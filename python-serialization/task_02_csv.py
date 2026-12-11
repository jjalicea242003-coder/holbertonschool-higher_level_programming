#!/usr/bin/env python3
 
"""A module that read a csv file and convert it to a json file."""

import csv
import json


def convert_csv_to_json(csvfile):
    """A function that reads csv file and writes it into a json file."""
    try:
        with open(csvfile, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            dict_list = list(reader)

        with open("data.json", "w", encoding="utf-8") as writer:
            json.dump(dict_list, writer, indent=4)

        return True

    except (OSError, UnicodeDecodeError, csv.Error):
        return False
