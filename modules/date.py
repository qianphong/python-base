from datetime import datetime,timezone

now = datetime.now()
print(now)

dt = datetime(1996,10,7,12,00)
print(dt)

print(dt.timestamp())
print(dt.resolution)

print(datetime.fromtimestamp(dt.timestamp(),timezone.utc))

print(datetime.now().strftime('%a, %b %d %H:%M'))