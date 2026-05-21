from abc import ABC, abstractmethod

# --- REQUIREMENT 1: THE BLUEPRINT (ABSTRACTION) ---
class Product(ABC):
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        # --- REQUIREMENT 3: DATA PROTECTION (ENCAPSULATION) ---
        self.__price = 0
        self.__stock = 0
        self.price = price  # Uses setter for validation
        self.stock = stock  # Uses setter for validation

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            print(f"Error: Price for {self.name} cannot be negative.")
            self.__price = 0
        else:
            self.__price = value

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            print(f"Error: Stock for {self.name} cannot be negative.")
            self.__stock = 0
        else:
            self.__stock = value

    @abstractmethod
    def apply_discount(self):
        """Must be implemented by subclasses"""
        pass

    @abstractmethod
    def display_info(self):
        """Must be implemented by subclasses"""
        pass

# --- REQUIREMENT 2: SPECIALIZATION (INHERITANCE) ---
class PhysicalProduct(Product):
    def __init__(self, product_id, name, price, stock, shipping_weight):
        super().__init__(product_id, name, price, stock)
        self.shipping_weight = shipping_weight

    # --- REQUIREMENT 4: SMART BEHAVIOR (POLYMORPHISM) ---
    def apply_discount(self):
        # 10% off + $5 shipping fee per kg
        discounted = self.price * 0.90
        shipping_fee = self.shipping_weight * 5
        return discounted + shipping_fee

    def display_info(self):
        return f"[Physical] ID: {self.product_id} | {self.name} | Price: ${self.price} | Weight: {self.shipping_weight}kg"

class DigitalProduct(Product):
    def __init__(self, product_id, name, price, stock, file_size):
        super().__init__(product_id, name, price, stock)
        self.file_size = file_size

    # --- REQUIREMENT 4: SMART BEHAVIOR (POLYMORPHISM) ---
    def apply_discount(self):
        # Flat 20% off, no shipping fees
        return self.price * 0.80

    def display_info(self):
        return f"[Digital]  ID: {self.product_id} | {self.name} | Price: ${self.price} | Size: {self.file_size}MB"

# --- REQUIREMENT 4: SHOPPING CART STRUCTURE ---
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product):
        if product.stock > 0:
            self.items.append(product)
            product.stock -= 1
            print(f"Added {product.name} to cart.")
        else:
            print(f"Sorry, {product.name} is out of stock.")

    def view_cart(self):
        print("\n--- Your Shopping Cart ---")
        if not self.items:
            print("Cart is empty.")
        for item in self.items:
            print(item.display_info())

    def checkout(self):
        total = sum(item.apply_discount() for item in self.items)
        print(f"\nFinal Total (after discounts and fees): ${total:.2f}")
        self.items = []
        print("Thank you for your purchase!")

# --- REQUIREMENT 5: TERMINAL INTERACTION ---
def main():
    store_inventory = [
        PhysicalProduct(101, "Laptop", 1200, 5, 2.5),
        PhysicalProduct(102, "Coffee Mug", 15, 10, 0.3),
        DigitalProduct(201, "E-Book: Python Basics", 30, 100, 5),
        DigitalProduct(202, "Pro Photo Filter", 50, 100, 1.2)
    ]
    cart = ShoppingCart()

    while True:
        print("\n=== Smart E-Commerce System ===")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            for p in store_inventory:
                print(p.display_info())
        elif choice == '2':
            try:
                p_id = int(input("Enter Product ID to add: "))
                product = next((p for p in store_inventory if p.product_id == p_id), None)
                if product:
                    cart.add_item(product)
                else:
                    print("Product not found.")
            except ValueError:
                print("Invalid input. Please enter a numerical ID.")
        elif choice == '3':
            cart.view_cart()
        elif choice == '4':
            cart.checkout()
        elif choice == '5':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")

if __name__ == "__main__":
    main()