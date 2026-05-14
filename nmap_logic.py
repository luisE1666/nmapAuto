import sys
import subprocess

def generar_comando(opcion, objetivo):
    """
    Construye la cadena de texto del comando. 
    Contiene el diccionario de traducción y detecta el sistema operativo.
    """
    argumentos = {
        "1": "-F",   # Escaneo rápido
        "2": "-sV",  # Versiones
        "3": "-A",   # Agresivo
        "4": "-sU",  # UDP
        "5": "-sn"   # Mapeo de red
    }
    
    flag = argumentos.get(opcion)
    if not flag:
        return None

    # Agrega 'sudo' automáticamente si se detecta Linux
    prefijo = "sudo " if sys.platform.startswith('linux') else ""
    
    return f"{prefijo}nmap {flag} {objetivo}"


def ejecutar_comando_nmap(comando):
    """
    Recibe el texto ya listo y lo lanza al sistema operativo.
    """
    try:
        # Aquí es donde la terminal de Kali toma el control para pedir la clave
        subprocess.run(comando, shell=True, check=True)
        return True
    except Exception:
        return False