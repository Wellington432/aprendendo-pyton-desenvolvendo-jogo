import random

print("=== O DESPERTAR DE KAEL ===")

nome = input("Digite seu nome, guerreiro: ")

# status do jogador
vida_jogador = 100
nivel = 1
xp = 0
ataque_base = 10

print("\nVocê encontrou um inimigo!")

# status do inimigo
vida_inimigo = random.randint(40, 60)

while vida_jogador > 0 and vida_inimigo > 0:

    print("\n====================")
    print("Nome:", nome)
    print("Vida:", vida_jogador)
    print("Nível:", nivel)
    print("XP:", xp)
    print("Vida do inimigo:", vida_inimigo)
    print("====================")

    escolha = input("(1) Atacar (2) Fugir: ")

    if escolha == "1":

        # dano aleatório jogador
        dano_jogador = random.randint(ataque_base, ataque_base + 10)
        vida_inimigo -= dano_jogador

        print("Você causou", dano_jogador, "de dano!")

        if vida_inimigo <= 0:
            print("\nVocê derrotou o inimigo!")

            xp += 50
            print("Você ganhou 50 XP!")

            # subir de nível
            if xp >= 100:
                nivel += 1
                xp = 0
                ataque_base += 5
                vida_jogador += 20

                print("\nVOCÊ SUBIU DE NÍVEL!")
                print("Agora você é nível", nivel)

            break

        # dano inimigo
        dano_inimigo = random.randint(5, 15)
        vida_jogador -= dano_inimigo

        print("O inimigo causou", dano_inimigo, "de dano!")

    elif escolha == "2":
        print("Você fugiu!")
        break

    else:
        print("Escolha inválida!")

# resultado final
if vida_jogador <= 0:
    print("\nVocê morreu...")
else:
    print("\nFim da batalha.")