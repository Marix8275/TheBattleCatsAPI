from rest_framework import viewsets, filters, generics
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import ValidationError
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.models import User
from django.shortcuts import render
from .models import Cat
from .serializers import CatSerializer, RegisterSerializer
from .filters import CatFilter


# Create your views here.
class CatViewSet(viewsets.ModelViewSet):
    queryset = Cat.objects.all()  # Queryset que define todos los carros disponibles
    serializer_class = CatSerializer  # Serializador que se usará para este modelo

    # Solo permitir usar GET para non-admins
    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        if self.request.method in ['POST', 'PATCH', 'PUT', 'DELETE']:
            return [IsAdminUser()]
        return [IsAuthenticated()]

    # Solo permitir usar GET sin autenticación
    def get_authenticators(self):
        if self.request.method == 'GET':
            return []
        return [JWTAuthentication()]

    # Opcionalmente, puedes personalizar filtros, permisos o acciones aquí.
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = CatFilter  # Filtros personalizados para el modelo Cat

    # Campos permitidos para ordenar
    ordering_fields = ['damage', 'health', 'name', 'standingrange', 'speed', 'form']
    #ordering = ['id']  # Orden predeterminado


# RegisterView es la vista para el registro de usuarios
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

def index(request):
    return render(request, "index.html")