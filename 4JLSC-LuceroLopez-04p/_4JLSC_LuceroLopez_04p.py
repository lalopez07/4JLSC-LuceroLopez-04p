import math
class figurageometrica:
    def __init__(self):
        pass
    def descripcion(self):
        return "soy una figura geometrica"
    def area(self):
        return 0

class cuadrilatero (figurageometrica):
    def __init__(self, base, altura):
        self.base=base
        self.altura=altura
    def descripcion(self):
        return "cuadrilatero"
    def area (self):
        return self.base * self.altura

class triangulo (figurageometrica):
    def __init__(self, base, altura):
        self.base=base
        self.altura=altura
    def descripcion(self):
        return "triangulo"
    def area (self):
        return (self.base * self.altura)/2
class circulo (figurageometrica):
    def __init__(self, radio):
        self.radio=radio
    def descripcion(self):
        return "circulo"
    def area (self):
        return 3.1416 *(self.radio * self.radio)

def main():
    print("selecciona una figura geometrica")
    print("1. cuadrilatero")
    print("2. triangulo")
    print("3. circulo")
    try:
        opcion=int(input("ingresa un valor del 1 al 3: \n"))
    except ValueError:
        print("ingresa un valor correcta")
        return
    if opcion == 1:
        try:
            base=float(input("ingrese el valor de la base"))
            altura = float (input("ingresa el valor de la altura"))
            Figura = cuadrilatero(base, altura)
        except ValueError:
            print ("ingrese valores correctos para el cuadrilatero")
            return
    elif opcion == 2:
        try:
            base=float(input("ingrese el valor de la base"))
            altura = float (input("ingresa el valor de la altura"))
            Figura = triangulo(base, altura)
        except ValueError:
            print("Error: ingrese valores correctos para el triangulo")
            return
    elif opcion ==3:
        try:
            radio=float(input("ingrese el valor del radio"))
            Figura = circulo(radio)
        except ValueError:
            print("Error: ingrese valores validos para circulo")
            return
        else:
            print("opcion invalida")
            return
        print(figura.descripcion())
        print(f"el area es:{figura.area():.2f}")
        print ("Error: infrese valores validos para el circulo")
        return
    else:
        print("opcion invalida")
        return
    print(Figura.descripcion())
    print(f"el area es: {Figura.area():.2f}")
if __name__ =="__main__":
    main()

