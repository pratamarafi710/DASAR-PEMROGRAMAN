import platform
import psutil

sisop = platform.system()
rilis = platform.release()
arsitektur = platform.architecture()
prosesor = platform.processor()
mesin = platform.machine()

# install
# Library Aftermath
ram = psutil.virtual_memory()
disk = psutil.disk_usage('/')

total_ram_gb = round(ram.total / (1024**3),2)
total_disk_gb = disk.total / (1024**3)


print(f"Sistem Operasi: {sisop} {rilis}")
print(f"Arsitektur: {arsitektur}")
print(f"Prosesor: {prosesor}")
print(f"Mesin: {mesin}")
print()
print(f"RAM: {ram}")
print(f"Disk: {disk}")