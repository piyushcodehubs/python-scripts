from pydantic import BaseModel
from fastapi import FastAPI,status,HTTPException

app = FastAPI()

class Product_update(BaseModel):
  name : str | None = None
  price : int | None = None
  unit : int | None = None
  
products = {
    1: {"name": "Elachi", "price": 100, "unit": 23},
    2: {"name": "Cashew", "price": 900, "unit": 12},
    3: {"name": "Lemon", "price": 40, "unit": 22},
    4: {"name": "Almond", "price": 750, "unit": 15},
    5: {"name": "Sugar", "price": 45, "unit": 50},
    6: {"name": "Rice", "price": 60, "unit": 30},
    7: {"name": "Wheat", "price": 35, "unit": 40},
    8: {"name": "Milk", "price": 55, "unit": 25},
    9: {"name": "Butter", "price": 120, "unit": 18},
    10: {"name": "Coffee", "price": 250, "unit": 10}
}

@app.get("/")
def home():
  return {"name":"raj"}

@app.get("/products")
def get_products():
  return products


@app.get("/products/{product_id}")
def get_products(prodcut_id:int):
  return products[prodcut_id]


@app.delete("/products/{product_id}")
def delete_products(product_id:int):
  if product_id not in products:
    raise HTTPException(
      status_code=404,
      detail="product not Found!"
    )
  removed = products.pop(product_id)
  return {
      "message":"product delete successfuly",
    "delete_product":removed
  }


# @app.patch("/products/{product_id}")
# def update_product(data:dict,product_id:int):
#   if product_id not in products:
#     raise HTTPException(
#       status_code=404,
#       detail="Product not found"
#     )

#   products[product_id].update(data)

#   return {
#         "message": "Product updated successfully",
#         "updated_product": products[product_id]
#     }




# ------------USING PYDENTIC --------------------------

@app.patch("/products/{product_id}")
def update_products(product_id:int,data:Product_update):

  if product_id not in products:
    raise HTTPException(
      status_code=404,
      detail="Id not found!"
    )
  update_data = data.model_dump(exclude_unset=True)
  products[product_id].update(update_data)

  return {
    "message":"product update successfully",
    "update_product":products[product_id]
  }


class Create_product(BaseModel):
  name : str
  price : int
  unit : int


@app.post("/products")
def post_procucts(data:Create_product):
  new_id = max(products.keys(),default=0)+1

  products[new_id]=data.model_dump()

  return{
    "message":"New product add successfully",
    "new_id":new_id,
    "new_product":products[new_id]
  }