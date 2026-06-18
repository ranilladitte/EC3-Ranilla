# Sistema de Biblioteca - EC3 - Versión final v2.0
# Autor: Ranilla
# Versión final - Sistema de Biblioteca v2.0

libros = []

def agregar_libro(titulo, autor):
    libro = {"titulo": titulo, "autor": autor, "disponible": True}
    libros.append(libro)
    print(f"✅ Libro '{titulo}' agregado")

def mostrar_libros():
    print("\n📚 LISTA DE LIBROS:")
    for i, libro in enumerate(libros, 1):
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"{i}. {libro['titulo']} - {libro['autor']} ({estado})")

def prestar_libro(indice):
    if 0 <= indice < len(libros):
        if libros[indice]["disponible"]:
            libros[indice]["disponible"] = False
            print(f"✅ Libro '{libros[indice]['titulo']}' prestado")
        else:
            print("❌ El libro ya está prestado")
    else:
        print("❌ Índice inválido")

def devolver_libro(indice):
    if 0 <= indice < len(libros):
        if not libros[indice]["disponible"]:
            libros[indice]["disponible"] = True
            print(f"✅ Libro '{libros[indice]['titulo']}' devuelto")
        else:
            print("❌ El libro no estaba prestado")
    else:
        print("❌ Índice inválido")

def mostrar_menu():
    print("\n" + "="*40)
    print("     SISTEMA DE BIBLIOTECA")
    print("="*40)
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Salir")
    print("="*40)

# Datos de ejemplo
agregar_libro("El Principito", "Antoine de Saint-Exupéry")
agregar_libro("Cien años de soledad", "Gabriel García Márquez")
agregar_libro("Don Quijote", "Miguel de Cervantes")
# === MEJORAS VERSIÓN FINAL ===
print("\n📖 BIENVENIDO AL SISTEMA DE BIBLIOTECA v2.0")
print(f"📚 {len(libros)} libros disponibles en el sistema")
print("="*40)

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        agregar_libro(titulo, autor)
    elif opcion == "2":
        mostrar_libros()
    elif opcion == "3":
        mostrar_libros()
        try:
            idx = int(input("Número del libro a prestar: ")) - 1
            prestar_libro(idx)
        except:
            print("❌ Ingrese un número válido")
    elif opcion == "4":
        mostrar_libros()
        try:
            idx = int(input("Número del libro a devolver: ")) - 1
            devolver_libro(idx)
        except:
            print("❌ Ingrese un número válido")
    elif opcion == "5":
        print("\n📚 ¡Gracias por usar el Sistema de Biblioteca!")
        print(f"Total de libros registrados: {len(libros)}")
        break
    else:
        print("❌ Opción inválida")