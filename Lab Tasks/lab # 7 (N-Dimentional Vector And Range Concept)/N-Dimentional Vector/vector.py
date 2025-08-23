
class Vector:
    def __init__(self, d):
        self._coords = [0] * d

    def __len__(self):
        return len(self._coords)

    def __getitem__(self, index):
        return self._coords[index]

    def __setitem__(self, index, value):
        self._coords[index] = value

    def __add__(self, other):
        if len(self) == len (other):
            result = Vector(len(self))
            for i in range(len(self)):
                result[i] = self[i] + other[i]
            return result
        else:
            raise ValueError("Dimension Of The Vector Are Not Same")

    def __sub__(self, other):
        if len(self) == len(other):
            result = Vector(len(self))
            for i in range(len(self)):
                result[i] = self[i] - other[i]
            return result
        else:
            raise ValueError("Dimension Of The Vector Are Not Same")

    def dot_product(self, other):
        if len(self) == len(other):
            result = 0
            for i in range(len(self)):
                result += self[i] * other[i]
            return result
        else:
            raise ValueError("Dimension Of The Vector Are Not Same")
        
    def cross_product(self, other):
        if len(self) == 3 and len(other) == 3:
            result = Vector(3)
            result[0] = self[1] * other[2] - self[2] * other[1]
            result[1] = self[2] * other[0] - self[0] * other[2]
            result[2] = self[0] * other[1] - self[1] * other[0]
            return result
        else:
            raise ValueError("Cross product is only defined for 3D vectors.")
        
    def clone(self):
        result = Vector(len(self))
        for i in range(len(self)):
            result[i] = self[i]
        return result

    def __eq__(self, other):
        return self._coords == other._coords
 
    def __ne__(self, other):
        return not self == other
    
    def __str__(self):
        return "<" + str(self._coords)[1:-1] + ">"