from flask_restful import Api

from controllers.indexController import IndexResource, HealthResource
from controllers.instituicaoEnsinoController import InstituicoesResource, InstituicaoResource
from controllers.InstituicaoEnsinoCursosController import InstituicaoEnsinoCursosController

api = Api(prefix='/v1')
api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(InstituicaoEnsinoCursosController,"/instituicoesensino/<int:id>/cursos")