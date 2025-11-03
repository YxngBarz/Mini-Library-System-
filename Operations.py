book_collection = {}
library_members = []
BOOK_CATEGORIES = ("Fiction", "Science", "History", "Biography", "Technology")


def integrate_new_book(isbn, title, author, category, total_copies):
    """Registers a new book in the library collection."""
    if isbn in book_collection:
        print("Error: A book with this ISBN already exists in the catalog.")
        return False
    category = category.title()
    if category not in BOOK_CATEGORIES:
        print(f"Invalid category. Please choose from: {BOOK_CATEGORIES}")
        return False
    book_collection[isbn] = {
        "book_title": title,
        "writer": author,
        "category": category,
        "total_units": total_copies,
        "units_available": total_copies
    }
    print(f"✅ Successfully added '{title}' to the library.")
    return True


def enroll_new_member(member_id, name, email):
    """Enrolls a new member into the library system."""
    for member in library_members:
        if member["membership_number"] == member_id:
            print("Error: A member with this ID is already registered.")
            return False
    new_member = {
        "membership_number": member_id,
        "full_name": name,
        "contact_email": email,
        "books_on_loan": []
    }
    library_members.append(new_member)
    print(f"✅ Member '{name}' has been successfully enrolled.")
    return True


def locate_books(search_term):
    """Searches for books by title or author."""
    results_found = False
    for isbn, details in book_collection.items():
        if (search_term.lower() in details["book_title"].lower() or
            search_term.lower() in details["writer"].lower()):
            status = f"{details['units_available']}/{details['total_units']} available"
            print(f"ISBN: {isbn} | Title: {details['book_title']} | Author: {details['writer']} | Status: {status}")
            results_found = True
    if not results_found:
        print("No matching books found in the catalog.")
    return results_found


def process_book_loan(member_id, isbn):
    """Processes the borrowing of a book by a member."""
    # Locate member
    member_record = None
    for mem in library_members:
        if mem["membership_number"] == member_id:
            member_record = mem
            break
    if not member_record:
        print("Error: Member ID not found.")
        return False

    # Validate book existence
    if isbn not in book_collection:
        print("Error: Book ISBN not found in catalog.")
        return False

    book_record = book_collection[isbn]
    member_name = member_record["full_name"]
    book_title = book_record["book_title"]

    # Check availability and loan limit
    if book_record["units_available"] < 1:
        print(f"Sorry, '{book_title}' is currently not available for loan.")
        return False
    if len(member_record["books_on_loan"]) >= 3:
        print(f"Loan limit reached for {member_name}. Please return a book to borrow another.")
        return False

    # Execute loan
    book_record["units_available"] -= 1
    member_record["books_on_loan"].append(isbn)
    print(f"✅ Loan processed: {member_name} has borrowed '{book_title}'.")
    return True


def process_book_return(member_id, isbn):
    """Processes the return of a borrowed book."""
    if isbn not in book_collection:
        print("Error: Book ISBN not found in catalog.")
        return False

    for member in library_members:
        if member["membership_number"] == member_id:
            if isbn in member["books_on_loan"]:
                member["books_on_loan"].remove(isbn)
                book_collection[isbn]["units_available"] += 1
                print(f"✅ Return confirmed: {member['full_name']} has returned '{book_collection[isbn]['book_title']}'.")
                return True
            else:
                print("Error: This book was not borrowed by the specified member.")
                return False
    print("Error: Member ID not found.")
    return False


def remove_book_record(isbn):
    """Removes a book from the catalog if no copies are on loan."""
    if isbn not in book_collection:
        print("Error: Book not found in the catalog.")
        return False
    book = book_collection[isbn]
    if book["units_available"] != book["total_units"]:
        print("Deletion failed. Not all copies of this book have been returned.")
        return False
    del book_collection[isbn]
    print("✅ Book successfully removed from the catalog.")
    return True


def unregister_member(member_id):
    """Removes a member from the system if they have no active loans."""
    for i, member in enumerate(library_members):
        if member["membership_number"] == member_id:
            if member["books_on_loan"]:
                print("Cannot unregister member. They have books currently on loan.")
                return False
            del library_members[i]
            print("✅ Member has been successfully unregistered.")
            return True
    print("Error: Member ID not found.")
    return False


def display_full_catalog():
    """Displays the entire book catalog."""
    if not book_collection:
        print("The library catalog is currently empty.")
        return
    print("\n--- LIBRARY CATALOG ---")
    for isbn, details in book_collection.items():
        print(f"ISBN: {isbn.ljust(10)} | Title: {details['book_title'].ljust(30)} | "
              f"Author: {details['writer'].ljust(20)} | "
              f"Available: {details['units_available']}/{details['total_units']}")


def display_all_members():
    """Displays all registered members."""
    if not library_members:
        print("No members are currently registered.")
        return
    print("\n--- REGISTERED MEMBERS ---")
    for member in library_members:
        print(f"ID: {member['membership_number']} | "
              f"Name: {member['full_name'].ljust(20)} | "
              f"Loans: {len(member['books_on_loan'])}")


# -------------------------------
# Main Interface
# -------------------------------
def main_interface():
    """Presents the main user interface menu."""
    while True:
        print("\n" + "=" * 45)
        print("     SIERRA LEONE LIBRARY MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1.  Integrate New Book")
        print("2.  Enroll New Member")
        print("3.  Locate Books")
        print("4.  Process Book Loan")
        print("5.  Process Book Return")
        print("6.  Display Full Catalog")
        print("7.  Display All Members")
        print("8.  Remove Book Record")
        print("9.  Unregister Member")
        print("0.  Exit System")
        print("-" * 45)

        user_choice = input("Please select an option (0-9): ").strip()

        if user_choice == "1":
            isbn = input("Enter ISBN: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author: ")
            print(f"Available categories: {BOOK_CATEGORIES}")
            category = input("Enter Category: ")
            try:
                copies = int(input("Enter Total Copies: "))
                integrate_new_book(isbn, title, author, category, copies)
            except ValueError:
                print("Invalid input. Please enter a number for copies.")

        elif user_choice == "2":
            mem_id = input("Enter Membership ID: ")
            name = input("Enter Full Name: ")
            email = input("Enter Email Address: ")
            enroll_new_member(mem_id, name, email)

        elif user_choice == "3":
            term = input("Enter search term (title or author): ")
            locate_books(term)

        elif user_choice == "4":
            mem_id = input("Enter Member ID: ")
            isbn = input("Enter Book ISBN to borrow: ")
            process_book_loan(mem_id, isbn)

        elif user_choice == "5":
            mem_id = input("Enter Member ID: ")
            isbn = input("Enter Book ISBN to return: ")
            process_book_return(mem_id, isbn)

        elif user_choice == "6":
            display_full_catalog()

        elif user_choice == "7":
            display_all_members()

        elif user_choice == "8":
            isbn = input("Enter ISBN of the book to remove: ")
            remove_book_record(isbn)

        elif user_choice == "9":
            mem_id = input("Enter Member ID to unregister: ")
            unregister_member(mem_id)

        elif user_choice == "0":
            print("Thank you for using the Library Management System. Goodbye!")
            break

        else:
            print("Invalid selection. Please choose a number between 0 and 9.")


# -------------------------------
# Program Entry Point
# -------------------------------
if __name__ == "__main__":
    main_interface()