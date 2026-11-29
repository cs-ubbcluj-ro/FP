from typing import Optional

from livecoding.bakery.domain.bakery_entity import BakeryEntity
from livecoding.bakery.domain.ingredient import Ingredient, UnitOfMeasurement


class RepositoryError(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class ObjectNotInRepositoryError(RepositoryError):
    def __init__(self, message: str):
        super().__init__(message)


class MemoryRepositoryIterator:
    def __init__(self, values):
        self._data = list(values)  # list() turns the collection into a list
        self._pos = -1

    def __next__(self):
        self._pos += 1
        if self._pos >= len(self._data):
            raise StopIteration()
        return self._data[self._pos]


class MemoryRepository:
    def __init__(self):
        # This is where we keep our entities
        self._data = {}

    def store(self, entity: BakeryEntity):
        """
        Store bakery entities. id's have to be unique
        """
        if not isinstance(entity, BakeryEntity):
            raise RepositoryError(f"Repository can only store BakeryEntity objects")

        if entity.id in self._data:
            raise RepositoryError(f"Object with id={entity.id} already in repository")

        self._data[entity.id] = entity

    # BakeryEntity | None -> Python 3 > 3.9
    def find(self, entity_id: int) -> Optional[BakeryEntity]:
        if entity_id not in self._data:
            return None
        return self._data[entity_id]

    def remove(self, entity: BakeryEntity) -> BakeryEntity:
        if self.find(entity.id) is None:
            raise ObjectNotInRepositoryError(f"Object with id={entity.id} not found")
        self._data.pop(entity.id)

    def __len__(self):
        return len(self._data)

    def __iter__(self):
        return MemoryRepositoryIterator(self._data.values())


ingr_1 = Ingredient(100, "Flour 550", UnitOfMeasurement.GRAM)
ingr_2 = Ingredient(101, "Flour 650", UnitOfMeasurement.GRAM)
ingr_3 = Ingredient(102, "Skim Milk", UnitOfMeasurement.MILLILITRE)
ingr_4 = Ingredient(103, "Milk", UnitOfMeasurement.MILLILITRE)
ingr_5 = Ingredient(104, "Sugar", UnitOfMeasurement.SPOONFUL)

repo = MemoryRepository()
for e in [ingr_1, ingr_2, ingr_3, ingr_4, ingr_5]:
    repo.store(e)
print(len(repo))
print(repo.find(104))
