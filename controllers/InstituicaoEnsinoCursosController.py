from flask_restful import Resource
from psycopg2 import Error as DatabaseError

from services.instituicaoEnsinoCursosService import InstituicaoEnsinoCursosService
from helpers.loggers import logger


class InstituicaoEnsinoCursosController(Resource):

    def get(self, id):
        try:
            logger.info(
                f"Listando cursos da instituição de ensino - ID {id}"
            )

            cursos = InstituicaoEnsinoCursosService().findById(id)

            if cursos is None:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, 404

            return cursos, 200

        except DatabaseError:
            logger.exception("Erro ao acessar o banco de dados")
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500