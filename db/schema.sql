-- Maths AI Team : historique et mémoire des missions (SQLite).
-- AUCUNE donnée d'élève (noms, notes) ne doit être enregistrée ici (règle transversale 10).
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS missions (
    id           TEXT PRIMARY KEY,                 -- ex. 20261209-201800-6eme-divisions
    niveau       TEXT NOT NULL,                    -- 6ème, 5ème, 3ème, 1ère TC
    chapitre     TEXT NOT NULL,
    chapitre_id  TEXT,                             -- id de references/programmes/ (si connu)
    nb_seances   INTEGER,
    options      TEXT NOT NULL DEFAULT '[]',       -- JSON : étapes facultatives retenues
    statut       TEXT NOT NULL DEFAULT 'en_cours' CHECK (statut IN ('en_cours','terminee','abandonnee')),
    creee_le     TEXT NOT NULL,
    maj_le       TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS steps (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    mission_id   TEXT NOT NULL REFERENCES missions(id) ON DELETE CASCADE,
    code         TEXT NOT NULL,
    ordre        INTEGER NOT NULL,
    kind         TEXT NOT NULL CHECK (kind IN ('agent','script','manuel')),
    agent        TEXT,                             -- nom du sous-agent Claude Code
    titre        TEXT NOT NULL,
    depends_on   TEXT NOT NULL DEFAULT '[]',       -- JSON : codes d'étapes
    groupe       TEXT,                             -- étapes d'un même groupe : parallélisables
    gate         TEXT,                             -- script de contrôle obligatoire avant « fait »
    statut       TEXT NOT NULL DEFAULT 'a_faire' CHECK (statut IN ('a_faire','en_cours','fait','bloque')),
    debut_le     TEXT,
    fin_le       TEXT,
    note         TEXT,
    UNIQUE (mission_id, code)
);

CREATE TABLE IF NOT EXISTS artifacts (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    mission_id   TEXT NOT NULL REFERENCES missions(id) ON DELETE CASCADE,
    step_code    TEXT NOT NULL,
    chemin       TEXT NOT NULL,                    -- relatif au dépôt
    sha256       TEXT NOT NULL,
    cree_le      TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS validations (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    mission_id   TEXT NOT NULL REFERENCES missions(id) ON DELETE CASCADE,
    step_code    TEXT NOT NULL,
    script       TEXT NOT NULL,
    fichier      TEXT NOT NULL,
    code_retour  INTEGER NOT NULL,
    sortie       TEXT NOT NULL,
    acceptee     INTEGER NOT NULL DEFAULT 0,       -- 1 si le professeur a validé un avertissement
    cree_le      TEXT NOT NULL
);

-- Mémoire durable : choix du professeur, règles de style confirmées, décisions par chapitre.
CREATE TABLE IF NOT EXISTS memoire (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    niveau       TEXT NOT NULL DEFAULT '',
    chapitre_id  TEXT NOT NULL DEFAULT '',
    cle          TEXT NOT NULL,
    valeur       TEXT NOT NULL,
    source       TEXT NOT NULL DEFAULT '',
    maj_le       TEXT NOT NULL,
    UNIQUE (niveau, chapitre_id, cle)
);

CREATE TABLE IF NOT EXISTS events (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    mission_id   TEXT REFERENCES missions(id) ON DELETE CASCADE,
    quand        TEXT NOT NULL,
    type         TEXT NOT NULL,
    detail       TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_steps_mission ON steps(mission_id, ordre);
CREATE INDEX IF NOT EXISTS idx_events_mission ON events(mission_id, id);
PRAGMA user_version = 1;
