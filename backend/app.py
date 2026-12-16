import sqlite3
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

CARPETA_DIST_VUE = Path(__file__).resolve().parent.parent / "frontend" / "dist"
RUTA_BASE_DATOS = Path(__file__).resolve().parent / "tareas.db"

aplicacion = Flask(
    __name__,
    static_folder=str(CARPETA_DIST_VUE),
    static_url_path="",
)
CORS(aplicacion)


def obtener_conexion():
    conexion = sqlite3.connect(RUTA_BASE_DATOS)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_base_datos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tareas (
            identificador INTEGER PRIMARY KEY AUTOINCREMENT,
            texto TEXT NOT NULL,
            completada INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conexion.commit()
    conexion.close()


def convertir_fila_a_diccionario(fila):
    esta_completada = False
    if fila["completada"] == 1:
        esta_completada = True

    return {
        "identificador": fila["identificador"],
        "texto": fila["texto"],
        "completada": esta_completada,
    }


@aplicacion.get("/api/tareas")
def listar_tareas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT identificador, texto, completada FROM tareas ORDER BY identificador ASC")
    filas = cursor.fetchall()
    conexion.close()

    lista_resultado = []
    for fila in filas:
        lista_resultado.append(convertir_fila_a_diccionario(fila))

    return jsonify(lista_resultado), 200


@aplicacion.post("/api/tareas")
def crear_tarea():
    datos_recibidos = request.get_json(silent=True)
    if datos_recibidos is None or "texto" not in datos_recibidos:
        return jsonify({"error": "El campo 'texto' es obligatorio."}), 400

    texto_limpio = str(datos_recibidos["texto"]).strip()
    if len(texto_limpio) < 3:
        return jsonify({"error": "La tarea debe tener al menos 3 caracteres."}), 400

    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO tareas (texto, completada) VALUES (?, ?)",
        (texto_limpio, 0),
    )
    nuevo_identificador = cursor.lastrowid
    conexion.commit()
    conexion.close()

    tarea_creada = {
        "identificador": nuevo_identificador,
        "texto": texto_limpio,
        "completada": False,
    }
    return jsonify(tarea_creada), 201


@aplicacion.put("/api/tareas/<int:identificador_tarea>/estado")
def alternar_estado_tarea(identificador_tarea):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT identificador, texto, completada FROM tareas WHERE identificador = ?",
        (identificador_tarea,),
    )
    fila = cursor.fetchone()

    if fila is None:
        conexion.close()
        return jsonify({"error": "Tarea no encontrada."}), 404

    nuevo_estado_entero = 0
    if fila["completada"] == 0:
        nuevo_estado_entero = 1

    cursor.execute(
        "UPDATE tareas SET completada = ? WHERE identificador = ?",
        (nuevo_estado_entero, identificador_tarea),
    )
    conexion.commit()
    conexion.close()

    esta_completada = False
    if nuevo_estado_entero == 1:
        esta_completada = True

    return jsonify(
        {
            "identificador": fila["identificador"],
            "texto": fila["texto"],
            "completada": esta_completada,
        }
    ), 200


@aplicacion.delete("/api/tareas/<int:identificador_tarea>")
def eliminar_tarea(identificador_tarea):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        "DELETE FROM tareas WHERE identificador = ?",
        (identificador_tarea,),
    )
    filas_afectadas = cursor.rowcount
    conexion.commit()
    conexion.close()

    if filas_afectadas == 0:
        return jsonify({"error": "Tarea no encontrada."}), 404

    return jsonify({"mensaje": "Tarea eliminada correctamente."}), 200


# Sirve el frontend compilado de Vue en "/" y en cualquier ruta de Vue Router
@aplicacion.get("/")
@aplicacion.get("/<path:ruta_frontend>")
def servir_aplicacion_vue(ruta_frontend=""):
    if ruta_frontend.startswith("api/"):
        return jsonify({"error": "Ruta de API no encontrada."}), 404

    archivo_solicitado = CARPETA_DIST_VUE / ruta_frontend
    if ruta_frontend != "" and archivo_solicitado.is_file():
        return send_from_directory(CARPETA_DIST_VUE, ruta_frontend)

    return send_from_directory(CARPETA_DIST_VUE, "index.html")


if __name__ == "__main__":
    inicializar_base_datos()
    aplicacion.run(host="127.0.0.1", port=5007, debug=True)