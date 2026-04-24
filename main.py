from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

product1 = Product("Gaming Laptop", 90000, 2)
product2 = Product("Bezicni Mis", 3500, 6)
product3 = Product("Mehanicka Tastatura", 7000, 4)
product4 = Product("Monitor", 25000, 3)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)
manager.add_product(product4)

cart = Cart()
cart.add_to_cart(product1)
cart.add_to_cart(product2)
cart.add_to_cart(product3)

print("Sadržaj korpe:")
cart.display_cart()

print(f"\nUkupna vrednost korpe za naplatu: {cart.calculate_total()} RSD")