def menu():
    print ("Menu")
    print("[1] c-> f ")
    print("[2] f -> c")
    print ("[3] Salir")
menu()

def temperatura():
    temperatura = float(input("Ingrese la temperatura que hace: "))
    return temperatura
funcion = temperatura()
print("La temperatura es: ",funcion)


c=float(input("Ingrese C"))
def cel_a_f(c):
    
    return(c*9/5)+32
f=float(input("Ingrese F"))
def far_a_c(f):
    
    return(f-32)*5/9


