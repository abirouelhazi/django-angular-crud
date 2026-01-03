from django.urls import path
from django import urls
from .views import UserDetail, UserList, helloworld


urlpatterns = [
    path('users/', UserList.as_view(), name='Users'),
    path('user/<int:pk>', UserDetail.as_view(), name='User'),
    path('hello/', helloworld, name='hello')
]


#as_view() permet de les utiliser comme des fonctions de vue.
"""
Pourquoi pk ?
Dans Django, pk (primary key) est souvent utilisé pour référencer un objet unique. Django REST Framework sait automatiquement que pk correspond à l’ID du modèle.

"""

"""
Nommer une URL avec name="..." permet de la retrouver facilement.
Évite d’écrire l’URL en dur, ce qui facilite la maintenance.
Utilisable avec reverse() en Python et {% url %} dans les templates.

"""
"""
1️⃣ Si helloworld est une fonction de vue (Vue basée sur une fonction - FBV)
👉 Il ne faut pas utiliser .as_view()
✔ Ici, helloworld est appelé directement, car c'est une fonction.

2️⃣ Si helloworld est une classe de vue (Vue basée sur une classe - CBV)
👉 Il faut utiliser .as_view()
✔ Ici, helloworld.as_view() transforme la classe en une fonction de vue utilisable par Django.
"""