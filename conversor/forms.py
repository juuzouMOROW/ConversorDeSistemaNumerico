from django import forms

class BinarioForm(forms.Form):
    numero_binario = forms.CharField(
        max_length=32,
        label='Número Binario',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese un número binario (ej: 101010)'
        })
    )
    
    def clean_numero_binario(self):
        binario = self.cleaned_data['numero_binario']
        
        # Validar que solo contenga 0s y 1s
        if not all(c in '01' for c in binario):
            raise forms.ValidationError("Error: Solo se permiten caracteres 0 y 1")
        
        # Validar que no esté vacío
        if not binario:
            raise forms.ValidationError("Error: Este campo no puede estar vacío")
            
        return binario