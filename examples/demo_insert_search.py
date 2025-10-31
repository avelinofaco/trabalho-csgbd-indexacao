from src.hash_extensible.index import ExtendibleHash
from src.BPlusTree.index import BPlusTree

def main():
    print("=== Demonstração Inicial ===")

    hash_index = ExtendibleHash()
    bplus_index = BPlusTree(order=3)

    print("Hash Extensível e Árvore B+ inicializados com sucesso!")
    print("Métodos disponíveis:")
    print("- insert(key, value)")
    print("- search(key)")
    print("- delete(key)")
    print("- display()")

if __name__ == "__main__":
    main()
