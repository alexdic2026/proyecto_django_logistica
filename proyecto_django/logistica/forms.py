from django import forms
from .models import Recepcion


class RecepcionForm(forms.ModelForm):

    class Meta:
        model = Recepcion
        fields = [
            'cliente',
            'producto',
            'banda',
            'peso_kg',
            'cantidad_bultos'
        ]


    def clean_peso_kg(self):
        peso = self.cleaned_data['peso_kg']

        if peso <= 0:
            raise forms.ValidationError(
                "El peso debe ser mayor que cero"
            )

        return peso


    def clean_cantidad_bultos(self):
        cantidad = self.cleaned_data['cantidad_bultos']

        if cantidad <= 0:
            raise forms.ValidationError(
                "La cantidad debe ser mayor que cero"
            )

        return cantidad