from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import time
from playwright.sync_api import sync_playwright


def build_url(config, checkin, checkout):
    return (
        f"https://www.booking.com/hotel/in/{config['hotel_slug']}.{config['language']}.html"
        f"?checkin={checkin}&checkout={checkout}"
        f"&group_adults={config['adults']}&group_children=0&no_rooms={config['rooms']}"
        f"&selected_currency={config['currency']}"
    )


def get_stay_dates(config):
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    dates = []
    for i in range(1, config["days_ahead"] + 1):
        checkin = today + timedelta(days=i)
        checkout = checkin + timedelta(days=config["nights"])
        dates.append((checkin.isoformat(), checkout.isoformat()))
    return dates


def fetch_html(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)
        time.sleep(3)
        html = page.content()
        browser.close()
    return html    