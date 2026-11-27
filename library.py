class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(f"{self.title} has been borrowed successfully.")
        else:
            print(f"{self.title} is already borrowed.")

    def return_book(self):
        if self.is_borrowed == True:
            self.is_borrowed = False
            print(f"{self.title} has been returned successfully.")
        else:
            print(f"{self.title} was not borrowed.")


book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("To kill a Mockingbird", "Harper Lee")
book3 = Book("Matilda", "Roald Dahl")

book1.borrow()
book2.borrow()

book1.return_book()
book2.return_book()

book3.borrow()

print("\nLibrary Book Status:")

for book in [book1, book2, book3]:
    if book.is_borrowed:
        status = "Borrowed"
    else:
        status = "Available"

    print(f"{book.title} by {book.author} - {status}")
