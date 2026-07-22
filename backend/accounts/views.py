from django.conf import settings
from rest_framework import status
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


def _cookie_options(max_age):
    """Build common cookie flags from settings."""
    return {
        "max_age": max_age,
        "httponly": getattr(settings, "AUTH_COOKIE_HTTP_ONLY", True),
        "secure": getattr(settings, "AUTH_COOKIE_SECURE", True),
        "samesite": getattr(settings, "AUTH_COOKIE_SAMESITE", "None"),
        "path": getattr(settings, "AUTH_COOKIE_PATH", "/"),
        "domain": getattr(settings, "AUTH_COOKIE_DOMAIN", None),
    }


def set_auth_cookies(response, access_token, refresh_token=None):
    """Set access/refresh cookies on a response object."""
    response.set_cookie(
        settings.AUTH_COOKIE,
        access_token,
        **_cookie_options(
            int(settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"].total_seconds())
        ),
    )

    if refresh_token:
        response.set_cookie(
            settings.AUTH_REFRESH_COOKIE,
            refresh_token,
            **_cookie_options(
                int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds())
            ),
        )


def clear_auth_cookies(response):
    """Delete access and refresh cookies from the response."""
    cookie_kwargs = {
        "path": getattr(settings, "AUTH_COOKIE_PATH", "/"),
        "domain": getattr(settings, "AUTH_COOKIE_DOMAIN", None),
        "samesite": getattr(settings, "AUTH_COOKIE_SAMESITE", "None"),
    }
    response.delete_cookie(settings.AUTH_COOKIE, **cookie_kwargs)
    response.delete_cookie(settings.AUTH_REFRESH_COOKIE, **cookie_kwargs)


class LoginRequestSerializer(serializers.Serializer):
    """Schema serializer for cookie-based login input."""

    email = serializers.CharField(
        help_text="Email address used as username (e.g. name@company.com)."
    )
    password = serializers.CharField(write_only=True, help_text="User password.")


class MessageResponseSerializer(serializers.Serializer):
    """Schema serializer for message-only responses."""

    detail = serializers.CharField()


class CookieTokenObtainPairView(TokenObtainPairView):
    """Authenticate a user and write JWT tokens to secure HttpOnly cookies.

    Frontend notes:
    - Send request with credentials mode enabled.
    - Response body intentionally does not include token strings.
    - Cookies are the single source of authentication state.
    """

    serializer_class = TokenObtainPairSerializer

    @extend_schema(
        summary="Login (Cookie-based JWT)",
        description=(
            "Validate credentials and set `access_token` / `refresh_token` cookies. "
            "For cross-origin SPAs, call with `credentials: 'include'`."
        ),
        request=LoginRequestSerializer,
        responses={
            200: OpenApiResponse(
                response=MessageResponseSerializer,
                description="Login successful, auth cookies set.",
                examples=[
                    OpenApiExample("Success", value={"detail": "Login successful"}),
                ],
            ),
            401: OpenApiResponse(description="Invalid credentials."),
        },
        tags=["Authentication - JWT Cookie"],
    )
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        access_token = serializer.validated_data["access"]
        refresh_token = serializer.validated_data["refresh"]

        response = Response({"detail": "Login successful"}, status=status.HTTP_200_OK)
        set_auth_cookies(
            response, access_token=access_token, refresh_token=refresh_token
        )
        return response

    post.__doc__ = "Login endpoint that stores access/refresh tokens in cookies."


class CookieTokenRefreshView(TokenRefreshView):
    """Issue a new access token from the refresh token cookie."""

    @extend_schema(
        summary="Refresh Access Token (Cookie-based JWT)",
        description=(
            "Read `refresh_token` from cookie and rotate access token cookie. "
            "No request body is required."
        ),
        request=None,
        responses={
            200: OpenApiResponse(
                response=MessageResponseSerializer,
                description="Access token refreshed and cookie updated.",
                examples=[
                    OpenApiExample("Success", value={"detail": "Token refreshed"}),
                ],
            ),
            401: OpenApiResponse(description="Refresh cookie missing or invalid."),
        },
        tags=["Authentication - JWT Cookie"],
    )
    def post(self, request, *args, **kwargs):
        refresh_token = request.COOKIES.get(settings.AUTH_REFRESH_COOKIE)

        if not refresh_token:
            return Response(
                {"detail": "No refresh token cookie found."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        serializer = self.get_serializer(data={"refresh": refresh_token})
        serializer.is_valid(raise_exception=True)
        access_token = serializer.validated_data["access"]
        rotated_refresh_token = serializer.validated_data.get("refresh")

        response = Response({"detail": "Token refreshed"}, status=status.HTTP_200_OK)
        set_auth_cookies(
            response,
            access_token=access_token,
            refresh_token=rotated_refresh_token,
        )
        return response

    post.__doc__ = "Refresh endpoint that reads refresh token from cookie only."


class LogoutView(APIView):
    """Blacklist refresh token (if present) and clear auth cookies."""

    @extend_schema(
        summary="Logout (Cookie-based JWT)",
        description=(
            "Invalidate refresh token when available and clear auth cookies. "
            "Always returns success to keep logout idempotent."
        ),
        request=None,
        responses={
            200: OpenApiResponse(
                response=MessageResponseSerializer,
                description="Cookies cleared.",
                examples=[
                    OpenApiExample("Success", value={"detail": "Logged out"}),
                ],
            ),
        },
        tags=["Authentication - JWT Cookie"],
    )
    def post(self, request):
        refresh_token = request.COOKIES.get(settings.AUTH_REFRESH_COOKIE)

        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except Exception:
                pass

        response = Response({"detail": "Logged out"}, status=status.HTTP_200_OK)
        clear_auth_cookies(response)
        return response
