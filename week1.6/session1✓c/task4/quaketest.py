from datetime import datetime
now = datetime.now()
from quake import Quake
q = Quake(now, 139.9, 28.0, 473.0, 7.0)
print(q)

from feed import QuakeFeed
feed = QuakeFeed("4.5", "week")
print(feed)

print("\n")
reader = feed.reader()
print(type(reader))
print(next(reader))
print("\n")
print(next(reader))

print("\n")
for info in reader: 
    print(info)