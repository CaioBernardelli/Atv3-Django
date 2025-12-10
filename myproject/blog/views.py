from datetime import date
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
# Create your views here.

def welcome(request):
    return HttpResponse("Bem vindo ao meu blog!")

def eco(request, texto):
    return HttpResponse(f"Você digitou: {texto}")

def info(request):
    data = {"disciplina": "RAD", "framework": "Django", "semestre": "2025.2"}
    return JsonResponse(data)

def home(request):
    contexto = {
        "nome": "kaua",
        "now": date.today(), 
        "is_logged_in": True,
        "age": 20,
        "role": "user",
        "produtos": [
            {"nome": "Banana", "preco": 1.50},
            {"nome": "Maçã", "preco": 2.00},
            {"nome": "Uva", "preco": 1.00}
        ]
        }
    return render(request, "blog/home.html", contexto)

def mult(request, num):
    
    return render(request, "blog/numero.html", {"num":int(num)*2})

def contato(request, phone):
        context = {
            "phone": phone
        }
        return render(request, "blog/contato.html", context)

def about(request):
    return render(request, "blog/about.html")
