from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, world. You're at the index page.")

def detalhe_pedido(request, pedido_id):
    return HttpResponse(f"Detalhes do pedido {pedido_id}")

# Create your views here.
