from fastapi import FastAPI 
from pydantic import BaseModel 
from motor.motor_asyncio import AsyncIOMotorClient 
from bson import ObjectId
import os 
from dotenv import load_dotenv 
import json 
import certifi

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")
print("MONGO URL : " , MONGO_URI)

client = AsyncIOMotorClient(MONGO_URI)
db = client['euron']
euron_data = db['euron_coll']

app = FastAPI()


class EuronTeam(BaseModel) : 
    name : str
    age : int 
    city : str
    course : str 


@app.post('/euron/insert')
async def data_insert(data:EuronTeam) : 
    print("data is : " , data , type(data))
    print(data.dict())
    result = await euron_data.insert_one(data.dict()) 
    return "Data is inserted with the id {}".format(result.inserted_id)

@app.get('/euron/get_data')
async def get_euron_data() : 
    print('This is running')
    items = [] 
    cursor = euron_data.find({})
    async for document in cursor : 
        items.append(document['name'])
    return items
