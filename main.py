from fastapi import FastAPI, HTTPException
from products import products
# from users import users
from pydantic import BaseModel
from db import product_catlogue


app = FastAPI()

class User(BaseModel):
    username: str
    email: str
    password: str

cart_items = []

users = []

class Loginrequest(BaseModel):
    username: str
    password: str


class item(BaseModel):
    product_id: int
    quantity: int

class Cart(BaseModel):
    user_id: int
    item: item
    cart_id: int



@app.get("/")
def get_home():
    return{"Message":"Welcome to our E-commerce API"}

# list of sample products
@app.get("/products")
def get_products():
    products = product_catlogue.find().to_list()
    return {"products": products}

@app.get("/products/{product_id}")
def get_product_by_id(product_id:int):
    for product in products:
        if products["id"] == product_id:
            return {"product": product}


@app.post("/register")
def register_users(user:User):
    for user_to_register in users:
        if user_to_register["username"] == user.username or user_to_register["email"] ==user.email:
            raise HTTPException(status_code=400, detail="User already exist")
    new_user = {
        "username": user.username,
        "email": user.email,
        "password": user.password
    }
    users.append(new_user)
    
    return{"message": " Hoala! Registration successful"}



@app.post("/login")
def login(request:Loginrequest):
    for user in users:
        if user["username"] == request.username and user["password"] == request.password:
            return{"message": "hoala! login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")


# @app.post("/cart")
# def add_product(user_id:int, item:Cart):
#     for cart_item in carts[user_id]:
#         if cart_item["product_id"] == item.product_id:
#             cart_item["quantity"] += item.quantity
#             return{"message": "Product quantity updated"}
        
#     carts[user_id].append({"products_id": item.product_id, "quantity": item.quantity})
#     return {"message": "Product added to cart"}

@app.post("/cart")
def add_to_cart(cart: Cart):
    get_product_by_id(cart.item.product_id)
    cart_items.append(cart.model_dump())



@app.get("/cart/{user_id}")
def get_cart(user_id:int):
    if user_id not in cart_items:
        raise HTTPException(status_code=404, detail="User not found")
    return{"user_id": user_id, "cart": cart_items[user_id]}