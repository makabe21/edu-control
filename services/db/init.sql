CREATE DATABASE IF NOT EXISTS educontrol;

USE educontrol;

CREATE TABLE usuarios(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL
);

CREATE TABLE cursos(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    cupo INT NOT NULL,
    creador_id INT,

    CONSTRAINT fk_creador
    FOREIGN KEY(creador_id)
    REFERENCES usuarios(id)
    ON DELETE SET NULL
);

CREATE TABLE inscripciones(
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    curso_id INT NOT NULL,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_usuario
    FOREIGN KEY(usuario_id)
    REFERENCES usuarios(id)
    ON DELETE CASCADE,

    CONSTRAINT fk_curso
    FOREIGN KEY(curso_id)
    REFERENCES cursos(id)
    ON DELETE CASCADE
);
INSERT INTO usuarios(
    nombre,
    email,
    password,
    rol
)
VALUES(
    'Administrador',
    'admin@educontrol.com',
    '$2b$12$EjemploHashTemporal',
    'admin'
);