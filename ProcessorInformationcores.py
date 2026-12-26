
import platform
import psutil

print("processor:",platform.processor())

print("architecture :",platform.machine())

print("physical cores :",psutil.cpu_count(logical=False))

print("logical cores :",psutil.cpu_count(logical=True))