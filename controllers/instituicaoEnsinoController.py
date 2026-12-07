
from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from psycopg2 import Error as DatabaseError

from services.instituicaoEnsinoService import InstituicaoEnsinoService
from models.instituicaoEnsino import InstituicaoEnsinoSchema
from models.paginacao import PaginacaoSchema
from helpers.loggers import logger


instituicaoEnsinoSchema = InstituicaoEnsinoSchema()
paginacao_schema = PaginacaoSchema()


class InstituicoesResource(Resource):

    def get(self):
        try:
            params = paginacao_schema.load(request.args)

            page = params["page"]
            per_page = params["per_page"]

            logger.info(
                f"Listando instituições - página {page}, "
                f"{per_page} registros"
            )

            resultado = InstituicaoEnsinoService().getAll(
                page,
                per_page
            )

            return resultado, 200

        except ValidationError as err:
            return {
                "erro": "Parâmetros de paginação inválidos",
                "campos": err.messages
            }, 400

        except DatabaseError:
            logger.exception("Erro ao acessar o banco de dados")
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500

    def post(self):
        try:
            dados = request.get_json(silent=True)

            if not isinstance(dados, dict):
                return {
                    "mensagem": "Envie um JSON válido no corpo da requisição"
                }, 400

            dados = instituicaoEnsinoSchema.load(dados)

            item = InstituicaoEnsinoService().insert(dados)

            return item, 201

        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages
            }, 400

        except DatabaseError:
            logger.exception("Erro ao acessar o banco de dados")
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500


class InstituicaoResource(Resource):

    def get(self, id):
        try:
            item = InstituicaoEnsinoService().getById(id)

            if item is None:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, 404

            return item, 200

        except DatabaseError:
            logger.exception("Erro ao acessar o banco de dados")
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500

    def put(self, id):
        try:
            dados = request.get_json(silent=True)

            if not isinstance(dados, dict):
                return {
                    "mensagem": "Envie um JSON válido no corpo da requisição"
                }, 400

            dados = instituicaoEnsinoSchema.load(dados)

            item = InstituicaoEnsinoService().update(id, dados)

            if item is None:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, 404

            return item, 200

        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages
            }, 400

        except DatabaseError:
            logger.exception("Erro ao acessar o banco de dados")
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500

    def delete(self, id):
        try:
            removida = InstituicaoEnsinoService().delete(id)

            if not removida:
                return {
                    "mensagem": "Instituição de ensino não encontrada"
                }, 404

            return "", 204

        except DatabaseError:
            logger.exception("Erro ao acessar o banco de dados")
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500
