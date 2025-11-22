CREATE TABLE IF NOT EXISTS leads (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255),
    correo VARCHAR(255) UNIQUE,
    telefono VARCHAR(20),
    interes VARCHAR(255),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- INSERT EXAMPLES
INSERT INTO leads (nombre, correo, telefono, interes)
VALUES ('Juan Perez','juan@gmail.com','123456789','Consultoría');

-- SELECT
SELECT * FROM leads;

-- UPDATE
UPDATE leads SET telefono='987654321' WHERE id=1;

-- DELETE
DELETE FROM leads WHERE id=1;

