# OOP_practice.py
# A simple OOP model for a supermarket

class Product:
    """Base class for all products"""
    def __init__(self, name, cost_price, sell_price, quantity=0):
        self.name = name
        self.cost_price = cost_price
        self.sell_price = sell_price
        self.quantity = quantity

    def get_profit(self):
        """Calculate profit per item"""
        return self.sell_price - self.cost_price

    def __str__(self):
        return f"{self.name} (Stock: {self.quantity}, Profit per item: £{self.get_profit():.2f})"


# Subclasses for product categories
class FrozenFood(Product):
    pass

class FruitVeg(Product):
    pass

class TinnedGoods(Product):
    pass

class Pharmacy(Product):
    pass


class Supermarket:
    """Represents a supermarket managing stock and profit"""
    def __init__(self, name):
        self.name = name
        self.inventory = []

    def buy_stock(self, product, quantity):
        """Buy in stock from suppliers"""
        product.quantity += quantity
        print(f"Bought {quantity} units of {product.name}.")

    def sell_product(self, product_name, quantity):
        """Sell to shoppers"""
        for item in self.inventory:
            if item.name == product_name:
                if item.quantity >= quantity:
                    item.quantity -= quantity
                    print(f"Sold {quantity} units of {item.name}.")
                else:
                    print(f"Not enough {item.name} in stock!")
                break
        else:
            print(f"Product {product_name} not found in inventory!")

    def check_profit(self):
        """Calculate total potential profit"""
        total_profit = sum(item.get_profit() * item.quantity for item in self.inventory)
        print(f"Potential profit (unsold stock): £{total_profit:.2f}")
        return total_profit

    def show_inventory(self):
        """Display all items in stock"""
        print(f"\n--- {self.name} Inventory ---")
        for item in self.inventory:
            print(item)
        print("-----------------------------\n")


# Example usage
if __name__ == "__main__":
    s = Supermarket("HappyMart")

    apple = FruitVeg("Apple", cost_price=0.3, sell_price=0.6)
    peas = FrozenFood("Peas", cost_price=1.0, sell_price=1.5)
    aspirin = Pharmacy("Aspirin", cost_price=2.0, sell_price=3.0)

    s.inventory.extend([apple, peas, aspirin])

    s.buy_stock(apple, 100)
    s.buy_stock(peas, 50)
    s.buy_stock(aspirin, 30)

    s.show_inventory()

    s.sell_product("Apple", 20)
    s.sell_product("Aspirin", 5)

    s.check_profit()
