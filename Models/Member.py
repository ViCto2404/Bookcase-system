from Models.User import User

class Member(User):
    def __init__(self, user_id: str, name: str):
        super().__init__(user_id, name)
        self.borrowed_books = []

    def get_role(self) -> str:
        return "Member" 
    
    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "borrowed books": self.borrowed_books
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        member = cls(data['user_id'], data['name'])
        member.borrowed_books = data.get('borrowed books', [])
        return member