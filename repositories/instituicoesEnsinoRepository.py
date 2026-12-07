
from helpers.database import get_db_connection
from models.instituicaoEnsino import InstituicaoEnsino
from models.cursoProfissional import CursoProfissional

class InstituicaoEnsinoRepository:

    def findAll(self, page, per_page):
        conn = None
        cursor = None

        try:
            offset = (page - 1) * per_page

            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                SELECT *
                FROM tb_instituicao_ensino
                WHERE deleted_at IS NULL
                ORDER BY id
                LIMIT %s OFFSET %s
            """

            cursor.execute(sql, (per_page, offset))
            dataset = cursor.fetchall()

            return [
                InstituicaoEnsino.from_tuple(row)
                for row in dataset
            ]

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def findById(self, id):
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

            cursor.execute(sql, (id,))
            row = cursor.fetchone()

            if row is None:
                return None

            return InstituicaoEnsino.from_tuple(row)

        finally:
            if cursor is not None:
                cursor.close()

    def insert(self, dados):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO tb_instituicao_ensino (
                    nome
                )
                VALUES (%s)
                RETURNING *
            """

            cursor.execute(sql, (
                dados["nome"],
            ))

            row = cursor.fetchone()
            conn.commit()

            return InstituicaoEnsino.from_tuple(row)

        except Exception:
            if conn is not None:
                conn.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def update(self, id, dados):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                UPDATE tb_instituicao_ensino
                SET nome = %s
                WHERE id = %s
                AND deleted_at IS NULL
                RETURNING *
            """

            cursor.execute(sql, (
                dados["nome"],
                id
            ))

            row = cursor.fetchone()
            conn.commit()

            if row is None:
                return None

            return InstituicaoEnsino.from_tuple(row)

        except Exception:
            if conn is not None:
                conn.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def delete(self, id):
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

            cursor.execute(sql, (id,))
            row = cursor.fetchone()

            conn.commit()

            return row is not None

        except Exception:
            if conn is not None:
                conn.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()

    def findCursosByInstituicaoId(self, id):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            sql = """
                SELECT c.*
                FROM tb_curso_profissional c
                JOIN tb_oferta_curso o
                    ON o.curso_id = c.id
                JOIN tb_instituicao_ensino i
                    ON i.id = o.instituicao_id
                WHERE i.id = %s
                    AND i.deleted_at IS NULL
                    AND c.deleted_at IS NULL
                    AND o.deleted_at IS NULL
                ORDER BY c.no_curso_educ_profissional
            """

            cursor.execute(sql, (id,))
            rows = cursor.fetchall()

            return [
                CursoProfissional.from_tuple(row)
                for row in rows
            ]

        finally:
            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()