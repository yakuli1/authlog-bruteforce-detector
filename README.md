# authlog-bruteforce-detector

> `/var/log/auth.log` içindeki **Failed password** satırlarını tarayıp IP bazında sayar.  
> Eşik (`--threshold`) ve **zaman penceresi** (`--window`, dk) ile **şüpheli** IP’leri listeler.

[![Security Lint](https://github.com/yakuli1/authlog-bruteforce-detector/actions/workflows/bandit.yml/badge.svg)](https://github.com/yakuli1/authlog-bruteforce-detector/actions/workflows/bandit.yml)

## Neden?
SSH brute-force denemelerini “log üzerinden hızlı göz” atarak görmek, fail2ban vb. önlemler almadan önce durumu sayısallaştırmak.

```bash
git clone https://github.com/yakuli1/authlog-bruteforce-detector
cd authlog-bruteforce-detector
python3 authlog_bruteforce.py --help
