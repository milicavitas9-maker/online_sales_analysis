from product import Product
from product_manager import ProductManager

manager = ProductManager()

product1 = Product("Gaming Laptop", 90000, 2)
product2 = Product("Bezicni Mis", 3500, 6)
product3 = Product("Mehanicka Tastatura", 7000, 4)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)
