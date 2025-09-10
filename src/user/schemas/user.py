from src.core.schema import SchemaBase


class BaseUser(SchemaBase):
    id: int
    name: str
    logo: str
