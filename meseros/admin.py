from django.contrib import admin

from meseros.models import Meseros

# Register your models here.
#admin.site.register(Meseros)

@admin.register(Meseros)
class MeserosAdmin(admin.ModelAdmin):
    list_filter = ('nombre', 'nacionalidad')