'''
Beispiel 1: kompakte Listen
'''

liste = []
for i in range(10):
    liste.append(i)

print(liste)
# Die Liste kann aber auch so hergestellt werden
liste = [i for i in range(10)]
print(liste)
# Die Liste kann auch mit Bedingungen gefiltert werden. Hierbei wird gecheckt, ob i gerade ist
liste = [i for i in range(10) if i % 2 == 0]
print(liste)
# Die Liste kann auch mit anderen Listen kombiniert werden
liste = [i for i in range(10) if i % 2 == 0] + [i for i in range(10) if i % 2 == 1]
print(liste)
# Die Variable innerhalb der Liste kann direkt modifiziert werden

def func(i):
    return 10*i

liste = [2*i for i in range(10)]
print(liste)
# Auch Funktionen/Objekte können innerhalb der Liste verwendet werden
liste = [func(i) for i in range(10)]
print(liste)

# Generelle Syntax ist
# [expression for item in iterable if condition]