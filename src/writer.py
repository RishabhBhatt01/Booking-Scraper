from datetime import datetime
from zoneinfo import ZoneInfo
import csv

COLUMNS = [
    "scrape_timestamp",
    "checkin_date",
    "checkout_date",
    "room_category",
    "rooms_available",
    "availability_source",
    "min_price_inr",
    "status",
    "room_type_id",
    "scarcity_message",
    "is_capped",
    "rate_plan_count",
    "error_detail",
]

 
def ist_timestamp():
    now = datetime.now(ZoneInfo("Asia/Kolkata"))
    return now.isoformat(timespec="seconds")


def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

        