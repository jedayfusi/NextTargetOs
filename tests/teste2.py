from backend import system

print("Sistema:", system.sistema())
print("Kernel:", system.kernel())
print("Hostname:", system.hostname())
print("IP:", system.ip())
print("RAM Total:", system.ram_total(), "GB")
print("Disco Total:", system.disco_total(), "GB")