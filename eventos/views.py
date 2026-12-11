from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def inicio(request):
    contexto = {
        "titulo": "Jueves 26 de noviembre",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
        "eventos": "PostgreSQL",
        "nombre": "B. Adolfo Chila Quispe",
    }
    return render(request, "eventos/inicio.html", contexto)


def acerca(request):
    return render(request, "eventos/acerca.html")