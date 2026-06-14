# core/urls.py
from django.urls import path
from .views import (
    LoginView, HomeView,
    UserCreateView, UserUpdateView, UserDeleteView, UserDetailView,
)

urlpatterns = [
    # Web routes (no prefix needed)
    path('login/', LoginView.as_view(), name='login'),
    path('', HomeView.as_view(), name='home'),
    path('users/create/', UserCreateView.as_view(), name='user-create'),
    path('users/<int:pk>/edit/', UserUpdateView.as_view(), name='user-update'),
    path('users/<int:pk>/delete/', UserDeleteView.as_view(), name='user-delete'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
]