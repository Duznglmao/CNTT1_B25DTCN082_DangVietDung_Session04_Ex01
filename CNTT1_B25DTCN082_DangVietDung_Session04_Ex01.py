"""
Sửa endpoint từ /products/product_id thành /products/{product_id} để FastAPI nhận product_id từ URL.
Đường dẫn /products/product_id chỉ là chuỗi cố định nên khi gọi /products/1 sẽ báo lỗi 404.
Path Parameter phải được đặt trong dấu {} và tên trong route phải trùng với tên tham số của hàm.
Sử dụng next() để tìm sản phẩm theo id, nếu không tìm thấy thì trả về thông báo.
"""

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000},
]


@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    product = next(
        (product for product in products if product["id"] == product_id), None
    )

    if product is None:
        return {"message": "Không tìm thấy sản phẩm"}

    return product
