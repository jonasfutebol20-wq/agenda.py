# Lista que vai armazenar todos os contatos
agenda = []

# Função para exibir todos os contatos
def mostrar_contatos():
    if not agenda:
        print("Agenda vazia.")
    else:
        for i, contato in enumerate(agenda):
            fav = "⭐" if contato.get("favorito") else ""
            print(f"{i} - {contato['nome']} ({contato['telefone']}) {fav}")

# Passo 2: Adicionar contatos

    
def adicionar_contato():
  nome = input("Nome:  ")
  telefone = input("Telefone:  ")
  contato = {
        "nome": nome,
        "telefone": telefone,
        "favorito": False
    }
  agenda.append(contato)
print(f"Contato {'nome'} adicionado com sucesso!")

# Passo 3: Editar um contato


def editar_contato():
    mostrar_contatos()
    indice = int(input("Escolha o índice do contato que quer editar: "))
    
    if 0 <= indice < len(agenda):
        nome = input("Novo nome: ")
        telefone = input("Novo telefone: ")
        agenda[indice]["nome"] = nome
        agenda[indice]["telefone"] = telefone
        print("Contato atualizado!")
    else:
        print("Índice inválido!")

# Passo 4: Deletar um contato

def deletar_contato():
    mostrar_contatos()
    indice = int(input("Escolha o índice do contato que quer deletar: "))
    
    if 0 <= indice < len(agenda):
        contato = agenda.pop(indice)
        print(f"Contato {contato['nome']} deletado!")
    else:
        print("Índice inválido!")

# Passo 5: Marcar/Desmarcar como favorito

def favoritar_contato():
    mostrar_contatos()
    indice = int(input("Escolha o índice do contato para favoritar/desfavoritar: "))
    
    if 0 <= indice < len(agenda):
        agenda[indice]["favorito"] = not agenda[indice]["favorito"]
        status = "favorito" if agenda[indice]["favorito"] else "não favorito"
        print(f"Contato {agenda[indice]['nome']} agora é {status}.")
    else:
        print("Índice inválido!")

# Passo 6: Menu principal

def menu():
    while True:
        print("\n=== AGENDA ===")
        print("1 - Mostrar contatos")
        print("2 - Adicionar contato")
        print("3 - Editar contato")
        print("4 - Deletar contato")
        print("5 - Favoritar/desfavoritar contato")
        print("0 - Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao ==  "1":
            mostrar_contatos()
        elif opcao == "2":
            adicionar_contato()
        elif opcao == "3":
            editar_contato()
        elif opcao == "4":
            deletar_contato()
        elif opcao == "5":
            favoritar_contato()
        elif opcao == "0":
            print("Saindo da agenda...")
            break
        else:
            print("Opção inválida!")


# Passo 7: Executar o programa

 # Executa o menu

menu()