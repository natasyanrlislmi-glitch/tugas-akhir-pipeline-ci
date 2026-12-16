from kalkulator import kurang, tambah


def test_tambah():
    assert tambah(2, 3) == 5


def test_kurang():
    assert kurang(5, 3) == 2


def test_kurang_dengan_hasil_negatif():
    assert kurang(3, 5) == -2
