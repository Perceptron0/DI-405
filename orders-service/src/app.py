from fastapi import FastAPI
from logic.products import get_product_by_id, get_products, create_product
from logic.busket import buskets, insert_to_busket
from common.schemas import Product

web_app = FastAPI()


@web_app.get("/products")
def products():
    products = get_products()
    return products

@web_app.get("/products/{id}")
def product(id: int):
    product = get_product_by_id(product_id=id)
    return product


@web_app.post("/products")
def product(data: Product):
    result = create_product(data=data)
    return result

@web_app.get("/busket/{user_id}")
def busket(user_id: int):
    return buskets.get(user_id, []) 

@web_app.post("/busket/{user_id}")
def add_to_busket(
    user_id: int,
    product_id: int,
    quantity: int
): 
    busket = insert_to_busket(user_id, product_id, quantity)
    return busket