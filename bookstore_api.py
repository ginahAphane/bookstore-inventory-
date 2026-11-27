import requests


API_URL = "https://6b0981e96a4ecd58b0077b07.mockapi.io/Api/Books"

def get_books():
    """Get all books from the API."""
    response = requests.get(API_URL)
    print("GET:", response.status_code)
    if response.status_code == 200:
        books = response.json()
        for book in books:
            print(book)
        return books
    else:
        print("GET failed:", response.text)
        return []

def add_book(title, author, rating):
    """Add a new book."""
    new_book = {
        "title": title,
        "author": author,
        "rating": rating
    }
    response = requests.post(API_URL, json=new_book)
    print("POST:", response.status_code)
    print(response.json())
    return response.json() if response.status_code == 201 else None

def update_book(book_id, updated_data):
    """Update a book using its real ID."""
    url = f"{API_URL}/{book_id}"
    response = requests.put(url, json=updated_data)
    print(f"PUT {book_id}:", response.status_code)
    print(response.json())
    return response

def delete_book(book_id):
    """Delete a book using its real ID."""
    url = f"{API_URL}/{book_id}"
    response = requests.delete(url)
    print(f"DELETE {book_id}:", response.status_code)
    print(response.text)
    return response

# --- Run the CRUD operations ---

print("--- 1. GET all books ---")
all_books = get_books()

print("\n--- 2. POST a new book ---")
add_book("Atomic Habits", "James Clear", "4.9")

print("\n--- 3. GET again to find the real IDs ---")
all_books = get_books()
print("Real IDs found:", [book["id"] for book in all_books])

if len(all_books) >= 2:
    print("\n--- 4. PUT update the first book ---")
    first_id = all_books[0]["id"]
    update_book(first_id, {
        "title": "The Silent Patient",
        "author": all_books[0].get("author", "Unknown"),
        "rating": all_books[0].get("rating", "4.5")
    })

    print("\n--- 5. DELETE the last book ---")
    last_id = all_books[-1]["id"]
    delete_book(last_id)
else:
    print("Not enough books to test PUT and DELETE")

print("\n--- 6. Final GET to confirm ---")
get_books()