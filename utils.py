from decimal import Decimal

def parse_product_price(price_text: str):
    price_number = price_text.replace("$", "")
    return Decimal(price_number)
    