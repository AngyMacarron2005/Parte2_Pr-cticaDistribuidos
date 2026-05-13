from xmlrpc.server import SimpleXMLRPCServer

# Persistencia en memoria: lista para los últimos 5 cálculos
registro_historial = []

def calcular_imc(peso, altura):
    """Calcula el IMC y clasifica el resultado con manejo de errores."""
    # Validación de errores solicitada
    if peso <= 0 or altura <= 0:
        return "Error: El peso y la altura deben ser valores positivos mayores a cero."
    
    try:
        imc = peso / (altura ** 2)
        categoria = ""

        if imc < 18.5:
            categoria = "Bajo peso"
        elif 18.5 <= imc < 25:
            categoria = "Normal"
        elif 25 <= imc < 30:
            categoria = "Sobrepeso"
        else:
            categoria = "Obesidad"

        resultado = f"IMC: {imc:.2f} - Categoría: {categoria}"
        
        # Guardar en el historial (solo los últimos 5)
        registro_historial.append(resultado)
        if len(registro_historial) > 5:
            registro_historial.pop(0) # Elimina el más antiguo
            
        return resultado
    except Exception as e:
        return f"Error inesperado en el servidor: {str(e)}"

def historial():
    """Retorna la lista de los últimos cálculos realizados."""
    if not registro_historial:
        return "El historial está vacío."
    return registro_historial

# Configuración del servidor
server = SimpleXMLRPCServer(("localhost", 8080), logRequests=True)
server.register_function(calcular_imc, "calcular_imc")
server.register_function(historial, "historial")

print("Servidor RPC de Salud escuchando en el puerto 8080...")
server.serve_forever()