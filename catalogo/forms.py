from django import forms
from .models import Categoria, Producto


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = (
            "codigo",
            "nombre",
            "categoria",
            "descripcion",
            "precio",
            "stock",
            "stock_minimo",
            "activo",
            "fecha_vencimiento",
        )
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
            "fecha_vencimiento": forms.DateInput(
                format="%Y-%m-%d", attrs={"type": "date"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["fecha_vencimiento"].input_formats = ["%Y-%m-%d"]

    def clean_stock_minimo(self):
        val = self.cleaned_data.get("stock_minimo")
        return 0 if val is None else val

    def clean_codigo(self):
        codigo = self.cleaned_data["codigo"].strip().upper()
        if (
            Producto.objects.filter(codigo__iexact=codigo)
            .exclude(pk=self.instance.pk)
            .exists()
        ):
            raise forms.ValidationError("Ya existe un producto con ese código.")
        return codigo


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ("nombre", "descripcion")
        widgets = {"descripcion": forms.Textarea(attrs={"rows": 3})}

    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"].strip()
        if (
            Categoria.objects.filter(nombre__iexact=nombre)
            .exclude(pk=self.instance.pk)
            .exists()
        ):
            raise forms.ValidationError("Ya existe esa categoría.")
        return nombre
