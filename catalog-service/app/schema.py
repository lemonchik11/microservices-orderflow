from pydantic import ConfigDict, BaseModel


class ProductReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    description: str
    price: int
    image: str
    category: str


class ProductCreateSchema(BaseModel):
    name: str
    description: str
    price: int
    image: str
    category: str