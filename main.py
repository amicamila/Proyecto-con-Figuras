from cuadrado import Cuadrado
from triangulo import Triangulo
from circulo import Circulo

def menu():
    print("----------")
    print("1. Cuadrado")
    print("2. Triangulo")
    print("3. Circulo")
    print("4. Salir")
    print("----------")


def main():
    while True:
        menu()
        opcion = input("Ingresa una opcion: ")
        if opcion == "1":
            lado = float(input("Ingresa el valor del lado del cuadrado: "))
            cuad= Cuadrado(lado)
            print("Perimetro:", cuad.perimetro())
            print("Área:", cuad.area())

        elif opcion == "2":
            lad1 = float(input("Valor lado 1: "))
            lad2 = float(input("Valor lado 2: "))
            lad3 = float(input("Valor lado 3: "))
            tring = Triangulo(lad1, lad2, lad3)
            print("Perimetro:", tring.perimetro())
            print("Area:", tring.area())

        elif opcion == "3":
            radio = float(input("Ingresa el valor del radio del círculo: "))
            cir = Circulo(radio)
            print("Perimetro:", cir.perimetro())
            print("Área:", cir.area())

        elif opcion == "4":
            print("Saliendo...")
            break

        else:
            print("Opcion no valida")

if __name__ == "__main__":
    main()
