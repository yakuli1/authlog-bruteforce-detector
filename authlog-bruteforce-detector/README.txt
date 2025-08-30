# authlog-bruteforce-detector
Linux `auth.log` dosyasında başarısız SSH giriş denemelerini sayar ve eşik üstünü işaretler.

## Kullanım
```bash
python3 authlog_bruteforce.py /var/log/auth.log 5
# veya örnek dosyayla:
python3 authlog_bruteforce.py samples/auth_sample.log 3
