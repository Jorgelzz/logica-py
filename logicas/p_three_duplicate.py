lista = [1,2,3,1]

dupe = False

for i in lista:
    if lista.count(i) > 1:
        dupe = True


print(dupe)
