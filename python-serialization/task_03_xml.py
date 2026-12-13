#!/usr/bin/env python3
"""A module for XML serialization and deserialization."""


import xml.etree.ElementTree as ET


def serialize_to_xml(dictionary, filename):
    """Serialize a Python dictionary to an XML file."""
    root = ET.Element("data")
    for clave, valor in dictionary.items():
        hijo = ET.SubElement(root, clave)
        hijo.text = str(valor)

    arbol = ET.ElementTree(root)
    ET.indent(arbol, space="    ")
    arbol.write(filename, encoding="utf-8", xml_declaration=True)


def deserialize_from_xml(filename):
    """Deserialize an XML file into a Python dictionary."""
    arbol = ET.parse(filename)
    raiz = arbol.getroot()

    datos = {}
    for hijos in raiz:
        datos[hijos.tag] = hijos.text
    return datos
