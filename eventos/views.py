from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.http import HttpResponse
from .models import Evento, Categoria


def inicio(request):
    proximos = (
        Evento.objects.filter(publicado=True, fecha_inicio__gte=timezone.now())
        .select_related("categoria")[:6]
    )
    contexto = {
        "titulo": "Jueves 26 de noviembre",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
        "eventos": proximos,
    }
    return render(request, "eventos/inicio.html", contexto)

def detalle(request, pk):
    evento = get_object_or_404(
        Evento.objects.select_related("categoria"), pk=pk, publicado=True
    )
    return render(request, "eventos/detalle.html", {"evento": evento})

def categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    eventos = categoria.eventos.filter(
        publicado=True, fecha_inicio__gte=timezone.now()
    ).select_related("categoria")
    contexto = {
        "titulo": categoria.nombre,
        "subtitulo": f"Próximos eventos de la categoría {categoria.nombre}.",
        "eventos": eventos,
    }
    return render(request, "eventos/inicio.html", contexto)



def acerca(request):
    return render(request, "eventos/acerca.html")