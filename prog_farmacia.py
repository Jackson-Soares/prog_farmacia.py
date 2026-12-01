'''criar um sistema de vendas:
cadastrar produtos e cliente; estoque; vendas;
contas a pagar e receber; painel de controle'''

estoque_de_produtos= {}

while True:
    print("\n=== MENU - CADASTRO DE PRODUTOS ===") # o \n é uma quebra de linha.
    print("1 - Cadastrar Produto")
    print("2 - Listar Produto")
    print("3 - Buscar Produto por código ou descrição")
    print("4 - Editar Produto")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\t--- Iniciando cadastro ---\n")
        codigo = input("Código de barras: ").strip() # Digitar o Código antes de qualquer dado, evita fazer todo cadastro caso já exista #
        if codigo in estoque_de_produtos:
            print(f"\nErro: Já existe um produto cadastrado com este Código!")   
        
        else:   # Se não existir, continue o cadastro. #
            descricao = input("Descrição do Produto: ").strip()
            validade = input("Validade: ").strip()
            while True:      # O try diz "tente executar isto", e o except "se der tal erro faça isso"
                try:
                    preco = float(input("Preço:").replace("," , "."))
                    break
                except ValueError:
                    print("Apenas números!")
            while True:
                try:
                    estoque = int (input ("Estoque: "))
                    if estoque < 0:
                        print("O estoque não pode ser negativo!")
                    else:
                        break
                except ValueError:
                    print("Valor inválido! Apenas números inteiros.")
            indicacao = input ("Indicação: ").strip()
            posologia = input ("Posologia: ").strip()
            contraindicacao = input("Contraindicações: ").strip()

            produto = {
                "descricao": descricao,
                "validade": validade,
                "preco": preco,
                "estoque": estoque,
                "indicacao": indicacao,
                "posologia" : posologia,
                "contraindicacao" : contraindicacao,
            }
            estoque_de_produtos[codigo] = produto #adiciona produto cadastrado ao dicionário cadastro_de_produtos
            print(f"\n Produto cadastrado com sucesso!")
    
    elif opcao == "2":
            if not estoque_de_produtos:
                print("Nenhum produto cadastrado ainda.")
            else:
                 print("\t--- LISTA DE PRODUTOS ---\n")
                 for codigo, dados in estoque_de_produtos.items():
                      print(f"Código: {codigo}")
                      print(f"Descrição: {dados['descricao']}")
                      print(f"Validade: {dados['validade']}")
                      print(f"Preço: {dados['preco']:.2f}")
                      print(f"Estoque: {dados['estoque']}")
                      print(f"Indicação: {dados['indicacao']}")
                      print(f"Posologia: {dados['posologia']}")
                      print(f"Contraindicação: {dados['contraindicacao']}")
                      print("=" * 20)

    elif opcao =="3":
        busca = input("\n Pesquisar por código ou Descrição: ").strip().lower()
        encontrou = False      #Flag(bandeirinha) essa variável é para saber se o for terminou sem encontrar o produto
        for codigo, dados in estoque_de_produtos.items():
            if busca == codigo or busca in dados['descricao'].lower():
                print(f"Código: {codigo}")
                print(f"Descrição: {dados['descricao']}")
                print(f"Validade: {dados['validade']}")
                print(f"Preço: {dados['preco']:.2f}")
                print(f"Estoque: {dados['estoque']}")
                print(f"Indicação: {dados['indicacao']}")
                print(f"Posologia: {dados['posologia']}")
                print(f"Contraindicação: {dados['contraindicacao']}")
                print("=" * 20)
                encontrou = True
        if not encontrou:
            print("Nenhum produto encontrado.")


    elif opcao == "4":
        codigo = input("\t\nCódigo do produto para editar:").strip()

        if codigo not in estoque_de_produtos:
            print("Código não encontrado!")
        else:
            dados = estoque_de_produtos[codigo]
            nova_descricao = input(f"Descrição (atual: {dados['descricao']}): ").strip()
            if nova_descricao:
                dados["descricao"] = nova_descricao
            
            nova_validade = input(f"Validade (atual: {dados['validade']}): ").strip()
            if nova_validade:
                dados["validade"] = nova_validade

            novo_preco = input(f"Preço (atual: {dados['preco']:.2f}): ").strip()
            if novo_preco:
                dados["preco"] = float(novo_preco.replace(",", "."))


            novo_estoque = input(f"Estoque (atual: {dados['estoque']}): ").strip()
            if novo_estoque:
                dados["estoque"] = int(novo_estoque)

            nova_indicacao = input(f"Indicação (atual: {dados['indicacao']}): ").strip()
            if nova_indicacao:
                dados["indicacao"] = nova_indicacao

            nova_posologia = input(f"Posologia (atual: {dados['posologia']}): ").strip()
            if nova_posologia:
                dados["posologia"] = nova_posologia

            nova_contraindicacao = input(f"Contraindicação (atual: {dados['contraindicacao']}): ").strip()
            if nova_contraindicacao:
                dados["contraindicacao"] = nova_contraindicacao
            print("Produto atualizado!")

    elif opcao == "0":
        print("\t\n Encerrando o Sistema...")
        break
    else:
        print("Opção Inválida!")
                        
            
