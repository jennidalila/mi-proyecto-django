# core/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, LoginView, HomeView

# 1. Creamos el router de Django Rest Framework
router = DefaultRouter()

# 2. Registramos el CRUD de usuarios en la API
# Esto genera automáticamente rutas como:
# GET /api/users/          -> Listar usuarios
# POST /api/users/         -> Crear usuario
# GET /api/users/<id>/     -> Ver un usuario
# PUT/PATCH /api/users/<id>/ -> Actualizar usuario
# DELETE /api/users/<id>/  -> Borrar usuario
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    # --- Rutas de la API ---
    # Incluimos las rutas del CRUD bajo el prefijo 'api/'
    path('api/', include(router.urls)),

    # --- Rutas Web (HTML) ---
    path('login/', LoginView.as_view(), name='login'),
    path('', HomeView.as_view(), name='home'),
]