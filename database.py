import sqlite3
from pathlib import Path


# La base de datos se creará en la misma carpeta del proyecto.
RUTA_BD = Path(__file__).resolve().parent / "consultorio.db"


def obtener_conexion():
    """
    Crea y devuelve una conexión con la base de datos.
    También activa el uso de llaves foráneas.
    """
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def crear_base_datos():
    """
    Crea las tablas necesarias para el sistema:
    pacientes, citas, expedientes y tratamientos.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # Tabla de pacientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (
            id_paciente INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido_paterno TEXT NOT NULL,
            apellido_materno TEXT,
            fecha_nacimiento TEXT,
            sexo TEXT,
            telefono TEXT NOT NULL,
            correo TEXT,
            direccion TEXT,
            alergias TEXT,
            fecha_registro TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tabla de citas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citas (
            id_cita INTEGER PRIMARY KEY AUTOINCREMENT,
            id_paciente INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            medico TEXT NOT NULL,
            motivo TEXT NOT NULL,
            estado TEXT NOT NULL DEFAULT 'Programada',
            observaciones TEXT,

            FOREIGN KEY (id_paciente)
                REFERENCES pacientes(id_paciente)
                ON UPDATE CASCADE
                ON DELETE RESTRICT,

            UNIQUE (fecha, hora, medico)
        )
    """)

    # Tabla de expedientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expedientes (
            id_expediente INTEGER PRIMARY KEY AUTOINCREMENT,
            id_paciente INTEGER NOT NULL UNIQUE,
            antecedentes TEXT,
            padecimientos TEXT,
            alergias TEXT,
            medicamentos_actuales TEXT,
            notas_generales TEXT,
            fecha_actualizacion TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (id_paciente)
                REFERENCES pacientes(id_paciente)
                ON UPDATE CASCADE
                ON DELETE CASCADE
        )
    """)

    # Tabla de tratamientos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tratamientos (
            id_tratamiento INTEGER PRIMARY KEY AUTOINCREMENT,
            id_expediente INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            diagnostico TEXT NOT NULL,
            tratamiento TEXT NOT NULL,
            medicamento TEXT,
            dosis TEXT,
            frecuencia TEXT,
            duracion TEXT,
            indicaciones TEXT,
            medico TEXT NOT NULL,

            FOREIGN KEY (id_expediente)
                REFERENCES expedientes(id_expediente)
                ON UPDATE CASCADE
                ON DELETE CASCADE
        )
    """)

    conexion.commit()
    conexion.close()

    print("Base de datos creada correctamente.")
    print(f"Ubicación: {RUTA_BD}")


# -------------------------------
# FUNCIONES PARA PACIENTES
# -------------------------------

def registrar_paciente(
    nombre,
    apellido_paterno,
    apellido_materno,
    fecha_nacimiento,
    sexo,
    telefono,
    correo,
    direccion,
    alergias
):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO pacientes (
            nombre,
            apellido_paterno,
            apellido_materno,
            fecha_nacimiento,
            sexo,
            telefono,
            correo,
            direccion,
            alergias
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        nombre,
        apellido_paterno,
        apellido_materno,
        fecha_nacimiento,
        sexo,
        telefono,
        correo,
        direccion,
        alergias
    ))

    id_paciente = cursor.lastrowid

    # Se crea automáticamente un expediente vacío.
    cursor.execute("""
        INSERT INTO expedientes (id_paciente)
        VALUES (?)
    """, (id_paciente,))

    conexion.commit()
    conexion.close()

    return id_paciente


def consultar_pacientes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM pacientes
        ORDER BY apellido_paterno, apellido_materno, nombre
    """)

    pacientes = cursor.fetchall()
    conexion.close()

    return pacientes


def buscar_paciente(texto):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    texto_busqueda = f"%{texto}%"

    cursor.execute("""
        SELECT *
        FROM pacientes
        WHERE nombre LIKE ?
           OR apellido_paterno LIKE ?
           OR apellido_materno LIKE ?
           OR telefono LIKE ?
        ORDER BY apellido_paterno, nombre
    """, (
        texto_busqueda,
        texto_busqueda,
        texto_busqueda,
        texto_busqueda
    ))

    pacientes = cursor.fetchall()
    conexion.close()

    return pacientes


def obtener_paciente(id_paciente):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM pacientes
        WHERE id_paciente = ?
    """, (id_paciente,))

    paciente = cursor.fetchone()
    conexion.close()

    return paciente


def actualizar_paciente(
    id_paciente,
    nombre,
    apellido_paterno,
    apellido_materno,
    fecha_nacimiento,
    sexo,
    telefono,
    correo,
    direccion,
    alergias
):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE pacientes
        SET nombre = ?,
            apellido_paterno = ?,
            apellido_materno = ?,
            fecha_nacimiento = ?,
            sexo = ?,
            telefono = ?,
            correo = ?,
            direccion = ?,
            alergias = ?
        WHERE id_paciente = ?
    """, (
        nombre,
        apellido_paterno,
        apellido_materno,
        fecha_nacimiento,
        sexo,
        telefono,
        correo,
        direccion,
        alergias,
        id_paciente
    ))

    conexion.commit()
    conexion.close()


# -------------------------------
# FUNCIONES PARA CITAS
# -------------------------------

def registrar_cita(
    id_paciente,
    fecha,
    hora,
    medico,
    motivo,
    observaciones=""
):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO citas (
                id_paciente,
                fecha,
                hora,
                medico,
                motivo,
                observaciones
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            id_paciente,
            fecha,
            hora,
            medico,
            motivo,
            observaciones
        ))

        conexion.commit()
        return True, "Cita registrada correctamente."

    except sqlite3.IntegrityError as error:
        conexion.rollback()

        if "UNIQUE constraint failed" in str(error):
            return False, (
                "Ya existe una cita para ese médico "
                "en la misma fecha y hora."
            )

        return False, f"No se pudo registrar la cita: {error}"

    finally:
        conexion.close()


def consultar_citas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            citas.id_cita,
            citas.fecha,
            citas.hora,
            citas.medico,
            citas.motivo,
            citas.estado,
            citas.observaciones,
            pacientes.id_paciente,
            pacientes.nombre,
            pacientes.apellido_paterno,
            pacientes.apellido_materno
        FROM citas
        INNER JOIN pacientes
            ON citas.id_paciente = pacientes.id_paciente
        ORDER BY citas.fecha, citas.hora
    """)

    citas = cursor.fetchall()
    conexion.close()

    return citas


def consultar_citas_por_fecha(fecha):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            citas.id_cita,
            citas.fecha,
            citas.hora,
            citas.medico,
            citas.motivo,
            citas.estado,
            pacientes.nombre,
            pacientes.apellido_paterno,
            pacientes.apellido_materno
        FROM citas
        INNER JOIN pacientes
            ON citas.id_paciente = pacientes.id_paciente
        WHERE citas.fecha = ?
        ORDER BY citas.hora
    """, (fecha,))

    citas = cursor.fetchall()
    conexion.close()

    return citas


def cambiar_estado_cita(id_cita, estado):
    estados_permitidos = {
        "Programada",
        "Confirmada",
        "Atendida",
        "Cancelada"
    }

    if estado not in estados_permitidos:
        raise ValueError("El estado de la cita no es válido.")

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE citas
        SET estado = ?
        WHERE id_cita = ?
    """, (estado, id_cita))

    conexion.commit()
    conexion.close()


def eliminar_cita(id_cita):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM citas
        WHERE id_cita = ?
    """, (id_cita,))

    conexion.commit()
    conexion.close()


# -------------------------------
# FUNCIONES PARA EXPEDIENTES
# -------------------------------

def obtener_expediente(id_paciente):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            expedientes.*,
            pacientes.nombre,
            pacientes.apellido_paterno,
            pacientes.apellido_materno,
            pacientes.fecha_nacimiento,
            pacientes.telefono
        FROM expedientes
        INNER JOIN pacientes
            ON expedientes.id_paciente = pacientes.id_paciente
        WHERE expedientes.id_paciente = ?
    """, (id_paciente,))

    expediente = cursor.fetchone()
    conexion.close()

    return expediente


def actualizar_expediente(
    id_paciente,
    antecedentes,
    padecimientos,
    alergias,
    medicamentos_actuales,
    notas_generales
):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE expedientes
        SET antecedentes = ?,
            padecimientos = ?,
            alergias = ?,
            medicamentos_actuales = ?,
            notas_generales = ?,
            fecha_actualizacion = CURRENT_TIMESTAMP
        WHERE id_paciente = ?
    """, (
        antecedentes,
        padecimientos,
        alergias,
        medicamentos_actuales,
        notas_generales,
        id_paciente
    ))

    conexion.commit()
    conexion.close()


# -------------------------------
# FUNCIONES PARA TRATAMIENTOS
# -------------------------------

def registrar_tratamiento(
    id_expediente,
    fecha,
    diagnostico,
    tratamiento,
    medicamento,
    dosis,
    frecuencia,
    duracion,
    indicaciones,
    medico
):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO tratamientos (
            id_expediente,
            fecha,
            diagnostico,
            tratamiento,
            medicamento,
            dosis,
            frecuencia,
            duracion,
            indicaciones,
            medico
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        id_expediente,
        fecha,
        diagnostico,
        tratamiento,
        medicamento,
        dosis,
        frecuencia,
        duracion,
        indicaciones,
        medico
    ))

    id_tratamiento = cursor.lastrowid

    conexion.commit()
    conexion.close()

    return id_tratamiento


def consultar_historial(id_paciente):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            tratamientos.*
        FROM tratamientos
        INNER JOIN expedientes
            ON tratamientos.id_expediente = expedientes.id_expediente
        WHERE expedientes.id_paciente = ?
        ORDER BY tratamientos.fecha DESC
    """, (id_paciente,))

    historial = cursor.fetchall()
    conexion.close()

    return historial


if __name__ == "__main__":
    crear_base_datos()

    id_paciente = registrar_paciente(
        nombre="María",
        apellido_paterno="López",
        apellido_materno="García",
        fecha_nacimiento="1998-05-20",
        sexo="Femenino",
        telefono="7221234567",
        correo="maria@gmail.com",
        direccion="Toluca, Estado de México",
        alergias="Penicilina"
    )

    print(f"Paciente registrado con ID: {id_paciente}")

    resultado, mensaje = registrar_cita(
        id_paciente=id_paciente,
        fecha="2026-08-10",
        hora="10:00",
        medico="Dr. Hernández",
        motivo="Dolor dental",
        observaciones="Primera consulta"
    )

    print(mensaje)

    for paciente in consultar_pacientes():
        print(dict(paciente))

    for cita in consultar_citas():
        print(dict(cita))