# 🛠️ Nmap Helper Tool - Master's in Cybersecurity

Este proyecto es un asistente inteligente diseñado para simplificar la ejecución de auditorías de red mediante **Nmap**. La herramienta automatiza la generación de comandos complejos, detecta el entorno de ejecución (OS Awareness) y gestiona privilegios elevados en sistemas Linux.

## 🚀 Características
* **Detección Automática de IP:** Identifica la interfaz de red activa para sugerir objetivos locales.
* **OS Awareness:** Detecta si el sistema es Linux (Kali/Parrot) y antepone automáticamente `sudo` para escaneos que requieren privilegios de root.
* **Interfaz Gráfica (GUI):** Construida en Tkinter para facilitar la selección de flags técnicos sin necesidad de memorizar la sintaxis de Nmap.
* **Ejecución Directa:** Lanza el proceso hacia la terminal del sistema, permitiendo la interacción directa para el ingreso de credenciales.

## 📁 Estructura del Proyecto
* `main.py`: Punto de entrada de la aplicación y manejo de la interfaz gráfica.
* `nmap_logic.py`: Motor de lógica que contiene el diccionario de argumentos y la gestión de subprocesos.
* `network_utils.py`: Utilidades para la gestión de sockets e identificación de red.

## 🛠️ Requisitos
* Python 3.x
* Nmap instalado en el PATH del sistema.
* Tkinter (usualmente incluido en Python, en Linux puede requerir `sudo apt install python3-tk`).

## 💻 Instalación y Uso
1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/LuisE1666/Mis_DevOps.git](https://github.com/LuisE1666/Mis_DevOps.git)
   cd nmap_helper