from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel, Field, model_validator 
 
app = FastAPI(title="Product API") 
 
class Product(BaseModel): 
    pId: int = Field(gt=0) 
    pName: str = Field(min_length=1) 
    pCategory: str = Field(min_length=1) 
    pIsInStock: bool 
    pAvailableQty: int = Field(ge=0) 
    pPrice: float = Field(ge=0, allow_inf_nan=False) 
 
    @model_validator(mode="after") 
    def validate_stock(self): 
        if self.pIsInStock != (self.pAvailableQty > 0): 
            raise ValueError("Stock flag must match quantity") 
        return self 
 
products = { 
    101: { 
        "pId": 101, "pName": "Laptop", 
        "pCategory": "Electronics", "pIsInStock": True, 
        "pAvailableQty": 10, "pPrice": 55000.0 
    }, 
    102: { 
        "pId": 102, "pName": "Office Chair", 
        "pCategory": "Furniture", "pIsInStock": False, 
        "pAvailableQty": 0, "pPrice": 6500.0 
    } 
} 
 
def check_product(pId: int): 
    if pId not in products: 
        raise HTTPException(404, "Product not found") 

@app.get("/products", response_model=list[Product]) 
def get_products(category: str):
    return list(filter(lambda product: product.get('pCategory') == category, products.values()))

@app.get("/products/in-stock", response_model=list[Product])
def get_products_in_stock():
    return list(filter(lambda product: product.get('pIsInStock') == True, products.values()))
 
@app.get("/products/{pId}", response_model=Product) 
def get_product(pId: int): 
    check_product(pId) 
    return products[pId] 
 
@app.post("/products", status_code=201, response_model=Product) 
def add_product(product: Product): 
    if product.pId in products: 
        raise HTTPException(409, "Product ID already exists") 
    products[product.pId] = product.model_dump() 
    return products[product.pId] 
 
@app.put("/products/{pId}", response_model=Product) 
def update_product(pId: int, product: Product): 
    check_product(pId) 
    if pId != product.pId: 
        raise HTTPException(400, "Path and body IDs must match") 
    products[pId] = product.model_dump() 
    return products[pId] 
 
@app.delete("/products/{pId}") 
def delete_product(pId: int): 
    check_product(pId) 
    return {"deleted": products.pop(pId)} 

@app.patch("/products/{pId}/price", )
def patch_product_price(pId: int, new_price: float):
    products[pId].update({"pPrice": new_price})
    return {f"patched: price is now {products[pId]["pPrice"]}"}