from pydantic import BaseModel, Field, field_validator


class User(BaseModel):
    id: int
    username: str = Field(min_length=3, max_length=20, description="Username")
    age: int
    is_verified: bool = False

    @field_validator("username")
    @classmethod
    def lower_username(cls, v: str) -> str:
        if not v.isalnum():
            raise Exception("username should have number and text only")
        return v.lower()

user2_data = {
    "id": "2",
    "username": "RRray23.",
    "age": 23,
    "is_verified": True
}


user3_data = {
    "id": "3",
    "username": "ray",
    "age": 23,
    "is_verified": True
}

user1 = User(
    id = 1,
    username = "bibek",
    age = "23"
)

user2 = User(**user2_data)

user3 = User.model_validate(user3_data)

print(user1)
print("="*12)
print("="*12)
print(user2)
print("="*12)
