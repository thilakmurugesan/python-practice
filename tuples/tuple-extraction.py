server_ports = {
    ("web", 80): "HTTP",
    ("web", 443): "HTTPS"
}

print(server_ports[("web", 80)])


server = ("web-01", "production", "running", 8080)

hostname, environment, status, port = server

print("Hostname:", hostname)
print("Environment:", environment)
print("Status:", status)
print("Port:", port)