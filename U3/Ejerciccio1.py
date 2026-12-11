#11.1


def gastos_envio(peso :float,urgente :bool)->(float,bool):
    precio:float
    
    if peso <=1 and urgente==True:
        precio=3+1.5
    elif peso <=1 and urgente==False:
        precio=3
    elif peso<=5 and urgente==True:
        precio=6+3
    elif peso<=5 and urgente==False:
        precio=6
    elif peso>=6 and urgente==True:
        precio=10+5
    elif peso>=6 and urgente==False:
            precio=10
    print(f"peso: {peso} |precio: {precio}|urgente: {urgente}|")

gastos_envio(0.8, False)                 # -> 3.0
gastos_envio(5, False)                   # -> 6.0
gastos_envio(12, True)                   # -> 15.0

#Solucion---------------------
def gastos_envio(peso_kg: float, urgente: bool) -> float:
    """Coste del envío según peso y urgencia."""
    if peso_kg <= 1:
        coste = 3.0
    elif peso_kg <= 5:
        coste = 6.0
    else:
        coste = 10.0
    if urgente:
        coste = coste * 1.5
    return coste





