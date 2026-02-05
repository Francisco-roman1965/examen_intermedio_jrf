from django.db import models

from clientes.models import Clientes

# Create your models here.
class Pedido(models.Model):
    fecha = models.DateField()

    clientes = models.ForeignKey(Clientes, on_delete=models.CASCADE)

