from database import conectar

class Objetivo:
    # Definimos os atributos com =None para dar flexibilidade na hora de instanciar
    def __init__(self, id_objetivo=None, descricao=None):
        self.id_objetivo = id_objetivo
        self.descricao = descricao

    # 1. CREATE (Criar)
    def criar_objetivo(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "INSERT INTO Objetivo (descricao) VALUES (%s)"
        # Usa apenas a descrição, o banco gera o ID automaticamente (AUTO_INCREMENT)
        cursor.execute(sql, (self.descricao,))
        conexao.commit()

        print(f"✅ Objetivo '{self.descricao}' cadastrado com sucesso!")

        cursor.close()
        conexao.close()

    # 2. READ (Ler / Listar)
    @staticmethod
    def listar_objetivos():
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "SELECT id_objetivo, descricao FROM Objetivo"
        cursor.execute(sql)
        dados = cursor.fetchall()

        print(f"\n{'ID':<5} | {'DESCRIÇÃO':<25}")
        print("-" * 33)
        for objetivo in dados:
            print(f"{objetivo[0]:<5} | {objetivo[1]:<25}")

        print(f"\nTotal de objetivos: {len(dados)}")

        cursor.close()
        conexao.close()

    # 3. UPDATE (Atualizar)
    def atualizar_objetivo(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "UPDATE Objetivo SET descricao = %s WHERE id_objetivo = %s"
        cursor.execute(sql, (self.descricao, self.id_objetivo))
        conexao.commit()

        print(f"✅ Objetivo com ID {self.id_objetivo} atualizado para '{self.descricao}' com sucesso!")

        cursor.close()
        conexao.close()

    # 4. DELETE (Deletar)
    def deletar_objetivo(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "DELETE FROM Objetivo WHERE id_objetivo = %s"
        cursor.execute(sql, (self.id_objetivo,))
        conexao.commit()

        print(f"✅ Objetivo com ID {self.id_objetivo} deletado com sucesso!")

        cursor.close()
        conexao.close()