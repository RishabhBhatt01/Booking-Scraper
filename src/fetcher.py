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
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_selector("table.hprt-table, div.bui-alert--error", timeout=20000)
        html = page.content()
        browser.close()
    return html
    

class RateLimiter:
    def __init__(self, delay_seconds):
        self.delay_seconds = delay_seconds
        self.last_load = 0

    def wait(self):
        elapsed = time.time() - self.last_load
        if elapsed < self.delay_seconds:
            time.sleep(self.delay_seconds - elapsed)
        self.last_load = time.time()


class BlockedError(Exception):
    pass


def fetch_with_retries(url, limiter, max_retries):
    last_error = None
    for attempt in range(max_retries + 1):
        limiter.wait()
        try:
            return fetch_html(url)
        except Exception as e:
            last_error = e
    raise last_error                