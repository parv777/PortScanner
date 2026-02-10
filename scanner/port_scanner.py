import socket

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex(("127.0.0.1", port))
        s.close()

        if result == 0:
            return f"Port {port} is OPEN"
        else:
            return f"Port {port} is CLOSED"

    except:
        return f"Port {port} ERROR"
