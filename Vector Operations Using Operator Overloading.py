class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result = Vector(self.x + other.x, self.y + other.y, self.z + other.z)
        return result
    
    def __mul__(self, other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result
    
    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"
        
    # Overridden __len__ method
    def __len__(self):
        """Returns the dimension of the vector."""
        return 3


a = int(input("Enter the i of the first vector: "))
b = int(input("Enter the j of the first vector: "))
c = int(input("Enter the k of the first vector: "))
x = int(input("Enter the i of the second vector: "))
y = int(input("Enter the j of the second vector: "))
z = int(input("Enter the k of the second vector: "))

v1 = Vector(a, b, c)
v2 = Vector(x, y, z)

print(f"\nSum: {v1 + v2}")
print(f"Dot Product: {v1 * v2}")
print(f"The dimension of v1 is: {len(v1)}") # Demonstration of len()




        