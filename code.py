import sys
import os
import torch
import gradio as gr
from modules import shared, paths, initialization
from modules import launch_utils

def main():
    # --- CONFIGURACIÓN SIN CENSURA Y WEB ---
    
    # 1. Escuchar en todas las interfaces (para acceder desde el móvil en la misma WiFi)
    shared.cmd_opts.listen = True 
    
    # 2. Habilitar API para control remoto
    shared.cmd_opts.api = True
    
    # 3. Desactivar controles de seguridad de NaN (común en GPUs móviles/integradas)
    shared.cmd_opts.disable_nan_check = True
    
    # 4. Habilitar Xformers para más velocidad (opcional, pero recomendado)
    shared.cmd_opts.use_xformers = True

    # Inicialización
    initialization.initialize()

    print("🚀 Iniciando SD Web App Sin Censura...")
    print("📱 Acceso local: http://localhost:7860")
    print("🌐 Acceso remoto (misma red): http://[TU_IP]:7860")

    try:
        from modules.ui import create_ui
        ui = create_ui()
        
        # Lanzar Gradio con configuración web
        ui.launch(
            server_name="0.0.0.0",  # Escucha en toda la red
            server_port=7860,
            share=False,             # False para uso local/red, True para enlace temporal público
            ssl_verify=False,
            title="SD Uncensored Room"
        )
    except Exception as e:
        print(f"❌ Error crítico: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()