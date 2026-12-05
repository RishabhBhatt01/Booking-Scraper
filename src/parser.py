from bs4 import BeautifulSoup

def get_room_names(html):
  soup = BeautifulSoup(html, "lxml")
  links = soup.select("a.hprt-roomtype-link")
  return [link.get_text(strip=True) for link in links]

def get_rooms(html):
    soup = BeautifulSoup(html, "lxml")
    rooms = []
    for row in soup.select("tr.js-rt-block-row"):
        link = row.select_one("a.hprt-roomtype-link")
        scarcity = row.select_one("span.only_x_left")
        scarcity_text = scarcity.get_text(strip=True) if scarcity else None
        options = row.select("select.hprt-nos-select option")
        dropdown_max = max(int(option["value"]) for option in options) if options else None
        price = row.select_one("span.prco-valign-middle-helper")
        price_text = price.get_text(strip=True) if price else None
        rooms.append({
            "room_id": link.get("data-room-id"),
            "name": link.get_text(strip=True),
            "scarcity_text": scarcity_text,
            "dropdown_max": dropdown_max,
            "price_text": price_text,
        }) 
    return rooms
  
 
def clean_price(price_text):
    if price_text is None:
        return None
    digits = "".join(ch for ch in price_text if ch.isdigit())
    return float(digits)  
  
def is_no_rooms_page(html):
    soup = BeautifulSoup(html, "lxml")
    return soup.select_one("div.bui-alert--error") is not None  