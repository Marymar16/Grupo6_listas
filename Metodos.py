class Node:
    # Constructor para inicializar el nodo con datos y un puntero al siguiente nodo
    def __init__(self, data):
        self.data = data
        self.next = None


# Clase para la lista enlazada
class LinkedList:
    def __init__(self):
        self.cabeza = None

    # Método para insertar un nuevo nodo al inicio de la lista
    def insetar_inicio(self, data):
        new_node = Node(data)
        new_node.next = self.cabeza
        self.cabeza = new_node

    # Método para insertar un nuevo nodo al final de la lista
    def insertar_al_final(self, data):
        new_node = Node(data)

        if self.cabeza is None:
            self.cabeza = new_node
            return

        actual = self.cabeza
        while actual.next is not None:
            actual = actual.next

        actual.next = new_node

    # Método para mostrar los elementos de la lista
    def display(self):
        actual = self.cabeza
        while actual is not None:
            print(actual.data, end=" -> ")
            actual = actual.next
        print("None")
        

    # Método para buscar un elemento en la lista
    def search(self, buscar):
        actual = self.cabeza

        while actual is not None:
            if actual.data == buscar:
                return True
            actual = actual.next
        return False

    # Método para obtener el tamaño de la lista
    def __len__(self):
        contador = 0
        actual = self.cabeza
        while actual is not None:
            contador += 1
            actual = actual.next
        return contador

    # Método para eliminar el primer elemento de la lista
    def eliminar_primer_elemento(self):
        if self.cabeza is not None:
            self.cabeza = self.cabeza.next  

    def eliminar_por_valor(self, valor):
        if self.cabeza is None:
            return

        if self.cabeza.data == valor:
            self.cabeza = self.cabeza.next
            return

        actual = self.cabeza
        while actual.next is not None:
            if actual.next.data == valor:
                actual.next = actual.next.next
                return
            actual = actual.next
    # Método para invertir la lista enlazada
    def invertir_lista(self):
        anterior = None
        actual = self.cabeza
        while actual is not None:
            next_node = actual.next
            actual.next = anterior
            anterior = actual
            actual = next_node
        self.cabeza = anterior
    
    # Método para ordenar la lista enlazada utilizando el algoritmo de burbuja
    # Intercambia apuntadores (nodos) en lugar de valores
    def ordenar_lista(self):
        if self.cabeza is None:
            return

        intercambios = True
        while intercambios:
            intercambios = False
            actual = self.cabeza
            anterior = None

            while actual and actual.next:
                siguiente = actual.next
                if actual.data > siguiente.data:
                    # Intercambiar nodos reorganizando apuntadores
                    actual.next = siguiente.next
                    siguiente.next = actual

                    if anterior is None:
                        self.cabeza = siguiente
                    else:
                        anterior.next = siguiente

                    anterior = siguiente
                    intercambios = True
                else:
                    anterior = actual
                    actual = actual.next