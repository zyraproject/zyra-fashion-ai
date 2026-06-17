from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# TEMP DATABASE
users = {}
closet = []
user_details = {}

class User(BaseModel):
    email: str
    password: str

class Message(BaseModel):
    message: str

class Details(BaseModel):
    body: str
    color: str
    occasion: str

# HOME
@app.get("/")
def home():
    return {"message": "Backend Running 🚀"}

# SIGNUP
@app.post("/signup")
def signup(user: User):
    if user.email in users:
        return {"success": False}
    users[user.email] = user.password
    return {"success": True}

# LOGIN
@app.post("/login")
def login(user: User):
    if users.get(user.email) == user.password:
        return {"success": True}
    return {"success": False}

# SAVE USER DETAILS
@app.post("/details")
def save_details(data: Details):
    user_details["data"] = data
    return {"success": True}

# AI CHAT
@app.post("/chat")
def chat(data: Message):
    msg = data.message.lower()

    if "party" in msg:
        return {"reply": "Try black shirt + jeans + sneakers 🔥"}
    elif "office" in msg:
        return {"reply": "Formal shirt + trousers 👔"}
    elif "color" in msg:
        return {"reply": "Blue & black suits you best 🎨"}
    else:
        return {"reply": "Zyra AI: " + data.message}

# RECOMMENDATION (MAIN AI)
@app.post("/recommend")
def recommend(data: Details):

    if data.body == "Slim" and data.occasion == "party":
        outfit = "Slim-fit black shirt + ripped jeans 🔥"
    elif data.body == "Average" and data.occasion == "office":
        outfit = "Formal shirt + trousers 👔"
    elif data.color == "Blue":
        outfit = "Blue shirt + black jeans 😎"
    else:
        outfit = "Casual T-shirt + jeans 👕"

    return {"outfit": outfit}

# CLOSET SAVE
@app.post("/closet")
def save_closet(item: dict):
    closet.append(item)
    return {"success": True, "closet": closet}