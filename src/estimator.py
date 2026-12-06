def number_from_message(message):
    digits = "".join(ch for ch in message if ch.isdigit())
    return int(digits)
  

def estimate_rooms(scarcity_text, dropdown_max):
    if scarcity_text:
        return number_from_message(scarcity_text), "scarcity_message", False
    is_capped = dropdown_max == 10
    return dropdown_max, "room_selector", is_capped 


def get_status(rooms_available):
    if rooms_available:
        return "ok"
    return "sold_out"