from livecoding.bakery.domain.bakery_entity import BakeryEntity
from livecoding.bakery.domain.ingredient import Ingredient, UnitOfMeasurement
from livecoding.bakery.repository.memory_repository import MemoryRepository

import pickle


class BinaryFileRepository(MemoryRepository):
    def __init__(self, file_name: str):
        super().__init__()
        self._file_name = file_name
        self._load_file()

    def store(self, entity: BakeryEntity):
        super().store(entity)
        self._save_file()

    def remove(self, entity: BakeryEntity) -> BakeryEntity:
        super().remove(entity)
        self._save_file()

    def _load_file(self):
        try:
            # with open guarantees that the file is closed regardless of errors
            with  open(self._file_name, "rb") as fin:
                self._data = pickle.load(fin)
        except FileNotFoundError:
            print("We start a new repository.")

    def _save_file(self):
        fout = open(self._file_name, "wb")
        pickle.dump(self._data, fout)
        fout.close()


ingr_1 = Ingredient(100, "Flour 550", UnitOfMeasurement.GRAM)
ingr_2 = Ingredient(101, "Flour 650", UnitOfMeasurement.GRAM)
ingr_3 = Ingredient(102, "Skim Milk", UnitOfMeasurement.MILLILITRE)
ingr_4 = Ingredient(103, "Milk", UnitOfMeasurement.MILLILITRE)
ingr_5 = Ingredient(104, "Sugar", UnitOfMeasurement.SPOONFUL)

# repo = MemoryRepository()
repo = BinaryFileRepository("ingredients.bin")
# for e in [ingr_1, ingr_2, ingr_3, ingr_4, ingr_5]:
#     repo.store(e)
# print(len(repo))
# print(repo.find(104))

for e in repo:
    print(e)
