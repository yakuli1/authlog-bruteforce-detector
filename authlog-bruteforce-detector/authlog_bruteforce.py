#!/usr/bin/env python3
import re, sys
from collections import Counter, defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "/var/log/auth.log"
threshold = int(sys.argv[2]) if len(sys.argv) > 2 else 5

# "Failed password" / "Failed publickey" satırlarını (IPv4/IPv6) yakala
pat = re.compile(r"(\w{3}\s+\d+\s[\d:]+).*Failed (?:password|publickey).* from ([0-9A-Fa-f\.:]+)")

counts = Counter()
timeline = defaultdict(list)

try:
    with open(path, "r", errors="ignore") as f:
        for line in f:
            m = pat.search(line)
            if m:
                ts, ip = m.groups()
                counts[ip] += 1
                timeline[ip].append(ts)
except FileNotFoundError:
    print(f"Log not found: {path}")
    sys.exit(1)

print("Top kaynak IP'ler (başarısız giriş sayısı):")
for ip, c in counts.most_common(10):
    print(f"{ip}\t{c}")

print(f"\nEşik ≥{threshold} olanlar (şüpheli):")
for ip, c in counts.items():
    if c >= threshold:
        first, last = timeline[ip][0], timeline[ip][-1]
        print(f"{ip}\t{c}\tilk:{first}\tson:{last}")
