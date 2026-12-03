territorios = ["Ganton", "Idlewood", "Jefferson", "East Beach"]
jogador = input("Nome do jogador: ")
total_inimigos = 0
for i in range(len(territorios)):
    print(f"\nTerritório: {territorios[i]}")
    inimigos = int(input("Quantos inimigos? "))
    total_inimigos += inimigos
    if inimigos >= 5: #deveria ter colocar >= a 5, pois assim reconheceria a partir do 5
        print("território difícil")
    else:
        print("território tranquilo")
    if total_inimigos >= 10:
        print("Muito arriscado! Campanha impossível de ser realizada.")
        total_inimigos -= inimigos
        break
print("\n--- Academia ---")
for serie in range(10, 51, 10):
    print(f"Série de {serie} repetições")
if total_inimigos > 0:
    print("\n--- Fuga da polícia ---") #o correto é colocar esse print dentro do if assim ele só aparece em caso onde houver ao menos 1 inimigo.
    calculo_estrelas = total_inimigos/2
    for estrelas in range(int(calculo_estrelas), 0, -1):
        print(f"Procurado: {estrelas} estrelas")
print(f"\n{jogador}, você enfrentou {total_inimigos} inimigos hoje!")

#break é um comando que estanca a repetição no for/while, mas é mais comum no for, a não ser que o while seja gigante.