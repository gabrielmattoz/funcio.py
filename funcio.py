print("Bem-vindo à Empresa do Gabriel Matos Pinho")

# Lista de funcionários 
lista_funcionarios = []
id_global = 5212131  #RU

# Função para cadastrar funcionário 
def cadastrar_funcionario(id):
    print("\n---------- MENU CADASTRAR FUNCIONÁRIO -------------------")
    funcionario = {}
    funcionario["id"] = id
    funcionario["nome"] = input("Por favor entre com o nome do Funcionário: ")
    funcionario["setor"] = input("Por favor entre com o setor do Funcionário: ")
    funcionario["salario"] = float(input("Por favor entre com o salário do Funcionário: "))
    lista_funcionarios.append(funcionario.copy())

# Função para consultar funcionários 
def consultar_funcionarios():
    while True:
        print("\n---------- MENU CONSULTAR FUNCIONÁRIO -------------------")
        print("1 - Consultar Todos os Funcionários")
        print("2 - Consultar Funcionário por id")
        print("3 - Consultar Funcionário(s) por setor")
        print("4 - Retornar")
        opcao = input(">>")
        
        if opcao == "1":
            for funcionario in lista_funcionarios:
                print("\n------------------------")
                for chave, valor in funcionario.items():
                    print(f"{chave}: {valor}")
                print("------------------------")
        elif opcao == "2":
            id_busca = int(input("Digite o id do funcionário: "))
            encontrado = False
            for funcionario in lista_funcionarios:
                if funcionario["id"] == id_busca:
                    print("\n------------------------")
                    for chave, valor in funcionario.items():
                        print(f"{chave}: {valor}")
                    print("------------------------")
                    encontrado = True
                    break
            if not encontrado:
                print("Funcionário não encontrado.")
        elif opcao == "3":
            setor_busca = input("Digite o setor do(s) funcionário(s): ")
            encontrados = False
            for funcionario in lista_funcionarios:
                if funcionario["setor"].lower() == setor_busca.lower():
                    print("\n------------------------")
                    for chave, valor in funcionario.items():
                        print(f"{chave}: {valor}")
                    print("------------------------")
                    encontrados = True
            if not encontrados:
                print("Nenhum funcionário encontrado nesse setor.")
        elif opcao == "4":
            return
        else:
            print("Opção inválida")

# Função para remover funcionário 
def remover_funcionario():
    print("\n---------- MENU REMOVER FUNCIONÁRIO -------------------")
    while True:
        try:
            id_remove = int(input("Digite o id do funcionário a ser removido: "))
            for funcionario in lista_funcionarios:
                if funcionario["id"] == id_remove:
                    lista_funcionarios.remove(funcionario)
                    print("Funcionário removido com sucesso!")
                    return
            print("Id inválido")
        except:
            print("Entrada inválida. Digite um número.")

# MENU PRINCIPAL 
while True:
    print("\n---------------- MENU PRINCIPAL -------------------")
    print("Escolha a opção desejada:")
    print("1 - Cadastrar Funcionários")
    print("2 - Consultar Funcionário(s)")
    print("3 - Remover Funcionário")
    print("4 - Sair")
    opcao = input(">>")

    if opcao == "1":
        cadastrar_funcionario(id_global)
        id_global += 1
    elif opcao == "2":
        consultar_funcionarios()
    elif opcao == "3":
        remover_funcionario()
    elif opcao == "4":
        print("Encerrando programa...")
        break
    else:
        print("Opção inválida")