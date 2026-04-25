from fastapi import FastAPI
from model.foodItem import FoodItem
from crud import  get_all_food_items, get_food_items_by_id, add_food, update_food, delete_food_item

app = FastAPI()

@app.get("/")
def firstMethod():
    return {"Hello, Pooja Sharma."}

@app.get("/secondMethod")
def secondMethod(name: int):
    return {f"Hello, {name}"}


@app.get("/getAllFoodItems")
def getAllFoodItems():
    return get_all_food_items()

@app.get("/getFoodItemById/{id}")
def getFoodItemById(id:int):
    return get_food_items_by_id(id)
    
@app.post("/addFoodItem")
def addFoodItem(fItem: FoodItem):
    return add_food(fItem)

@app.put("/updateFoodItem/{id}")
def updateFood(id: int, foodItem: FoodItem):
    return update_food(id, foodItem)

@app.delete("/deleteFoodItem/{id}")
def updateFood(id: int):
    return delete_food_item(id)


