from django import forms

class SearchForm(forms.Form):
    query = forms.CharField(
        label='Buscar produtos',
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: iPhone, sofá, bicicleta...'})
    )
