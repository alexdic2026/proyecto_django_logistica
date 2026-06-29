from django.shortcuts import render, redirect, get_object_or_404
from .models import Recepcion
from .forms import RecepcionForm
from django.core.paginator import Paginator



def lista_recepciones(request):

    recepciones = Recepcion.objects.all()

    paginator = Paginator(recepciones, 10)

    pagina = request.GET.get('page')

    recepciones = paginator.get_page(pagina)


    return render(
        request,
        'logistica/lista.html',
        {
            'recepciones': recepciones
        }
    )



def crear_recepcion(request):

    if request.method == 'POST':

        form = RecepcionForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('lista_recepciones')


    else:

        form = RecepcionForm()


    return render(
        request,
        'logistica/crear.html',
        {
            'form': form
        }
    )



def editar_recepcion(request, id):

    recepcion = get_object_or_404(
        Recepcion,
        id=id
    )


    if request.method == 'POST':

        form = RecepcionForm(
            request.POST,
            instance=recepcion
        )

        if form.is_valid():

            form.save()

            return redirect('lista_recepciones')


    else:

        form = RecepcionForm(
            instance=recepcion
        )


    return render(
        request,
        'logistica/editar.html',
        {
            'form': form
        }
    )



def eliminar_recepcion(request, id):

    recepcion = get_object_or_404(
        Recepcion,
        id=id
    )


    if request.method == 'POST':

        recepcion.delete()

        return redirect('lista_recepciones')


    return render(
        request,
        'logistica/eliminar.html',
        {
            'recepcion': recepcion
        }
    )



def crear_recepcion(request):

    if request.method == 'POST':

        form = RecepcionForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('lista_recepciones')


    else:

        form = RecepcionForm()


    return render(
        request,
        'logistica/crear.html',
        {
            'form': form
        }
    )



def editar_recepcion(request, id):

    recepcion = get_object_or_404(
        Recepcion,
        id=id
    )


    if request.method == 'POST':

        form = RecepcionForm(
            request.POST,
            instance=recepcion
        )

        if form.is_valid():

            form.save()

            return redirect('lista_recepciones')


    else:

        form = RecepcionForm(
            instance=recepcion
        )


    return render(
        request,
        'logistica/editar.html',
        {
            'form': form
        }
    )



def eliminar_recepcion(request, id):

    recepcion = get_object_or_404(
        Recepcion,
        id=id
    )


    if request.method == 'POST':

        recepcion.delete()

        return redirect('lista_recepciones')


    return render(
        request,
        'logistica/eliminar.html',
        {
            'recepcion': recepcion
        }
    )

# Create your views here.
