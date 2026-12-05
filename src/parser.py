from bs4 import BeautifulSoup

def get_room_names(html):
  soup = BeautifulSoup(html, "lxml")
  links = soup.select("a.hprt-roomtype-link")
  return [link.get_text(strip=True) for link in links]