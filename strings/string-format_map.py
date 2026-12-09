server = {
    "name": "web-01",
    "ip": "192.168.1.10"
}

message = "Server {name} has IP {ip}".format_map(server)

print(message)
# Server web-01 has IP 192.168.1.10