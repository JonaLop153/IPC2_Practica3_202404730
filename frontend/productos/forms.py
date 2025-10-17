# frontend/productos/forms.py
from django import forms

class ProductoForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    categoria = forms.CharField(max_length=100)
    descripcion = forms.CharField(widget=forms.Textarea)
    precio = forms.DecimalField(max_digits=10, decimal_places=2)
    cantidad_en_stock = forms.IntegerField(min_value=0)
    fecha_vencimiento = forms.CharField(max_length=20, required=False)