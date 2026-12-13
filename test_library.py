from library import add_book, show_books


def test_add_book(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "Dune")
    books = []
    add_book(books)
    assert books == ["Dune"]


def test_add_keeps_existing_books(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "Emma")
    books = ["Dune"]
    add_book(books)
    assert books == ["Dune", "Emma"]


def test_show_empty_list(capsys):
    show_books([])
    assert capsys.readouterr().out == "No books yet.\n"


def test_show_books(capsys):
    show_books(["Dune", "Emma"])
    assert capsys.readouterr().out == "- Dune\n- Emma\n"