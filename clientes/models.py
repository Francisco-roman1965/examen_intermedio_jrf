from django.db import models

# Create your models here.
class Clientes(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    dni = models.CharField(max_length=8)

    def __str__(self):
        return "Don(ña) {} con DNI {}".format(self.nombre, self.dni)
