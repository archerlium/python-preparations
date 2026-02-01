# mydevices.py

class Device:
    def __init__(self, name, ipaddress, hostname):
        self.name = name
        self.ipaddress = ipaddress
        self.hostname = hostname
        self.status = "offline"

    def isOnline(self):
        '''Setting the device online or offline based on its status. If offline, turn it on. If online, turn it off.. '''
        if self.status == "offline":
            print("The device is currently offline. Setting status to online..")
            self.status = "online"
        elif self.status == "online":
            print("The device is currently online. Setting status to offline..")
            self.status = "offline"
        else:
            print("The device status unknown state, setting to offline...")
            self.status = "offline"

    def device_properties(self):
        '''Function to format and print results'''
        print(f"The device {self.name} is currently {self.status} with ip address {self.ipaddress} and hostname {self.hostname}")
