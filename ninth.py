def dec_to_bin(cislo):

    cislo = int(cislo)

    if cislo == 0:
        return "0"

    bin_cislo = ""
    
    while (cislo>0):
        zbytek = cislo % 2
        bin_cislo = str(zbytek) + bin_cislo
        cislo = cislo //2
    return bin_cislo

def test_bin_to_dec():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"
    #assert dec_to_bin("157") == "10000000" #schválně špatně pro spuštění AssertionErroru

if __name__ == "__main__":
    print(dec_to_bin(0))
    print(dec_to_bin("1"))
    print(dec_to_bin(100))
    print(dec_to_bin(101))
    print(dec_to_bin("127"))
    print(dec_to_bin(157)) #správná hodnota pro výsledek 10011101
    print(dec_to_bin(167)) #167 na bin je 10100111
    test_bin_to_dec()
