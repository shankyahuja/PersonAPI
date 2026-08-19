from pydantic import BaseModel, ConfigDict

#create Pydantic model (schema) for pydantic to orm (database) model mapping
class Person(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str = None
    last_name: str = None
    email: str = None
    gender: str
    ip_address: str = None
    country_code: str
