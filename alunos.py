import os
DADOS =  "dados.txt"

def carregar_alunos():
    alunos = []
    if os.path.exists(DADOS):
        with open(DADOS, "r", encoding="utf-8") as dado:
            for linha in dado:
                try:
                  nome,idade,situacao_aluno = linha.strip().split(";")
                  alunos.append({"nome": nome, "idade": idade , "situacao": situacao_aluno.strip()})
                except ValueError:
                    print()
    return alunos

def salvar_alunos(alunos):
    with open(DADOS, "w", encoding="utf-8") as dado:
        for u in alunos:
            valor_situacao = u.get('situacao', 'nao definida')
            dado.write(f"{u['nome']};{u['idade']};{valor_situacao} \n")


def menuAlunos():
    print("\n====== Sistema de cadastro ========")
    print("1 - cadastrar alunos e notas")
    print("2 - Listar alunos")
    print("3 - buscar alunos")
    print("4 - editar dados alunos")
    print("5 - sair do sistema")
    print("=======================")

alunos = carregar_alunos()

while True:
    menuAlunos()
    opcao = input("escolhar uma opção: ")

    #faz o cadastro do aluno e das notas na mesma seção e ja da a situação
    if opcao == "1":
        nome = input("digite o nome do aluno: ").strip()
        idade = input("digite a idade do aluno: ").strip()

        if nome and idade.isdigit():
            alunoscadastro = {"nome":nome, "idade":idade}
            alunos.append(alunoscadastro)
            aluno_indice = len(alunos) - 1
            print(f"aluno '{nome} cadastrado com sucesso")
        else:
            print("aluno nao cadastrado.Tente novamente")
            continue

        print(f"------Cadastro de notas do aluno '{nome}' ----")

        nota1 = int(input("digite a primeira nota do aluno "))
        nota2 = int(input("digite a segunda nota do aluno "))
        nota3 = int(input("digite a terceira nota do aluno "))

        notas = (nota1+nota2+nota3)/3
        print("media do aluno: ",notas)
        print("----situação do aluno---")

        situacao = ""
        if notas >= 7:
            situacao = "aluno aprovado"
        elif notas >=5:
            situacao ="aluno em recuperação "
        else:
            situacao ="aluno reprovado"

        print(f"{situacao}")
        alunos[aluno_indice]["situacao"] = situacao
        salvar_alunos(alunos)

    #amostra todos os alunos cadastrados e e sua situação
    elif opcao == "2":
        print("\n Listar Alunos")
        if len(alunos) == 0:
            print("nenhum aluno cadastrado")
        else:
            for i, u in enumerate(alunos, 1):
                situacao_exibir = u.get('situacao', 'nao definida')
                print(f"{i}. Nome: {u['nome']} | idade: {u['idade']} | Situação: {situacao_exibir}")
    
    elif opcao == "3":
        aluno_busca = input("digite o nome do aluno que deseja buscar: ").strip()
        encontrado = False
        for u in alunos:
            if u["nome"].lower() == aluno_busca.lower():
                print(f"Aluno encontrado: {u['nome']} - {u['idade']} anos - {u['situacao']}")
                encontrado = True
                break
        if not encontrado:
            print("aluno nao encontrado. ")

    #faz a edição do dados do aluno e tambem ja dar a situação
    elif opcao == "4":
        editar_aluno_nome = input("Digite o nome do aluno que deseja editar: ").strip()
        aluno_encontrado = None
        indice_aluno = -1

        for i, aluno in enumerate(alunos):
            if aluno["nome"].lower() == editar_aluno_nome.lower():
                aluno_encontrado = aluno
                indice_aluno = i
                break

        if aluno_encontrado:
            print(f"Editando dados do aluno: {aluno_encontrado['nome']}")
            
            novo_nome = input(f"Novo nome (atual: {aluno_encontrado['nome']}): ").strip()
            if novo_nome:
                alunos[indice_aluno]['nome'] = novo_nome

            nova_idade = input(f"Nova idade (atual: {aluno_encontrado['idade']}): ").strip()
            if nova_idade and nova_idade.isdigit():
                alunos[indice_aluno]['idade'] = nova_idade

            editar_notas = input("Deseja editar as notas e a situação? (s/n): ").strip().lower()
            if editar_notas == 's':
                nota1 = int(input("Digite a primeira nova nota: "))
                nota2 = int(input("Digite a segunda nova nota: "))
                nota3 = int(input("Digite a terceira nova nota: "))
                notas = (nota1 + nota2 + nota3) / 3
                
                if notas >= 7:
                    alunos[indice_aluno]['situacao'] = "aluno aprovado"
                elif notas >= 5:
                    alunos[indice_aluno]['situacao'] = "aluno em recuperação"
                else:
                    alunos[indice_aluno]['situacao'] = "aluno reprovado"
                print(f"Nova situação: {alunos[indice_aluno]['situacao']}")

            salvar_alunos(alunos)
            print("Dados do aluno atualizados com sucesso!")
        else:
            print("Aluno não encontrado.")

        #fecha o sistema
    elif opcao == "5":
        print("saindo do sistema...")
        break
        # caso o sistema nao tenha a opção
    else:
        print("opção invalida.tente novamente")
    