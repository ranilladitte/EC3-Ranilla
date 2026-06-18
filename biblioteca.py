# Sistema de Biblioteca - EC3
# Autor: Ranilla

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

# Agregar libros de ejemplo
agregar_libro("El Principito", "Antoine de Saint-Exupéry")
agregar_libro("Cien años de soledad", "Gabriel García Márquez")
mostrar_libros()