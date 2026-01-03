from rest_framework import serializers
from .models import User 

class UserSerializer(serializers.ModelSerializer): #le UserSerializer: le serializer pour convertir User en JSON
    class Meta:  #sert à dire quel modèle utiliser et quels champs inclure.
        model = User
        fields='__all__'