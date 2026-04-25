from fastapi import FastAPI
from pydantic import BaseModel
from model.foodItem import FoodItem


foodItemData = [
        { 
            "id": 1,
            "ItemName": "Vada",
            "ItemPrice": 10,
            "ItemDescription": "It is very famous Mumbai dish."
        },
        { 
            "id": 2,
            "ItemName": "Suji Halwa",
            "ItemPrice": 50,
            "ItemDescription": "It is very famous Delhi dish."
        },
        { 
            "id": 3,
            "ItemName": "Dosa",
            "ItemPrice": 100,
            "ItemDescription": "It is very famous South India dish."
        },
        { 
            "id": 4,
            "ItemName": "Sarso da saag",
            "ItemPrice": 80,
            "ItemDescription": "It is very famous Punjab dish."
        },
        { 
            "id": 5,
            "ItemName": "Dhokla",
            "ItemPrice": 150,
            "ItemDescription": "It is very famous Gujarat dish."
        },
    ]
 

def get_all_food_items():
    return foodItemData

def get_food_items_by_id(id: int):
    for data in foodItemData:
        if(data["id"] == id):
            return data

def add_food(fItem: FoodItem):
    foodItemData.append( {
        "id": fItem.id,
        "ItemName": fItem.ItemName,
        "ItemPrice": fItem.ItemPrice,
        "ItemDescription": fItem.ItemDescription
    })
    return foodItemData

def update_food(id: int, foodItem: FoodItem):
    for data in foodItemData:
        if(data["id"] == id):
            data["ItemName"] = foodItem.ItemName
            data["ItemPrice"] = foodItem.ItemPrice
            data["ItemDescription"] = foodItem.ItemDescription
            return foodItemData
    
    
def delete_food_item(id: int):
    for data in foodItemData:
        if(data["id"] == id):
            foodItemData.remove(data)
    return foodItemData