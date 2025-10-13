import sqlite3
import os
import sys

# Add the parent directory to the path so we can import library
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def get_db_path():
    """Helper function to get the database path"""
    return os.path.join(os.path.dirname(__file__), '..', 'library.db')

def setup_database():
    """Setup the database by running the library script"""
    import subprocess
    library_path = os.path.join(os.path.dirname(__file__), '..', 'library.py')
    subprocess.run([sys.executable, library_path], capture_output=True)

def get_fiction_books():
    """Helper function to get fiction books from the database"""
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM books WHERE genre = 'Fiction'")
    fiction = cursor.fetchall()
    connection.close()
    return fiction

# Ensure database is set up before running tests
setup_database()

# Test that the books table has been created
def test_books_table_exists():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='books';")
    result = cursor.fetchone()
    assert result is not None
    connection.close()

# Test that the books table has the correct columns
def test_books_table_columns():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("PRAGMA table_info(books);")
    columns = cursor.fetchall()
    column_names = [column[1] for column in columns]
    assert 'id' in column_names
    assert 'title' in column_names
    assert 'author' in column_names
    assert 'publication_year' in column_names
    connection.close()

# Test that fiction holds all the books in the fiction genre
def test_fiction_genre():
    fiction = get_fiction_books()
    assert len(fiction) == 5
    assert fiction[0][1] == 'The Great Gatsby'

# Test that the Handmaids Tale has been updated to a publication year of 1985
def test_handmaids_tale_update():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    # Fetch the updated row
    updated = cursor.execute("SELECT * FROM books WHERE title = 'The Handmaids Tale';").fetchone()
    
    # Assert that the publication year is 1985
    assert updated[3] == 1985
    connection.close()

# Verify that 1984 has been deleted
def test_1984_deletion():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    # Attempt to fetch the deleted row
    deleted = cursor.execute("SELECT * FROM books WHERE title = '1984';").fetchone()
    
    # Assert that the row no longer exists
    assert deleted is None
    connection.close()

# Verify the table has 9 rows and that the rows have the correct values
def test_final_book_table_length():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    # Fetch all rows
    rows = cursor.execute("SELECT * FROM books;").fetchall()
    
    # Assert that there are 9 rows
    assert len(rows) == 9
    
    connection.close()


def test_final_books_table_contents():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    # Fetch all rows
    rows = cursor.execute("SELECT * FROM books;").fetchall()
    
    # Assert that the rows have the correct values
    expected_titles = [
        'The Great Gatsby',
        'To Kill a Mockingbird',
        'The Lord of the Rings',
        'The Catcher in the Rye',
        'One Hundred Years of Solitude',
        'The Hitchhikers Guide to the Galaxy',
        'The Handmaids Tale',
        'War and Peace',
        'Ulysses'
    ]
    
    actual_titles = [row[1] for row in rows]
    
    assert sorted(actual_titles) == sorted(expected_titles)
    
    connection.close()