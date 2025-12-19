from simulation import run_simulation
from internal import IndexDict, BookCollection, Book, Library, EBook
from simulation import generate_random_book
from copy import deepcopy


def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """

    dict = IndexDict()

    book1 = generate_random_book()
    book2 = generate_random_book()
    book2._genre = book1.genre
    dict.add_book(book1)
    dict.add_book(book2)
    dict.remove_book(book1)
    print(str(book2))

    col1 = BookCollection()
    col2 = BookCollection()
    col1.add(book1)
    print(len(col2))

    index1 = IndexDict()
    index1.add_book(book1)
    index2 = IndexDict()
    index2.add_book(deepcopy(book1))
    is_eq = index1 == index2
    print(is_eq)

    ebook1 = EBook("123", "123", 2025, "123", 12345, size=5, pages=100, file_ext="pdf")
    ebook1.progress(20)
    ebook1.progress(30)
    print(ebook1)
    run_simulation(steps=3, seed="i love my cat")


if __name__ == "__main__":
    main()
