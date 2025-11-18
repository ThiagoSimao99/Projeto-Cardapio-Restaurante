# cardapio/models.py
from django.db import models

class Prato(models.Model):
    # Opções para o campo 'categoria'
    CATEGORIA_CHOICES = [
        ('BEBIDAS', 'Bebidas'),
        ('ENTRADAS', 'Entradas'),
        ('PRINCIPAL', 'Prato Principal'),
        ('SOBREMESAS', 'Sobremesas'),
    ]

    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True) # blank=True significa que não é obrigatório
    preco = models.DecimalField(max_digits=6, decimal_places=2) # Ex: 9999.99
    categoria = models.CharField(max_length=50, choices=CATEGORIA_CHOICES, default='PRINCIPAL')
    disponivel = models.BooleanField(default=True)
    
    # --- ADICIONE ESTE CAMPO ---
    # 'upload_to' diz ao Django para salvar as fotos
    # dentro de uma pasta 'pratos/'
    foto = models.ImageField(upload_to='pratos/', blank=True, null=True)
    # (Usamos blank=True e null=True para que a foto seja opcional)

    def __str__(self):
        # Isso ajuda a mostrar um nome legível no Admin
        return self.nome