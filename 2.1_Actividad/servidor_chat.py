import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432

# Lista para guardar los sockets de los clientes conectados
clientes_conectados = []

def broadcast(mensaje, conexion_emisor):
    """Envía un mensaje a todos los clientes excepto al que lo envió."""
    for cliente in clientes_conectados:
        if cliente != conexion_emisor:
            try:
                cliente.sendall(mensaje)
            except:
                # Si hay error al enviar, asumimos que el cliente se desconectó
                cliente.close()
                if cliente in clientes_conectados:
                    clientes_conectados.remove(cliente)

def manejar_cliente(conexion, direccion):
    """Función que se ejecuta en un hilo separado para cada cliente."""
    print(f"Nueva conexión desde {direccion[0]}:{direccion[1]}")
    clientes_conectados.append(conexion)
    
    while True:
        try:
            # Esperamos recibir datos (hasta 1024 bytes)
            datos = conexion.recv(1024)
            if not datos:
                break
            
            mensaje = datos.decode('utf-8')
            
            # Obtener el timestamp actual
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # Formatear el registro para la consola del servidor
            log_servidor = f"[{timestamp}] {direccion[0]}:{direccion[1]} → '{mensaje}'"
            print(log_servidor)
            
            # Lógica para desconectar limpiamente
            if mensaje.strip().upper() == 'SALIR':
                break
                
            # Hacer broadcast a los demás (enviamos el mensaje con la info de quién lo mandó)
            mensaje_broadcast = f"[{direccion[1]}]: {mensaje}".encode('utf-8')
            broadcast(mensaje_broadcast, conexion)
            
        except Exception as e:
            print(f"Error con el cliente {direccion}: {e}")
            break

    # Cuando el ciclo termina (por error o por SALIR), limpiamos la conexión
    print(f"Desconectando a {direccion[0]}:{direccion[1]}")
    if conexion in clientes_conectados:
        clientes_conectados.remove(conexion)
    conexion.close()

def iniciar_servidor():
    # Creamos el socket del servidor
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        # Permite reutilizar el puerto inmediatamente si reinicias el servidor
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORT))
        servidor.listen()
        print(f"Servidor escuchando en {HOST}:{PORT}...")

        while True:
            # Aceptamos una nueva conexión (esto bloquea hasta que alguien se conecte)
            conexion, direccion = servidor.accept()
            
            # Creamos un hilo nuevo para este cliente
            hilo_cliente = threading.Thread(target=manejar_cliente, args=(conexion, direccion))
            hilo_cliente.start()

if __name__ == "__main__":
    iniciar_servidor()