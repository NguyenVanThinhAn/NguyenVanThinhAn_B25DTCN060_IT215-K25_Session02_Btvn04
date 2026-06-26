from fastapi import FastAPI

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

app = FastAPI()

@app.get("/books/low-stock")
def get_low_stock():
    # filter_books = list(filter(lambda book: book.get("quantity",None) <= 5,books))
    filter_books = [book for book in books if book.get("quantity",None) <= 5]
    result = {}
    result["message"] = "Successfully"
    result["data"] = filter_books
    if not filter_books:
        result["message"] = "Không có sách nào sắp hết hàng"

    return result


#Cách 1: dùng hàm thuần
#Cách 2: dùng rút gọn hoặc filter lambda
# Các tiêu chí:
# Độ dễ hiểu: cách 1
# Độ ngắn gọn: cách 2
# Dễ xử lý bẫy dữ liệu: cách 1
# Dễ bảo trì: cách 1
# Ko có cách nào tốt hơn, chỉ có phù hợp hơn, ở đây em muốn tốc độ cao, bản chất List comprehension được xây dựng trên lớp C của python
