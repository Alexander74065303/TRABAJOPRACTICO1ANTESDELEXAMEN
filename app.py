import sqlite3

conn = sqlite3.connect("practica_emergentes.db")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS cursos (
    id INTEGER PRIMARY KEY,
    descripcion TEXT NOT NULL,
    horas INTEGER NOT NULL
    );
"""
)

# Insertar un curso de ejemplo si no existe
conn.execute(
    """
    INSERT OR IGNORE INTO cursos (descripcion, horas)
    VALUES ('JAVA PRINCIPIANTES', 20);
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    );
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS inscripciones (
        id INTEGER PRIMARY KEY,
        id_estudiante INTEGER NOT NULL,
        id_curso INTEGER NOT NULL,
        fecha_inscripcion TEXT NOT NULL,
        FOREIGN KEY (id_estudiante) REFERENCES estudiantes(id),
        FOREIGN KEY (id_curso) REFERENCES cursos(id)
    );
    """
)

conn.execute(
    """
    INSERT INTO estudiantes (nombre, apellidos, fecha_nacimiento)
    VALUES ('Juan', 'Perez', '2000-01-01'),
           ('Maria', 'Gomez', '1999-05-15'),
           ('Carlos', 'Lopez', '2001-09-30');
    """
)

# CORREGIDO: usar fecha_inscripcion en lugar de fecha
conn.execute(
    """
    INSERT INTO inscripciones (fecha_inscripcion, id_estudiante, id_curso)
    VALUES ('2024-06-01', 1, 1),
           ('2024-06-02', 2, 1);
    """
)

print("\nCursos:")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)

print("\nEstudiantes:")
cursor = conn.execute("SELECT * FROM estudiantes")
for fila in cursor:
    print(fila)

print("\nInscripciones:")
cursor = conn.execute("SELECT * FROM inscripciones")
for fila in cursor:
    print(fila)

conn.commit()
conn.close()