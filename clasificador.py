# Tema 2: Análisis de metodología de resolución de problemas
# Práctica 2: Clasificación de Números

def clasificar_numeros(lista):
    # Definición precisa de variables contadoras
    positivos = 0
    negativos = 0
    ceros = 0
    
    # Bucle para recorrer la lista de datos discretos
    for num in lista:
        # Estructuras condicionales para determinar la categoría del número
        if num > 0:
            positivos += 1
        elif num < 0:
            negativos += 1
        else:
            ceros += 1
            
    return positivos, negativos, ceros

if __name__ == "__main__":
    print("=== PRÁCTICA 2: CLASIFICADOR DE NÚMEROS ===")
    entrada = input("Introduce números separados por espacios (ej: 10 -5 0 3 -2): ")
    
    try:
        # Conversión de la entrada de texto a una lista de números flotantes
        numeros = [float(x) for x in entrada.split()]
        pos, neg, cer = clasificar_numeros(numeros)
        
        print("\n--- RESULTADOS DEL ANÁLISIS ---")
        print(f"Total de elementos evaluados: {len(numeros)}")
        print(f"Números Positivos: {pos}")
        print(f"Números Negativos: {neg}")
        print(f"Cantidad de Ceros: {cer}")
    except ValueError:
        print("Error: Por favor, introduce únicamente valores numéricos válidos.")
