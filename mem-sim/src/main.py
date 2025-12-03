import configparser

def leer_config():
    config = configparser.ConfigParser()
    config.read("config.ini")
    sistema = config["sistema"]
    ram = int(sistema["ram_kb"])
    swap = int(sistema["swap_kb"])
    page = int(sistema["page_kb"])
    return ram, swap, page

def main():
    ram_kb, swap_kb, page_kb = leer_config()
    print("Configuración cargada:")
    print("RAM:", ram_kb, "KB")
    print("Swap:", swap_kb, "KB")
    print("Tamaño de página:", page_kb, "KB")

if __name__ == "__main__":
    main()


from procesos import Proceso

def main():
    ram_kb, swap_kb, page_kb = leer_config()
    print("Configuración cargada:")
    print("RAM:", ram_kb, "KB")
    print("Swap:", swap_kb, "KB")
    print("Tamaño de página:", page_kb, "KB")

       # Crear varios procesos
    procesos = [
        Proceso(pid=1, size_kb=700, page_kb=page_kb),
        Proceso(pid=2, size_kb=1200, page_kb=page_kb),
        Proceso(pid=3, size_kb=500, page_kb=page_kb),
        Proceso(pid=4, size_kb=900, page_kb=page_kb),
    ]

    memoria = Memoria(ram_kb, swap_kb, page_kb)

    for proceso in procesos:
        print(f"\nProceso creado:")
        print(f"PID: {proceso.pid}")
        print(f"Tamaño: {proceso.size_kb} KB")
        print(f"Páginas necesarias: {proceso.pages}")
        memoria.cargar_proceso(proceso)
        memoria.mostrar_estado()



from memoria import Memoria
from procesos import Proceso
from config import leer_config

def main():
    ram_kb, swap_kb, page_kb = leer_config()
    memoria = Memoria(ram_kb, swap_kb, page_kb)
    
    print("Configuración cargada:")
    print("RAM:", ram_kb, "KB")
    print("Swap:", swap_kb, "KB")
    print("Tamaño de página:", page_kb, "KB")

    proceso1 = Proceso(pid=1, size_kb=700, page_kb=page_kb)
    print("\nProceso creado:")
    print("PID:", proceso1.pid)
    print("Tamaño:", proceso1.size_kb, "KB")
    print("Páginas necesarias:", proceso1.pages)

    memoria = Memoria(ram_kb, swap_kb, page_kb)
    memoria.mostrar_estado()
    memoria.cargar_proceso(proceso1)
    memoria.mostrar_estado()

    print("\n--- Métricas de rendimiento ---")
    print(f"Fallos de página: {memoria.fallos_pagina}")
    print(f"Reemplazos realizados: {memoria.reemplazos}")
    print(f"Uso de RAM: {sum(1 for m in memoria.ram if m is not None)} / {len(memoria.ram)} marcos")
    print(f"Uso de Swap: {sum(1 for s in memoria.swap if s is not None)} / {len(memoria.swap)} marcos")


if __name__ == "__main__":
    main()


   