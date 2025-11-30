from django.contrib import admin
from .models import PerfilUBS, NossaEquipe, ServicoOferecido




@admin.register(PerfilUBS)
class PerfilUBSAdmin(admin.ModelAdmin):
    list_display = ('nome', 'endereco', 'telefone', 'horario_funcionamento','get_admin_nome')
    readonly_fields = ('get_admin_nome',)
    search_fields = ('nome', 'endereco')
    list_filter = ('horario_funcionamento',)


    def get_admin_nome(self, obj):
        """ Retorna o nome do administrador associado à unidade. """
        if obj.administrador:
            return obj.administrador.username
        return "Sem Administrador"
    
    get_admin_nome.short_description = 'Administrador'

    def get_queryset(self,request):
        """ Filtrar o queryset para mostra apenas o que o usuário pode ver."""

        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs
        
        try:
            return qs.filter(administrador=request.user)
        except:
            return qs.none()
        
    
    def get_fieldsets(self, request, obj=None):
        """
        Controla exatamente quais campos aparecem no formulário de edição.
        """

        # Campos que todos podem ver/editar
        campos_basicos = ('nome', 'email', 'endereco', 'telefone', 'horario_funcionamento', 'foto', 'servicos_oferecidos', 'biografia')
        
        # Agora, decidimos qual campo de "admin" mostrar
        if request.user.is_superuser:
            # O Superuser vê o campo ORIGINAL, editável
            campos_de_admin = ('administrador',)
        else:
            # O usuário Staff vê o MÉTODO (só texto)
            campos_de_admin = ('get_admin_nome',)



        # Montamos o formulário
        fieldsets = (
            (None, {
                'fields': campos_basicos + campos_de_admin
            }),
        )
        return fieldsets


@admin.register(NossaEquipe)
class NossaEquipeAdmin(admin.ModelAdmin):
    list_display = ('nome_membro', 'cargo')
    search_fields = ('nome_membro', 'cargo')


    def get_queryset(self, request):
        """
        Filtra a lista principal. 
        Mostra TUDO para o superuser.
        Mostra APENAS o objeto do staff.
        """
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        
        # Filtra para mostrar apenas a unidade ligada ao usuário logado
        return qs.filter(perfil_ubs__administrador=request.user)


@admin.register(ServicoOferecido)

class ServicoOferecidoAdmin(admin.ModelAdmin):
    list_display = ('get_nome_servico_display',)
    search_fields = ('nome_servico',)

    def get_queryset(self,request):
        """ Filtrar o queryset para mostra apenas o que o usuário pode ver."""

        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs
        
        try:
            return qs.filter(ubs__administrador=request.user)
        except:
            return qs.none()