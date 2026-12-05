from pathlib import Path
from src.parser import get_room_names

html = Path("tests/fixtures/zostel_2026-12-18_full.html").read_text(encoding="utf-8")
print(get_room_names(html))