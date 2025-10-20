"""
Demo Script for Mini Library Management System
Demonstrates the usage of all core functionalities.
"""

from operations import *

def demo():
    """Demonstrate the library management system functionality."""
    print("=" * 60)
    print("MINI LIBRARY MANAGEMENT SYSTEM - DEMO")
    print("=" * 60)
    
    # Clear any existing data
    global books, members
    books.clear()
    members.clear()
    
    print("\n1. ADDING BOOKS")
    print("-" * 20)
    add_book("978-0-7432-7356-5", "The Seven Husbands of Evelyn Hugo", "Taylor Jenkins Reid", "Fiction", 3)
    add_book("978-1-250-17162-6", "Project Hail Mary", "Andy Weir", "Sci-Fi", 2)
    add_book("978-0-525-55983-5", "The Midnight Library", "Matt Haig", "Fiction", 4)
    add_book("978-1-250-20122-4", "The Silent Patient", "Alex Michaelides", "Mystery", 1)
    
    print("\n2. ADDING MEMBERS")
    print("-" * 20)
    add_member("M001", "Alice Johnson", "alice.johnson@email.com")
    add_member("M002", "Bob Smith", "bob.smith@email.com")
    add_member("M003", "Carol Davis", "carol.davis@email.com")
    
    print("\n3. DISPLAYING BOOKS")
    print("-" * 20)
    display_books()
    
    print("\n4. DISPLAYING MEMBERS")
    print("-" * 20)
    display_members()
    
    print("\n5. SEARCHING BOOKS")
    print("-" * 20)
    print("Searching for books with 'Evelyn' in title:")
    results = search_books("Evelyn", "title")
    for isbn, book in results:
        print(f"  Found: {book['title']} by {book['author']} (ISBN: {isbn})")
    
    print("\nSearching for books by 'Weir':")
    results = search_books("Weir", "author")
    for isbn, book in results:
        print(f"  Found: {book['title']} by {book['author']} (ISBN: {isbn})")
    
    print("\n6. BORROWING BOOKS")
    print("-" * 20)
    print("Alice borrows The Seven Husbands of Evelyn Hugo:")
    borrow_book("M001", "978-0-7432-7356-5")
    
    print("\nBob borrows Project Hail Mary:")
    borrow_book("M002", "978-1-250-17162-6")
    
    print("\nAlice borrows The Midnight Library:")
    borrow_book("M001", "978-0-525-55983-5")
    
    print("\nCarol borrows The Silent Patient:")
    borrow_book("M003", "978-1-250-20122-4")
    
    print("\n7. DISPLAYING CURRENT STATE")
    print("-" * 20)
    display_books()
    display_members()
    
    print("\n8. TESTING BORROW LIMITS")
    print("-" * 20)
    print("Alice tries to borrow another book (should succeed - only has 2 books):")
    add_book("978-0-06-245771-4", "The Alchemist", "Paulo Coelho", "Fiction", 1)
    borrow_book("M001", "978-0-06-245771-4")
    
    print("\nAlice tries to borrow one more book (should fail - already has 3 books):")
    add_book("978-0-14-312774-1", "The Book Thief", "Markus Zusak", "Fiction", 1)
    borrow_book("M001", "978-0-14-312774-1")
    
    print("\n9. TESTING NO COPIES AVAILABLE")
    print("-" * 20)
    print("Bob tries to borrow The Silent Patient (should fail - no copies left):")
    borrow_book("M002", "978-1-250-20122-4")
    
    print("\n10. RETURNING BOOKS")
    print("-" * 20)
    print("Alice returns The Seven Husbands of Evelyn Hugo:")
    return_book("M001", "978-0-7432-7356-5")
    
    print("\nBob returns Project Hail Mary:")
    return_book("M002", "978-1-250-17162-6")
    
    print("\n11. DISPLAYING STATE AFTER RETURNS")
    print("-" * 20)
    display_books()
    display_members()
    
    print("\n12. UPDATING BOOK AND MEMBER INFORMATION")
    print("-" * 20)
    print("Updating book information:")
    update_book("978-0-7432-7356-5", title="The Seven Husbands of Evelyn Hugo (Special Edition)", total_copies=5)
    
    print("\nUpdating member information:")
    update_member("M001", name="Alice Johnson-Smith", email="alice.smith@email.com")
    
    print("\n13. TESTING DELETE OPERATIONS")
    print("-" * 20)
    print("Trying to delete a book with borrowed copies (should fail):")
    delete_book("978-0-525-55983-5")
    
    print("\nTrying to delete a member with borrowed books (should fail):")
    delete_member("M001")
    
    print("\nAlice returns all her books:")
    return_book("M001", "978-0-525-55983-5")
    return_book("M001", "978-0-06-245771-4")
    
    print("\nNow trying to delete the member (should succeed):")
    delete_member("M001")
    
    print("\nTrying to delete a book with no borrowed copies (should succeed):")
    delete_book("978-0-14-312774-1")
    
    print("\n14. FINAL STATE")
    print("-" * 20)
    display_books()
    display_members()
    
    print("\n15. ERROR HANDLING DEMONSTRATIONS")
    print("-" * 20)
    print("Trying to add book with invalid genre:")
    add_book("978-0-00-000000-0", "Invalid Genre Book", "Author", "InvalidGenre", 1)
    
    print("\nTrying to add member with invalid email:")
    add_member("M004", "Invalid Email", "invalid-email")
    
    print("\nTrying to borrow non-existent book:")
    borrow_book("M002", "978-9-99-999999-9")
    
    print("\nTrying to return book that wasn't borrowed:")
    return_book("M002", "978-0-7432-7356-5")
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    demo()
