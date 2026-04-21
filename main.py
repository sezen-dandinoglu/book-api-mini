from fastapi import FastAPI, HTTPException, status
from schemas import BookCreate, BookResponse, BookUpdate
import os
import json

app = FastAPI()

def get_file_path() -> str:
    cur_path = os.path.dirname(__file__)
    return os.path.join(cur_path, "books.json")

def json_read() -> list:    
    file_path = get_file_path()
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: Books JSON file not found!")
        return []
    
    except json.JSONDecodeError:
        raise
    
    except Exception as e:
        raise RuntimeError(f"Error while reading JSON file: {e}") from e


def json_write(data_list: list) -> bool:
    file_path = get_file_path()
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data_list, file, indent=4)
        return True
    
    except IOError as e:
        print(f"An error occurred while writing to the file: {e}")
        return False
    
    except Exception as e:
        print(f"Error Message: {str(e)}")
        return False


@app.get("/books", response_model= list[BookResponse])
def get_books():
    book_list = json_read()
    if not book_list:
        return []
    return book_list


@app.get("/books/{book_id}", response_model= BookResponse)
def get_book(book_id: int):
    book_list = json_read()
    if not book_list:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found!")
    else:
        for items in book_list:
            if items["id"] == book_id:
                return items
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                        detail="Book not found!")


@app.post("/books", response_model= BookResponse)
def post_book(book: BookCreate):
    new_book = {}
    book_list = json_read()
    new_id = max([b["id"] for b in book_list], default=0) + 1

    new_book= {
        "id": new_id,
        "title": book.title,
        "author": book.author,
        "type": book.type,
        "year": book.year
    }
    
    book_list.append(new_book)
    is_write = json_write(book_list)
    if not is_write:
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Book not saved!")
    else:
        return new_book


@app.put("/books/{book_id}", response_model= BookResponse)
def update_book(updated_book: BookUpdate, book_id: int):
    book_list = json_read()

    for index, book in enumerate(book_list):
        if book["id"] == book_id:
            book_list[index] = {"id": book_id,
                                "author": updated_book.author,
                                "title": updated_book.title,
                                "type": updated_book.type,
                                "year": updated_book.year
                            }
            is_write = json_write(book_list)
            if not is_write:
                raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                                        detail="Book not updated!")
            else:
                return book_list[index]
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="Book not found!")

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    book_list = json_read()

    new_book_list = [book for book in book_list if book["id"] != book_id]

    if len(new_book_list) == len(book_list):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="Book not found!")

    is_write = json_write(new_book_list)
    if not is_write:
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Book not deleted!")
    else:
        return {"message":"Book removed successfully!"}
    
    

