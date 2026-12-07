from datetime import datetime

from marshmallow import Schema, fields, validate


class CursoProfissional:

    def __init__(
        self,
        id: int | None,
        co_curso_educ_profissional: int,
        no_curso_educ_profissional: str,
        id_area_curso_profissional: int | None,
        no_area_curso_profissional: str | None,
        created_at: datetime | None,
        deleted_at: datetime | None
    ):
        self.id = id
        self.co_curso_educ_profissional = co_curso_educ_profissional
        self.no_curso_educ_profissional = no_curso_educ_profissional
        self.id_area_curso_profissional = id_area_curso_profissional
        self.no_area_curso_profissional = no_area_curso_profissional
        self.created_at = created_at
        self.deleted_at = deleted_at

    def __str__(self):
        return (
            "<Curso Profissional>\n"
            "========================================\n"
            f"ID:              {self.id}\n"
            f"Código do curso: {self.co_curso_educ_profissional}\n"
            f"Nome do curso:   {self.no_curso_educ_profissional}\n"
            f"Código da área:  {self.id_area_curso_profissional}\n"
            f"Nome da área:    {self.no_area_curso_profissional}\n"
            f"Criado em:       {self.created_at}\n"
            f"Deletado em:     {self.deleted_at}\n"
            "========================================"
        )

    def to_dict(self):
        return {
            "id": self.id,
            "co_curso_educ_profissional": self.co_curso_educ_profissional,
            "no_curso_educ_profissional": self.no_curso_educ_profissional,
            "id_area_curso_profissional": self.id_area_curso_profissional,
            "no_area_curso_profissional": self.no_area_curso_profissional,
            "created_at": self.created_at,
            "deleted_at": self.deleted_at
        }

    @classmethod
    def from_dict(cls, dados: dict):
        return cls(
            id=dados.get("id"),
            co_curso_educ_profissional=dados.get(
                "co_curso_educ_profissional"
            ),
            no_curso_educ_profissional=dados.get(
                "no_curso_educ_profissional"
            ),
            id_area_curso_profissional=dados.get(
                "id_area_curso_profissional"
            ),
            no_area_curso_profissional=dados.get(
                "no_area_curso_profissional"
            ),
            created_at=dados.get("created_at"),
            deleted_at=dados.get("deleted_at")
        )

    @classmethod
    def from_tuple(cls, dados: tuple):
        created_at = dados[5]
        deleted_at = dados[6]

        if isinstance(created_at, str):
            created_at = datetime.fromisoformat(created_at)

        if isinstance(deleted_at, str):
            deleted_at = datetime.fromisoformat(deleted_at)

        return cls(
            id=dados[0],
            co_curso_educ_profissional=dados[1],
            no_curso_educ_profissional=dados[2],
            id_area_curso_profissional=dados[3],
            no_area_curso_profissional=dados[4],
            created_at=created_at,
            deleted_at=deleted_at
        )


class CursoProfissionalSchema(Schema):

    co_curso_educ_profissional = fields.Int(
        required=True,
        validate=validate.Range(
            min=0
        )
    )

    no_curso_educ_profissional = fields.Str(
        required=True,
        validate=validate.Length(
            min=1,
            max=255
        )
    )

    id_area_curso_profissional = fields.Int(
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    no_area_curso_profissional = fields.Str(
        allow_none=True,
        validate=validate.Length(
            max=255
        )
    )


class CursoProfissionalResponseSchema(Schema):

    id = fields.Int()

    co_curso_educ_profissional = fields.Int()

    no_curso_educ_profissional = fields.Str()

    id_area_curso_profissional = fields.Int(
        allow_none=True
    )

    no_area_curso_profissional = fields.Str(
        allow_none=True
    )

    created_at = fields.DateTime(
        allow_none=True
    )

    deleted_at = fields.DateTime(
        allow_none=True
    )