from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from motorartigos.models import Autor, Artigo, EixoTecnologia


def index(request):
    termo = request.GET.get('q', '')
    eixo_id = request.GET.get('eixo', '')

    artigos = Artigo.objects.filter(publicada=True)
    eixo_selecionado = None
    django_destaque = None
    django_lista = None

    if termo:
        artigos = artigos.filter(
            Q(titulo__icontains=termo) |
            Q(id_fk_autor__nome__icontains=termo) |
            Q(id_fk_eixo__nome__icontains=termo)
        )

    if eixo_id:
        eixo_selecionado = get_object_or_404(EixoTecnologia, id=eixo_id)
        artigos = artigos.filter(id_fk_eixo=eixo_selecionado)

    if not termo and not eixo_id:
        django_artigos = Artigo.objects.filter(publicada=True, id_fk_eixo__nome__iexact='django')
        if django_artigos.exists():
            django_destaque = django_artigos.first()
            django_lista = django_artigos[1:5]

    return render(request, 'motorartigos/index.html', {
        'artigos': artigos,
        'termo_busca': termo,
        'eixo_selecionado': eixo_selecionado,
        'django_destaque': django_destaque,
        'django_lista': django_lista,
    })


def artigo(request, id):
    artigo = get_object_or_404(Artigo, id=id, publicada=True)
    return render(request, 'motorartigos/artigo.html', {'artigo': artigo})