import sys
def main():
    print("1. Insertar al inicio")
    print("2. Insertar al final")
    print("3. Mostrar lista")
    print("4. Buscar elemento")
    print("5. Eliminar primer elemento")
    print("6. Eliminar por valor")
    print("7. Tamaño de la lista")
    print("8. Invertir lista")
    print("9. Ordenar lista")
    print("10. Salir")
    opcion = int(input("Ingrese una opcion"))
    match opcion:
        case 1: 
            print("opcion 1")

            dato = int(input("Dato: "))
            new_node = Node(dato)
            new_node.next = lista.head
            lista.head = new_node

            
        case 2:
            print("opcion 2")
            
            actual = lista.head
            while actual:
                print(actual.data, "→", end=" ")
                actual = actual.next
            print("null")

        case 3:
            print("opcion 3")
        case 4:
            print("opcion 4")
        case 5:
            print("opcion 5")
        case 6:
            print("opcion 6")
        case 7:
            print("opcion 7")
        case 8:
            print("opcion 8")
        case 9:
            print("opcion 9")
        case 10:
            print("salir")
            sys.exit()
        case _:
            print("invalido")
            

        
