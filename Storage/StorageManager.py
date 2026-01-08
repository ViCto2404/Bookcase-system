import json
import os
from Models.Book import Book
from Models.Member import Member

class StorageManager:
    def __init__(self, books_file:str='books.json', members_file:str='members.json'):
        self.books_file = books_file
        self.members_file = members_file

    def save_books(self, books: list):
        data = [book.to_dict() for book in books]
        with open(self.books_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def load_books(self) -> list:
        if not os.path.exists(self.books_file):
            return []
        
        try:
            with open(self.books_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Book.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            return []

    def save_users(self, members: list):
        data = [user.to_dict() for user in members]
        with open(self.members_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def load_users(self) -> list:
        if not os.path.exists(self.members_file):
            return []

        try:
            with open(self.members_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Member.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            return [] 
        