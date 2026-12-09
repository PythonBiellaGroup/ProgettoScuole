import random

massimo = 10
tentativi = 3
segreto = random.randint(1, massimo)

print("Scegli un numero da 1 a", massimo)
while tentativi > 0:
    scelta = int(input("Che numero ho in mente? "))
    if scelta == segreto:
        print("Bravo, hai vinto!")
        break
    tentativi = tentativi - 1
print("Fine del gioco")
