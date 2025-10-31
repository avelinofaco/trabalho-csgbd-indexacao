class BPlusTree:
    """
    Implementação inicial da Árvore B+.
    Apenas define a estrutura e interface pública.
    """

    def __init__(self, order=3):
        self.order = order
        self.root = None

    def insert(self, key: int, value: any):
        """Insere (chave, valor) na árvore B+."""
        raise NotImplementedError("Método insert() ainda não implementado")

    def search(self, key):
        """Busca valor pela chave."""
        raise NotImplementedError("Método search() ainda não implementado")

    def delete(self, key):
        """Remove chave da árvore."""
        raise NotImplementedError("Método delete() ainda não implementado")

    def display(self):
        """Mostra a estrutura atual da árvore."""
        raise NotImplementedError("Método display() ainda não implementado")
