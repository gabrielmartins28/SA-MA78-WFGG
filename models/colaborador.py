from database import conectar

class Colaborador:
    def __init__(self, nome_colaborador=None, email_colaborador=None, telefone_colaborador=None,
                 cargo_funcionario=None, status_funcionario=None, possui_cnh=None, 
                 id_departamento=None, id_gestor=None, id_colaborador=None):
        # Atributos da Classe
        self.id_colaborador = id_colaborador
        self.nome_colaborador = nome_colaborador
        self.email_colaborador = email_colaborador
        self.telefone_colaborador = telefone_colaborador
        self.cargo_funcionario = cargo_funcionario
        self.status_funcionario = status_funcionario
        self.possui_cnh = possui_cnh
        self.id_departamento = id_departamento
        self.id_gestor = id_gestor

    def inserir(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        INSERT INTO colaborador (nome_colaborador, email_colaborador, telefone_colaborador, cargo_funcionario, status_funcionario, possui_cnh, id_departamento, id_gestor)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        valores = (
            self.nome_colaborador, self.email_colaborador, self.telefone_colaborador, 
            self.cargo_funcionario, self.status_funcionario, self.possui_cnh, 
            self.id_departamento, self.id_gestor
        )

        cursor.execute(sql, valores)
        conexao.commit()

        print(f"✅ Colaborador {self.nome_colaborador} inserido com sucesso!")

        cursor.close()
        conexao.close()

    @classmethod
    def listar(cls):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        SELECT id_colaborador, nome_colaborador, cargo_funcionario, email_colaborador, status_funcionario, possui_cnh, id_departamento, id_gestor
        FROM colaborador
        """
        cursor.execute(sql)
        dados = cursor.fetchall()

        print(f"\n{'ID':<5} | {'NOME':<25} | {'CARGO':<20} | {'E-MAIL':<28} | {'STATUS':<10} | {'CNH':<4} | {'DEPTO':<6} | {'GESTOR':<6}")
        print("-" * 130)
        for colaborador in dados:
            id_colaborador, nome, cargo, email, status, possui_cnh, id_departamento, id_gestor = colaborador
            nome_resumido = (nome[:22] + '...') if nome and len(nome) > 22 else (nome or '')
            cargo_resumido = (cargo[:17] + '...') if cargo and len(cargo) > 17 else (cargo or '')
            cnh_str = 'Sim' if possui_cnh else 'Não'
            gestor_str = str(id_gestor) if id_gestor is not None else '-'
            print(f"{id_colaborador:<5} | {nome_resumido:<25} | {cargo_resumido:<20} | {email:<28} | {status:<10} | {cnh_str:<4} | {id_departamento:<6} | {gestor_str:<6}")

        print(f"\nTotal de colaboradores: {len(dados)}")

        cursor.close()
        conexao.close()

    def atualizar(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        UPDATE colaborador
        SET nome_colaborador = %s, cargo_funcionario = %s, email_colaborador = %s
        WHERE id_colaborador = %s
        """
        valores = (self.nome_colaborador, self.cargo_funcionario, self.email_colaborador, self.id_colaborador)

        cursor.execute(sql, valores)
        conexao.commit()

        print(f"✅ Colaborador com ID {self.id_colaborador} atualizado com sucesso!")

        cursor.close()
        conexao.close()

    @classmethod
    def deletar(cls, id_colaborador):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "DELETE FROM colaborador WHERE id_colaborador = %s"
        cursor.execute(sql, (id_colaborador,))
        conexao.commit()

        print(f"✅ Colaborador com ID {id_colaborador} deletado com sucesso!")

        cursor.close()
        conexao.close()

    @classmethod
    def buscar(cls, id_colaborador):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        SELECT id_colaborador, nome_colaborador, cargo_funcionario, email_colaborador, status_funcionario, possui_cnh, id_departamento, id_gestor
        FROM colaborador
        WHERE id_colaborador = %s
        """
        cursor.execute(sql, (id_colaborador,))
        colaborador = cursor.fetchone()

        if colaborador:
            id_colab, nome, cargo, email, status, possui_cnh, id_departamento, id_gestor = colaborador
            cnh_str = 'Sim' if possui_cnh else 'Não'
            gestor_str = str(id_gestor) if id_gestor is not None else '-'
            print(f"\nID: {id_colab}\nNome: {nome}\nCargo: {cargo}\nE-mail: {email}\nStatus: {status}\nPossui CNH: {cnh_str}\nDepartamento ID: {id_departamento}\nID do Gestor: {gestor_str}")
        else:
            print(f"\n❌ Colaborador com ID {id_colaborador} não encontrado.")

        cursor.close()
        conexao.close()