#imports and global variables
from fastapi import FastAPI , status , HTTPException
from pydantic import BaseModel , Field
from uuid import UUID

app = FastAPI()
products = [
    {"id" :"09be7361-2895-4033-96bf-2c5d6938451d",
     "name" : "laptop",
     "price" : 4500
     
     }

]



# our structure
class Product(BaseModel):
    id : UUID
    name : str
    price : float = Field(gt=0)





#capabilities
@app.get("/products")
async def get_products(max_price : float | None = None):
    if max_price is None :
        return products
    filtered_products = [
        product for product in products
        if product["price"] <= max_price
    ]
    return filtered_products







@app.post("/products" , status_code=status.HTTP_201_CREATED )
async def create_product(product = Product):
    new_product = {
        "id" : "UUID"
        **product.model_dump()

    }
    products.append(new_product)



@app.get("/products/{id}")
async def get_products(id : UUID):
    for product in products :
        if product["id"] == id :
            return product
    raise HTTPException(status_code = 404 , detail = "Product not found" )



@app.put("/products/{id}")
async def update_product(id : UUID , update_product : Product) :
    for index , product in enumerate(products):
        if product["id"] == id :
            products[index] = {
                "id" : id , 
                **update_product.model_dump()
            }
            return products[index]

    raise HTTPException(status_code=404 , detail = "Product not found ")





@app.delete("/products/{id}")
async def delete_product(id : UUID):
    for product in products :
        if product["id"] == id :
            products.remove(product)
        return {"message" : "Product deleted successfully" ,
                "deleted_product" : product
                
                }

    raise HTTPException(status_code=404 , detail = "Product not found")





















