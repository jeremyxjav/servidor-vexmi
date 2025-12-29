#  
# 
# 
# 
# 
#     Craftsman server launcher
#  
#  Creado por Unichick_ xD
#  Todos los creditos a Unichick_xD
#  Youtube: Unichick_xD
#
#
#
#
import os
import subprocess
import sys
import time
import urllib.request
import zipfile
import shutil

# ================= COLORES =================
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
RESET = "\033[0m"

# ================= CONFIG =================
ZIP_URL = "https://github.com/jeremyxjav/craftsman0.15.10/archive/refs/heads/main.zip"
ZIP_NAME = "craftsman.zip"

START_SH_CONTENT = """#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
"$DIR/bin/php7/bin/php" "$DIR/PocketMine-MP.phar"
"""

# ================= UTIL =================
def log(msg, color=RESET):
    print(f"{color}[INFO]{RESET} {msg}")
    time.sleep(0.3)

# ================= DESCARGA =================
def download_zip():
    if os.path.exists(ZIP_NAME):
        log("El ZIP ya existe, no se descargará", YELLOW)
        return
    log("Descargando ZIP ...", CYAN)
    urllib.request.urlretrieve(ZIP_URL, ZIP_NAME)
    log("Descarga completada", GREEN)

def unzip_zip():
    if not os.path.exists(ZIP_NAME):
        return

    log("Descomprimiendo ZIP ...", CYAN)
    with zipfile.ZipFile(ZIP_NAME, 'r') as zip_ref:
        zip_ref.extractall(".")

    for item in os.listdir("craftsman0.15.10-main"):
        s = os.path.join("craftsman0.15.10-main", item)
        d = os.path.join(".", item)

        if os.path.exists(d):
            if os.path.isdir(d):
                shutil.rmtree(d)
            else:
                os.remove(d)

        shutil.move(s, d)

    os.rmdir("craftsman0.15.10-main")
    log("Contenido movido correctamente", GREEN)

# ================= VERIFICACIÓN =================
def check_files():
    log("Verificando archivos ...", CYAN)

    if not os.path.exists("bin"):
        print(f"{RED}[ERROR]{RESET} Falta bin/")
        return False

    if not os.path.exists("PocketMine-MP.phar"):
        print(f"{RED}[ERROR]{RESET} Falta PocketMine-MP.phar")
        return False

    if not os.path.exists("playit-linux-amd64"):
        print(f"{RED}[ERROR]{RESET} Falta playit-linux-amd64")
        return False

    log("Archivos verificados correctamente", GREEN)
    return True

# ================= PERMISOS =================
def create_start_sh():
    if not os.path.exists("start.sh"):
        log("Creando start.sh ...", YELLOW)
        with open("start.sh", "w") as f:
            f.write(START_SH_CONTENT)
        subprocess.call("chmod +x start.sh", shell=True)

def give_permissions():
    subprocess.call("chmod -R +x bin", shell=True)
    subprocess.call("chmod +x playit-linux-amd64", shell=True)

# ================= PLAYIT (BASH SEPARADO) =================
def start_playit():
    log("Iniciando Playit en bash separado ...", CYAN)

    subprocess.Popen(
        ["bash", "-c", "./playit-linux-amd64"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True  # ← CLAVE: bash independiente
    )

    log("Playit ejecutándose correctamente", GREEN)

# ================= SERVIDOR =================
def start_server():
    log("Prendiendo servidor PocketMine ...", CYAN)

    # Playit primero (NO bloquea)
    start_playit()

    log("Servidor iniciándose (bash principal) ...", YELLOW)

    # PocketMine ocupa este bash
    subprocess.call(["bash", "start.sh"])

# ================= MAIN =================
def main():
    print("\n===============================")
    print(" POCKETMINE 0.15.10 LAUNCHER")
    print(" Archivo ejecutador de Pocketmine y Playit")
    print("===============================\n")
    print("1) Iniciar")
    print("2) Salir\n")

    option = input("Selecciona una opción: ")

    if option == "1":
        download_zip()
        unzip_zip()

        if not check_files():
            log("Error: archivos faltantes", RED)
            sys.exit(1)

        create_start_sh()
        give_permissions()
        start_server()

    else:
        log("Saliendo ...", YELLOW)
        sys.exit()

if __name__ == "__main__":
    main()
