# cardapio/urls.py
from django.urls import path
from . import views  # Importa as views do app atual

urlpatterns = [
    # O path '' significa a URL raiz do app (ex: www.site.com/)
    # views.mostrar_cardapio é a função que será chamada
    # name='pagina_cardapio' é um apelido para essa rota
    path('', views.mostrar_cardapio, name='pagina_cardapio'),
]