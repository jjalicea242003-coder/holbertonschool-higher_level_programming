#!/usr/bin/env python3

"""Module for basic serialization"""

import json


def serialize_and_save_to_file(data, filename):
    """Serialize a python dictionary to a JSON file"""
    with open(filename, "w", encoding="utf-8") as archivo:
        json.dump(data, archivo)


def load_and_deserialize(filename):
    """Deserialize a JSON file"""
    with open(filename, "r", encoding="utf-8") as archivo:
        resultado = json.load(archivo)
        return resultado
