import json

logs = [
    {"timestamp": "2024-01-15 09:01:00", "level": "ERROR", "service": "QRIS", "message": "Timeout connecting to payment gateway"},
    {"timestamp": "2024-01-15 09:01:05", "level": "INFO",  "service": "QRIS", "message": "Transaction success"},
    {"timestamp": "2024-01-15 09:01:10", "level": "ERROR", "service": "BI-FAST", "message": "Database connection failed"},
    {"timestamp": "2024-01-15 09:01:15", "level": "INFO",  "service": "BI-FAST", "message": "Transaction success"},
    {"timestamp": "2024-01-15 09:01:20", "level": "ERROR", "service": "QRIS", "message": "Timeout connecting to payment gateway"},
    {"timestamp": "2024-01-15 09:01:25", "level": "ERROR", "service": "RTOL", "message": "Database connection failed"},
    {"timestamp": "2024-01-15 09:01:30", "level": "ERROR", "service": "RTOL", "message": "Database connection failed"},
    {"timestamp": "2024-01-15 09:01:35", "level": "ERROR", "service": "RTOL", "message": "Database connection failed"},
]

# Dictionary untuk hitung tiap error message
error_counts = {}

for log in logs:
    if log["level"] == "ERROR":
        message = log["message"]
        
        if message in error_counts:
            error_counts[message] += 1  # udah ada, tambah 1
        else:
            error_counts[message] = 1   # belum ada, mulai dari 1

# Tampilkan hasil
print("=== Error Frequency ===")
shorted_msg = sorted(error_counts.items(),key= lambda x: x[1], reverse=True)

for message, count in shorted_msg:
    print(f"{count}x - {message}")
# ```

# ---

# **Output yang akan muncul:**
# ```
# === Error Frequency ===
# 2x - Timeout connecting to payment gateway
# 1x - Database connection failed