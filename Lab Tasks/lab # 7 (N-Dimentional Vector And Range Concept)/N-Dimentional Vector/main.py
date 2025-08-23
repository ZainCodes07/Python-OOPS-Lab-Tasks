from vector import Vector

v1 = Vector(3)
v2 = Vector(3)

v1[0] = 1
v1[1] = 2
v1[2] = 3

v2[0] = 4
v2[1] = 5
v2[2] = 6

# Vector Representation

print ("Vector # 1: ", v1)
print ("Vector # 2: ", v2)

# Length Of Vectors 

print ("Length Of Vector # 1: ", v1.__len__())
print ("Length Of Vector # 2: ", v2.__len__())

# # Get Value From The Defined Index

# print ("Get Value At Index 1 Of Vector # 1: ", v1.__getitem__(1))

# # Set Value On the Defined Index

# print ("Set Value At Index 1 Of Vector # 1: ", v1.__setitem__(1, 10))
# print ("Vector # 1 (After Set): ", v1)

# Vector Addition

v3 = v1 + v2
print ("Vector # 3 (Addition Of v1 And v2): ", v3)

# Vector Subtraction

v4 = v1 - v2
print ("Vector # 4 (Subtraction Of v1 And v2): ", v4)

# Vector Dot Product

print ("v1 . v2: ", v1.dot_product(v2))

# Vector Cross Product

print ("v1 x v2: ", v1.cross_product(v2))

# Vector Clone

v5 = v1.clone()
print ("Vector # 5 (Clone Of v1): ", v5)

# Vector Equality

print ("v1 Is Equal To v2: ", v1.__eq__(v2))

# Vector Inequality

print ("v1 Is Not Equal To v2: ", v1.__ne__(v2))