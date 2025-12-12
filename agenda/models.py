from django.db import models
from django.contrib.auth.models import User

class Evento(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='eventos', default=1)
    fecha = models.DateField()
    titulo = models.CharField(max_length=50)
    descripcion = models.TextField()

    def __str__(self):
        return f"{self.fecha} - {self.titulo}"