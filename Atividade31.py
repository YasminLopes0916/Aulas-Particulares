contagem = int(input("Vamos contar! Informe um número limite da contagem: "))
for i in range (contagem)
    print(f"A contagem está em: {i+1}")

contagem = int(input("Vamos contar os ímpares! Informe um número limite da contagem: "))
numero = 1
while numero <= contagem: #!=
    print(f"A contagem está em: {numero}")
    numero +=2

contagem = int(input("Vamos contar os pares! Informe um número limite da contagem: "))
numero = 2
while numero <= contagem: #!=
    print(f"A contagem está em: {numero}")
    numero +=2

"""Vamos contar com o for e o range! O usuário irá fornecer um número e então nosso programa vai precisar mostrar na tela a 
contagem do 1 até esse número. Dica:
Use um input() para receber do usuário até que número ele quer contar (de 1 até quanto?).
Use o for com um range que contém a variável do input.
Use um print() para mostrar na tela o número, com um texto antes do número."""
"""Fazer isso i = i+1: não funciona, pois assim só apareceria valores ímpares a partir de 1. O correto é fazer a "adaptação" no 
print mesmo usando o format ->  print(f"A contagem está em: {i+1}") ou então, poderia ser feito como: for i in range (1, contagem+1):
outras formas interessantes de atualizar variável:i += 1. Nessa atv verificamos como o for tende a ser mais prático que o while, porém apresenta
menos flexibilidade, pra mostrar ímpares e pares, por exemplo, tivemos que usar o while."""