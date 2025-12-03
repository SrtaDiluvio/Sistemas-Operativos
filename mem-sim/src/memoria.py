class Memoria:
    def __init__(self, ram_kb, swap_kb, page_kb):
        self.page_kb = page_kb
        self.ram_frames = ram_kb // page_kb
        self.swap_frames = swap_kb // page_kb

        self.ram = [None] * self.ram_frames  # Lista de marcos en RAM
        self.swap = [None] * self.swap_frames  # Lista de marcos en Swap

        self.contador = 0
        self.uso_paginas = {}

        self.fallos_pagina = 0
        self.reemplazos = 0


    def registrar_acceso(self, pid, pagina):
        self.contador += 1
        self.uso_paginas[(pid, pagina)] = self.contador


        # Registro de accesos para LRU
        self.uso_paginas = {}  # clave: (pid, pagina), valor: contador de uso
        self.contador = 0


    def mostrar_estado(self):
        print("\nEstado de la RAM:")
        for i, marco in enumerate(self.ram):
            print(f"  Marco {i}: {marco}")

        print("\nEstado del Swap:")
        for i, marco in enumerate(self.swap):
            print(f"  Swap {i}: {marco}")

    def cargar_proceso(self, proceso):
        pagina_actual = 0

        while pagina_actual < proceso.pages:
            espacio_libre = False

            # Intentar asignar a RAM
            for i in range(len(self.ram)):
                if self.ram[i] is None:
                    self.ram[i] = f"PID {proceso.pid} - Página {pagina_actual}"
                    proceso.tabla_paginas[pagina_actual]["presente"] = True
                    proceso.tabla_paginas[pagina_actual]["marco"] = i
                    self.registrar_acceso(proceso.pid, pagina_actual)
                    espacio_libre = True
                    break

            # Si no hay espacio libre, usar LRU
            if not espacio_libre:
                self.reemplazar_lru(proceso, pagina_actual)

            pagina_actual += 1

        print(f"\nProceso {proceso.pid} cargado:")
        print(f"  Páginas en RAM: {sum(1 for p in proceso.tabla_paginas.values() if p['presente'])}")
        print(f"  Páginas en Swap: {sum(1 for p in proceso.tabla_paginas.values() if p['swap_idx'] is not None)}")


    def reemplazar_fifo(self, proceso, pagina_actual):
        # Buscar la primera página cargada en RAM (FIFO)
        for i, marco in enumerate(self.ram):
            if marco is not None:
                # Sacar esa página y mandarla a Swap
                pid, pag = marco.split(" - Página ")
                pid = int(pid.replace("PID ", ""))
                pag = int(pag)

                # Actualizar el proceso anterior
                proceso_viejo = proceso if proceso.pid == pid else None
                if proceso_viejo:
                    proceso_viejo.tabla_paginas[pag]["presente"] = False
                    proceso_viejo.tabla_paginas[pag]["swap_idx"] = 0  # ejemplo: mandamos a Swap[0]

                # Reemplazar en RAM con la nueva página
                self.ram[i] = f"PID {proceso.pid} - Página {pagina_actual}"
                proceso.tabla_paginas[pagina_actual]["presente"] = True
                proceso.tabla_paginas[pagina_actual]["marco"] = i
                print(f"Página {pagina_actual} del Proceso {proceso.pid} reemplazó a Página {pag} del Proceso {pid} en RAM")
                return


    def reemplazar_lru(self, proceso, pagina_actual):

        self.fallos_pagina += 1
        self.reemplazos += 1


        # Buscar la página menos recientemente usada
        victima = None
        menor_uso = float("inf")

        for i, marco in enumerate(self.ram):
            if marco is not None:
                pid_str, pag_str = marco.split(" - Página ")
                pid = int(pid_str.replace("PID ", ""))
                pag = int(pag_str)

                uso = self.uso_paginas.get((pid, pag), 0)
                if uso < menor_uso:
                    menor_uso = uso
                    victima = (i, pid, pag)

        if victima:
            i, pid, pag = victima
            # Mover la víctima a Swap
            for j in range(len(self.swap)):
                if self.swap[j] is None:
                    self.swap[j] = f"PID {pid} - Página {pag}"
                    break

            # Reemplazar en RAM con la nueva página
            self.ram[i] = f"PID {proceso.pid} - Página {pagina_actual}"
            proceso.tabla_paginas[pagina_actual]["presente"] = True
            proceso.tabla_paginas[pagina_actual]["marco"] = i
            self.registrar_acceso(proceso.pid, pagina_actual)

            print(f"Página {pagina_actual} del Proceso {proceso.pid} reemplazó a Página {pag} del Proceso {pid} (LRU)")
