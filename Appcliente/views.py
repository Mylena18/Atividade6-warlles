from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, world. You're at the index page.")

def detalhe_cliente(request, cliente_id):
    return HttpResponse(f"Detalhes do cliente {cliente_id}.")

# Create your views here.
