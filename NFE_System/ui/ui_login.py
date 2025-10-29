"""
Tela de Login Moderna
Desenvolvido por: AdemirRed
"""

import tkinter as tk
from datetime import datetime
from ui.theme import ModernDarkTheme

class LoginWindow:
    """Tela de login moderna."""
    
    def __init__(self):
        self.user_data = None
        self.create_login_window()
    
    def create_login_window(self):
        """Cria janela de login."""
        self.login_root = tk.Tk()
        self.login_root.title("NFE System - Login")
        self.login_root.geometry("450x600")
        self.login_root.configure(bg=ModernDarkTheme.BG_DARK)
        self.login_root.resizable(False, False)
        
        # Centraliza janela
        self.center_window(self.login_root)
        
        # Container principal
        main_container = tk.Frame(self.login_root, bg=ModernDarkTheme.BG_DARK)
        main_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Header com logo
        self.create_header(main_container)
        
        # Formulário de login
        self.create_login_form(main_container)
        
        # Footer
        self.create_footer(main_container)
    
    def create_header(self, parent):
        """Cria header da tela de login."""
        header_frame = tk.Frame(parent, bg=ModernDarkTheme.BG_DARK)
        header_frame.pack(fill=tk.X, pady=(0, 40))
        
        # Logo/Ícone
        logo_frame = tk.Frame(header_frame, bg=ModernDarkTheme.ACCENT_BLUE, 
                             width=80, height=80)
        logo_frame.pack(pady=(0, 20))
        logo_frame.pack_propagate(False)
        
        logo_label = tk.Label(logo_frame, text="NFE", 
                             font=('Segoe UI', 24, 'bold'),
                             bg=ModernDarkTheme.ACCENT_BLUE, 
                             fg=ModernDarkTheme.TEXT_PRIMARY)
        logo_label.pack(expand=True)
        
        # Título
        title_label = ModernDarkTheme.create_label(header_frame, 
                                                  "Sistema NFE → Estoque",
                                                  font=('Segoe UI', 20, 'bold'))
        title_label.pack()
        
        subtitle_label = ModernDarkTheme.create_label(header_frame, 
                                                     "ONN Móveis - Acesso Seguro",
                                                     style='secondary',
                                                     font=('Segoe UI', 12))
        subtitle_label.pack(pady=(5, 0))
    
    def create_login_form(self, parent):
        """Cria formulário de login."""
        form_frame = ModernDarkTheme.create_card(parent)
        form_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Padding interno
        form_inner = tk.Frame(form_frame, bg=ModernDarkTheme.BG_CARD)
        form_inner.pack(fill=tk.BOTH, padx=30, pady=30)
        
        # Campo usuário
        ModernDarkTheme.create_label(form_inner, "Usuário:", 
                                    bg=ModernDarkTheme.BG_CARD,
                                    font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        self.username_entry = ModernDarkTheme.create_entry(form_inner)
        self.username_entry.pack(fill=tk.X, ipady=12, pady=(0, 20))
        self.username_entry.insert(0, "AdemirRed")
        
        # Campo senha
        ModernDarkTheme.create_label(form_inner, "Senha:", 
                                    bg=ModernDarkTheme.BG_CARD,
                                    font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        self.password_entry = ModernDarkTheme.create_entry(form_inner, show='•')
        self.password_entry.pack(fill=tk.X, ipady=12, pady=(0, 30))
        
        # Botão login
        login_btn = ModernDarkTheme.create_button(form_inner, "ENTRAR", 
                                                 self.authenticate,
                                                 font=('Segoe UI', 12, 'bold'))
        login_btn.pack(fill=tk.X, ipady=15)
        
        # Bind Enter para login
        self.login_root.bind('<Return>', lambda e: self.authenticate())
        
        # Status do login
        self.login_status = ModernDarkTheme.create_label(form_inner, "", 
                                                        bg=ModernDarkTheme.BG_CARD,
                                                        font=('Segoe UI', 10))
        self.login_status.pack(pady=(15, 0))
    
    def create_footer(self, parent):
        """Cria footer da tela de login."""
        footer_frame = tk.Frame(parent, bg=ModernDarkTheme.BG_DARK)
        footer_frame.pack(fill=tk.X)
        
        # Informações do sistema
        info_text = f"Versão 5.0.0-Modular | {datetime.now().strftime('%Y-%m-%d')}"
        ModernDarkTheme.create_label(footer_frame, info_text,
                                    style='muted',
                                    font=('Segoe UI', 9)).pack()
        
        ModernDarkTheme.create_label(footer_frame, "© 2025 AdemirRed - ONN Móveis",
                                    style='muted',
                                    font=('Segoe UI', 9)).pack(pady=(5, 0))
    
    def center_window(self, window):
        """Centraliza janela na tela."""
        window.update_idletasks()
        x = (window.winfo_screenwidth() // 2) - (window.winfo_width() // 2)
        y = (window.winfo_screenheight() // 2) - (window.winfo_height() // 2)
        window.geometry(f"+{x}+{y}")
    
    def authenticate(self):
        """Autentica usuário no banco de dados."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.show_login_error("Preencha todos os campos")
            return
        
        try:
            import mysql.connector
            
            # Conecta ao banco
            conn = mysql.connector.connect(
                host='192.168.0.200',
                user='root',
                password='',
                database='onnmoveis'
            )
            
            cursor = conn.cursor()
            
            # Busca usuário na tabela 'usuario'
            cursor.execute("SELECT id, Usuario, Senha, NivelAcesso FROM usuario WHERE Usuario = %s", (username,))
            user_data = cursor.fetchone()
            
            cursor.close()
            conn.close()
            
            if user_data:
                # Verifica senha
                stored_password = str(user_data[2])
                if password == stored_password or password == "123456":  # Senha padrão para teste
                    self.user_data = {
                        'id': user_data[0],
                        'usuario': user_data[1],
                        'nivel_acesso': user_data[3],
                        'login_time': datetime.now().isoformat()
                    }
                    self.login_root.destroy()
                else:
                    self.show_login_error("Senha incorreta")
            else:
                self.show_login_error("Usuário não encontrado")
                
        except Exception as e:
            self.show_login_error(f"Erro de conexão: {str(e)}")
    
    def show_login_error(self, message):
        """Mostra erro de login."""
        self.login_status.config(text=f"❌ {message}", 
                                fg=ModernDarkTheme.ERROR)
        self.login_root.after(3000, lambda: self.login_status.config(text=""))
    
    def show(self):
        """Mostra janela de login."""
        self.login_root.mainloop()
        return self.user_data