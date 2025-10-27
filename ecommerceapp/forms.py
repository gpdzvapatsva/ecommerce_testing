# forms.py
from django import forms
from .models import Products  # import your model


class ProductsForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = '__all__'  # list your actual model fields
