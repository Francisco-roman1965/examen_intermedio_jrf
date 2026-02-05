from django.db import models

# Create your models here.
class Meseros(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100)
    edad = models.CharField(max_length=10, null=True)
    def __str__(self):
        return "Don(ña) {} de {}".format(self.nombre, self.nacionalidad)


