from django.contrib.auth.models import AbstractUser
from django.db import models

class UsuarioApuestas(AbstractUser):
    # 1. Forzamos a que el email sea único y obligatorio en la base de datos
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    
    # 2. Agregamos un campo personalizado para tu temática de apuestas
    saldo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    # 3. LE DECIMOS A DJANGO Y A JWT QUE EL EMAIL ES EL NUEVO USERNAME PARA LOGUEARSE
    USERNAME_FIELD = 'email'
    
    # Campos obligatorios que te pedirá Django si creas un administrador por consola
    REQUIRED_FIELDS = ['username'] 

    def __str__(self):
        return f"{self.email} - Saldo: ${self.saldo}"