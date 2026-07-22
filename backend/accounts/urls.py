from django.urls import path, include
from accounts.views import CookieTokenObtainPairView, CookieTokenRefreshView, LogoutView


urlpatterns = [
    path('', include('djoser.urls')),
    # path('jwt/create/', CookieTokenObtainPairView.as_view(), name='jwt-create'),
    # path('jwt/refresh/', CookieTokenRefreshView.as_view(), name='jwt-refresh'),
    # path('jwt/logout/', LogoutView.as_view(), name='jwt-logout'),
    # Optional aliases for frontend readability.
    path('login/', CookieTokenObtainPairView.as_view(), name='login'),
    path('refresh/', CookieTokenRefreshView.as_view(), name='refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
