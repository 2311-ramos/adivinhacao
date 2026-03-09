import random

while True:
    print("\n--- MENU DE DIFICULDADE ---")
    print("1 - Facil (0 a 10, 5 chances)")
    print("2 - Médio (0 a 25, 5 chances)")
    print("3 - Dificil (0 a 100, 5 chances)")
    print("4 - Sair")
    
    opcao = int(input("Digite a opção desejada (1 a 4): "))
    
    if opcao == 1:
        print("--- Selecionado fácil ---")
        sorteio_max = 10
        tentativas_max = 5
    elif opcao == 2:
        print("--- Selecionado médio ---")
        sorteio_max = 25
        tentativas_max = 5
    elif opcao == 3:
        print("--- Selecionado dificil ---")
        sorteio_max = 100
        tentativas_max = 5
    elif opcao == 4:
        print("Saindo... Até mais!")
        break
    else:
        print("Opção inválida! Tente novamente.")
        continue # Volta para o início do menu

    # Sorteia o número baseado na dificuldade
    numero = random.randint(0, sorteio_max)
    tentativas = 1
    errou = True

    # Loop do Jogo
    while tentativas <= tentativas_max:
        print(f"Tentativa {tentativas} de {tentativas_max}")
        chute = int(input(f"Digite o seu chute (0 a {sorteio_max}): "))
        
        if chute == numero:
            print("Parabéns, você é o bonzão mesmo!")
            errou = False
            break
        else:
            tentativas += 1
            if chute < numero:
                print("Errou :c - O número sorteado é MAIOR.")
            else:
                print("Errou :c - O número sorteado é MENOR.")
                
    if errou:
        print(f"Acabaram as tentativas! O número sorteado era: {numero}")
    
    print("### FIM DO JOGO ###")