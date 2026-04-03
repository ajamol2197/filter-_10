# 1
soz = [1, 2, 3, 4, 5, 6, 7, 8]
print(soz)

roy = list(filter(lambda el: el % 2 == 0, soz))
print(roy)

# 2
soz = [10, 15, 20, 25, 30]
print(soz)

roy = list(filter(lambda el: el % 2 != 0, soz))
print(roy)

# 3
soz = [-5, 3, -2, 7, -1, 0, 9]
print(soz)

roy = list(filter(lambda el: el > 0, soz))
print(roy)

# 4
soz = [4, -3, 0, -7, 8, -1]
print(soz)

roy = list(filter(lambda el: el < 0, soz))
print(roy)

# 5
soz = [-2, 0, 5, 8, -1]
print(soz)

roy = list(filter(lambda el: el > 0, soz))
print(roy)

# 6
soz = [1, 6, 3, 8, 2, 10]
print(soz)

roy = list(filter(lambda el: el > 5, soz))
print(roy)

# 7
soz = [12, 5, 7, 20, 3, 15]
print(soz)

roy = list(filter(lambda el: el < 10, soz))
print(roy)

# 8
a = [3, 5, 9, 10, 12, 14]
print(a)

b = list(filter(lambda el: el % 3 == 0, a))
print(b)

# 9
a = [6, 8, 12, 15, 18, 20]
print(a)

b = list(filter(lambda el: el % 3 == 0 and el % 2 == 0, a))
print(b)

# 10
a = [0, 1, 2, 0, 3, 0, 4]
print(a)

b = list(filter(lambda el: el != 0, a))
print(b)
