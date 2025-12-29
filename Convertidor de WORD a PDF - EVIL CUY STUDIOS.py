import os
import sys
import time

# Intentar cargar librerías
try:
    from docx2pdf import convert
    import tkinter as tk
    from tkinter import filedialog
except ImportError:
    print("--- ERROR DE SISTEMA ---")
    print("Falta la librería 'docx2pdf'.")
    print("Instálala con: pip install docx2pdf")
    input("\nPresiona ENTER para salir...")
    sys.exit()

def mostrar_arte():
    cuy_ascii = """
    #########################################
    #          EVIL CUY STUDIOS             #
    #   Convertidor de Word a PDF masivo    #
    #########################################
    
             _     _
            (c).-.(c)
             / . . \      ¡Cuy al ataque!
            =\__Y__/=     Convirtiendo...
             /`   `\\
            /       \\
            \_.-._./
            `-'   `-'

    [ By Procyon ]
    _________________________________________
    """
    print(cuy_ascii)

def ejecutar():
    # Configuración de ventana oculta para el selector
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)

    os.system('cls' if os.name == 'nt' else 'clear') # Limpia la pantalla
    mostrar_arte()

    print(">> Selecciona la carpeta con tus archivos Word...")
    time.sleep(1) # Pequeña pausa para efecto visual
    
    carpeta = filedialog.askdirectory()

    if carpeta:
        print(f"\n[!] Carpeta seleccionada: {carpeta}")
        print("[!] Iniciando conversión masiva... por favor espera.\n")
        
        try:
            # La magia de la conversión
            convert(carpeta)
            print("\n" + "="*41)
            print("  ¡MISIÓN CUMPLIDA POR EVIL CUY STUDIOS!  ")
            print("="*41)
        except Exception as e:
            print(f"\n[X] Error crítico: {e}")
    else:
        print("\n[?] Operación cancelada: No se eligió ninguna carpeta.")

    print("\n")
    input("Presiona ENTER para cerrar el programa...")

if __name__ == "__main__":
    ejecutar()