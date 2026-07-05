"""
Exercice 5 : Classe "Product" avec valeur totale du stock
"""

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_value(self):
        return self.price * self.quantity


p1 = Product("Laptop", 899.99, 5)
print(f"Valeur totale du stock de « {p1.name} » : "
      f"{p1.total_value():,.2f} $".replace(",", " ").replace(".", ","))
