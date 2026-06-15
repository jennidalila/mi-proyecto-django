# core/serializers.py
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

# 1. Enseña a JWT a usar el Email en lugar del Username para iniciar sesión
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = User.USERNAME_FIELD

# 2. Serializador para el CRUD de tus Usuarios de Apuestas
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'saldo', 'password']
        extra_kwargs = {
            'password': {'write_only': True} # La contraseña no se mostrará al hacer GET
        }

    def create(self, validated_data):
        # Encripta la contraseña de forma segura al crear un usuario en el CRUD
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user