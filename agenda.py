
lista_contatos=[]

def adicionar_contato(nome_contato, telefone_contato, email_contato, lista_contatos):
    lista_contatos.append({"Nome": nome_contato,"Telefone": telefone_contato,"Email": email_contato,"Favorito": False})
    print(f"O contato '{nome_contato}' foi adicionado com sucesso!")
    return

def ver_contatos(lista_contatos):
    if not lista_contatos:
        print("\nNenhum contato cadastrado.")
        return
    print("\nLista de contatos: ")
    for indice, contato in enumerate(lista_contatos):
        favoritar = "✫" if contato["Favorito"] else " "
        print(f"{indice+1}.{favoritar} Nome: {contato['Nome']}, Telefone: {contato['Telefone']}, Email: {contato['Email']}")
    
def editar_contato (lista_contatos):
    indice_contato = input("Digite o ID do contato que deseja atualizar: ")
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >=0 and indice_contato_ajustado < len(lista_contatos):
        indice_dicionario = input ("""\nQual informação gostaria de alterar?
            1. Nome
            2. Telefone
            3. Email: 
            """)
        if int(indice_dicionario) <= 3 and int(indice_dicionario) > 0:
                indice_dicionario_ajustado = int(indice_dicionario) - 1
                ajuste = input("Digite o ajuste para o contato: ") 
                lista_contatos[indice_contato_ajustado][list(lista_contatos[indice_contato_ajustado].keys())[indice_dicionario_ajustado]] = ajuste
                print("Contato editado com sucesso!")

        else: 
                print("Digite opção válida ")
    else:
        print ("Digite um indice válido ")

def favoritar(lista_contatos):
    indice = input("\nDigite o ID do contato que deseja favoritar: ")
    indice_ajustado = int(indice) - 1
    lista_contatos[indice_ajustado]["Favorito"] = True
    return

def ver_favoritos(lista_contatos):
    contador = 0
    for indice, contato in enumerate(lista_contatos):
        if contato["Favorito"]:
            print(f"\n{indice+1}.✫ Nome: {contato['Nome']}, Telefone: {contato['Telefone']}, Email: {contato['Email']}")
            contador = contador + 1
    if contador == 0:
            print("\nNão há nenhum contato como 'Favorito'.")
    return

def apagar_contato(lista_contatos):
    if not lista_contatos:
        print("\nNenhum contato cadastrado.")
        return
    else:
        indice_deletar = input("Digite o ID que deseja deletar: ")
        indice_deletar_ajustado = int(indice_deletar) - 1
        del lista_contatos [indice_deletar_ajustado]
        print("\nContato deletado com sucesso!")

while True:
    print("\nMenu Agenda:")
    print("1. Ver Contatos")
    print("2. Adicionar Contato")
    print("3. Editar Contato")
    print("4. Favoritar Contato")
    print("5. Ver Favoritos")
    print("6. Apagar Contato")
    print("7. Sair")

    escolha = input("\nEscolha uma opção: ")

    if escolha == "1":
        ver_contatos(lista_contatos)

    elif escolha == "2":
        nome_contato = input("Digite o nome do contato: ")
        telefone = input ("Digite o telefone de contato: ")
        telefone_contato = telefone.replace("(","").replace(")","").replace("-","")
        email_contato = input ("Digite o email de contato: ")
        adicionar_contato(nome_contato, telefone, email_contato, lista_contatos)

    elif escolha == "3":
        ver_contatos(lista_contatos)
        editar_contato(lista_contatos)

    elif escolha == "4":
        ver_contatos(lista_contatos)
        favoritar(lista_contatos)

    elif escolha == "5":
        ver_favoritos(lista_contatos)

    elif escolha == "6":
        ver_contatos(lista_contatos)
        apagar_contato(lista_contatos)

    elif escolha == "7":
        print("\nPrograma encerrado!")
        break

    else:
        print("\nEscolha uma opção válida: ")
