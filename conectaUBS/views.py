from django.shortcuts import render
from django.views.generic import TemplateView, DetailView
from .models import PerfilUBS, NossaEquipe, ServicoOferecido


class HomeView(TemplateView):
    template_name = 'home.html'

class PerfilView(DetailView):
    model = PerfilUBS
    template_name = 'perfil.html'
    context_object_name = 'perfil'

class FormularioView(TemplateView):
    template_name = 'formulario.html'

class ChatView(TemplateView):
    template_name = 'partials/chat.html'