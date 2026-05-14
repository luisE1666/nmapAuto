import tkinter as tk
from tkinter import messagebox
from network_utils import obtener_ip_local
from nmap_logic import generar_comando, ejecutar_comando_nmap

def mostrar_resultado():
    """
    Gestiona la generación del comando y su ejecución posterior.
    Coordina la interacción entre la interfaz y el sistema operativo.
    """
    target = entry_target.get()
    opcion = var_opcion.get()
    
    if not target:
        target = ip_detectada
        
    comando = generar_comando(opcion, target)
    
    if comando:
        # Actualiza la interfaz con el comando generado
        label_comando.config(text=f"Comando: {comando}", fg="blue")
        
        # Copia al portapapeles para conveniencia del usuario
        root.clipboard_clear()
        root.clipboard_append(comando)
        
        # --- NUEVA LÓGICA DE EJECUCIÓN ---
        
        # Avisa al usuario si se requiere intervención en la terminal (Linux)
        if "sudo" in comando:
            messagebox.showinfo("Autorización", 
                                "El escaneo requiere privilegios de root.\n\n"
                                "POR FAVOR, INGRESA TU CLAVE EN LA TERMINAL.")

        # Llama a la función de ejecución en nmap_logic.py
        exito = ejecutar_comando_nmap(comando)
        
        if exito:
            messagebox.showinfo("Finalizado", "El escaneo se ejecutó correctamente.")
        else:
            messagebox.showerror("Error", "Hubo un problema al ejecutar el comando.")
            
    else:
        messagebox.showwarning("Error", "Selecciona una opción de escaneo.")

# Configuración de la ventana principal
root = tk.Tk()
root.title("Nmap Helper Tool")
root.geometry("450x450") # Aumentamos un poco el tamaño para comodidad

ip_detectada = obtener_ip_local()

# Elementos de la Interfaz
tk.Label(root, text="NMAP COMMAND GENERATOR", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(root, text=f"Tu IP local: {ip_detectada}", fg="gray").pack()

tk.Label(root, text="Introduce el objetivo (IP/Rango):").pack(pady=5)
entry_target = tk.Entry(root, width=30)
entry_target.insert(0, ip_detectada) 
entry_target.pack()

tk.Label(root, text="Selecciona tipo de escaneo:").pack(pady=5)

var_opcion = tk.StringVar(value="1")
opciones = [
    ("Fast Scan (-F)", "1"),
    ("Service Versions (-sV)", "2"),
    ("Aggressive Scan (-A)", "3"),
    ("UDP Scan (-sU)", "4"),
    ("Ping Sweep (-sn)", "5")
]

for texto, valor in opciones:
    tk.Radiobutton(root, text=texto, variable=var_opcion, value=valor).pack(anchor="w", padx=80)

# Botón principal
tk.Button(root, text="Generar y Ejecutar", command=mostrar_resultado, 
          bg="#28a745", fg="white", font=("Arial", 10, "bold"), width=20).pack(pady=20)

label_comando = tk.Label(root, text="", font=("Courier", 9), wraplength=400)
label_comando.pack(pady=5)

root.mainloop()