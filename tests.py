# tests.py
from main import integrate_new_book, enroll_new_member, process_book_loan, process_book_return, book_collection, library_members

print("🧪 Running Library System Tests...")

# Test adding a new book
assert integrate_new_book("12345", "Python Basics", "John Doe", "Technology", 3) == True
assert "12345" in book_collection
print("✅ Book added successfully.")

# Test enrolling a new member
assert enroll_new_member("M001", "Alice Smith") == True
assert any(m['membership_number'] == "M001" for m in library_members)
print("✅ Member added successfully.")

# Test borrowing a book
assert process_book_loan("M001", "12345") == True
print("✅ Book borrowed successfully.")

# Test returning a book
assert process_book_return("M001", "12345") == True
print("✅ Book returned successfully.")

print("\n🎉 All tests passed successfully!")