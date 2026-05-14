import sqlite3 as connector #importação do banco

#conexao com o banco
conexao = connector.connect("rad_python.db")
cursor = conexao.cursor()

#tabelas
cursor.execute ("""
CREATE TABLE IF NOT EXISTS Pessoa(
    cpf TEXT PRIMARY KEY,
    nome TEXT NOT NULL,
    nascimento TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Veiculo(
    placa TEXT PRIMARY KEY,
    cor TEXT NOT NULL,
    cpf TEXT
)
""")
conexao.commit()
 
#cadastrar pessoa

def cadastrar_pessoa():
    cpf = input("CPF:")
    nome = input("NOME:")
    nascimento = input("NASCIMENTO:")
    
    try:
        cursor.execute("""
        INSERT INTO Pessoa (cpf, nome, nascimento)
        VALUES (?,?,?)
        """, (cpf, nome, nascimento))
        conexao.commit()
        print("Pessoa cadastrada com sucesso!")
    except ConnectionAbortedError:
        print("Erro ao cadastrar pessoa.")

#cadastrar veiculo
def cadastrar_veiculo():
    placa = input("PLACA:")
    cor = input("COR:")
    cpf = input("CPF do proprietário:")

    try:
        cursor.execute("""
        INSERT INTO Veiculo (placa,cor,cpf)
        VALUES (?,?,?)
        """, (placa, cor, cpf))
        conexao.commit()
        print("Veiculo cadastrado com sucesso!")
    except ConnectionAbortedError:
        print("Erro ao cadastrar veiculo")

#menu

def menu():
    while True:
        print("1 - Cadastrar Pessoa")
        print("2 - Cadastrar Veiculo")
        print("3 - Sair")
        opcao = input("Escolha uma opção:")
        
        if opcao == "1":
            cadastrar_pessoa()
        elif opcao == "2":
            cadastrar_veiculo()
        elif opcao == "3":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamanete.")

if __name__ == "__main__":
    menu()