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
    return socket.gethostbyname(socket.gethostname())
