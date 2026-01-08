from Models.Book import Book
from Models.Member import Member
from Storage.StorageManager import StorageManager

class LibrarySystem:
    def __init__(self):
        self.storage = StorageManager()
        self.books = self.storage.load_books()
        self.members = self.storage.load_users()

    def add_book(self, isbn: str, title: str, author: str):
        new_book = Book(isbn, title, author)
        self.books.append(new_book)
        self.storage.save_books(self.books)
        print(f"Libro {title} agregado exitosamente.")

    def add_user(self, user_id: str, name: str):
        new_member = Member(user_id, name)
        self.members.append(new_member)
        self.storage.save_users(self.members)
        print(f"Miembro {name} registrado exitosamente.")

    def lend_book(self, isbn: str, user_id: str) -> bool:
        book = next((b for b in self.books if b.isbn == isbn), None)
        member = next((m for m in self.members if m.user_id == user_id), None)

        if not book:
            print("Libro no encontrado.")
            return False
        if not member:
            print("Miembro no encontrado.")
            return False
        if not book.is_available:
            print("El libro no está disponible para préstamo.")
            return False

        book.is_available = False
        member.borrowed_books.append(isbn)

        self.storage.save_books(self.books)
        self.storage.save_users(self.members)
        print(f"El libro {book.title} ha sido prestado a {member.name}.")

    def show_available_books(self):
        available_books = [book for book in self.books if book.is_available]

        if not available_books:
            print("No hay libros disponibles en este momento.")
        else:
            print("Libros disponibles:")
            for b in available_books:
                print(b)