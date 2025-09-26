from pydantic import BaseModel

class AuthModel(BaseModel):
    uri: str
    database: str
    username: str
    password: str