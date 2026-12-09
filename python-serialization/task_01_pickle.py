#!/usr/bin/env python3

"""A module that serialize and deserialize an object with the method pickle."""

import pickle


class CustomObject():
    """Represent a custom Python object."""

    def __init__(self, name, age, is_student):
        self.name = name
        self.age = age
        self.is_student = is_student

    def display(self):
        print(f"Name: {self.name}",
              f"Age: {self.age}",
              f"Is Student: {self.is_student}",
              sep="\n"
              )

    def serialize(self, filename):
        """Serialize the current instance to a file."""
        try:
            with open(filename, "wb") as archivo:
                pickle.dump(self, archivo)
        except (OSError, pickle.PicklingError):
            return None

    @classmethod
    def deserialize(cls, filename):
        """Deserialize an instance from a file."""
        try:
            with open(filename, "rb") as archivo:
                resultado = pickle.load(archivo)
                return resultado
        except (OSError, pickle.UnpicklingError, EOFError):
            return None
