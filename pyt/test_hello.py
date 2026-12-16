
def test_wal_level(node):
    assert node.sql("SHOW wal_level") == "logical"
