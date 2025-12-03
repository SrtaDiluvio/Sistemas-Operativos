import configparser

def leer_config():
    config = configparser.ConfigParser()
    config.read("config.ini")

    ram_kb = int(config["sistema"]["ram_kb"])
    swap_kb = int(config["sistema"]["swap_kb"])
    page_kb = int(config["sistema"]["page_kb"])

    return ram_kb, swap_kb, page_kb
