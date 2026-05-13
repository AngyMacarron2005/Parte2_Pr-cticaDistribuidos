import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8080/")

print("--- PRUEBAS DE CÁLCULO DE IMC ---")

print(f"Prueba 1 (70kg, 1.75m): {proxy.calcular_imc(70, 1.75)}")

print(f"Prueba 2 (95kg, 1.70m): {proxy.calcular_imc(95, 1.70)}")

print(f"Prueba 3 (Error - Altura 0): {proxy.calcular_imc(60, 0)}")

print(f"Prueba 4 (Error - Peso negativo): {proxy.calcular_imc(-50, 1.60)}")

proxy.calcular_imc(50, 1.65)
proxy.calcular_imc(80, 1.80) 

print("\n--- CONSULTA DE HISTORIAL (Últimos 5) ---")
lista_historial = proxy.historial()

if isinstance(lista_historial, list):
    for i, registro in enumerate(lista_historial, 1):
        print(f"{i}. {registro}")
else:
    print(lista_historial)