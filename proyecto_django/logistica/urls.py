from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.lista_recepciones,
        name='lista_recepciones'
    ),


    path(
        'crear/',
        views.crear_recepcion,
        name='crear_recepcion'
    ),


    path(
        'editar/<int:id>/',
        views.editar_recepcion,
        name='editar_recepcion'
    ),


    path(
        'eliminar/<int:id>/',
        views.eliminar_recepcion,
        name='eliminar_recepcion'
    ),

]