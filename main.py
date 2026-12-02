import os

LINE = "Set `statement_timeout=0` to stop the false-positive query cancellations; queries now run until the replica, the connection, or the on-call gives out."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
