from typing import Union
from fastapi import FastAPI
from enum import Enum

app = FastAPI()

class TypeOfFoodBallCompetition(str, Enum):
    world_cup = "world_cup"
    champions_league = "champions_league"
    euro = "euro"
    copa_america = "copa_america"


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/hello")
def name_of_me():
    return {"Hello world"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.get("/competition/{competition}")
async def competition_info(competition: TypeOfFoodBallCompetition):
    if competition == TypeOfFoodBallCompetition.world_cup:
        return {"competition": competition, "info": "World Cup is the most popular football competition in the world."}
    elif competition == TypeOfFoodBallCompetition.champions_league:
        return {"competition": competition, "info": "Champions League is the most popular football competition in Europe."}
