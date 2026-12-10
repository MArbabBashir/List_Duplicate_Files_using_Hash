from pathlib import Path
from datetime import datetime

now = datetime.now()
print(now)
now_1 = datetime.now()
print(now)


now = now - now_1
print(now)
