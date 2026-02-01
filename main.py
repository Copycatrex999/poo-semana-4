def menu():
    print("menu")
    print("1.saludar")
    print("2.salir")
    opcion=int(input("ingrese una opcion: "))
    return opcion

while True:
    choice=menu()
    if choice==1:
        print("Bienvenido al sistema")

    elif choice==2:
        break
    else:
        print("opcion no valida")