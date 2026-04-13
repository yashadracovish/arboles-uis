class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.hijos = []
 
    def agregar_hijo(self, nodo_hijo):
        self.hijos.append(nodo_hijo)
 
 
class Arbol:
    def __init__(self):
        self.raiz = None
 
    def peso(self, nodo=None, es_llamada_inicial=True):
        if es_llamada_inicial:
            nodo = self.raiz
        if nodo is None:
            return 0
        total = 1
        for hijo in nodo.hijos:
            total += self.peso(hijo, es_llamada_inicial=False)
        return total
 
    def orden(self, nodo=None, es_llamada_inicial=True):
        if es_llamada_inicial:
            nodo = self.raiz
        if nodo is None:
            return 0
        max_hijos = len(nodo.hijos)
        for hijo in nodo.hijos:
            max_hijos = max(max_hijos, self.orden(hijo, es_llamada_inicial=False))
        return max_hijos
 
    def altura(self, nodo=None, es_llamada_inicial=True):
        if es_llamada_inicial:
            nodo = self.raiz
        if nodo is None:
            return 0
        if not nodo.hijos:
            return 0
        return 1 + max(self.altura(hijo, es_llamada_inicial=False) for hijo in nodo.hijos)
 
    def mostrar(self, nodo=None, nivel=0, es_llamada_inicial=True):
        if es_llamada_inicial:
            nodo = self.raiz
        if nodo is None:
            print("El árbol está vacío.")
            return
        prefijo = "    " * nivel + ("└── " if nivel > 0 else "")
        print(f"{prefijo}{nodo.valor}")
        for hijo in nodo.hijos:
            self.mostrar(hijo, nivel + 1, es_llamada_inicial=False)
 
    def buscar(self, valor):
        if self.raiz is None:
            return None
        cola = [self.raiz]
        while cola:
            actual = cola.pop(0)
            if actual.valor == valor:
                return actual
            cola.extend(actual.hijos)
        return None
 
 
def menu():
    arbol = Arbol()
 
    while True:
        print("\n========== MENÚ ÁRBOL ==========")
        print("1. Insertar nodo raíz")
        print("2. Insertar nodo hijo")
        print("3. Mostrar árbol")
        print("4. Peso del árbol")
        print("5. Orden del árbol")
        print("6. Altura del árbol")
        print("7. Salir")
        print("=================================")
 
        opcion = input("Seleccione una opción: ").strip()
 
        if opcion == "1":
            if arbol.raiz is not None:
                print("⚠ Ya existe una raíz.")
            else:
                valor = input("Ingrese el valor de la raíz: ").strip()
                arbol.raiz = Nodo(valor)
                print(f"✔ Raíz '{valor}' creada.")
 
        elif opcion == "2":
            if arbol.raiz is None:
                print("⚠ Primero debe crear la raíz.")
            else:
                padre_val = input("Ingrese el valor del nodo PADRE: ").strip()
                padre = arbol.buscar(padre_val)
                if padre is None:
                    print(f"✘ No se encontró el nodo '{padre_val}'.")
                else:
                    hijo_val = input("Ingrese el valor del nuevo nodo HIJO: ").strip()
                    padre.agregar_hijo(Nodo(hijo_val))
                    print(f"✔ Nodo '{hijo_val}' agregado como hijo de '{padre_val}'.")
 
        elif opcion == "3":
            arbol.mostrar()
 
        elif opcion == "4":
            print(f"Peso del árbol: {arbol.peso()}")
 
        elif opcion == "5":
            print(f"Orden del árbol: {arbol.orden()}")
 
        elif opcion == "6":
            print(f"Altura del árbol: {arbol.altura()}")
 
        elif opcion == "7":
            print("Saliendo...")
            break
 
        else:
            print("Opción no válida.")
 
 
if __name__ == "__main__":
    menu()
