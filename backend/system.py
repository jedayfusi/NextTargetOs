import platform
import socket
import psutil


def sistema():
    return platform.system()


def versao():
    return platform.release()


def cpu():
    return psutil.cpu_percent(interval=1)


def memoria():
    return psutil.virtual_memory().percent


def disco():
    return psutil.disk_usage("/").percent


def ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        endereco = s.getsockname()[0]
        s.close()
        return endereco
    except:
        return "Sem conexão"
def hostname():
    return socket.gethostname()


def ram_total():
    return round(psutil.virtual_memory().total / (1024**3), 1)


def disco_total():
    return round(psutil.disk_usage("/").total / (1024**3), 1)


def kernel():
    return platform.release()