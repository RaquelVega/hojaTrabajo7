"""
Clase Association <K, V> que representa las asociaciones del diccionario.
Referencia: Estructura basada en el concepto de Map Entry / Key-Value Pair
descrito en "Data Structures and Algorithms in Java" de Goodrich & Tamassia.
"""


class Association:
    """
    Representa una asociación clave-valor (key, value).
    La comparación se realiza únicamente por la clave (key).
    """

    def __init__(self, key, value):
        """
        Inicializa una asociación con una clave y un valor.
        
        Args:
            key: La clave de la asociación (palabra en inglés).
            value: El valor de la asociación (palabra en español).
        """
        self.key = key
        self.value = value

    def __lt__(self, other):
        """Compara si esta asociación es menor que otra, basado en la clave."""
        if isinstance(other, Association):
            return self.key < other.key
        return NotImplemented

    def __gt__(self, other):
        """Compara si esta asociación es mayor que otra, basado en la clave."""
        if isinstance(other, Association):
            return self.key > other.key
        return NotImplemented

    def __eq__(self, other):
        """Compara si esta asociación es igual a otra, basado en la clave."""
        if isinstance(other, Association):
            return self.key == other.key
        return NotImplemented

    def __le__(self, other):
        """Compara si esta asociación es menor o igual que otra."""
        if isinstance(other, Association):
            return self.key <= other.key
        return NotImplemented

    def __ge__(self, other):
        """Compara si esta asociación es mayor o igual que otra."""
        if isinstance(other, Association):
            return self.key >= other.key
        return NotImplemented

    def __repr__(self):
        """Representación en cadena de la asociación."""
        return f"({self.key}, {self.value})"

    def __str__(self):
        """Representación en cadena de la asociación."""
        return f"({self.key}, {self.value})"