lista = [-10, -5, -2]

max = lista[0]
min = lista[0]

for i in lista:
    if i > max:
        max = i
    if i < min:
        min = i


print(max)
print(min)