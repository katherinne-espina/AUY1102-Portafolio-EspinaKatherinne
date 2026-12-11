
"""Servidor web de BiblioTech: búsqueda en el catálogo.

Ejecutar en una terminal:
    python carga/servidor.py
"""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PUERTO = 8080
CAPACIDAD = 15
TIEMPO_CONSULTA = 0.02
ESPERA_MAXIMA = 1.0

CATALOGO = [
    "Don Quijote de la Mancha",
    "Cien años de soledad",
    "La casa de los espíritus",
    "Veinte poemas de amor",
    "Hijo de ladrón",
    "Martín Rivas",
    "El túnel",
    "Rayuela",
    "Ficciones",
    "Pedro Páramo",
    "La ciudad y los perros",
    "Sub terra",
]

cupos = threading.Semaphore(CAPACIDAD)
candado = threading.Lock()
visitas = 0


def consultar_catalogo(termino):
    """Busca títulos que contienen el término."""
    time.sleep(TIEMPO_CONSULTA)
    return [
        titulo for titulo in CATALOGO
        if termino.lower() in titulo.lower()
    ]


class BiblioTechWeb(BaseHTTPRequestHandler):

    def do_GET(self):
        global visitas

        if not cupos.acquire(timeout=ESPERA_MAXIMA):
            self._responder(503, {"error": "Servidor saturado"})
            return

        try:
            termino = parse_qs(
                urlparse(self.path).query
            ).get("titulo", [""])[0]

            # La consulta se ejecuta fuera del candado.
            # Así se permiten hasta 15 consultas simultáneas.
            resultados = consultar_catalogo(termino)

            # Solo protegemos el contador de visitas.
            with candado:
                visitas += 1
                numero_visita = visitas

            self._responder(
                200,
                {
                    "resultados": resultados,
                    "visita": numero_visita
                }
            )

        finally:
            cupos.release()

    def _responder(self, codigo, datos):
        cuerpo = json.dumps(datos).encode()

        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, *args):
        pass


class Servidor(ThreadingHTTPServer):
    request_queue_size = 1024
    daemon_threads = True


if __name__ == "__main__":
    print(
        f"BiblioTech escuchando en http://localhost:{PUERTO} "
        "(Ctrl+C para detener)"
    )

    try:
        Servidor(
            ("localhost", PUERTO),
            BiblioTechWeb
        ).serve_forever()

    except KeyboardInterrupt:
        print("\nServidor detenido")
