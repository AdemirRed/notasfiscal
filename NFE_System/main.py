#!/usr/bin/env python3
"""
NFE Sistema Modular - Arquivo Principal
Desenvolvido por: AdemirRed
Data: 2025-10-29 17:54:08 UTC
Login: AdemirRed
"""

import sys
import os
from datetime import datetime
from tkinter import messagebox

# Adiciona diretórios ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from ui.login import LoginWindow
    from ui.dashboard import ModernNFESystem
except ImportError as e:
    messagebox.showerror("Erro de Importação", 
        f"Erro ao importar módulos:\n{e}\n\nVerifique se todos os arquivos estão presentes.")
    sys.exit(1)

def main():
    """Função principal."""
    try:
        print("🚀 Iniciando Sistema NFE Modular")
        print(f"👤 Login: AdemirRed")
        print(f"📅 Data/Hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
        print("🎨 Interface: Modern Dark Theme")
        print("📁 Arquivos: Estrutura Modular")
        print("=" * 60)
        
        # Mostra tela de login
        login_window = LoginWindow()
        user_data = login_window.show()
        
        if user_data:
            # Inicia sistema principal
            app = ModernNFESystem(user_data)
            app.run()
        else:
            print("❌ Login cancelado ou falhou")
        
    except Exception as e:
        print(f"❌ Erro crítico: {e}")
        messagebox.showerror("Erro Crítico", f"Erro ao iniciar o sistema:\n\n{str(e)}")

if __name__ == "__main__":
    main()