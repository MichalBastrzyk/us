def adres_sieci(adres_hosta: str, maska_podsieci: int) -> str:
    if not 0 <= maska_podsieci <= 32:
        raise ValueError("Maska podsieci musi mieścić się w zakresie 0–32")

    czesci = adres_hosta.split(".")
    if len(czesci) != 4:
        raise ValueError(
            "Adres IP musi składać się z czterech oktetów oddzielonych kropkami"
        )
    try:
        oktety = [int(octet) for octet in czesci]
    except ValueError:
        raise ValueError("Każdy oktet adresu IP musi być liczbą całkowitą")
    if any(o < 0 or o > 255 for o in oktety):
        raise ValueError("Każdy oktet adresu IP musi być w zakresie 0-255")

    """
    Adres hosta zapisany jako liczba całkowita
    Używamy przesunięć bitowych do umieszczenia każdego oktetu na właściwej pozycji
    Oraz operacji OR do połączenia ich w jedną wartość
    """
    ip = (oktety[0] << 24) | (oktety[1] << 16) | (oktety[2] << 8) | oktety[3]

    """
    Tworzymy maskę sieci jako liczbę całkowitą
    Używamy do tego liczby w zapisie szesnastkowym 0xFFFFFFFF i przesunięć bitowych
    Przesuwamy bity w lewo o (32 - maska_podsieci) i maskujemy wynikiem 0xFFFFFFFF
    """
    maska = (
        0
        if maska_podsieci == 0
        else ((0xFFFFFFFF << (32 - maska_podsieci)) & 0xFFFFFFFF)
    )

    wynik = ip & maska

    return ".".join(
        str((wynik >> shift) & int("11111111", 2)) for shift in (24, 16, 8, 0)
    )
