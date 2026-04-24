from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

product1 = Product("Laptop", 80000, 5)
product2 = Product("Mis", 2000, 10)
product3 = Product("Tastatura", 5000, 7)
product4 = Product("Monitor", 25000, 3)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)
manager.add_product(product4)

print("Dostupni proizvodi:")
manager.display_products()

print(f"\nUkupna vrednost inventara: {manager.total_inventory_value()} RSD")

print("\nUklanjanje proizvoda 'Mis':")
manager.remove_product("Mis")

print("\nProizvodi nakon uklanjanja:")
manager.display_products()

cart = Cart()
cart.add_to_cart(product1)
cart.add_to_cart(product3)
cart.add_to_cart(product4)

print("\nSadržaj korpe:")
cart.display_cart()

print(f"\nUkupna vrednost korpe za naplatu: {cart.calculate_total()} RSD")
