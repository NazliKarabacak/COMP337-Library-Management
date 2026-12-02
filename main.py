import sqlite3
from datetime import datetime
def setup_database(cursor):
    with open("schema.sql", "r", encoding="utf-8") as f:
        cursor.executescript(f.read())
    with open("data.sql", "r", encoding="utf-8") as f:
        cursor.executescript(f.read())
def list_books(cursor):
    query = """
    SELECT b.book_id, b.title, a.name, c.category_name, b.available_copies
    FROM books b
    INNER JOIN authors a ON b.author_id = a.author_id
    INNER JOIN categories c ON b.category_id = c.category_id;
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    print("\n--- BOOK LIST ---")
    for row in rows:
        print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Category: {row[3]} | Copies: {row[4]}")
def search_book(cursor):
    try:
        book_id = int(input("\nEnter the book ID to search (e.g., 101): "))
        query = "SELECT book_id, title, available_copies FROM books WHERE book_id = ?;"
        cursor.execute(query, (book_id,))
        book = cursor.fetchone()
        if book:
            print(f"ID: {book[0]} | Title: {book[1]} | Copies: {book[2]}")
        else:
            print("No book found with this ID.")
    except ValueError:
        print("Invalid input! The book ID must be a number.")
def add_book(conn, cursor):
    try:
        cursor.execute("SELECT author_id, name FROM authors;")
        print("\nAuthors:")
        for author in cursor.fetchall():
            print(f"{author[0]} - {author[1]}")
        cursor.execute("SELECT category_id, category_name FROM categories;")
        print("Categories:")
        for category in cursor.fetchall():
            print(f"{category[0]} - {category[1]}")

        book_id = int(input("\nEnter the new book ID (e.g., 108): "))
        title = input("Enter the book title: ").strip()
        if title == "":
            print("The title cannot be empty.")
            return
        author_id = int(input("Enter the author ID: "))
        category_id = int(input("Enter the category ID: "))
        copies = int(input("Enter the number of copies: "))
        query = """
        INSERT INTO books (book_id, title, author_id, category_id, available_copies)
        VALUES (?, ?, ?, ?, ?);
        """
        cursor.execute(query, (book_id, title, author_id, category_id, copies))
        conn.commit()
        print("Book added successfully!")
    except sqlite3.Error as e:
        conn.rollback()
        print("Database error:", e)
    except ValueError:
        print("Invalid input! The IDs and the number of copies must be numbers.")
def list_active_loans(cursor):
    query = """
    SELECT l.loan_id, b.title, m.full_name, l.loan_date
    FROM loans l
    INNER JOIN books b ON l.book_id = b.book_id
    INNER JOIN members m ON l.member_id = m.member_id
    WHERE l.return_date IS NULL;
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    print("\n--- ACTIVE LOANS ---")
    if len(rows) == 0:
        print("There are no active loans.")
    for row in rows:
        print(f"Loan ID: {row[0]} | Book: {row[1]} | Member: {row[2]} | Loan date: {row[3]}")
def return_book(conn, cursor):
    try:
        list_active_loans(cursor)
        loan_id = int(input("\nEnter the loan ID to return: "))
        return_date = input("Enter the return date (YYYY-MM-DD): ").strip()
        datetime.strptime(return_date, "%Y-%m-%d")
        cursor.execute("SELECT book_id, loan_date FROM loans WHERE loan_id = ? AND return_date IS NULL;", (loan_id,))
        loan = cursor.fetchone()
        if loan is None:
            print("No active loan found with this ID (or it is already returned).")
        elif return_date < loan[1]:
            print("The return date cannot be earlier than the loan date.")
        else:
            cursor.execute("UPDATE loans SET return_date = ? WHERE loan_id = ?;", (return_date, loan_id))
            cursor.execute("UPDATE books SET available_copies = available_copies + 1 WHERE book_id = ?;", (loan[0],))
            conn.commit()
            print("Book returned and the number of copies updated successfully!")
    except sqlite3.Error as e:
        conn.rollback()
        print("Database error:", e)
    except ValueError:
        print("Invalid input! The loan ID must be a number and the date must be YYYY-MM-DD.")
conn = None
cursor = None
try:
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    setup_database(cursor)
    while True:
        print("\n=== LIBRARY MANAGEMENT SYSTEM ===")
        print("1. List all books")
        print("2. Search a book by ID")
        print("3. Add a new book")
        print("4. List active loans")
        print("5. Return a borrowed book")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            list_books(cursor)
        elif choice == "2":
            search_book(cursor)
        elif choice == "3":
            add_book(conn, cursor)
        elif choice == "4":
            list_active_loans(cursor)
        elif choice == "5":
            return_book(conn, cursor)
        elif choice == "6":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice! Please try again.")
except sqlite3.Error as e:
    print("Connection error:", e)
except FileNotFoundError:
    print("schema.sql or data.sql was not found. Run the program from the project folder.")
except (EOFError, KeyboardInterrupt):
    print("\nProgram stopped.")
finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()