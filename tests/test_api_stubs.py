from src.hash_extensible.index import ExtendibleHash
from src.BPlusTree.index import BPlusTree

def test_hash_interface():
    h = ExtendibleHash()
    assert hasattr(h, "insert")
    assert hasattr(h, "search")
    assert hasattr(h, "delete")
    assert hasattr(h, "display")

def test_bplus_interface():
    t = BPlusTree()
    assert hasattr(t, "insert")
    assert hasattr(t, "search")
    assert hasattr(t, "delete")
    assert hasattr(t, "display")
