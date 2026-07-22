from django.conf import settings
from rest_framework import exceptions
from rest_framework.authentication import CSRFCheck
from rest_framework_simplejwt.authentication import JWTAuthentication


class CookieJWTAuthentication(JWTAuthentication):
    """Authenticate requests exclusively from the access-token cookie.

    This class intentionally ignores the ``Authorization`` header to enforce
    cookie-only authentication.

    CSRF enforcement can be enabled with ``AUTH_COOKIE_ENFORCE_CSRF=True``.
    """

    def enforce_csrf(self, request):
        """Run DRF's CSRF check and raise if validation fails."""
        check = CSRFCheck(lambda _: None)
        check.process_request(request)
        reason = check.process_view(request, None, (), {})
        if reason:
            raise exceptions.PermissionDenied(f"CSRF Failed: {reason}")

    def authenticate(self, request):
        raw_token = request.COOKIES.get(settings.AUTH_COOKIE)
        if raw_token is None:
            return None

        validated_token = self.get_validated_token(raw_token)
        if getattr(settings, "AUTH_COOKIE_ENFORCE_CSRF", False):
            self.enforce_csrf(request)
        return self.get_user(validated_token), validated_token
