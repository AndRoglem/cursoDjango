from motorartigos.models import EixoTecnologia


def eixos_tecnologia(request):
    return {
        'todos_eixos': EixoTecnologia.objects.all(),
    }