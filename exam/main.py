# main.py

from mydevices import *

net_device = Device("desktop computer", "192.168.1.1", "windows_computer")

net_device.isOnline()
net_device.isOnline()
net_device.isOnline()
net_device.status = "bad"
net_device.isOnline()
net_device.isOnline()
net_device.device_properties()
