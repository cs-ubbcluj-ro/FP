class BakeryEntity:
    def __init__(self, object_id: int, object_name: str):
        if not isinstance(object_id, int):
            raise TypeError("Id must be int")
        if not isinstance(object_name, str):
            raise TypeError("Name must be str")
        if len(object_name) < 3:
            raise ValueError("Name must be >3 characters")

        self._id = object_id
        self._name = object_name

    def get_id(self):
        return self._id

    def get_name(self):
        return self._name

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_value: str):
        if not isinstance(new_value, str):
            raise TypeError("Name must be str")
        if len(new_value) < 3:
            raise ValueError("Name must be >3 characters")
        self._name = new_value

    def __str__(self):
        return f"id=({self.id}), name=({self.name})"


flour = BakeryEntity(100, "Flour 550")
# print(flour.get_id(), flour.get_name())
print(flour.id, flour.name)
flour.name = "Flour 650"
print(flour.id, flour.name)
try:
    flour.name = "X"
except ValueError as ve:
    pass

print(flour.name)
print(flour)