from rest_framework import serializers
from .models import Genero, Artista, Album, Cancion

class GeneroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genero
        fields = '__all__'

class ArtistaSerializer(serializers.ModelSerializer):
    generos_nombres = serializers.StringRelatedField(source='generos', many=True, read_only=True)
    genero_principal_nombre = serializers.StringRelatedField(source='genero_principal', read_only=True)
    
    class Meta:
        model = Artista
        fields = '__all__'

class AlbumSerializer(serializers.ModelSerializer):
    artista_nombre = serializers.StringRelatedField(source='artista', read_only=True)
    genero_nombre = serializers.StringRelatedField(source='genero', read_only=True)
    
    class Meta:
        model = Album
        fields = '__all__'

class CancionSerializer(serializers.ModelSerializer):
    album_titulo = serializers.StringRelatedField(source='album', read_only=True)
    genero_nombre = serializers.StringRelatedField(source='genero', read_only=True)
    
    class Meta:
        model = Cancion
        fields = '__all__'