import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 5000

def receive(client):
    """Receive and display messages"""
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            if msg:
                print(msg)
        except:
            print("\n✗ Connection lost")
            client.close()
            break

def send(client):
    """Send messages to server"""
    while True:
        try:
            msg = input()
            if msg.lower() == '/quit':
                client.close()
                sys.exit(0)
            client.send(msg.encode('utf-8'))
        except:
            break

def main():
    """Connect to server and start chat"""
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
        
        threading.Thread(target=receive, args=(client,), daemon=True).start()
        threading.Thread(target=send, args=(client,), daemon=True).start()
        
        # Keep main thread alive
        while True:
            pass
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
        client.close()
    except ConnectionRefusedError:
        print("✗ Cannot connect. Is the server running?")

if __name__ == "__main__":
    main()