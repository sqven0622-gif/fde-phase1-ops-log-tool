alerts = [
    {"ip": "10.0.1.12", "severity": "CRITICAL", "message": "Firewall drop spike"},
    {"ip": "10.0.2.8", "severity": "LOW", "message": "Scheduled backup completed"},
    {"ip": "10.0.3.21", "severity": "HIGH", "message": "API latency > 2s"},
    {"ip": "192.168.1.11","severity": "MEDIUM","message": "CPU usage >=60"},
    {"ip": "192.168.1.110","severity": "CRITICAL","message": "Java process exception"},
    {"ip": "192.168.1.111","severity": "HIGH","message": "CPU usage >=80"},
]

def filter_by_severity(items, target_level):
    matched = []
    for item in items:
        if item["severity"] == target_level:
            # 在这里把 item 放进 matched 列表里
            matched.append(item)
    return matched


high_alerts = filter_by_severity(alerts, "HIGH")
print("HIGH 数量:", len(high_alerts))
print(high_alerts)


