from django.db import models

# Create your models here.
class Platos(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.CharField(max_length=5, default=0)

    def __str__(self):
        return "plato {}".format(self.nombre)

