import Metodos


def main():


    lista = Metodos.LinkedList()

 



    while True:
        print("______________")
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
        opcion = int(input("Ingrese una opcion: "))
        match opcion:
            case 1: 
      
                
                dato = int(input("Ingrese el dato a insertar: "))
                lista.insetar_inicio(dato)
                print("dato insertado al inicio")
            case 2:
              
                dato = int(input("Ingrese el dato a insertar: "))
                lista.insertar_al_final(dato)
                print("dato insertado al final")

            case 3:
                
                lista.display()
                print("lista mostrada")
            case 4:
                
                dato = int(input("Ingrese el dato a buscar: "))
                if lista.search(dato):
                    print("Elemento encontrado")
                    
                else:
                    print("Elemento no encontrado")

            case 5:
                
                lista.eliminar_primer_elemento()
                print("primer elemento eliminado")

            case 6:
               
                valor = int(input("Ingrese el valor a eliminar: "))
                lista.eliminar_por_valor(valor)
                print("elemento eliminado por valor")
            case 7:
               tamaño= len(lista)
               print("tamaño de la lista: ", tamaño)


            case 8:
                lista.invertir_lista()
                print("lista invertida")
            case 9:
                lista.ordenar_lista()
                print("lista ordenada")
            case 10:
                print("¡Hasta luego!")
                break
                
            case _:
                print("invalido")
        
main()
