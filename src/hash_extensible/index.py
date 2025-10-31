class ExtendibleHash:
    """
    Implementação de Hash Extensível (estrutura inicial).
    Cada bucket armazena pares (chave, valor) e o diretório
    é duplicado quando ocorre overflow.
    """

    def __init__(self, bucket_size=4):
        self.bucket_size = bucket_size
        self.directory = {0: []}
        self.global_depth = 1

    def insert(self, key, value):
        """Insere um par (chave, valor) no hash."""
        raise NotImplementedError("Método insert() ainda não implementado")

    def search(self, key):
        """Busca valor pela chave."""
        raise NotImplementedError("Método search() ainda não implementado")

    def delete(self, key):
        """Remove uma chave do hash."""
        raise NotImplementedError("Método delete() ainda não implementado")

    def display(self):
        """Mostra o estado atual do diretório e buckets."""
        raise NotImplementedError("Método display() ainda não implementado")
