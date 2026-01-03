from django.http import HttpRequest, HttpResponse
from .models import User
from .serializer import UserSerializer
from rest_framework import generics

# user by id - get - update - delete
#la méthode retrieve est utilisée pour obtenir un seul objet par son ID.
# RetrieveDestroyAPIView ne supporte pas POST (ajouter) ni PUT (modifier).
class UserDetail(generics.RetrieveUpdateDestroyAPIView): #Retrieve(get) + Destroy(delete)   
    queryset = User.objects.all() #recupere tous les utilisateurs
    serializer_class = UserSerializer # Utilise UserSerializer pour convertir les données
    
#get users
class UserList(generics.ListCreateAPIView): #list(get): retourne tous les users + create(post) ajoute un nouvel utilisateur dans la base
    queryset = User.objects.all() #recupere tous les utilisateurs
    serializer_class = UserSerializer # Utilise UserSerializer pour convertir les données

# hello world
def helloworld(HttpRequest):
    return HttpResponse("Hello World!")
    
    
    
    
