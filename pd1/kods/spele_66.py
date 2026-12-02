
import random

def spele_quiz(jautajumi, vards):
    izveletie = random.sample(jautajumi, 5)
    punkti = 0

    print(f"\nSveiks, {vards}! Sākam viktorīnu!")
    
    for nr, j in enumerate(izveletie, start=1):
        print(f"\n{nr}. {j['teksts']}")

        for i, variants in enumerate(j["varianti"], start=1):
            print(f"{i}. {variants}")

        atbilde = int(input("Atbilde: ")) - 1

        if atbilde == j["pareizais"]:
            print("Pareizi!")
            punkti += 1
        else:
            print("Nepareizi!")

    print(f"\n{vards}, tavs rezultāts: {punkti}/5")
    return punkti
