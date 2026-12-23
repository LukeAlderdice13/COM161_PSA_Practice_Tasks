def ask_author():
    while not (author := input("What is the name of the author: ").strip()):
        print("Please provide the name of the author.")
    return author

def ask_publisher():
    while not (publisher := input("What is the name of the publisher: ").strip()):
        print("Please provide the name of the publisher.")
    return publisher

def ask_discount():
    while True:
        try:
            discount = int(input("What is the value of the discount? (1 - 99): "))
            if 1 <= discount <= 99:
                break
        except ValueError:
            pass
        print("Please enter a number between 1 and 99.")
    return discount

class Book:
    books = []

    def __init__(self, title, author, publisher, page_count, price):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.page_count = page_count
        self.price = price

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, Publisher: {self.publisher}, Pages: {self.page_count}, Price: {self.price}"

    @classmethod
    def average_price(cls):
        total = sum(book.price for book in cls.books)
        return total / len(cls.books)

    @classmethod
    def averge_page_count(cls):
        total = sum(book.page_count for book in cls.books)
        return total / len(cls.books)

    @classmethod
    def apply_author_discount(cls, author, discount):
        discounted = 0
        for book in cls.books:
            if book.author.lower() == author.lower():
                book.price = round(book.price * (100 - discount) / 100, 2)
                discounted += 1
        if discounted == 0:
            print("No books have been discounted.")
        elif discounted == 1:
            print(f"1 book has been discounted by {discount}%")
        else:
            print(f"{discounted} books have been discounted by {discount}%.")

    @classmethod
    def apply_publisher_discount(cls, author, discount):
        discounted = 0
        for book in cls.books:
            if book.author.lower() == author.lower():
                book.price = round(book.price * (100 - discount) / 100, 2)
                discounted += 1
        if discounted == 0:
            print("No books have been discounted.")
        elif discounted == 1:
            print(f"1 book has been discounted by {discount}%")
        else:
            print(f"{discounted} books have been discounted by {discount}%.")

    
class EBook(Book):
    allowed_types = ["epub", "pdf", "mobi", "azw3"]

    def __init__(self, title, author, publisher, page_count, price, file_size, file_format):
        super().__init__(title, author, publisher, page_count, price)
        self.file_size = file_size
        self.file_format = file_format.lower()

    def __str__(self):
        prefix = super().__str__()
        return f"{prefix}, File size: {self.file_size}, File format: {self.file_format}"

    def is_allowed(self):
        return self.extension in self.allowed_types

book_file_path = "books.txt"

def read_books_from_file(filepath):
    with open(filepath, 'r') as book_file:
        for i in book_file:
            line = i.split(',')
            if not line[0].strip() or not line[1].strip() or not line[2].strip():
                continue
            try:
                page_count = int(line[3])
                if page_count <= 0:
                    continue
            except ValueError:
                continue

            try:
                price = float(line[4])
                if price <= 0:
                    continue
            except ValueError:
                continue

            book = Book(line[0].strip(), line[1].strip(), line[2].strip(), page_count, price)
            Book.books.append(book)

def append_book():
    while True:
        while not (title := input("What is the name of the book: ").strip()):
            print("The name of the book cannot be empty.")
        while not (author := input("Who is the author of the book: ").strip()):
            print("The author of the book cannot be empty.")
        while not (publisher := input("Who is the publisher of the book: ").strip()):
            print("The publisher of the book cannot be empty.")
        while not (page_count := input("What is the page count of the book: ").strip()).isdigit():
            print("The page count must be a positive integer.")
        page_count = int(page_count)
        if page_count <= 0:
            print("The page count must be a positive integer.")
        while True:
            try:
                price = float(input("What is the price of the book: "))
                if price > 0:
                    break
            except ValueError:
                print("The price of the book must be a positive number.")
                continue
            print("The price of the book must be a positive number.")
            
        book = Book(title, author, publisher, page_count, price)
    
        if any(vars(book) == vars(n) for n in Book.books):
            print("That book has already been added")
            continue

        Book.books.append(book)
        break

def write_books_to_file(filepath):
    with open(filepath, 'w') as book_file:
        for book in Book.books:
            book_file.write(f'{book.title}, {book.author}, {book.publisher}, {book.page_count}, {book.price}\n')

def main():
    read_books_from_file(book_file_path)

    while True:
        print("\n1. View books")
        print("2. Add a book")
        print("3. Average price")
        print("4. Average page count")
        print("5. Discount by author")
        print("6. Discount by publisher")
        print("7. Save and exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            for book in Book.books:
                print(book)
        elif choice == "2":
            append_book()
        elif choice in ("3", "4") and not Book.books:
            print("There are no books yet.")
        elif choice == "3":
            print(f"Average price: {Book.average_price():.2f}")
        elif choice == "4":
            print(f"Average page count: {Book.averge_page_count():.0f}")
        elif choice == "5":
            author = ask_author()
            Book.apply_author_discount(author, ask_discount())
        elif choice == "6":
            publisher = ask_publisher()
            Book.apply_publisher_discount(publisher, ask_discount())
        elif choice == "7":
            write_books_to_file(book_file_path)
            break
        else:
            print("Please enter a number from 1 to 7.")

main()