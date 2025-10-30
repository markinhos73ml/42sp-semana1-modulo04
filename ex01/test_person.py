from person import Person


def test_person_initialization() -> None:
    p = Person("Alice", 30)
    assert p.name == "Alice"
    assert p.age == 30


def test_person_birthday() -> None:
    p = Person("Claudia", 30)
    p.birthday()
    assert p.name == "Claudia"
    assert p.age == 31
