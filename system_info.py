import socket
import platform
import psutil
import json

def get_system_info():
    """
    Recopila información básica del sistema y la devuelve como diccionario JSON.
    """
    info = {
        "hostname": socket.gethostname(),
        "os": platform.system() + " " + platform.release(),
        "private_ip": socket.gethostbyname(socket.gethostname()),
        "ram_total": psutil.virtual_memory().total,
        "cpu_usage": psutil.cpu_percent(interval=1)
    }
    return json.dumps(info)

if __name__ == "__main__":
    print(get_system_info())