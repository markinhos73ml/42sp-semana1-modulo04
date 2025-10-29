class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def birthday(self) -> None:
        """Aumenta a idade da pessoa em 1 ano."""
        self.age += 1
