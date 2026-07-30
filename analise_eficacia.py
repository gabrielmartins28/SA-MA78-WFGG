from database import conectar

class AnaliseEficacia:
    def __init__(self, data_analise=None, id_viagem=None, id_colaborador=None, 
                 indicador_sucesso=None, observacao_colaborador=None, id_analise=None):
        # Atributos da Classe
        self.id_analise = id_analise
        self.data_analise = data_analise
        self.id_viagem = id_viagem
        self.id_colaborador = id_colaborador
        self.indicador_sucesso = indicador_sucesso
        self.observacao_colaborador = observacao_colaborador

    def cadastrar(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        INSERT INTO analise_eficacia_viagem (data_analise, id_viagem, id_colaborador, indicador_sucesso, observacao_colaborador)
        VALUES (%s, %s, %s, %s, %s)
        """
        valores = (self.data_analise, self.id_viagem, self.id_colaborador, self.indicador_sucesso, self.observacao_colaborador)

        cursor.execute(sql, valores)
        conexao.commit()

        print("✅ Análise de eficácia cadastrada!")

        cursor.close()
        conexao.close()

    @classmethod
    def listar(cls):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "SELECT id_analise, data_analise, id_viagem, id_colaborador, indicador_sucesso, observacao_colaborador FROM analise_eficacia_viagem"
        cursor.execute(sql)
        dados = cursor.fetchall()

        print(f"\n{'ID':<5} | {'DATA':<12} | {'ID VIAGEM':<10} | {'ID COLAB':<10} | {'IND. SUCESSO':<13} | {'OBSERVAÇÃO':<40}")
        print("-" * 100)
        for analise in dados:
            id_analise, data, id_viagem, id_colab, indicador, obs = analise
            data_str = data.strftime('%d/%m/%Y') if data and hasattr(data, 'strftime') else str(data or '')
            obs_resumida = (obs[:37] + '...') if obs and len(obs) > 37 else (obs or '')
            
            print(f"{id_analise:<5} | {data_str:<12} | {id_viagem:<10} | {id_colab:<10} | {indicador:<13} | {obs_resumida:<40}")

        print("\nConsulta de análises de eficácia finalizada.")

        cursor.close()
        conexao.close()

    def atualizar(self):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        UPDATE analise_eficacia_viagem 
        SET data_analise = %s, id_viagem = %s, id_colaborador = %s, indicador_sucesso = %s, observacao_colaborador = %s 
        WHERE id_analise = %s
        """
        valores = (self.data_analise, self.id_viagem, self.id_colaborador, self.indicador_sucesso, self.observacao_colaborador, self.id_analise)

        cursor.execute(sql, valores)
        conexao.commit()

        print(f"✅ Análise ID {self.id_analise} atualizada com sucesso.")

        cursor.close()
        conexao.close()

    @classmethod
    def deletar(cls, id_analise):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "DELETE FROM analise_eficacia_viagem WHERE id_analise = %s"
        cursor.execute(sql, (id_analise,))
        conexao.commit()

        print(f"✅ Análise ID {id_analise} deletada.")

        cursor.close()
        conexao.close()

    @classmethod
    def buscar(cls, id_analise):
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "SELECT id_analise, data_analise, id_viagem, id_colaborador, indicador_sucesso, observacao_colaborador FROM analise_eficacia_viagem WHERE id_analise = %s"
        cursor.execute(sql, (id_analise,))
        analise = cursor.fetchone()

        if analise:
            id_analise, data, id_viagem, id_colab, indicador, obs = analise
            data_str = data.strftime('%d/%m/%Y') if data and hasattr(data, 'strftime') else str(data or '')
            obs_resumida = (obs[:37] + '...') if obs and len(obs) > 37 else (obs or '')
            print(f"\n{'ID':<5} | {'DATA':<12} | {'ID VIAGEM':<10} | {'ID COLAB':<10} | {'IND. SUCESSO':<13} | {'OBSERVAÇÃO':<40}")
            print("-" * 100)
            print(f"{id_analise:<5} | {data_str:<12} | {id_viagem:<10} | {id_colab:<10} | {indicador:<13} | {obs_resumida:<40}")
        else:
            print(f"❌ Análise ID {id_analise} não encontrada.")

        cursor.close()
        conexao.close()
        return analise