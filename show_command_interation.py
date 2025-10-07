from netmiko import ConnectHandler, redispatch

bastion = {
    'device_type': 'cisco_ios',
    'host': '192.168.100.155',
    'username': 'cisco',
    'password': 'Cisco123!',
}

internal_devices = [
    {'name': 'R1', 'ip': '192.168.20.156'},
    {'name': 'R2', 'ip': '192.168.21.156'},
    {'name': 'R3', 'ip': '192.168.22.156'},
]

results = {}

with ConnectHandler(**bastion) as hub:
    for device in internal_devices:
        print(f"\n=== Connecting to {device['name']} via R0 ===\n")
        output = hub.send_command_timing(f"ssh -l cisco {device['ip']}")
        if "Password" in output:
            output += hub.send_command_timing("Cisco123!")
        redispatch(hub, device_type='cisco_ios')
        int_output = hub.send_command_timing("show ip int brief")
        results[device['name']] = int_output
        print(int_output)
hub.disconnect()
