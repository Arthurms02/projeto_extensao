from django.urls import path
from .views import FormularioView, HomeView, PerfilView


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('perfil/', PerfilView.as_view(), name='perfil'),
    path('formulario/', FormularioView.as_view(), name='formulario'),   
]