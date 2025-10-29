class Person:
    def __init__(person, name: str, age: int):
        person.name = name
        person.age = age

    def birthday(person) -> None:
        """Aumenta a idade da pessoa em 1 ano."""
        person.age += 1
