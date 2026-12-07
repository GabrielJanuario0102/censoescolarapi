from repositories.instituicoesEnsinoRepository import InstituicaoEnsinoRepository

from models.cursoProfissional import CursoProfissionalResponseSchema


class InstituicaoEnsinoCursosService:

    def __init__(self):
        self.instituicao_repository = InstituicaoEnsinoRepository()
        self.response_schema = CursoProfissionalResponseSchema(many=True)

    def findById(self, id):

        instituicao = self.instituicao_repository.findById(id)

        if instituicao is None:
            return None

        cursos = self.instituicao_repository.findCursosByInstituicaoId(id)

        return self.response_schema.dump(cursos)