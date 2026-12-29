import socket
import threading
import ssl

def client_handler(tls_conn, address):
    try:
        print("client is connected to IP ",address[0], "and port" , address[1])
        tls_conn.sendall(b"welcome to new server \nconnection successful\n\n")
        while True:
            tls_conn.sendall(b"Enter message : ")
            message = tls_conn.recv(1024)

            if message == b"":
                print("Client disconnected")
                break
            if message.decode().strip() == "exit" :
                tls_conn.sendall(b"Bye Conenction closed\n")
                break

            print("Message : ", message.decode())

    except OSError as e:
        print("Client Side error", e)
    finally:    
        try:
            raw_socket = tls_conn.unwrap()
            raw_socket.close()
        except (ssl.SSLError, OSError):
            tls_conn.close()

# encryption

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")
print("Available ciphers:")
for cipher in context.get_ciphers():
    print(cipher["name"])

# server main logic

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1",9000))
print("Socket is created",server)
server.listen(5)
print("Server is listening.....")
while True:
    conn , address = server.accept()

    # wrapup TLS

    try:
        tls_conn = context.wrap_socket(conn, server_side = True)
    except ssl.SSLError as e:
        print("TLS handshake failed", e)
        conn.close()
        continue

    # Multi Thread

    t = threading.Thread(target= client_handler, args =(tls_conn, address))
    t.start()
    