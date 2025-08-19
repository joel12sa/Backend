-- SQL para tabla de usuarios y login básico

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insertar usuario de prueba (ejemplo, usar hash real en producción)
INSERT INTO usuarios (username, password, email)
VALUES ('admin', 'admin123', 'admin@correo.com');