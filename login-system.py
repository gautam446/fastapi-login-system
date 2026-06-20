from fastapi import FastAPI
from pydantic import BaseModel
from passlib.context import CryptContext
import jwt

app = FastAPI()

SECRET_KEY = "gautam"

pwd = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

database = []


class User(BaseModel):
    username: str
    password: str


@app.post("/register")
def register(user: User):

    hashed_password = pwd.hash(
        user.password
    )

    database.append(
        {
            "username": user.username,
            "password": hashed_password
        }
    )

    return {
        "message": "User Registered"
    }


@app.post("/login")
def login(user: User):

    for data in database:

        if (
            data["username"] == user.username
            and
            pwd.verify(
                user.password,
                data["password"]
            )
        ):

            token = jwt.encode(
                {
                    "username": user.username
                },
                SECRET_KEY,
                algorithm="HS256"
            )

            return {
                "token": token
            }

    return {
        "message": "Invalid Credentials"
    }