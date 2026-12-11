import re

log = """
Server web-01: 192.168.1.10
Server db-01: 192.168.1.20
"""

ips = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", log)

print(ips)
# ['192.168.1.10', '192.168.1.20']