import xmlrpc.client

# Conexión al servidor
proxy = xmlrpc.client.ServerProxy("http://localhost:8080/")

print("--- PRUEBAS DE CÁLCULO DE IMC ---")

# Prueba 1: Caso Normal
print(f"Prueba 1 (70kg, 1.75m): {proxy.calcular_imc(70, 1.75)}")

# Prueba 2: Caso Sobrepeso/Obesidad
print(f"Prueba 2 (95kg, 1.70m): {proxy.calcular_imc(95, 1.70)}")

# Prueba 3: Error - Altura cero
print(f"Prueba 3 (Error - Altura 0): {proxy.calcular_imc(60, 0)}")

# Prueba 4: Error - Peso negativo
print(f"Prueba 4 (Error - Peso negativo): {proxy.calcular_imc(-50, 1.60)}")

# Prueba adicional para llenar el historial
proxy.calcular_imc(50, 1.65) # Bajo peso
proxy.calcular_imc(80, 1.80) # Normal

print("\n--- CONSULTA DE HISTORIAL (Últimos 5) ---")
lista_historial = proxy.historial()

if isinstance(lista_historial, list):
    for i, registro in enumerate(lista_historial, 1):
        print(f"{i}. {registro}")
else:
    print(lista_historial)