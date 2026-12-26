
import platform
import psutil

print("processor:",platform.processor())

print("architecture :",platform.machine())

print("physical cores :",psutil.cpu_count(logical=False))

print("logical cores :",psutil.cpu_count(logical=True))

RAM=psutil.virtual_memory()

print("total RAM",RAM.total/(1024 ** 3),"GB")

HDD=psutil.disk_usage("/")
print("total Disk size",HDD.total/(1024 ** 3),"GB")
print("used Disk size",HDD.used/(1024 ** 3),"GB")
print("free Disk size",HDD.free/(1024 ** 3),"GB")


