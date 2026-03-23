"""
Clase BinaryTree (Árbol Binario de Búsqueda - BST).
Referencia: Implementación basada en el concepto de Binary Search Tree
descrito en "Data Structures and Algorithms in Python" de Goodrich, Tamassia & Goldwasser,
Capítulo 11 - Search Trees.
"""


class TreeNode:
    """Nodo de un árbol binario de búsqueda."""

    def __init__(self, data):
        """
        Inicializa un nodo del árbol.
        
        Args:
            data: El dato almacenado en el nodo (una Association).
        """
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """
    Árbol Binario de Búsqueda (BST).
    Permite insertar, buscar y recorrer elementos de forma ordenada.
    Los elementos deben ser comparables (implementar __lt__, __gt__, __eq__).
    """

    def __init__(self):
        """Inicializa un árbol binario vacío."""
        self.root = None

    def insert(self, element):
        """
        Inserta un elemento en el árbol binario de búsqueda.
        Si el elemento ya existe (misma clave), actualiza su valor.
        
        Args:
            element: El elemento a insertar (debe ser comparable).
        """
        if self.root is None:
            self.root = TreeNode(element)
        else:
            self._insert_recursive(self.root, element)

    def _insert_recursive(self, node, element):
        """
        Método auxiliar recursivo para insertar un elemento.
        
        Args:
            node: Nodo actual en el recorrido.
            element: El elemento a insertar.
        """
        if element < node.data:
            if node.left is None:
                node.left = TreeNode(element)
            else:
                self._insert_recursive(node.left, element)
        elif element > node.data:
            if node.right is None:
                node.right = TreeNode(element)
            else:
                self._insert_recursive(node.right, element)
        else:
            # Si la clave ya existe, actualiza el valor
            node.data = element

    def search(self, element):
        """
        Busca un elemento en el árbol binario de búsqueda.
        
        Args:
            element: El elemento a buscar (debe ser comparable).
            
        Returns:
            El elemento encontrado, o None si no existe.
        """
        return self._search_recursive(self.root, element)

    def _search_recursive(self, node, element):
        """
        Método auxiliar recursivo para buscar un elemento.
        
        Args:
            node: Nodo actual en el recorrido.
            element: El elemento a buscar.
            
        Returns:
            El dato del nodo encontrado, o None si no existe.
        """
        if node is None:
            return None
        if element == node.data:
            return node.data
        elif element < node.data:
            return self._search_recursive(node.left, element)
        else:
            return self._search_recursive(node.right, element)

    def in_order(self):
        """
        Recorre el árbol en In-order (izquierda, raíz, derecha).
        
        Returns:
            Una lista con los elementos del árbol en orden ascendente.
        """
        result = []
        self._in_order_recursive(self.root, result)
        return result

    def _in_order_recursive(self, node, result):
        """
        Método auxiliar recursivo para el recorrido In-order.
        
        Args:
            node: Nodo actual en el recorrido.
            result: Lista donde se acumulan los elementos.
        """
        if node is not None:
            self._in_order_recursive(node.left, result)
            result.append(node.data)
            self._in_order_recursive(node.right, result)

    def is_empty(self):
        """
        Verifica si el árbol está vacío.
        
        Returns:
            True si el árbol está vacío, False en caso contrario.
        """
        return self.root is None

    def __str__(self):
        """Representación en cadena del árbol (recorrido In-order)."""
        elements = self.in_order()
        return " ".join(str(e) for e in elements)