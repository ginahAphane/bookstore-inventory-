import requests

API_URL = "https://6b0ac3dcad1cde8121142f15.mockapi.io/books"

# ------------------------------------------------------------------
# Part B - 1a: GET all books
# ------------------------------------------------------------------
def get_books():
    """Fetch every book from the API and print JSON + status code."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        print("Status code:", response.status_code)
        books = response.json()
        for book in books:
            print(book)
        return books
    except requests.exceptions.HTTPError as err:
        print("HTTP error while fetching books:", err)
        return []


# ------------------------------------------------------------------
# Part B - 1b: POST a new book
# ------------------------------------------------------------------
def add_book(book):
    """Create a new book. Expects a dict with title, author, rating."""
    try:
        response = requests.post(API_URL, json=book)
        response.raise_for_status()
        print("Status code:", response.status_code)   # should be 201
        print("Created:", response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error while adding book:", err)
        return None


# ------------------------------------------------------------------
# Part B - 1c: PUT to replace one existing book
# ------------------------------------------------------------------
def update_book(book_id, book):
    """Replace the book with the given id using PUT."""
    url = f"{API_URL}/{book_id}"
    try:
        response = requests.put(url, json=book)
        response.raise_for_status()
        print("Status code:", response.status_code)
        print("Updated:", response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error while updating book {book_id}:", err)
        return None


# ------------------------------------------------------------------
# Part B - 1d: DELETE one book, then GET it to prove it's gone
# ------------------------------------------------------------------
def delete_book(book_id):
    """Delete a book by id, then confirm a GET on that id now fails."""
    url = f"{API_URL}/{book_id}"
    try:
        response = requests.delete(url)
        response.raise_for_status()
        print("DELETE status code:", response.status_code)
        print("Deleted response:", response.text)

        # Confirm the resource no longer exists
        check = requests.get(url)
        check.raise_for_status()
        print("Unexpected: GET after delete still succeeded:", check.text)
        return False
    except requests.exceptions.HTTPError as err:
        print("Confirmed: GET after delete returned an HTTP error:", err)
        return True


# ------------------------------------------------------------------
# Driver / demo run
# ------------------------------------------------------------------
if __name__ == "__main__":
    print("--- 1. GET all books ---")
    books = get_books()
    print("Total books:", len(books))

    print("\n--- 2. POST a 6th book ---")
    new_book = {
        "title": "Sapiens",
        "author": "Yuval Noah Harari",
        "rating": "9.2"
    }
    add_book(new_book)

    print("\n--- 3. PUT to replace the first existing book ---")
    if books:
        target_id = books[0]["id"]
        replacement = {
            "title": "The Silent Patient",
            "author": "Alex Michaelides",
            "rating": "8.8"
        }
        update_book(target_id, replacement)

    print("\n--- 4. DELETE the last book, then verify it's gone ---")
    if books:
        delete_id = books[-1]["id"]
        delete_book(delete_id)

    print("\n--- 5. Final GET to show the current inventory ---")
    get_books()
