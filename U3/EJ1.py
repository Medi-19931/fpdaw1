#forma bacica -if, elif, else

nota: float = 7.0

if nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")
    
if nota >= 5:
    print("Aprobado")        # dentro del if
print("Fin")                 # fuera: se ejecuta siempre

nota: float = 7.0

#condiciones
if nota >= 9:
    calificacion = "Sobresaliente"
elif nota >= 7:
    calificacion = "Notable"
elif nota >= 6:
    calificacion = "Bien"
elif nota >= 5:
    calificacion = "Suficiente"
else:
    calificacion = "Insuficiente"

print(calificacion)          # Notable

#condiciones compuestas

edad: int = 20
tiene_carnet: bool = True

if edad >= 18 and tiene_carnet:
    print("Puede conducir")

if not tiene_carnet or edad < 18:
    print("No puede conducir")
#------------------------------------------------------------------
#while

contador: int = 1
while contador <= 3:
    print(contador)
    contador = contador + 1     # ¡imprescindible!


#menu


opcion: str = ""
while opcion != "0":
    print("1 - Saludar")
    print("0 - Salir")
    opcion = input("Opción: ")
    if opcion == "1":
        print("¡Hola!")
print("Adiós")


#------------------------------------------------------------------
#for

notas: list[float] = [5.0, 7.5, 9.0]

for nota in notas:
    print(nota)

#range








