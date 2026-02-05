from django.contrib import admin

from platos.models import Platos

# admin.site.register(Platos)
@admin.register(Platos)
class PlatosAdmin(admin.ModelAdmin):
    list_filter = ('nombre',)

