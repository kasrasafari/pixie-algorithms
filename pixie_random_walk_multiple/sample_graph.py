"""Each entry lists the Pins saved to one synthetic Board."""

BOARDS = {
    "Coffee at home": ["Iced latte", "Cold brew", "Oat latte", "Espresso"],
    "Summer drinks": ["Iced latte", "Cold brew", "Espresso tonic", "Iced tea"],
    "Cafe menu": ["Iced latte", "Oat latte", "Cinnamon roll", "Almond croissant"],
    "Cafe frio": ["Iced latte", "Cafe con hielo", "Granizado", "Cold brew"],
    "Desayuno": ["Cafe con hielo", "Tostada", "Churros", "Espresso"],
    "Weekend brunch": ["Cinnamon roll", "Oat latte", "French toast", "Berry bowl"],
    "Bread oven": ["Cinnamon roll", "Almond croissant", "Banana bread", "Sourdough"],
    "Morning bakes": ["Banana bread", "Blueberry muffin", "Almond croissant"],
    "Light breakfast": ["Berry bowl", "Iced tea", "Blueberry muffin", "Tostada"],
}


def build_pin_index(boards):
    """Reverse the Board lists so the same edges can be followed both ways."""
    pin_boards = {}
    for board, pins in boards.items():
        for pin in pins:
            pin_boards.setdefault(pin, []).append(board)
    return pin_boards


# Each incoming edge uses the destination's (language, topic) as its features.
BOARD_FEATURES = {
    "Coffee at home": ("en", "coffee"),
    "Summer drinks": ("en", "drinks"),
    "Cafe menu": ("en", "baking"),
    "Cafe frio": ("es", "coffee"),
    "Desayuno": ("es", "breakfast"),
    "Weekend brunch": ("en", "breakfast"),
    "Bread oven": ("en", "baking"),
    "Morning bakes": ("en", "baking"),
    "Light breakfast": ("en", "breakfast"),
}

PIN_FEATURES = {
    "Iced latte": ("en", "coffee"),
    "Cold brew": ("en", "coffee"),
    "Oat latte": ("en", "coffee"),
    "Espresso": ("en", "coffee"),
    "Espresso tonic": ("en", "coffee"),
    "Iced tea": ("en", "drinks"),
    "Cinnamon roll": ("en", "baking"),
    "Almond croissant": ("en", "baking"),
    "Cafe con hielo": ("es", "coffee"),
    "Granizado": ("es", "drinks"),
    "Tostada": ("es", "breakfast"),
    "Churros": ("es", "baking"),
    "French toast": ("en", "breakfast"),
    "Berry bowl": ("en", "breakfast"),
    "Banana bread": ("en", "baking"),
    "Sourdough": ("en", "baking"),
    "Blueberry muffin": ("en", "baking"),
}
