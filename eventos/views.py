from django.shortcuts import render
from django.utils import timezone

from .models import Evento


def inicio(request):
    proximos = (
        Evento.objects.filter(publicado=True, fecha_inicio__gte=timezone.now())
        .select_related("categoria")[:6]
    )
    contexto = {
        "titulo": "Próximos eventos",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
        "eventos": proximos,
    }
    return render(request, "eventos/inicio.html", contexto)


def acerca(request):
    return render(request, "eventos/acerca.html")