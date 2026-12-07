CREATE TABLE IF NOT EXISTS tb_instituicao_ensino (
    id SERIAL PRIMARY KEY,
    no_entidade TEXT NOT NULL,
    co_entidade INTEGER NOT NULL UNIQUE,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio TEXT NOT NULL,
    co_municipio INTEGER NOT NULL,
    no_mesorregiao TEXT,
    co_mesorregiao INTEGER,
    no_microrregiao TEXT,
    co_microrregiao INTEGER,
    nu_ano_censo INTEGER NOT NULL,
    no_regiao TEXT,
    co_regiao INTEGER,
    qt_mat_bas INTEGER DEFAULT 0,
    qt_mat_inf INTEGER DEFAULT 0,
    qt_mat_fund INTEGER DEFAULT 0,
    qt_mat_med INTEGER DEFAULT 0,
    qt_mat_prof INTEGER DEFAULT 0,
    qt_mat_eja INTEGER DEFAULT 0,
    qt_mat_esp INTEGER DEFAULT 0,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tb_curso_profissional (
    id SERIAL PRIMARY KEY,

    co_curso_educ_profissional INTEGER NOT NULL UNIQUE,
    no_curso_educ_profissional TEXT NOT NULL,

    id_area_curso_profissional INTEGER,
    no_area_curso_profissional TEXT,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tb_oferta_curso (
    id SERIAL PRIMARY KEY,

    instituicao_id INTEGER NOT NULL,
    curso_id INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,

    qt_curso_tec INTEGER DEFAULT 0,
    qt_mat_curso_tec INTEGER DEFAULT 0,

    qt_curso_tec_iftp INTEGER DEFAULT 0,
    qt_mat_curso_tec_iftp INTEGER DEFAULT 0,

    qt_curso_tec_iftp_mt INTEGER DEFAULT 0,
    qt_mat_curso_tec_iftp_mt INTEGER DEFAULT 0,

    qt_curso_tec_iftp_otme INTEGER DEFAULT 0,
    qt_mat_curso_tec_iftp_otme INTEGER DEFAULT 0,

    qt_curso_tec_iftp_oe INTEGER DEFAULT 0,
    qt_mat_curso_tec_iftp_oe INTEGER DEFAULT 0,

    qt_curso_tec_nm INTEGER DEFAULT 0,
    qt_mat_curso_tec_nm INTEGER DEFAULT 0,

    qt_curso_tec_conc INTEGER DEFAULT 0,
    qt_mat_curso_tec_conc INTEGER DEFAULT 0,

    qt_curso_tec_subs INTEGER DEFAULT 0,
    qt_mat_curso_tec_subs INTEGER DEFAULT 0,

    qt_curso_tec_iftp_ct INTEGER DEFAULT 0,
    qt_mat_curso_tec_iftp_ct INTEGER DEFAULT 0,

    qt_curso_tec_eja INTEGER DEFAULT 0,
    qt_mat_curso_tec_eja INTEGER DEFAULT 0,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP,

    FOREIGN KEY (instituicao_id)
        REFERENCES tb_instituicao_ensino(id)
        ON DELETE RESTRICT,

    FOREIGN KEY (curso_id)
        REFERENCES tb_curso_profissional(id)
        ON DELETE RESTRICT,

    UNIQUE (instituicao_id, curso_id, nu_ano_censo)
);

CREATE TABLE IF NOT EXISTS tb_usuario (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    cpf VARCHAR(11) NOT NULL UNIQUE,
    nascimento DATE NOT NULL,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP
);