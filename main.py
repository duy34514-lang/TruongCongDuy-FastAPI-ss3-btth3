from fastapi import FastAPI
app = FastAPI()

books = [
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]


@app.get("/books/statistics")
def book_staristics():
    totall_book = len(books)
    available_books = 0
    borrowed_books = 0
    for book in books:
        if book["is_available"]:
            available_books += 1
    borrowed_books = totall_book - available_books

    return {

        "total_books": totall_book,

        "available_books": available_books,

        "borrowed_books": borrowed_books

    }


@app.get("/books/categories")
def book_categories():
    hihi = []
    for item in books:
        if item["category"] in hihi:
            continue
        hihi.append(item["category"])

    return {
        "categories": hihi
    }


@app.get("/books/latest")
def book_latest():

    if not books:
        return {

            "message": "No books available"

        }
    top = 0
    i = 0
    for index, item in enumerate(books):
        if item['year'] > top:
            top = item['year']
            i = index
    return books[i]
