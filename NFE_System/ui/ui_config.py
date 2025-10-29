"""
Interface de Configurações Modular
Desenvolvido por: AdemirRed
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading

from ui.theme import ModernDarkTheme

class ConfigurationUI:
    """Interface de configurações modular."""
    
    def __init__(self, parent_frame, config_manager, log_function):
        self.parent = parent_frame
        self.config = config_manager
        self.log = log_function
        
        self.create_config_ui()
    
    def create_config_ui(self):
        """Cria interface de configurações."""
        # Container com scroll
        canvas = tk.Canvas(self.parent, bg=ModernDarkTheme.BG_DARK, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=ModernDarkTheme.BG_DARK)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas e scrollbar
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        scrollbar.pack(side="right", fill="y")
        
        # Seções de configuração
        self.create_email_section(scrollable_frame)
        self.create_mysql_section(scrollable_frame)
        self.create_filters_section(scrollable_frame)
        self.create_search_section(scrollable_frame)
        self.create_automation_section(scrollable_frame)
        self.create_action_buttons(scrollable_frame)
    
    def create_email_section(self, parent):
        """Cria seção de configuração de email."""
        section = self.create_section(parent, "📧 Configurações de Email")
        
        # Servidor IMAP
        ModernDarkTheme.create_label(section, "Servidor IMAP:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.email_server_entry = ModernDarkTheme.create_entry(section)
        self.email_server_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.email_server_entry.insert(0, self.config.get('email', 'server'))
        
        # Porta
        ModernDarkTheme.create_label(section, "Porta:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.email_port_entry = ModernDarkTheme.create_entry(section)
        self.email_port_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.email_port_entry.insert(0, str(self.config.get('email', 'port')))
        
        # Email
        ModernDarkTheme.create_label(section, "Endereço de Email:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.email_address_entry = ModernDarkTheme.create_entry(section)
        self.email_address_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.email_address_entry.insert(0, self.config.get('email', 'email'))
        
        # Senha
        ModernDarkTheme.create_label(section, "Senha de App:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.email_password_entry = ModernDarkTheme.create_entry(section, show='•')
        self.email_password_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.email_password_entry.insert(0, self.config.get('email', 'password'))
        
        # Limite de emails
        ModernDarkTheme.create_label(section, "Máximo de Emails:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.max_emails_entry = ModernDarkTheme.create_entry(section)
        self.max_emails_entry.pack(fill=tk.X, ipady=8, pady=(0, 10))
        self.max_emails_entry.insert(0, str(self.config.get('email', 'max_emails')))
        
        ModernDarkTheme.create_label(section, "0 = todos os emails | número específico = limite", 
                                    style='muted',
                                    font=('Segoe UI', 9),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W)
    
    def create_mysql_section(self, parent):
        """Cria seção de configuração MySQL."""
        section = self.create_section(parent, "🗄️ Configurações MySQL")
        
        # Host
        ModernDarkTheme.create_label(section, "Host:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.mysql_host_entry = ModernDarkTheme.create_entry(section)
        self.mysql_host_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.mysql_host_entry.insert(0, self.config.get('mysql', 'host'))
        
        # Usuário
        ModernDarkTheme.create_label(section, "Usuário:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.mysql_user_entry = ModernDarkTheme.create_entry(section)
        self.mysql_user_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.mysql_user_entry.insert(0, self.config.get('mysql', 'user'))
        
        # Database
        ModernDarkTheme.create_label(section, "Database:", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.mysql_database_entry = ModernDarkTheme.create_entry(section)
        self.mysql_database_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        self.mysql_database_entry.insert(0, self.config.get('mysql', 'database'))
    
    
    def create_filters_section(self, parent):
        """Cria seção de filtros."""
        section = self.create_section(parent, "🎯 Filtros de Produtos")
        
        # Produtos incluir
        ModernDarkTheme.create_label(section, "Produtos a Incluir (separados por vírgula):", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.include_products_text = tk.Text(section, height=3,
                                           font=('Segoe UI', 10),
                                           bg=ModernDarkTheme.BG_LIGHT,
                                           fg=ModernDarkTheme.TEXT_PRIMARY,
                                           relief='flat',
                                           bd=0,
                                           insertbackground=ModernDarkTheme.TEXT_PRIMARY)
        self.include_products_text.pack(fill=tk.X, pady=(0, 15))
        include_text = ", ".join(self.config.get('filters', 'produtos_incluir'))
        self.include_products_text.insert(tk.END, include_text)
        
        # Produtos excluir
        ModernDarkTheme.create_label(section, "Produtos a Excluir (separados por vírgula):", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.exclude_products_text = tk.Text(section, height=3,
                                           font=('Segoe UI', 10),
                                           bg=ModernDarkTheme.BG_LIGHT,
                                           fg=ModernDarkTheme.TEXT_PRIMARY,
                                           relief='flat',
                                           bd=0,
                                           insertbackground=ModernDarkTheme.TEXT_PRIMARY)
        self.exclude_products_text.pack(fill=tk.X, pady=(0, 15))
        exclude_text = ", ".join(self.config.get('filters', 'produtos_excluir'))
        self.exclude_products_text.insert(tk.END, exclude_text)
        
        # Valores
        values_frame = tk.Frame(section, bg=ModernDarkTheme.BG_CARD)
        values_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Valor mínimo
        min_frame = tk.Frame(values_frame, bg=ModernDarkTheme.BG_CARD)
        min_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        ModernDarkTheme.create_label(min_frame, "Valor Mínimo (R$):", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.min_value_entry = ModernDarkTheme.create_entry(min_frame)
        self.min_value_entry.pack(fill=tk.X, ipady=8)
        self.min_value_entry.insert(0, str(self.config.get('filters', 'valor_minimo')))
        
        # Valor máximo
        max_frame = tk.Frame(values_frame, bg=ModernDarkTheme.BG_CARD)
        max_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        
        ModernDarkTheme.create_label(max_frame, "Valor Máximo (R$):", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.max_value_entry = ModernDarkTheme.create_entry(max_frame)
        self.max_value_entry.pack(fill=tk.X, ipady=8)
        self.max_value_entry.insert(0, str(self.config.get('filters', 'valor_maximo')))
    
    def create_search_section(self, parent):
        """Cria seção de configuração de busca."""
        section = self.create_section(parent, "🔍 Critérios de Busca")
        
        ModernDarkTheme.create_label(section, "Palavras-chave para busca (separadas por vírgula):", 
                                    font=('Segoe UI', 10, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W, pady=(0, 5))
        
        self.search_criteria_text = tk.Text(section, height=3,
                                           font=('Segoe UI', 10),
                                           bg=ModernDarkTheme.BG_LIGHT,
                                           fg=ModernDarkTheme.TEXT_PRIMARY,
                                           relief='flat',
                                           bd=0,
                                           insertbackground=ModernDarkTheme.TEXT_PRIMARY)
        self.search_criteria_text.pack(fill=tk.X, pady=(0, 10))
        search_text = ", ".join(self.config.get('search_criteria'))
        self.search_criteria_text.insert(tk.END, search_text)
        
        ModernDarkTheme.create_label(section, "Ex: NF-e, Nota Fiscal, XML, fiscal, DANFE", 
                                    style='muted',
                                    font=('Segoe UI', 9),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W)
    
    def create_automation_section(self, parent):
        """Cria seção de automação."""
        section = self.create_section(parent, "⚡ Configurações de Automação")
        
        # Checkboxes
        self.auto_send_mysql = tk.BooleanVar(value=self.config.get('automation', 'auto_send_mysql'))
        self.auto_filter_items = tk.BooleanVar(value=self.config.get('automation', 'auto_filter_items'))
        self.only_xml_files = tk.BooleanVar(value=self.config.get('automation', 'only_xml_files'))
        self.auto_backup = tk.BooleanVar(value=self.config.get('automation', 'auto_backup'))
        
        check_frame1 = tk.Frame(section, bg=ModernDarkTheme.BG_CARD)
        check_frame1.pack(fill=tk.X, pady=(0, 10))
        
        tk.Checkbutton(check_frame1, text="🗄️ Enviar automaticamente para MySQL", 
                      variable=self.auto_send_mysql,
                      font=('Segoe UI', 10),
                      bg=ModernDarkTheme.BG_CARD,
                      fg=ModernDarkTheme.TEXT_PRIMARY,
                      selectcolor=ModernDarkTheme.BG_LIGHT,
                      activebackground=ModernDarkTheme.BG_CARD,
                      activeforeground=ModernDarkTheme.TEXT_PRIMARY).pack(anchor=tk.W)
        
        check_frame2 = tk.Frame(section, bg=ModernDarkTheme.BG_CARD)
        check_frame2.pack(fill=tk.X, pady=(0, 10))
        
        tk.Checkbutton(check_frame2, text="🎯 Aplicar filtros automáticos", 
                      variable=self.auto_filter_items,
                      font=('Segoe UI', 10),
                      bg=ModernDarkTheme.BG_CARD,
                      fg=ModernDarkTheme.TEXT_PRIMARY,
                      selectcolor=ModernDarkTheme.BG_LIGHT,
                      activebackground=ModernDarkTheme.BG_CARD,
                      activeforeground=ModernDarkTheme.TEXT_PRIMARY).pack(anchor=tk.W)
        
        check_frame3 = tk.Frame(section, bg=ModernDarkTheme.BG_CARD)
        check_frame3.pack(fill=tk.X, pady=(0, 10))
        
        tk.Checkbutton(check_frame3, text="📄 Processar apenas arquivos XML", 
                      variable=self.only_xml_files,
                      font=('Segoe UI', 10),
                      bg=ModernDarkTheme.BG_CARD,
                      fg=ModernDarkTheme.TEXT_PRIMARY,
                      selectcolor=ModernDarkTheme.BG_LIGHT,
                      activebackground=ModernDarkTheme.BG_CARD,
                      activeforeground=ModernDarkTheme.TEXT_PRIMARY).pack(anchor=tk.W)
        
        check_frame4 = tk.Frame(section, bg=ModernDarkTheme.BG_CARD)
        check_frame4.pack(fill=tk.X, pady=(0, 10))
        
        tk.Checkbutton(check_frame4, text="💾 Backup automático do banco", 
                      variable=self.auto_backup,
                      font=('Segoe UI', 10),
                      bg=ModernDarkTheme.BG_CARD,
                      fg=ModernDarkTheme.TEXT_PRIMARY,
                      selectcolor=ModernDarkTheme.BG_LIGHT,
                      activebackground=ModernDarkTheme.BG_CARD,
                      activeforeground=ModernDarkTheme.TEXT_PRIMARY).pack(anchor=tk.W)
    
    def create_action_buttons(self, parent):
        """Cria botões de ação das configurações."""
        section = self.create_section(parent, "💾 Ações")
        
        buttons_frame = tk.Frame(section, bg=ModernDarkTheme.BG_CARD)
        buttons_frame.pack(fill=tk.X)
        
        # Primeira linha de botões
        row1 = tk.Frame(buttons_frame, bg=ModernDarkTheme.BG_CARD)
        row1.pack(fill=tk.X, pady=(0, 10))
        
        # Salvar configurações
        save_btn = ModernDarkTheme.create_button(row1, "💾 SALVAR CONFIGURAÇÕES", 
                                                self.save_config,
                                                ModernDarkTheme.ACCENT_GREEN,
                                                font=('Segoe UI', 12, 'bold'))
        save_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=15, padx=(0, 10))
        
        # Testar configurações
        test_btn = ModernDarkTheme.create_button(row1, "🧪 TESTAR CONFIGURAÇÕES", 
                                               self.test_config,
                                               ModernDarkTheme.ACCENT_ORANGE,
                                               font=('Segoe UI', 12, 'bold'))
        test_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=15, padx=(10, 0))
        
        # Segunda linha de botões
        row2 = tk.Frame(buttons_frame, bg=ModernDarkTheme.BG_CARD)
        row2.pack(fill=tk.X)
        
        # Exportar configurações
        export_btn = ModernDarkTheme.create_button(row2, "📤 Exportar Config", 
                                                  self.export_config,
                                                  ModernDarkTheme.ACCENT_BLUE,
                                                  font=('Segoe UI', 10, 'bold'))
        export_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=12, padx=(0, 5))
        
        # Importar configurações
        import_btn = ModernDarkTheme.create_button(row2, "📥 Importar Config", 
                                                  self.import_config,
                                                  ModernDarkTheme.ACCENT_BLUE,
                                                  font=('Segoe UI', 10, 'bold'))
        import_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=12, padx=5)
        
        # Reset para padrão
        reset_btn = ModernDarkTheme.create_button(row2, "🔄 Restaurar Padrão", 
                                                 self.reset_config,
                                                 ModernDarkTheme.ACCENT_RED,
                                                 font=('Segoe UI', 10, 'bold'))
        reset_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=12, padx=(5, 0))
    
    def create_section(self, parent, title):
        """Cria seção de configuração."""
        section_frame = ModernDarkTheme.create_card(parent)
        section_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Header da seção
        header = tk.Frame(section_frame, bg=ModernDarkTheme.BG_LIGHT)
        header.pack(fill=tk.X)
        
        ModernDarkTheme.create_label(header, title, 
                                    font=('Segoe UI', 12, 'bold'),
                                    bg=ModernDarkTheme.BG_LIGHT).pack(pady=15)
        
        # Conteúdo da seção
        content = tk.Frame(section_frame, bg=ModernDarkTheme.BG_CARD)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        return content
    
    def save_config(self):
        """Salva configurações."""
        def run():
            try:
                self.log("💾 Salvando configurações...")
                
                # Email
                self.config.set('email', 'server', self.email_server_entry.get())
                self.config.set('email', 'port', int(self.email_port_entry.get()))
                self.config.set('email', 'email', self.email_address_entry.get())
                self.config.set('email', 'password', self.email_password_entry.get())
                self.config.set('email', 'max_emails', int(self.max_emails_entry.get()))
                
                # MySQL
                self.config.set('mysql', 'host', self.mysql_host_entry.get())
                self.config.set('mysql', 'user', self.mysql_user_entry.get())
                self.config.set('mysql', 'database', self.mysql_database_entry.get())
                
                # Filtros
                include_products = [p.strip() for p in self.include_products_text.get(1.0, tk.END).strip().split(',') if p.strip()]
                exclude_products = [p.strip() for p in self.exclude_products_text.get(1.0, tk.END).strip().split(',') if p.strip()]
                
                self.config.set('filters', 'produtos_incluir', include_products)
                self.config.set('filters', 'produtos_excluir', exclude_products)
                self.config.set('filters', 'valor_minimo', float(self.min_value_entry.get()))
                self.config.set('filters', 'valor_maximo', float(self.max_value_entry.get()))
                
                # Critérios de busca
                search_criteria = [c.strip() for c in self.search_criteria_text.get(1.0, tk.END).strip().split(',') if c.strip()]
                self.config.config['search_criteria'] = search_criteria
                
                # Automação
                self.config.set('automation', 'auto_send_mysql', self.auto_send_mysql.get())
                self.config.set('automation', 'auto_filter_items', self.auto_filter_items.get())
                self.config.set('automation', 'only_xml_files', self.only_xml_files.get())
                self.config.set('automation', 'auto_backup', self.auto_backup.get())
                
                # Salva arquivo
                if self.config.save_config():
                    self.log("✅ Configurações salvas com sucesso!")
                    messagebox.showinfo("Sucesso", "✅ Configurações salvas com sucesso!")
                else:
                    raise Exception("Falha ao salvar arquivo de configuração")
                    
            except Exception as e:
                self.log(f"❌ Erro ao salvar configurações: {e}")
                messagebox.showerror("Erro", f"❌ Erro ao salvar configurações:\n\n{str(e)}")
        
        threading.Thread(target=run, daemon=True).start()
    
    def test_config(self):
        """Testa configurações."""
        def run():
            try:
                self.log("🧪 Testando configurações...")
                
                # Testa email
                try:
                    import imaplib
                    mail = imaplib.IMAP4_SSL(
                        self.email_server_entry.get(),
                        int(self.email_port_entry.get())
                    )
                    mail.login(
                        self.email_address_entry.get(),
                        self.email_password_entry.get()
                    )
                    mail.select('INBOX')
                    mail.close()
                    mail.logout()
                    
                    self.log("✅ Email: Conexão OK")
                    
                except Exception as e:
                    self.log(f"❌ Email: {e}")
                
                # Testa MySQL
                try:
                    import mysql.connector
                    conn = mysql.connector.connect(
                        host=self.mysql_host_entry.get(),
                        user=self.mysql_user_entry.get(),
                        password='',
                        database=self.mysql_database_entry.get(),
                        connect_timeout=10
                    )
                    cursor = conn.cursor()
                    cursor.execute("SELECT COUNT(*) FROM itens")
                    count = cursor.fetchone()[0]
                    cursor.close()
                    conn.close()
                    
                    self.log(f"✅ MySQL: Conexão OK ({count} itens)")
                    
                except Exception as e:
                    self.log(f"❌ MySQL: {e}")
                
                messagebox.showinfo("Teste Concluído", 
                    "🧪 Teste de configurações concluído!\n\nVerifique o log para detalhes.")
                
            except Exception as e:
                self.log(f"❌ Erro no teste: {e}")
                messagebox.showerror("Erro", f"❌ Erro no teste:\n\n{str(e)}")
        
        threading.Thread(target=run, daemon=True).start()
    
    def export_config(self):
        """Exporta configurações para arquivo."""
        file_path = filedialog.asksaveasfilename(
            title="Exportar configurações",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            if self.config.export_config(file_path):
                self.log(f"📤 Configurações exportadas: {file_path}")
                messagebox.showinfo("Sucesso", "Configurações exportadas com sucesso!")
            else:
                messagebox.showerror("Erro", "Erro ao exportar configurações")
    
    def import_config(self):
        """Importa configurações de arquivo."""
        file_path = filedialog.askopenfilename(
            title="Importar configurações",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            if messagebox.askyesno("Confirmar", "Importar configurações substituirá as atuais. Continuar?"):
                if self.config.import_config(file_path):
                    self.log(f"📥 Configurações importadas: {file_path}")
                    messagebox.showinfo("Sucesso", "Configurações importadas! Reinicie o sistema para aplicar.")
                else:
                    messagebox.showerror("Erro", "Erro ao importar configurações")
    
    def reset_config(self):
        """Reseta configurações para padrão."""
        if messagebox.askyesno("Confirmar Reset", 
            "🔄 Restaurar configurações padrão?\n\nTodas as configurações atuais serão perdidas."):
            
            if self.config.reset_to_defaults():
                self.log("🔄 Configurações restauradas para padrão")
                messagebox.showinfo("Reset", "Configurações restauradas! Reinicie o sistema para aplicar.")
            else:
                messagebox.showerror("Erro", "Erro ao restaurar configurações")
                                
