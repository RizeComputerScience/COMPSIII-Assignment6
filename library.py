import sqlite3
# Connect to a new SQLite database file (library.db)
connection = sqlite3.connect("library.db")

# Create a cursor object to run SQL commands
cursor = connection.cursor()

# Drop the books table if it already exists
cursor.execute("DROP TABLE IF EXISTS books")

# Create the books table
cursor.execute('''
    CREATE TABLE books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        publication_year INTEGER,
        genre TEXT
    )
''')

# Insert 10 books into the table
books_data = [
    ('The Great Gatsby', 'F. Scott Fitzgerald', 1925, 'Fiction'),
    ('To Kill a Mockingbird', 'Harper Lee', 1960, 'Fiction'),
    ('1984', 'George Orwell', 1949, 'Dystopian Fiction'),
    ('The Lord of the Rings', 'J.R.R. Tolkien', 1954, 'Fantasy'),
    ('The Catcher in the Rye', 'J.D. Salinger', 1951, 'Fiction'),
    ('One Hundred Years of Solitude', 'Gabriel Garcia Marquez', 1967, 'Magical Realism'),
    ('The Hitchhikers Guide to the Galaxy', 'Douglas Adams', 1979, 'Science Fiction'),
    ('The Handmaids Tale', 'Margaret Atwood', 1980, 'Dystopian Fiction'),
    ('War and Peace', 'Leo Tolstoy', 1869, 'Fiction'),
    ('Ulysses', 'James Joyce', 1922, 'Fiction')
]

cursor.executemany('''
    INSERT INTO books (title, author, publication_year, genre)
    VALUES (?, ?, ?, ?)
''', books_data)

# Select and print all books
cursor.execute("SELECT * FROM books")
all_books = cursor.fetchall()
print("All Books:", all_books)

# Select and print all Fiction books
cursor.execute("SELECT * FROM books WHERE genre = 'Fiction'")
fiction = cursor.fetchall()
print("Fiction Books:", fiction)

# Update The Handmaids Tale publication year to 1985
cursor.execute('''
    UPDATE books
    SET publication_year = 1985
    WHERE title = 'The Handmaids Tale'
''')

# Delete the book "1984"
cursor.execute("DELETE FROM books WHERE title = '1984'")

# Commit the changes
connection.commit()

# Close the connection
connection.close()
