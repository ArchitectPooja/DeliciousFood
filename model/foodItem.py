from pydantic import BaseModel

class FoodItem(BaseModel):
    id:int
    ItemName:str
    ItemPrice:float
    ItemDescription:str