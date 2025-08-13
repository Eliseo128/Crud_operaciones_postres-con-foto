from django.db import models
from django.utils import timezone

class Postres(models.Model):
    nombre = models.CharField(max_length=100, default='Sin nombre')
    precio = models.CharField(max_length=20, default='0.00')
    existencia = models.CharField(max_length=100, default='0')
    img_postre = models.FileField(upload_to='foto_postres/')  # Carpeta donde se guardan las imágenes
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'postres'  # Nombre de la tabla en la base de datos

    def __str__(self):
        return self.nombre