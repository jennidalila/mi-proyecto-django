# core/views.py
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
import requests
from rest_framework import viewsets, permissions
from .serializers import UserSerializer, TodoSerializer
from .models import Todo

User = get_user_model()

# ---------- API ----------
class UserViewSet(viewsets.ModelViewSet):
    """CRUD API for User (JWT protected)."""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]

# ---------- Web views ----------
class LoginView(View):
    template_name = 'login.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if not email or not password:
            messages.error(request, 'Por favor, completa todos los campos')
            return render(request, self.template_name)
            
        # Usar autenticación estándar de Django
        from django.contrib.auth import authenticate, login
        user = authenticate(request, email=email, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Credenciales incorrectas')
            return render(request, self.template_name)
@method_decorator(login_required, name='dispatch')
class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        token = self.request.session.get('access')
        headers = {'Authorization': f'Bearer {token}'} if token else {}
        resp = requests.get(self.request.build_absolute_uri('/api/users/'), headers=headers)
        ctx['users'] = resp.json() if resp.status_code == 200 else []
        return ctx

# Visual CRUD for Users (admin‑like UI)
class UserCreateView(CreateView):
    model = User
    fields = ('username', 'email', 'first_name', 'last_name', 'password')
    template_name = 'user_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.set_password(form.cleaned_data['password'])
        return super().form_valid(form)

class UserUpdateView(UpdateView):
    model = User
    fields = ('email', 'first_name', 'last_name')
    template_name = 'user_form.html'
    success_url = reverse_lazy('home')

class UserDeleteView(DeleteView):
    model = User
    template_name = 'user_confirm_delete.html'
    success_url = reverse_lazy('home')

class UserDetailView(DetailView):
    model = User
    template_name = 'user_detail.html'