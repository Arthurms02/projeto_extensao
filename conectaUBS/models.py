from django.db import models
from django.contrib.auth.models import User


class PerfilUBS(models.Model):
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=255)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    foto = models.ImageField(upload_to='ubs_fotos/', blank=True, null=True)
    horario_funcionamento = models.CharField(max_length=100)
    biografia = models.TextField(blank=True)
    administrador = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='ubs_administrada')
    servicos_oferecidos = models.ManyToManyField('ServicoOferecido', blank=True)


    def __str__(self):
        return self.nome


class NossaEquipe(models.Model):
    nome_membro = models.CharField(max_length=100)
    cargo = models.CharField(max_length=100)
    foto = models.ImageField(upload_to='equipe_fotos/', blank=True, null=True)
    perfil_ubs = models.ManyToManyField('PerfilUBS', blank=True)
    def __str__(self):
        return f"{self.nome_membro} - {self.cargo}"
    

class ServicoOferecido(models.Model):
    SERVIÇOS_CHOICES = [
        ('MED', 'Consulta Médica'),
        ('VAC', 'Vacinação'),
        ('EXA', 'Exames Laboratoriais'),
        ('ODO', 'Atendimento Odontológico'),
        ('PRE', 'Acompanhamento Pré-Natal'),
    ]
    nome_servico = models.CharField(max_length=3, choices=SERVIÇOS_CHOICES)

    def __str__(self):
        return f"{self.get_nome_servico_display()}"


    @property
    def get_icons_servicos(self):
        """ Retorna o ícone correspondente ao serviço oferecido. """
        if self.nome_servico == 'MED':
            return 'stethoscope'
        elif self.nome_servico == 'VAC':
            return 'syringe'
        elif self.nome_servico == 'EXA':
            return 'vials'
        elif self.nome_servico == 'ODO':
            return 'tooth'
        elif self.nome_servico == 'PRE':
            return 'baby-carriage'
        else:
            return 'plus-circle'
        