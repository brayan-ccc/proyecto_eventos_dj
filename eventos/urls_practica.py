from django.urls import path
 
from . import views_practica as v

app_name = "practica"

urlpatterns = [
    path("", v.indice, name="indice"),
    path("hola/<str:nombre>/", v.hola, name="hola"),
    path("doble/<int:numero>/", v.doble, name="doble"),
    path("verificar/<int:numero>/", v.par_o_impar, name = "verificar_par")
]

