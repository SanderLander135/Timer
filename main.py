import time
import os


def loendus(minutid, teade):
    # Arvutame sekundid
    sekundid = minutid * 60

    while sekundid > 0:
        # Puhastame ekraani, et taimer püsiks ühes kohas
        os.system('cls' if os.name == 'nt' else 'clear')

        # Teisendame sekundid minutiteks ja sekunditeks näitamiseks
        min_jääk, sek_jääk = divmod(sekundid, 60)
        taimeri_tekst = f"{min_jääk:02d}:{sek_jääk:02d}"

        print("=" * 30)
        print(f" STAATUS: {teade}")
        print("=" * 30)
        print(f"\n      Aega jäänud: {taimeri_tekst}\n")

        # Lihtne progressiriba (lisab "vau" efekti)
        protsent = int((1 - sekundid / (minutid * 60)) * 20)
        riba = "█" * protsent + "-" * (20 - protsent)
        print(f" [{riba}]")
        print("\n" + "=" * 30)
        print("Lõpetamiseks vajuta Ctrl + C")

        time.sleep(1)
        sekundid -= 1


def alusta_pomodoro():
    try:
        print("Tere tulemast taimerisse.")
        töö_aeg = int(input("Mitu minutit soovid õppida? (tavaline on 25): ") or 25)
        pausi_aeg = int(input("Mitu minutit on paus? (tavaline on 5): ") or 5)

        while True:
            loendus(töö_aeg, "ÕPPIMISE AEG")
            print("\a")  # Teeb piip-heli (kui süsteem toetab)

            input("\nVajuta Enter, et alustada pausi")

            loendus(pausi_aeg, "PAUS")
            print("\a")

            valik = input("\nKas soovid uut aega? (jah/ei): ").lower()
            if valik != 'jah':
                print("Nägemist")
                break

    except KeyboardInterrupt:
        print("\nTaimer katkestatud.")
    except ValueError:
        print("\nViga: Palun sisesta ainult numbreid.")


if __name__ == "__main__":
    alusta_pomodoro()