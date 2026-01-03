from lib import adres_sieci


def main():
    # Mając adres hosta
    adres_hosta = "192.168.12.13"
    # Maskę podsieci
    maska_podsieci = 22

    print(adres_sieci(adres_hosta, maska_podsieci))


if __name__ == "__main__":
    main()
