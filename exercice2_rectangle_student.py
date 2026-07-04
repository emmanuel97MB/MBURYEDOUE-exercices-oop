"""
Exercice 3 & 4 : Classes "Rectangle" et "Student"
"""

# ---------------------------------------------------------
# Exercice 3 : Classe "Rectangle" avec aire et périmètre
# ---------------------------------------------------------
class Rectangle:
    def __init__(self, longueur, largeur):
        self.longueur = longueur
        self.largeur = largeur

    def area(self):
        return self.longueur * self.largeur

    def perimeter(self):
        return 2 * (self.longueur + self.largeur)


rect = Rectangle(10, 4)
print(f"aire = {rect.area()} et périmètre = {rect.perimeter()}")


# ---------------------------------------------------------
# Exercice 4 : Classe "Student" avec note moyenne
# ---------------------------------------------------------
class Student:
    def __init__(self, name, notes):
        self.name = name
        self.notes = notes

    def average(self):
        return sum(self.notes) / len(self.notes)


s1 = Student("Alice", [85, 90, 78, 92, 88])
print(f"Moyenne d'Alice : {s1.average():.1f}".replace(".", ","))
