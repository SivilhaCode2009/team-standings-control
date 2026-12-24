times = []

continuar = 's'
qtd_times = 0
pontos=0

while continuar == 's':


    while True:

        nome = input('\nDigite o nome do time: ').strip()

        if nome == "":
            print("o nome nao pode ficar vazio.")
            continue

        if not nome.replace(" ", "").isalpha():
            print("digite apenas letras no nome do time.")
            continue

        break

    pt_partidas = []

    tt_pontos = 0
    vitorias = 0


    for x in range(1, 6):

        while True:

            pontuacao = input(f'Informe a pontuacao do {x}º jogo (0, 1 ou 3): ')


            if not pontuacao.isdigit():
                print("Digite apenas numeros.")
                continue

            pontos = int(pontuacao)


            if pontos not in [0, 1, 3]:
                print("Valor invalido Digite apenas 0, 1 ou 3.")
                continue

            break

        pt_partidas.append(pontos)
        tt_pontos += pontos

        if pontos == 3:
         vitorias += 1

    TuplaPtp = (pt_partidas[0], pt_partidas[1], pt_partidas[2], pt_partidas[3], pt_partidas[4])

    dados_time = {
        "nome": nome,
        "pontos_partidas": TuplaPtp,
        "total": tt_pontos,
        "vitorias": vitorias
    }

    times.append(dados_time)
    qtd_times += 1


    while True:

        continuar = input("\nDeseja cadastrar outro time? (s/n): ").lower().strip()

        if continuar != 's' and continuar != 'n':
            print("Digite apenas 's' ou 'n'.")
        else:
            break

print("=" * 50)
print("Times cadastrados com sucesso")


if qtd_times > 0:

    campeao = times[0]
    vice = times[0]
    menos_pontos = times[0]
    mais_vitorias = times[0]

    for y in times:


        if y["total"] < menos_pontos["total"]:
            menos_pontos = y

        if y["vitorias"] > mais_vitorias["vitorias"]:
            mais_vitorias = y


        if y["total"] > campeao["total"]:
            vice = campeao
            campeao = y

        elif y != campeao:

            if vice == campeao or y["total"] > vice["total"]:
                vice = y

    print("=" * 50)
    print(f"{'RESULTADOS FINAIS':^50}")
    print("=" * 50)

    print(f"\nESTRUTURA COMPLETA:\n{times}\n")

    for y in times:

        aproveitamento = (y["total"] / 15) * 100

        print(
            f"Time: {y['nome']} | "
            f"Vitorias: {y['vitorias']} | "
            f"Aproveitamento: {aproveitamento:.1f}%"
        )

    print("=" * 50)

    print(f"CAMPEAO: {campeao['nome']} ({campeao['total']} pts)")

    if qtd_times > 1:
        print(f"VICE-CAMPEAO: {vice['nome']} ({vice['total']} pts)")
    else:
        print("VICE-CAMPEAO: Nenhum (Apenas um time)")

    print(f"MAIS VITORIAS: {mais_vitorias['nome']} ({mais_vitorias['vitorias']} vitorias)")
    print(f"MENOS PONTOS: {menos_pontos['nome']} ({menos_pontos['total']} pts)")

    print("=" * 50)

else:
    print("Nenhum time cadastrado.")