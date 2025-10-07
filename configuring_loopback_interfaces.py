from netmiko import ConnectHandler, redispatch

bastion = {
    "device_type": "cisco_ios",
    "host": "192.168.100.155",
    "username": "cisco",
    "password": "Cisco123!",
    "secret": "Cisco123!",
}

internal_devices = [
    {"name": "R1", "ip": "192.168.20.156"},
    {"name": "R2", "ip": "192.168.21.156"},
    {"name": "R3", "ip": "192.168.22.156"},
]

print("\n=== NovaCore Network Automation Lab 001 ===")
print("\nConfiguring Loopback IP's on Internal Routers\n")

with ConnectHandler(**bastion) as hub:
    for device in internal_devices:
        print(f"\n=== Connecting to {device['name']} via R0 ===\n")
        
        output = hub.send_command_timing(f"ssh -l cisco {device['ip']}")
        if "Password" in output:
            output += hub.send_command_timing("Cisco123!")
        redispatch(hub, device_type="cisco_ios")
        
        loopback_ip = input(f"Enter Loopback IP for {device['name']} (e.g., 1.1.1.1 255.255.255.255): ").strip()
        
        config_commands = [
            f"interface loopback0",
            f"ip address {loopback_ip}",
            f"no shutdown",
            f"exit",
        ]
        
        print(f"\n--- Applying Configuration to {device['name']} ---")
        cfg_output = hub.send_config_set(config_commands)
        print(cfg_output)
        
        print(f"\n--- Verifying {device['name']} interfaces ---")
        verify_output = hub.send_command("show ip int brief")
        print(verify_output)
        
        hub.send_command_timing("exit")
        redispatch(hub, device_type="cisco_ios")

hub.disconnect()
print("\n Loopback configuration complete.")
