
import re
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

tz = ZoneInfo("Europe/Kyiv")
now = datetime.now(tz)

upload = now.replace(hour=0, minute=0, second=7, microsecond=0).isoformat()
start = upload
end = now.replace(hour=23, minute=59, second=55, microsecond=0).isoformat()
zhzh3_date = now.replace(hour=0, minute=1, second=0, microsecond=0).isoformat()

for path in Path(".").rglob("*"):
    if path.suffix.lower() not in (".html", ".htm"):
        continue

    content = path.read_text(encoding="utf-8")

    if '"@type": "VideoObject"' not in content:
        continue

    content = re.sub(
        r'"uploadDate"\s*:\s*"[^"]+"',
        f'"uploadDate": "{upload}"', content
    )

    content = re.sub(
        r'"startDate"\s*:\s*"[^"]+"',
        f'"startDate": "{start}"', content
    )

    content = re.sub(
        r'"endDate"\s*:\s*"[^"]+"',
        f'"endDate": "{end}"', content
    )

    content, count = re.subn(
        r'(<span class="fa fa-clock-o"></span>\s*)'
        r'(?:\d{2}-\d{2}-\d{4},\s*\d{2}:\d{2}|'
        r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2})',
        lambda m: m.group(1) + zhzh3_date,
        content
    )

    path.write_text(content, encoding="utf-8")
    print("Updated:", path, "| zhzh3:", count)
