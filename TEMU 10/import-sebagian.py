from platform import system, release, architecture, processor, machine
from psutil import virtual_memory
import sys

try:
    sisop = system()
    rilis = release()
    arsitektur = architecture()
    prosesor = processor()
    mesin = machine()
    ram = virtual_memory()
    disk = disk_usage('/')

except:
    print("Ada pesan error:", sys.exc_info()[1])

print(f"Sistem Operasi: {sisop} {rilis}")
print(f"RAM: {ram}")