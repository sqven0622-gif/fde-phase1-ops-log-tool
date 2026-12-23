alerts = [
    {"ip": "10.0.1.12", "severity": "CRITICAL", "message": "Firewall drop spike"},
    {"ip": "10.0.2.8", "severity": "LOW", "message": "Scheduled backup completed"},
    {"ip": "10.0.3.21", "severity": "HIGH", "message": "API latency > 2s"},
]


def summarize_alerts(items: list[dict]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        level = item["severity"]
        counts[level] = counts.get(level, 0) + 1
        if level in {"CRITICAL", "HIGH"}:
            print(f"[{level}] {item['ip']} - {item['message']}")
    return counts


if __name__ == "__main__":
    summary = summarize_alerts(alerts)
    print("Summary:", summary)
