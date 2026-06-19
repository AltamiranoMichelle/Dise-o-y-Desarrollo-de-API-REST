from django.db import models
from django.contrib.auth.models import User

from django.db import models

class Genero(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre
    

class Artista(models.Model):
    TIPO_ARTISTA = [
        ('SOLO', 'Solista'),
        ('BANDA', 'Banda/Grupo'),
    ]
    
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_ARTISTA)
    genero_principal = models.ForeignKey(Genero, on_delete=models.SET_NULL, null=True, related_name='artistas_principales')
    generos = models.ManyToManyField(Genero, related_name='artistas', blank=True)  
    pais_origen = models.CharField(max_length=100, blank=True)
    año_formacion = models.IntegerField(null=True, blank=True)
    biografia = models.TextField(blank=True)
    imagen_url = models.URLField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre
    

class Album(models.Model):
    titulo = models.CharField(max_length=200)
    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name='albumes')
    genero = models.ForeignKey(Genero, on_delete=models.SET_NULL, null=True, related_name='albumes')
    año_lanzamiento = models.IntegerField()
    portada_url = models.URLField(blank=True, null=True)
    descripcion = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.titulo} - {self.artista.nombre}"
    

class Cancion(models.Model):
    titulo = models.CharField(max_length=200)
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='canciones')
    duracion = models.DurationField(help_text="Duración de la canción (HH:MM:SS)")
    numero_pista = models.IntegerField()
    genero = models.ForeignKey(Genero, on_delete=models.SET_NULL, null=True, related_name='canciones')
    reproducciones = models.IntegerField(default=0)
    letra = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo