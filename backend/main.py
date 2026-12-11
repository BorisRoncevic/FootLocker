from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Footlocker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to Footlocker API"}


@app.get("/products")
def get_products():
    return [
        {
            "id": 1,
            "name": "Nike Air Max",
            "price": 150
        },
        {
            "id": 2,
            "name": "Adidas Samba",
            "price": 120
        },
        {
            "id": 3,
            "name": "New Balance 550",
            "price": 140
        }
    ]