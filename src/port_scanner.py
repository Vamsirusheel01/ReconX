import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(target, port, timeout=1.0):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((target, port))
            try:
                banner = s.recv(1024).decode(errors='ignore').strip()
            except Exception:
                banner = ''
            return port, True, banner
    except Exception:
        return port, False, ''

def scan_ports(target, ports, workers=100):
    results = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = {ex.submit(scan_port, target, p): p for p in ports}
        for fut in as_completed(futures):
            results.append(fut.result())
    # sort by port
    results.sort(key=lambda x: x[0])
    return results
