from collections import Counter

logs = [
    "2026-12-08 10:00:01 INFO Service started",
    "2026-12-08 10:00:05 ERROR Database connection failed",
    "2026-12-08 10:00:08 INFO Retry successful",
    "2026-12-08 10:01:01 ERROR API timeout",
    "2026-12-08 10:01:05 ERROR Database connection failed",
    "2026-12-08 10:02:01 WARNING High memory usage"
]

# Count log levels
level_counts = {"INFO": 0, "ERROR": 0, "WARNING": 0}

# Store error messages
errors = []

for log in logs:
    parts = log.split()

    level = parts[2]
    message = " ".join(parts[3:])

    if level in level_counts:
        level_counts[level] += 1

    if level == "ERROR":
        errors.append(message)

# Find most frequent error
error_counter = Counter(errors)
most_frequent_error = error_counter.most_common(1)[0][0]

# Print results
print(f"INFO: {level_counts['INFO']}")
print(f"ERROR: {level_counts['ERROR']}")
print(f"WARNING: {level_counts['WARNING']}")

print("\nMost frequent error:")
print(most_frequent_error)

print(f"\nTotal errors: {level_counts['ERROR']}")