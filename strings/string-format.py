name = "web-01"
port = 8080

print(f"Server {name} is running on port {port}")

print("Server {} runs on port {}".format("web-01", 8080))

print("Server %s runs on port %d" % ("web-01", 8080))

price = 125.5678

print(f"{price:.2f}")       # 125.57
print(f"{1000000:,}")       # 1,000,000
print(f"{0.75:.0%}")         # 75%
print(f"{'Python':>15}")     # Right aligned
print(f"{'Python':<15}")     # Left aligned
print(f"{'Python':^15}")     # Center aligned
