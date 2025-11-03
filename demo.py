# demo.py
from main import (
    integrate_new_book,
    enroll_new_member,
    process_book_loan,
    process_book_return,
    display_catalog,
    display_members
)

print("📚 Sierra Leone Library Management System – Demo Mode\n")

# Add books
integrate_new_book("1001", "The Lion and the Jewel", "Wole Soyinka", "Fiction", 5)
integrate_new_book("1002", "Basic Economics", "Thomas Sowell", "Economics", 4)

# Enroll members
enroll_new_member("M001", "Joseph Kamara")
enroll_new_member("M002", "Fatu Sesay")

# Borrow books
process_book_loan("M001", "1001")
process_book_loan("M002", "1002")

# Display data
print("\n--- Catalog ---")
display_catalog()

print("\n--- Members ---")
display_members()

# Return a book
print("\n--- Processing Return ---")
process_book_return("M001", "1001")

# Show final state
print("\n--- Updated Members ---")
display_members()

print("\n🎉 Demo completed successfully.")