from django.shortcuts import render
from .forms import BinarioForm
from .logica_conversion import realizar_conversiones

def conversor_binario(request):
    contexto = {}
    
    if request.method == 'POST':
        form = BinarioForm(request.POST)
        
        if form.is_valid():
            numero_binario = form.cleaned_data['numero_binario']
            
            # Realizar conversiones
            resultados = realizar_conversiones(numero_binario)
            
            contexto['resultados'] = resultados
            contexto['numero_binario'] = numero_binario
            contexto['mensaje_exito'] = f"Conversiones realizadas para: {numero_binario}"
    
    else:
        form = BinarioForm()
    
    contexto['form'] = form
    return render(request, 'conversor/index.html', contexto)