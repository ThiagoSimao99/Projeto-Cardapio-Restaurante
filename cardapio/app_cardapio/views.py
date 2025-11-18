# cardapio/views.py
from django.shortcuts import render
from .models import Prato  # Importe seu modelo de Prato

def mostrar_cardapio(request):
    # Dicionário para guardar os pratos por categoria
    pratos_por_categoria = {}

    # Pega as categorias direto das "choices" do modelo
    for categoria_id, categoria_nome in Prato.CATEGORIA_CHOICES:

        # Filtra os pratos daquela categoria E que estejam disponíveis
        pratos = Prato.objects.filter(
            categoria=categoria_id, 
            disponivel=True
        ).order_by('nome') # Ordena por nome

        # Só adiciona a categoria ao dicionário se ela tiver pratos
        if pratos.exists():
            pratos_por_categoria[categoria_nome] = pratos

    # 'contexto' é o dicionário de dados que será enviado ao HTML
    contexto = {
        'pratos_por_categoria': pratos_por_categoria
    }

    # "render" junta os dados (contexto) com o template (HTML) e envia ao usuário
    return render(request, 'app_cardapio/cardapio.html', contexto)