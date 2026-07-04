"""
Exercice 1 & 2 : Classe "Vehicle"
"""

# ---------------------------------------------------------
# Exercice 1 : Classe "Vehicle" vide
# ---------------------------------------------------------
class Vehicle:
    pass


print(Vehicle)  # <class '__main__.Vehicle'>


# ---------------------------------------------------------
# Exercice 2 : Classe "Vehicle" avec attributs d'instance
# ---------------------------------------------------------
class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage


vehicule1 = Vehicle("Tesla Model S", 250, 18)
print(f"Nom du véhicule : {vehicule1.name}, "
      f"Vitesse : {vehicule1.max_speed}, "
      f"Kilométrage : {vehicule1.mileage}")
