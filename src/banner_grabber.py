import socket

def grab_banner(target, port, timeout=1.0):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((target, port))
            # send a simple HTTP request if port 80/443 or try to read banner
            if port in (80, 8080, 8000):
                s.sendall(b'GET / HTTP/1.0\r\nHost: ' + target.encode() + b'\r\n\r\n')
            try:
                data = s.recv(2048)
                return data.decode(errors='ignore').strip()
            except Exception:
                return ''
    except Exception:
        return ''
