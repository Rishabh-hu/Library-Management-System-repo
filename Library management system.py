import datetime
import sys

class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def __str__(self):
        return f"[{self.book_id}] {self.title} by {self.author} (Available: {self.available_copies}/{self.total_copies})"

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []

    def __str__(self):
        return f"{self.user_id}: {self.name} (Borrowed: {len(self.borrowed_books)} books)"

class Library:
    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self, book_id, title, author, total_copies):
        if book_id in self.books:
            print("❌ Book ID already exists.")
        else:
            self.books[book_id] = Book(book_id, title, author, total_copies)
            print("✅ Book added successfully.")

    def remove_book(self, book_id):
        if book_id not in self.books:
            print("❌ Book ID not found.")
        else:
            del self.books[book_id]
            print("✅ Book removed.")

    def register_user(self, user_id, name):
        if user_id in self.users:
            print("❌ User ID already exists.")
        else:
            self.users[user_id] = User(user_id, name)
            print("✅ User registered successfully.")

    def borrow_book(self, user_id, book_id):
        if user_id not in self.users:
            print("❌ Invalid user.")
            return
        if book_id not in self.books:
            print("❌ Invalid book.")
            return

        book = self.books[book_id]
        user = self.users[user_id]

        if book.available_copies <= 0:
            print("❌ Book is not available.")
            return

        if book_id in user.borrowed_books:
            print("❌ User has already borrowed this book.")
            return

        book.available_copies -= 1
        user.borrowed_books.append(book_id)
        print(f"✅ {user.name} borrowed '{book.title}'.")

    def return_book(self, user_id, book_id):
        if user_id not in self.users:
            print("❌ Invalid user.")
            return
        if book_id not in self.books:
            print("❌ Invalid book.")
            return

        user = self.users[user_id]
        book = self.books[book_id]

        if book_id not in user.borrowed_books:
            print("❌ This book was not borrowed by user.")
            return

        user.borrowed_books.remove(book_id)
        book.available_copies += 1
        print(f"✅ {user.name} returned '{book.title}'.")

    def list_books(self):
        if not self.books:
            print("📚 No books available.")
        else:
            for book in self.books.values():
                print(book)

    def list_users(self):
        if not self.users:
            print("👥 No users registered.")
        else:
            for user in self.users.values():
                print(user)

    def list_user_borrowed_books(self, user_id):
        if user_id not in self.users:
            print("❌ User not found.")
            return

        user = self.users[user_id]
        print(f"📦 Books borrowed by {user.name}:")
        if not user.borrowed_books:
            print("  None")
        else:
            for book_id in user.borrowed_books:
                book = self.books[book_id]
                print(f"  - {book.title} by {book.author}")

def show_menu():
    print("\n📘 Library Management Menu:")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Register User")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. List All Books")
    print("7. List All Users")
    print("8. View User Borrowed Books")
    print("9. Exit")

def main():
    library = Library()

    # Preload sample data
    library.add_book("B101", "1984", "George Orwell", 4)
    library.add_book("B102", "To Kill a Mockingbird", "Harper Lee", 3)
    library.add_book("B103", "The Alchemist", "Paulo Coelho", 5)

    library.register_user("U001", "Alice")
    library.register_user("U002", "Bob")
    library.register_user("U003", "Charlie")

    while True:
        show_menu()
        choice = input("👉 Enter your choice (1-9): ").strip()

        if choice == '1':
            book_id = input("📚 Enter Book ID: ")
            title = input("📖 Enter Title: ")
            author = input("👨‍🏫 Enter Author: ")
            try:
                total = int(input("🔢 Enter Total Copies: "))
                library.add_book(book_id, title, author, total)
            except ValueError:
                print("❌ Invalid number.")

        elif choice == '2':
            book_id = input("📚 Enter Book ID to Remove: ")
            library.remove_book(book_id)

        elif choice == '3':
            user_id = input("👤 Enter User ID: ")
            name = input("📛 Enter Name: ")
            library.register_user(user_id, name)

        elif choice == '4':
            user_id = input("👤 Enter User ID: ")
            book_id = input("📚 Enter Book ID: ")
            library.borrow_book(user_id, book_id)

        elif choice == '5':
            user_id = input("👤 Enter User ID: ")
            book_id = input("📚 Enter Book ID: ")
            library.return_book(user_id, book_id)

        elif choice == '6':
            library.list_books()

        elif choice == '7':
            library.list_users()

        elif choice == '8':
            user_id = input("👤 Enter User ID: ")
            library.list_user_borrowed_books(user_id)

        elif choice == '9':
            print("👋 Exiting Library System. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()





