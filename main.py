LINE = "My alarm rang, I negotiated a five-minute extension, and my subconscious signed a two-hour treaty."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
