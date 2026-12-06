from src.estimator import estimate_rooms, get_status
from src.parser import clean_price
from src.fetcher import build_url, fetch_with_retries
from src.parser import get_rooms, is_no_rooms_page

def make_row(room, checkin, checkout, timestamp):
    count, source, capped = estimate_rooms(room["scarcity_text"], room["dropdown_max"])
    status = get_status(count)
    price = clean_price(room["price_text"])
    return {
        "scrape_timestamp": timestamp,
        "checkin_date": checkin,
        "checkout_date": checkout,
        "room_category": room["name"],
        "rooms_available": count,
        "availability_source": source,
        "min_price_inr": f"{price:.2f}" if status == "ok" else "",
        "status": status,
        "room_type_id": room["room_id"],
        "scarcity_message": room["scarcity_text"] or "",
        "is_capped": capped,
        "rate_plan_count": 1,
        "error_detail": "",
    }


def make_no_rooms_row(checkin, checkout, timestamp):
    return {
        "scrape_timestamp": timestamp,
        "checkin_date": checkin,
        "checkout_date": checkout,
        "status": "no_rooms_listed",
    }


def make_error_row(checkin, checkout, timestamp, reason):
    return {
        "scrape_timestamp": timestamp,
        "checkin_date": checkin,
        "checkout_date": checkout,
        "status": "error",
        "error_detail": reason,
    }


def scrape_date(config, limiter, checkin, checkout, timestamp):
    try:
        url = build_url(config, checkin, checkout)
        html = fetch_with_retries(url, limiter, config["max_retries"])
        if is_no_rooms_page(html):
            return [make_no_rooms_row(checkin, checkout, timestamp)]
        rooms = get_rooms(html)
        if not rooms:
            return [make_error_row(checkin, checkout, timestamp, "no room table found")]
        return [make_row(room, checkin, checkout, timestamp) for room in rooms]
    except Exception as e:
        return [make_error_row(checkin, checkout, timestamp, str(e)[:200])]


        