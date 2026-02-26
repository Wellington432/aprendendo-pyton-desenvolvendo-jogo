import random

# ===== INICIO DO JOGO =====

print("=== O DESPERTAR DE KAEL ===")

nome = input("Digite seu nome, guerreiro: ")

vida = 100
vida_max = 100
ataque = 10
ouro = 50
xp = 0
nivel = 1
inventario = []

# ===== LOOP PRINCIPAL =====

while vida > 0:

    print("\n========================")
    print("Nome:", nome)
    print("Vida:", vida, "/", vida_max)
    print("Nível:", nivel)
    print("XP:", xp)
    print("Ataque:", ataque)
    print("Ouro:", ouro)
    print("Inventário:", inventario)
    print("========================")

    print("\n1 - Explorar")
    print("2 - Loja")
    print("3 - Usar Poção")
    print("4 - Sair")

    escolha = input("> ")

    # ===== EXPLORAR =====
    if escolha == "1":

        evento = random.randint(1, 4)

        # INIMIGO
        if evento == 1:

            print("\n⚔ Um inimigo apareceu!")

            vida_inimigo = random.randint(30, 60)

            while vida_inimigo > 0 and vida > 0:

                print("\nSua vida:", vida)
                print("Vida do inimigo:", vida_inimigo)

                acao = input("1-Atacar 2-Fugir: ")

                if acao == "1":

                    dano = random.randint(ataque, ataque + 5)
                    vida_inimigo -= dano

                    print("Você causou", dano, "de dano")

                    if vida_inimigo <= 0:

                        ganho_ouro = random.randint(10, 30)

                        print("Você venceu o inimigo!")
                        print("Você ganhou", ganho_ouro, "ouro e 50 XP")

                        ouro += ganho_ouro
                        xp += 50

                        # subir nível
                        if xp >= 100:

                            nivel += 1
                            xp = 0
                            ataque += 5
                            vida_max += 20
                            vida = vida_max

                            print("\n⭐ VOCÊ SUBIU DE NÍVEL!")
                            print("Agora você é nível", nivel)

                        break

                    dano_inimigo = random.randint(5, 15)
                    vida -= dano_inimigo

                    print("Você recebeu", dano_inimigo, "de dano")

                elif acao == "2":

                    print("Você fugiu!")
                    break

        # TESOURO
        elif evento == 2:

            ganho = random.randint(10, 30)
            ouro += ganho

            print("\n💰 Você encontrou", ganho, "ouro!")

        # POÇÃO
        elif evento == 3:

            inventario.append("Poção")

            print("\n🧪 Você encontrou uma poção!")

        # NADA
        else:

            print("\nNada aconteceu...")

    # ===== LOJA =====
    elif escolha == "2":

        while True:

            print("\n=== LOJA ===")
            print("Ouro:", ouro)
            print("1 - Comprar Poção (20 ouro)")
            print("2 - Comprar Espada (50 ouro)")
            print("3 - Sair")

            compra = input("> ")

            if compra == "1":

                if ouro >= 20:

                    ouro -= 20
                    inventario.append("Poção")

                    print("Você comprou uma poção!")

                else:

                    print("Ouro insuficiente!")

            elif compra == "2":

                if ouro >= 50:

                    ouro -= 50
                    inventario.append("Espada")
                    ataque += 5

                    print("Você comprou uma espada!")
                    print("Ataque aumentado!")

                else:

                    print("Ouro insuficiente!")

            elif compra == "3":

                break

    # ===== USAR POÇÃO =====
    elif escolha == "3":

        if "Poção" in inventario:

            inventario.remove("Poção")

            cura = 30
            vida += cura

            if vida > vida_max:
                vida = vida_max

            print("Você usou uma poção e recuperou", cura, "de vida!")

        else:

            print("Você não tem poções!")

    # ===== SAIR =====
    elif escolha == "4":

        print("Saindo do jogo...")
        break

    else:

        print("Escolha inválida!")

# ===== GAME OVER =====

if vida <= 0:

    print("\n💀 Você morreu...")

print("\nFim do jogo.")