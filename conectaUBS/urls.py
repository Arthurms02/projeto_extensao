from django.urls import path
from .views import FormularioView, HomeView, PerfilView, ChatView


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('perfil/<int:pk>/', PerfilView.as_view(), name='perfil'),
    path('formulario/', FormularioView.as_view(), name='formulario'),
    path('chat/', ChatView.as_view(), name='chat'),
]