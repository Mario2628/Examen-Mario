from clases.areas import Areas

def main():
    a = Areas()
    opcion = 0

    while opcion != 4:
        print("-Calculo de Areas -")
        print("1. Triangulo")
        print("2. Rectangulo")
        print("3. Circulo")
        print("4. Salir")
        opcion = int(input("Selecciona una opcion (1, 2, 3 o 4): "))

        if opcion == 1:
            base = float(input("Ingresa la base: "))
            altura = float(input("Ingresa la altura: "))
            print("Area del triangulo:", a.area_triangulo(base, altura))
        elif opcion == 2:
            base = float(input("Ingresa la base: "))
            altura = float(input("Ingresa la altura: "))
            print("Area del rectangulo:", a.area_rectangulo(base, altura))
        elif opcion == 3:
            radio = float(input("Ingresa el radio: "))
            print("Area del circulo:", a.area_circulo(radio))
        elif opcion == 4:
            print("Saliendo del programa...")
        else:
            print("Opcion no valida")

        print()  

if __name__ == "__main__":
    main()
