#for--------------------------------
notas: list[float] = [5.0, 7.5, 9.0]

for nota in notas:
    print(nota)
print("----------------------------")      
for nota in notas:
    if nota>=7:
        print(f"sueprado {nota}")
    else:
        print(f"no sueprado {nota}")
print("----------------------------")      
for i in range(5):
    print(i)
print("----------------------------")   
for i in range(3,6):
    print(i)
print("----------------------------")      
for i in range(0,10,2):
    print(i)
print("----------------------------")  
for i in range(5,0,-1):
    print(i)
print("----------------------------")  
for i in range(5,0,-2):
    print(i)
    
 #built in functions sum(),min(),max()   
print("-----------------------------")

print(round(sum(notas)/ len(notas),2)) #9.0

print("-----------------------------")
for nota in reversed(notas):         # 9.0, 7.5, 5.0   (no cambia la lista)
    print(nota)
for nota in notas[::-1]:             # lo mismo, con una porción
    print(nota)
for i in range(len(notas) - 1, -1, -1):   # 2, 1, 0: las posiciones al revés
    print(i, notas[i])
    
#acumular--------------------------------------------

notas: list[float] = [5.0, 7.5, 9.0]

total: float = 0.0
for nota in notas:
    total = total + nota        # también: total += nota

print(f"Suma: {total}")         # 21.5
print(f"Media: {total / len(notas):.2f}")

aprobados: int = 0
for nota in notas:
    if nota >= 5:
        aprobados += 1
print(aprobados)      # 3


#listas cadenas y tuplas-----------------------------------------------------------
print("-----------------------------")
letras = ["a", "b", "c", "d", "e"]
#          0    1    2    3    4
#         -5   -4   -3   -2   -1

#slaysis :
"""
letras[0]        # 'a'
letras[-1]       # 'e'          el último
letras[1:3]      # ['b', 'c']   de la 1 a la 2
letras[:2]       # ['a', 'b']   los dos primeros
letras[-2:]      # ['d', 'e']   los dos últimos
letras[::2]      # ['a', 'c', 'e']  de dos en dos
letras[::-1]     # ['e', 'd', 'c', 'b', 'a']  dada la vuelta
letras[10]       # ✗ IndexError: con un índice, fuera de rango es error
letras[2:10]     # ['c', 'd', 'e']  con una porción, no
"""

cola = ["Ana", "Luis"]
cola[0] = "Eva" 

# cambiar un elemento

cola.reverse()
print(cola)

cola.append("pedro")
print(cola)
print(cola.index)