from django.contrib.auth import get_user_model
from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView
from rest_framework import viewsets, permissions
from .serializers import UserSerializer

User = get_user_model()

# ==========================================
# 1. ENDPOINTS DE LA API (REST Framework + JWT)
# ==========================================

class UserViewSet(viewsets.ModelViewSet):
    """
    CRUD completo para los Usuarios de Apuestas.
    Accesible mediante /api/users/
    """
    queryset = User.objects.all().order_by('-id') # Muestra los últimos registrados primero
    serializer_class = UserSerializer
    
    # Requisito profesional: Solo usuarios autenticados con JWT pueden usar el CRUD
    permission_classes = [permissions.IsAuthenticated]


# ==========================================
# 2. VISTAS WEB (Renderizan las plantillas HTML)
# ==========================================

class LoginView(View):
    """Renderiza la pantalla de inicio de sesión."""
    template_name = 'login.html'

    def get(self, request):
        return render(request, self.template_name)


class HomeView(TemplateView):
    """
    Renderiza la página principal donde se mostrará 
    el CRUD visual y el estado de las apuestas.
    """
    template_name = 'home.html'