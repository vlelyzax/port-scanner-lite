import socket
def check_port(host: str, port: int) -> bool:
    s = socket.socket()
    s.settimeout(0.5)
    try: s.connect((host, port)); return True
    except: return False
    finally: s.close()
