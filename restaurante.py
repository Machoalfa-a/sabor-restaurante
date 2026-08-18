import os


restaurantes = []


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def nome():
    print("\nBem-vindo ao Sabor Energético!\n")

     
def exibir_opcao():
    print("1 - Cadastrar restaurante")
    print("2 - Listar restaurantes")
    print("3 - Alterar estado do restaurante")
    print("4 - Sair\n")


def exibir_subtitulo(texto):
    limpar_tela()
    print(texto)
    print("-" * len(texto))
    print()


def cadastrar_novo_restaurante():
    exibir_subtitulo("Cadastrar novo restaurante")

    nome = input("Digite o nome do restaurante: ")
    categoria = input("Digite a categoria do restaurante: ")

    dados_do_restaurante = {
        "nome": nome,
        "categoria": categoria,
        "ativo": False
    }

    restaurantes.append(dados_do_restaurante)

    print(f"\nO restaurante '{nome}' foi cadastrado com sucesso!")

    voltar_ao_menu_principal()


def listar_restaurantes():
    exibir_subtitulo("Lista de restaurantes")

    if not restaurantes:
        print("Nenhum restaurante cadastrado.")
    else:
        print(f'{"Nome".ljust(20)} | {"Categoria".ljust(15)} | {"Status"}')
        print("-" * 55)

        for restaurante in restaurantes:
            status = "Ativado" if restaurante["ativo"] else "Desativado"

            print(
                f'{restaurante["nome"].ljust(20)} | '
                f'{restaurante["categoria"].ljust(15)} | '
                f'{status}'
            )

    voltar_ao_menu_principal()


def alterar_estado_restaurante():
    exibir_subtitulo("Alterando estado do restaurante")

    nome_restaurante = input("Digite o nome do restaurante: ")

    restaurante_encontrado = False

    for restaurante in restaurantes:
        if restaurante["nome"].lower() == nome_restaurante.lower():
            restaurante["ativo"] = not restaurante["ativo"]

            status = "ativado" if restaurante["ativo"] else "desativado"

            print(f"\nO restaurante '{restaurante['nome']}' foi {status} com sucesso!")

            restaurante_encontrado = True
            break

    if not restaurante_encontrado:
        print("\nRestaurante não encontrado.")

    voltar_ao_menu_principal()

    

def opcao_invalida():
    print("\nOpção inválida!")
    voltar_ao_menu_principal()


def encerrando_programa():
    exibir_subtitulo("Encerrando o programa...")


def opcao_escolhida():
    try:
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            cadastrar_novo_restaurante()


        elif opcao == 2:
            listar_restaurantes()

        elif opcao == 3:
            alterar_estado_restaurante()

        elif opcao == 4:
            encerrando_programa()

        else:
            opcao_invalida()

         
    except ValueError:
        opcao_invalida()
  

          


def voltar_ao_menu_principal():
    input("\nPressione Enter para voltar ao menu principal...")
    main()


def main():
    limpar_tela()
    nome()
    exibir_opcao()
    opcao_escolhida()
    

if __name__ == "__main__":
    main()
      