from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect

def indice(request):
    return HttpResponse("Laboratorio de rutas: prueba /practica/hola/Ana/")

def hola(request, nombre):
    return HttpResponse(f"Hola, {nombre}. Bienvenido a mi proyecto de DJango.")


def doble(request, numero):
    return HttpResponse(f"El doble de {numero} es {numero * 2}.")

# EJERCICIO: Crear una vista que compruebe que un número es PAR o IMPAR 

def par_o_impar(request, numero):
    if numero % 2 == 0:
        return HttpResponse(f"El número {numero} es PAR")
    else:
        return HttpResponse(f"El número {numero} es IMPAR")