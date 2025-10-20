# Mini Library Management System

A simple, object-oriented library management system built in Python that demonstrates core programming concepts using data structures and functions.

## 📚 Overview

This project implements a complete library management system that allows users to:
- Add and manage books with ISBN, title, author, genre, and copy information
- Register and manage library members
- Borrow and return books with proper validation
- Search books by title or author
- Update book and member information
- Delete books and members (with safety checks)

## 🏗️ Project Structure

```
mini_library/
├── operations.py      # Core library management functions
├── demo.py           # Demonstration script showing all features
├── tests.py          # Unit tests for all functionality
└── README.md         # This documentation file
```

## 🚀 Features

### Book Management
- **Add Books**: Register new books with ISBN, title, author, genre, and total copies
- **Search Books**: Find books by title or author (case-insensitive)
- **Update Books**: Modify book details including title, author, genre, and copy count
- **Delete Books**: Remove books (only if no copies are currently borrowed)
- **Display Books**: View all books with availability status

### Member Management
- **Add Members**: Register new library members with ID, name, and email
- **Update Members**: Modify member information
- **Delete Members**: Remove members (only if they have no borrowed books)
- **Display Members**: View all members with their borrowed books

### Borrowing System
- **Borrow Books**: Members can borrow up to 3 books at a time
- **Return Books**: Return borrowed books to make them available again
- **Availability Check**: Prevents borrowing when no copies are available
- **Duplicate Prevention**: Members cannot borrow the same book twice

### Data Validation
- **ISBN Uniqueness**: Ensures each book has a unique ISBN
- **Email Validation**: Basic email format validation for members
- **Genre Validation**: Only allows predefined book genres
- **Copy Validation**: Ensures positive copy counts

## 📖 Book Collection

The system comes pre-loaded with a curated collection of popular books:

| ISBN | Title | Author | Genre | Copies |
|------|-------|--------|-------|--------|
| 978-0-7432-7356-5 | The Seven Husbands of Evelyn Hugo | Taylor Jenkins Reid | Fiction | 3 |
| 978-1-250-17162-6 | Project Hail Mary | Andy Weir | Sci-Fi | 2 |
| 978-0-525-55983-5 | The Midnight Library | Matt Haig | Fiction | 4 |
| 978-1-250-20122-4 | The Silent Patient | Alex Michaelides | Mystery | 1 |
| 978-0-06-245771-4 | The Alchemist | Paulo Coelho | Fiction | 1 |
| 978-0-14-312774-1 | The Book Thief | Markus Zusak | Fiction | 1 |

## 🎯 Valid Genres

The system supports the following book genres:
- Fiction
- Non-Fiction
- Sci-Fi
- Mystery
- Romance
- Biography
- History
- Science

## 🛠️ Installation & Usage

### Prerequisites
- Python 3.6 or higher

### Running the Demo
```bash
python demo.py
```

The demo script will:
1. Add sample books and members
2. Demonstrate all library operations
3. Show borrowing and returning functionality
4. Test error handling and validation
5. Display the final state of the library

### Running Tests
```bash
python tests.py
```

The test suite includes:
- Book addition and validation tests
- Member management tests
- Borrowing and returning tests
- Search functionality tests
- Error handling tests

## 📋 API Reference

### Book Functions

#### `add_book(isbn, title, author, genre, total_copies)`
Adds a new book to the library.
- **Parameters**: ISBN (str), title (str), author (str), genre (str), total_copies (int)
- **Returns**: bool (success status)

#### `search_books(search_term, search_by="title")`
Searches for books by title or author.
- **Parameters**: search_term (str), search_by (str) - "title" or "author"
- **Returns**: list of matching books

#### `update_book(isbn, **kwargs)`
Updates book information.
- **Parameters**: ISBN (str), keyword arguments for fields to update
- **Returns**: bool (success status)

#### `delete_book(isbn)`
Deletes a book from the library.
- **Parameters**: ISBN (str)
- **Returns**: bool (success status)

### Member Functions

#### `add_member(member_id, name, email)`
Adds a new library member.
- **Parameters**: member_id (str), name (str), email (str)
- **Returns**: bool (success status)

#### `update_member(member_id, **kwargs)`
Updates member information.
- **Parameters**: member_id (str), keyword arguments for fields to update
- **Returns**: bool (success status)

#### `delete_member(member_id)`
Deletes a member from the library.
- **Parameters**: member_id (str)
- **Returns**: bool (success status)

### Borrowing Functions

#### `borrow_book(member_id, isbn)`
Allows a member to borrow a book.
- **Parameters**: member_id (str), ISBN (str)
- **Returns**: bool (success status)

#### `return_book(member_id, isbn)`
Allows a member to return a borrowed book.
- **Parameters**: member_id (str), ISBN (str)
- **Returns**: bool (success status)

### Display Functions

#### `display_books()`
Displays all books in the library with their details.

#### `display_members()`
Displays all members with their borrowed books.

## 🔒 Business Rules

1. **Borrowing Limits**: Members can borrow a maximum of 3 books at a time
2. **Availability Check**: Books can only be borrowed if copies are available
3. **Duplicate Prevention**: Members cannot borrow the same book multiple times
4. **Deletion Safety**: Books and members can only be deleted if they have no active borrowings
5. **Data Validation**: All inputs are validated for format and constraints

## 🧪 Testing

The project includes comprehensive unit tests covering:
- ✅ Book addition and validation
- ✅ Duplicate ISBN prevention
- ✅ Borrowing when no copies available
- ✅ Member borrowing limits (3 books max)
- ✅ Book deletion with borrowed copies
- ✅ Search functionality (title and author)
- ✅ Book return functionality

Run tests with: `python tests.py`

## 🎓 Learning Objectives

This project demonstrates:
- **Object-Oriented Programming**: Data structures and encapsulation
- **Data Validation**: Input validation and error handling
- **Business Logic**: Implementing real-world constraints
- **Testing**: Unit testing with assertions
- **Documentation**: Clear code documentation and user guides

## 🤝 Contributing

This is a learning project. Feel free to:
- Add new features
- Improve error handling
- Add more comprehensive tests
- Enhance the user interface
- Add data persistence

## 📝 License

This project is open source and available under the MIT License.

---

**Note**: This is a demonstration project for educational purposes. In a production environment, you would want to add features like data persistence, user authentication, and a proper database backend.
