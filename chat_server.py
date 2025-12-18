import socket
import threading

HOST = '127.0.0.1'
PORT = 5000
clients = {}

def broadcast(message, sender_addr):
    """Send message to all clients except sender"""
    for addr, conn in clients.items():
        if addr != sender_addr:
            try:
                conn.send(message)
            except:
                pass

def handle_client(conn, addr):
    """Handle individual client connection"""
    print(f"✓ {addr} joined")
    conn.send(b"=== Chat Room ===\n")
    
    try:
        while True:
            msg = conn.recv(1024)
            if not msg:
                break
            formatted = f"[{addr[1]}]: {msg.decode('utf-8')}"
            print(formatted)
            broadcast(formatted.encode('utf-8'), addr)
    except:
        pass
    finally:
        conn.close()
        clients.pop(addr, None)
        print(f"✗ {addr} left")

def start_server():
    """Initialize and run server"""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"🚀 Server running on {HOST}:{PORT}\n")
    
    try:
        while True:
            conn, addr = server.accept()
            clients[addr] = conn
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
        server.close()

if __name__ == "__main__":
    start_server()