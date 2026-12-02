
def saglaba(vards, punkti):
    with open("66_highscore.csv", "a", encoding="utf-8") as fails:
        fails.write(f"{vards},{punkti}\n")


def paradi_top():
    rezultati = []

    with open("66_highscore.csv", "r", encoding="utf-8") as fails:
        for rinda in fails:
            dati = rinda.strip().split(",")
            rezultati.append((dati[0], int(dati[1])))

    rezultati.sort(key=lambda x: x[1], reverse=True)

    print("\n--- TOP 5 ---")

    for vieta, (vards, punkti) in enumerate(rezultati[:5], start=1):
        print(f"{vieta}. {vards} - {punkti} punkti")
