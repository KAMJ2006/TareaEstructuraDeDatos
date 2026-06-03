
from django.shortcuts import render

def presentacion(request):
    contexto = {}

    if request.method == 'POST':
        numeros_texto = request.POST.get('numeros', '')
        
        try:
    
            lista_numeros = list(map(lambda x: int(x.strip()), numeros_texto.split(','))) #5,6,7,8 [" 5 ", " 6 ", " 7 ", "8"]
            
            if lista_numeros:
                suma_total = sum(lista_numeros)
                promedio = suma_total / len(lista_numeros)
                numero_mayor = max(lista_numeros)
                numero_menor = min(lista_numeros)

                pares = list(filter(lambda x: x % 2 == 0, lista_numeros))
                impares = list(filter(lambda x: x % 2 != 0, lista_numeros))

                cuadrados = list(map(lambda x: x ** 2, lista_numeros))

                mayores_al_promedio = list(filter(lambda x: x > promedio, lista_numeros))
                mensajes_destacados = list(map(lambda x: f"¡El número {x} superó el promedio!", mayores_al_promedio))

                contexto = {
                    'numeros_ingresados': lista_numeros,
                    'suma_total': suma_total,
                    'promedio': round(promedio, 2), 
                    'numero_mayor': numero_mayor,
                    'numero_menor': numero_menor,
                    'pares': pares,
                    'impares': impares,
                    'cuadrados': cuadrados,
                    'mensajes_destacados': mensajes_destacados,
                }
        except ValueError:
            contexto['error'] = "Error: Por favor, ingresa únicamente números separados por comas."

    return render(request, 'base.html', contexto)