import requests
API_URL = "https://6b0981e96a4ecd58b0077b07.mockapi.io/Api/Books"

def get_books():
    """GET all books - READ"""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        print("GET All Books - Status:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("GET failed with HTTPError:", err)

def add_book(book):
    """POST a new book - CREATE"""
    try:
        response = requests.post(API_URL, json=book)
        response.raise_for_status()
        print("\nPOST New Book - Status:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("POST failed with HTTPError:", err)

def update_book(book_id, updated_book):
    """PUT - Replace a book completely by id"""
    try:
        url = f"{API_URL}/{book_id}"
        response = requests.put(url, json=updated_book)
        response.raise_for_status()
        print(f"\nPUT Update Book {book_id} - Status:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("PUT failed with HTTPError:", err)

def delete_book(book_id):
    """DELETE a book by id, then GET it again to confirm it's gone"""
    try:
        url = f"{API_URL}/{book_id}"
        response = requests.delete(url)
        response.raise_for_status()
        print(f"\nDELETE Book {book_id} - Status:", response.status_code)
        print(response.json())
    except requests.exceptions.HTTPError as err:
        print("DELETE failed with HTTPError:", err)
        return

    # Confirm deletion - this GET should now fail
    print(f"\nConfirming Book {book_id} is deleted...")
    try:
        check = requests.get(url)
        check.raise_for_status()
        print("Unexpected - book still exists:", check.json())
    except requests.exceptions.HTTPError as err:
        print("Confirmed deleted. GET returned HTTPError as expected:", err)

if __name__ == "__main__":
    # 1. GET all books
    get_books()

    # 2. POST 6th book
    new_book = {
        "title": "I Know Why the Caged Bird Sings",
        "author": "Maya Angelou",
        "rating": "10"
    }
    add_book(new_book)

    # 3. PUT - replace book id 3 completely
    replacement_book = {
        "title": "The Silent Patient",
        "author": "Alex Michaelides",
        "rating": "8"
    }
    update_book("3", replacement_book)

    # 4. DELETE - delete book id 5, then confirm
    delete_book("5")

    # Final check - show what is left
    print("\n--- Final List After All Operations ---")
    get_books()