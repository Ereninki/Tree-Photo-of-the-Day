import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import requests
from random import choice
import json

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_methods=["*"],
    allow_origins=["*"],
    allow_headers=["*"]
)

pixabay_api = os.getenv("pixabay_api")

@app.get("/get-image")
async def get_image():
    rp = requests.get(f"https://pixabay.com/api/?key={pixabay_api}&q=forest+trees&image_type=photo")
    rp_json = rp.json()
    all_ids = []
    for a in rp_json["hits"]:
        all_ids.append(a["id"])
    id = choice(all_ids)
    for a in rp_json["hits"]:
        if a["id"] == id:
            tree_information = a
            break
    return a

if __name__ == "__main__":
    uvicorn.run(app)