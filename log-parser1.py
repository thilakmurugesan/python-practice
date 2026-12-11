logs = [
    "INFO: Application started",
    "ERROR: Database connection failed",
    "INFO: Health check successful",
    "WARNING: High memory usage",
    "ERROR: API timeout",
    "ERROR: Database connection failed",
    "WARNING: CPU usage high"
]

info_count = 0
error_count = 0
warning_count = 0

for log in logs:
    if log.startswith("INFO"):
        info_count += 1
    elif log.startswith("ERROR"):
        error_count += 1
    elif log.startswith("WARNING"):
        warning_count += 1

total_logs = len(logs)

print(f"INFO count: {info_count}")
print(f"ERROR count: {error_count}")
print(f"WARNING count: {warning_count}")

print(f"\nTotal logs: {total_logs}")
print(f"Total errors: {error_count}")