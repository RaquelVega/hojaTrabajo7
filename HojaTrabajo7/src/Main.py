"""
Programa principal: Diccionario Inglés-Español usando un BST.
Hoja de Trabajo #7 - Binary Search Trees

Este programa:
1. Lee el archivo diccionario.txt y construye un BST con las asociaciones.
2. Muestra el recorrido In-order del árbol (palabras ordenadas por inglés).
3. Lee el archivo texto.txt y traduce cada palabra al español.
   Si la palabra no está en el diccionario, la encierra entre asteriscos.

Referencia: Implementación propia basada en los conceptos de BST
del libro "Data Structures and Algorithms in Python" de Goodrich, Tamassia & Goldwasser.
"""

import re
from model.Association import Association
from model.TreeNode import BinaryTree


def parse_dictionary(filename):
    """
    Lee el archivo de diccionario y retorna una lista de asociaciones (key, value).
    El formato esperado de cada línea es: (palabra_ingles, palabra_español)
    Se ignoran líneas que no coincidan con el patrón.
    
    Args:
        filename: Ruta al archivo de diccionario.
        
    Returns:
        Lista de tuplas (inglés, español).
    """
    associations = []
    # Patrón para extraer las asociaciones: (key, value)
    pattern = re.compile(r'\(([^,]+),\s*([^)]+)\)')

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            # Eliminar el número de línea al inicio (ej: "001|")
            if '|' in line:
                line = line.split('|', 1)[1]
            line = line.strip()
            match = pattern.search(line)
            if match:
                key = match.group(1).strip().lower()
                value = match.group(2).strip()
                associations.append((key, value))

    return associations


def build_bst(associations):
    """
    Construye un BST a partir de una lista de asociaciones.
    
    Args:
        associations: Lista de tuplas (inglés, español).
        
    Returns:
        Un objeto BinaryTree con todas las asociaciones insertadas.
    """
    bst = BinaryTree()
    for key, value in associations:
        assoc = Association(key, value)
        bst.insert(assoc)
    return bst


def translate_text(filename, bst):
    """
    Lee un archivo de texto en inglés y traduce cada palabra usando el BST.
    Si la palabra no se encuentra en el diccionario, se encierra entre asteriscos.
    La búsqueda es case-insensitive.
    
    Args:
        filename: Ruta al archivo de texto.
        bst: El árbol binario de búsqueda con el diccionario.
        
    Returns:
        El texto traducido como cadena.
    """
    translated_lines = []

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            # Eliminar el número de línea al inicio (ej: "001|")
            if '|' in line:
                line = line.split('|', 1)[1]
            line = line.rstrip('\n')

            # Si la línea está vacía, agregar línea vacía
            if not line.strip():
                translated_lines.append("")
                continue

            # Separar la línea en tokens preservando puntuación
            # Usamos regex para separar palabras de puntuación
            tokens = re.findall(r"[a-zA-Z']+|[^a-zA-Z'\s]+|\s+", line)

            translated_tokens = []
            for token in tokens:
                # Si es espacio o puntuación, mantener tal cual
                if not token.strip() or not re.match(r"[a-zA-Z']", token):
                    translated_tokens.append(token)
                else:
                    # Buscar la palabra en minúsculas en el BST
                    word_lower = token.lower()
                    search_assoc = Association(word_lower, "")
                    result = bst.search(search_assoc)

                    if result is not None:
                        translated_tokens.append(result.value)
                    else:
                        # Palabra no encontrada: encerrar entre asteriscos
                        translated_tokens.append(f"*{token}*")

            translated_lines.append("".join(translated_tokens))

    return "\n".join(translated_lines)


def main():
    """Función principal del programa."""
    dict_file = "diccionario.txt"
    text_file = "texto.txt"

    # 1. Leer y parsear el diccionario
    print("=" * 60)
    print("DICCIONARIO INGLÉS-ESPAÑOL USANDO BST")
    print("=" * 60)
    print()

    associations = parse_dictionary(dict_file)
    print(f"Se leyeron {len(associations)} asociaciones del diccionario.")
    print()

    # 2. Construir el BST
    bst = build_bst(associations)

    # 3. Mostrar recorrido In-order (palabras ordenadas por inglés)
    print("-" * 60)
    print("RECORRIDO IN-ORDER DEL ÁRBOL (ordenado por palabra en inglés):")
    print("-" * 60)
    in_order_list = bst.in_order()
    for assoc in in_order_list:
        print(assoc)
    print()
    print(f"Total de palabras en el diccionario: {len(in_order_list)}")
    print()

    # 4. Traducir el texto
    print("-" * 60)
    print("TRADUCCIÓN DEL TEXTO:")
    print("-" * 60)
    translated = translate_text(text_file, bst)
    print(translated)
    print()


if __name__ == "__main__":
    main()