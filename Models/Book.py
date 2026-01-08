class Book:
    def __init__(self, isbn: str, title: str, author: str, is_available: bool = True):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.is_available = is_available
    
    def to_dict(self):
        return{
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "is_available": self.is_available
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)
    
    def __str__(self):
        status = "Available" if self.is_available else "Lent"
        return f"[{self.isbn}] {self.title} - {self.author} ({status})"