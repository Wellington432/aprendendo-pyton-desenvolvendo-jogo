print (" ==== O DESPERTAR DE KAEL ====")
nome = input("digite seu nome, guerreiro:  ")
print("bem vindo", nome)
print("Você acorda em uma floresta escura ...")
print("você vê dois caminhos.")
escolha = input("Ir para (1) esquerda ou (2) direita?")
if escolha == "1":
    print("você encontrou um tesouro! ")
else:
    print("Você encontrou um inimigo!")

vida = 100

print ("Um inimigo atacou!")
vida = vida - 20
print ("Sua vida é:", vida)

pocao = 20
resposta= input("você deseja utilizar uma poção (s/n)")

if resposta == "s" :
    vida = vida + pocao
else:
    print("item será guardado")

vida = 100

while vida > 0:
    print("Sua vida:", vida)
    
    ataque = input("Você quer lutar? (s/n): ")
    
    if ataque == "s":
        print("Você derrotou o inimigo!")
        break
    else:
        vida = vida - 10
        print("O inimigo te atacou!")

if vida <= 0:
    print("Você morreu...")