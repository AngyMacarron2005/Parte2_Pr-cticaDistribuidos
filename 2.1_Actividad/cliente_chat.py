import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 65432

def recibir_mensajes(sock):
    """Escucha constantemente mensajes del servidor."""
    while True:
        try:
            datos = sock.recv(1024)
            if not datos:
                break
            print(f"\n{datos.decode('utf-8')}")
        except:
            break

def iniciar_cliente():
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORT))
        print("Conectado al servidor. Escribe tu mensaje (o 'SALIR' para salir).")
        
        hilo_escucha = threading.Thread(target=recibir_mensajes, args=(cliente,))
        hilo_escucha.daemon = True
        hilo_escucha.start()

        while True:
            mensaje = input("")
            if mensaje:
                cliente.sendall(mensaje.encode('utf-8'))
                if mensaje.strip().upper() == 'SALIR':
                    break
                    
    except Exception as e:
        print(f"Error de conexión: {e}")
    finally:
        cliente.close()
        print("Desconectado.")
        sys.exit(0)

if __name__ == "__main__":
    iniciar_cliente()