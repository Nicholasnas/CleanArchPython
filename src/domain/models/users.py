class Users:
    def __init__(self, id: int, first_name: str, last_name: str, age: int):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.age = age


user1 = Users(1, "John", "Doe", 30)
print(user1.first_name)  # Output: "John"
