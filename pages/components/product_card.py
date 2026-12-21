

class ProductCard:
    def __init__(self, root):
        self.root = root
        self.name = root.get_by_test_id("inventory-item-name")
        self.price = root.get_by_test_id("inventory-item-price")
        self.add_button = root.get_by_role("button", name="Add to cart")
        self.remove_button = root.get_by_role("button", name="Remove")


    def add_to_cart(self):
        self.add_button.click()
        return self

    def remove_from_cart(self):
        self.remove_button.click()
        return self