from helpers.database.paginacao import Paginacao


from helpers.database import get_db_connection
from models.instituicaoEnsino import InstituicaoEnsino


class InstituicoesEnsinoRepository:

    def findAll(self, paginacao: Paginacao):
        conn = None
        cursor = None

        try:

            offset = (paginacao.pagina - 1) * paginacao.por_pagina

            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                SELECT *
                FROM tb_instituicao_ensino
                WHERE deleted_at IS NULL
                ORDER BY id
                LIMIT %s OFFSET %s
            """

            cursor.execute(sql, (paginacao.por_pagina, offset))
            dataset = cursor.fetchall()

            return [
                InstituicaoEnsino.from_tuple(row)
                for row in dataset
            ]

        except Exception as e:
            print(f"Erro no findAll: {e}")
            return []
        
    def findById(self, id: int):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                SELECT *
                FROM tb_instituicao_ensino
                WHERE id = %s
                AND deleted_at IS NULL
            """

            cursor.execute(sql, (int(id),))
            data = cursor.fetchone()

            if data is not None:
                return InstituicaoEnsino.from_tuple(data)

            return None

        except Exception as e:
            print(f"Erro no findById: {e}")
            return None

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def insert(self, instituicao: InstituicaoEnsino):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO tb_instituicao_ensino (
                    no_entidade,
                    co_entidade,
                    no_uf,
                    sg_uf,
                    co_uf,
                    no_municipio,
                    co_municipio,
                    no_mesorregiao,
                    co_mesorregiao,
                    no_microrregiao,
                    co_microrregiao,
                    nu_ano_censo,
                    no_regiao,
                    co_regiao,
                    qt_mat_bas,
                    qt_mat_inf,
                    qt_mat_fund,
                    qt_mat_med,
                    qt_mat_prof,
                    qt_mat_eja,
                    qt_mat_esp
                )
                VALUES (
                    %(no_entidade)s,
                    %(co_entidade)s,
                    %(no_uf)s,
                    %(sg_uf)s,
                    %(co_uf)s,
                    %(no_municipio)s,
                    %(co_municipio)s,
                    %(no_mesorregiao)s,
                    %(co_mesorregiao)s,
                    %(no_microrregiao)s,
                    %(co_microrregiao)s,
                    %(nu_ano_censo)s,
                    %(no_regiao)s,
                    %(co_regiao)s,
                    %(qt_mat_bas)s,
                    %(qt_mat_inf)s,
                    %(qt_mat_fund)s,
                    %(qt_mat_med)s,
                    %(qt_mat_prof)s,
                    %(qt_mat_eja)s,
                    %(qt_mat_esp)s
                )
                RETURNING *
            """

            cursor.execute(sql, instituicao.to_dict())

            dataset = cursor.fetchone()

            conn.commit()

            if dataset is not None:
                return InstituicaoEnsino.from_tuple(dataset)

            return None

        except Exception as e:
            if conn is not None:
                conn.rollback()

            print(f"Erro no insert: {e}")
            return None

    def update(self, instituicao: InstituicaoEnsino):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                UPDATE tb_instituicao_ensino
                SET
                    no_entidade = %(no_entidade)s,
                    co_entidade = %(co_entidade)s,
                    no_uf = %(no_uf)s,
                    sg_uf = %(sg_uf)s,
                    co_uf = %(co_uf)s,
                    no_municipio = %(no_municipio)s,
                    co_municipio = %(co_municipio)s,
                    co_mesorregiao = %(co_mesorregiao)s,
                    no_mesorregiao = %(no_mesorregiao)s,
                    no_microrregiao = %(no_microrregiao)s,
                    co_microrregiao = %(co_microrregiao)s,
                    nu_ano_censo = %(nu_ano_censo)s,
                    no_regiao = %(no_regiao)s,
                    co_regiao = %(co_regiao)s,
                    qt_mat_bas = %(qt_mat_bas)s,
                    qt_mat_inf = %(qt_mat_inf)s,
                    qt_mat_fund = %(qt_mat_fund)s,
                    qt_mat_med = %(qt_mat_med)s,
                    qt_mat_prof = %(qt_mat_prof)s,
                    qt_mat_eja = %(qt_mat_eja)s,
                    qt_mat_esp = %(qt_mat_esp)s
                WHERE id = %(id)s
                AND deleted_at IS NULL
                RETURNING *
            """

            cursor.execute(sql, instituicao.to_dict())

            dataset = cursor.fetchone()

            conn.commit()

            if dataset is not None:
                return InstituicaoEnsino.from_tuple(dataset)

            return None

        except Exception as e:
            if conn is not None:
                conn.rollback()

            print(f"Erro no update de Instituicao: {e}")
            return None

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def delete(self, id: int):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                UPDATE tb_instituicao_ensino
                SET deleted_at = CURRENT_TIMESTAMP
                WHERE id = %s
                AND deleted_at IS NULL
                RETURNING id
            """

            cursor.execute(sql, (int(id),))

            dataset = cursor.fetchone()

            conn.commit()

            return dataset is not None

        except Exception as e:
            if conn is not None:
                conn.rollback()

            print(f"Erro ao deletar: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def test(self):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            print("Encoding:", conn.encoding)

            cursor.execute("SELECT 1")
            print("Resultado:", cursor.fetchone())

        except Exception as e:
            print(f"Erro no teste de conexão: {e}")

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()
