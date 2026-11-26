missoes = ["Entrega no porto", "Corrida de rua", "Cobrança em Little Havana", "Fuga de lancha"]
recompensas = [500, 800, 1200, 1500]
nome = input("Nome do jogador: ")
meta = float(input("Meta de dinheiro: R$ "))
dinheiro = 0
feitas = 0
while dinheiro < meta and feitas < 4:
    print("\n--- Missões disponíveis ---")
    for i in range(4):
        print(f"{i + 1}. {missoes[i]}  (R$ {recompensas[i]})")
    escolha = int(input("Escolha o número da missão (1 a 4): "))
    indice = escolha - 1  # converte para índice da lista (0 a 3)

    if missoes[indice] == "concluída":
        print("Essa missão já foi concluída! Escolha outra.")
    else:
        dinheiro += recompensas[indice]
        feitas += 1
        missoes[indice] = "concluída"
        print(f"Missão concluída!")
    print(f"\n===== Resultado de {nome} =====")
    print(f"Dinheiro atual: R$ {dinheiro}\n Meta: R$ {meta}")
if dinheiro >= meta:
    print(f"Meta atingida! Você juntou R$ {dinheiro}.")
else:
    falta = meta - dinheiro
    print(f"Acabaram as missões. Faltam R$ {falta} para a meta.")

#Refinamentos: No resultado, além do valor obtido com a missão, informar a meta estipulada no início do programa.
#Cuidado com a identação depois do segundo loop, se não fizer correto vira loop infinito. 