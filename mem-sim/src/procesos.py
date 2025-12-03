import math

class Proceso:
    def __init__(self, pid, size_kb, page_kb):
        self.pid = pid  # Identificador del proceso
        self.size_kb = size_kb  # Tamaño total del proceso en KB
        self.page_kb = page_kb  # Tamaño de cada página
        self.pages = math.ceil(size_kb / page_kb)  # Número total de páginas
        self.tabla_paginas = {}  # Diccionario para guardar info de cada página

        # Inicializar la tabla de páginas
        for p in range(self.pages):
            self.tabla_paginas[p] = {
                "presente": False,     # ¿Está en RAM?
                "marco": None,         # ¿En qué marco está?
                "swap_idx": None,      # ¿En qué posición del swap está?
                "ultimo_uso": 0        # Para algoritmos como LRU
            }
