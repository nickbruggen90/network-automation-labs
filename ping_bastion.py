from netmiko import ConnectHandler

r0 = {
    "device_type": "cisco_ios",
    "ip": "192.168.100.155",
    "username": "cisco",
    "password": "Cisco123!"
}

connection = ConnectHandler(**r0)
output = connection.send_command("ping 192.168.100.155 repeat 5")
print(output)
connection.disconnect()
