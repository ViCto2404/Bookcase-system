from System_library.LibrarySystem import LibrarySystem
import sys

def main_menu():
    system = LibrarySystem()

    while True:
        print("\n--- 📚 SISTEMA DE GESTIÓN DE BIBLIOTECA ---")
        print("1. Agregar un nuevo libro")
        print("2. Registrar un nuevo socio")
        print("3. Prestar un libro")
        print("4. Mostrar libros disponibles")
        print("5. Salir")

        option = input("Seleccione una opción (1-5): ")

        if option == '1':
            isbn = input("Ingrese el ISBN del libro: ")
            title = input("Ingrese el título del libro: ")
            author = input("Ingrese el autor del libro: ")
            system.add_book(isbn, title, author)

        elif option == '2':
            user_id = input("Ingrese el ID del socio: ")
            name = input("Ingrese el nombre del socio: ")
            system.add_user(user_id, name)

        elif option == '3':
            isbn = input("Ingrese el ISBN del libro a prestar: ")
            user_id = input("Ingrese el ID del socio: ")
            system.lend_book(isbn, user_id)

        elif option == '4':
            system.show_available_books()
        
        elif option == '5':
            print("Saliendo del sistema. ¡Hasta luego!")
            sys.exit()
        else: 
            print('Opcion invalida, ingrese una de las opciones disponibles en el menu')

if __name__ == "__main__":
    main_menu()
        