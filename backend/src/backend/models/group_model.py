from typing import Optional
from core.entity_model import EntityModel


class GroupModel(EntityModel):

    def __init__(self, name: Optional[str] = None):
        super().__init__(name)

    @classmethod
    def create(cls, name: str):
        return cls(name=name)