import sqlite3

# Função para conectar ao banco de dados (ou criar se não existir)


def conectar():
    conexao = sqlite3.connect("meu_banco.db")
    return conexao

# Função para criar a tabela


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            email TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()


# Testando se a tabela é criada
if __name__ == "__main__":
    criar_tabela()
    print("Tabela criada com sucesso!")

# Função para inserir um usuário


def inserir_usuario(nome, idade, email):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO usuarios (nome, idade, email) VALUES (?, ?, ?)",
        (nome, idade, email)
    )
    conexao.commit()
    conexao.close()
    print(f"✅ Usuário '{nome}' inserido com sucesso!")


if __name__ == "__main__":
    criar_tabela()

    # Teste de inserção
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    email = input("Digite o email: ")

    inserir_usuario(nome, idade, email)


def atualizar_usuario(id_usuario, novo_nome, nova_idade, novo_email):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE usuarios 
        SET nome = ?, idade = ?, email = ? 
        WHERE id = ?
    """, (novo_nome, nova_idade, novo_email, id_usuario))
    conexao.commit()
    conexao.close()
    print("✅ Usuário atualizado com sucesso!")

# Função para deletar usuário


def deletar_usuario():
    listar_usuarios()  # mostra os usuários para o usuário escolher
    try:
        id_usuario = int(input("Digite o ID do usuário que deseja excluir: "))
    except ValueError:
        print("⚠️ Digite um número válido.")
        return

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id_usuario,))
    conexao.commit()
    conexao.close()
    print("✅ Usuário excluído com sucesso!")

# Função para listar usuários


def listar_usuarios():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conexao.close()

    if usuarios:
        print("\n=== Lista de Usuários ===")
        for u in usuarios:
            print(f"ID: {u[0]} | Nome: {u[1]} | Idade: {u[2]} | Email: {u[3]}")
    else:
        print("⚠️ Nenhum usuário encontrado.")


if __name__ == "__main__":
    criar_tabela()

    while True:
        print("\n=== MENU ===")
        print("1 - Inserir usuário")
        print("2 - Listar usuários")
        print("3 - atualizar usuario")
        print("4 - deletar usuario")
        print("5 - sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome: ")
            idade = int(input("Digite a idade: "))
            email = input("Digite o email: ")
            inserir_usuario(nome, idade, email)

        elif opcao == "2":
            listar_usuarios()

        elif opcao == "5":
            print("Saindo... 👋")
            break

        elif opcao == "3":
            listar_usuarios()
            id_usuario = int(
                input("Digite o ID do usuário que deseja atualizar: "))
            novo_nome = input("Digite o novo nome: ")
            nova_idade = int(input("Digite a nova idade: "))
            novo_email = input("Digite o novo email: ")
            atualizar_usuario(id_usuario, novo_nome, nova_idade, novo_email)

        elif opcao == "4":
            deletar_usuario()

        else:
            print("Opção inválida! Tente novamente.")
