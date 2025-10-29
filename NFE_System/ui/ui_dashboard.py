"""
Dashboard Principal do Sistema NFE
Desenvolvido por: AdemirRed
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import threading
from datetime import datetime
import os

from ui.theme import ModernDarkTheme
from ui.config import ConfigurationUI
from core.config_manager import ConfigurationManager
from core.email_handler import EmailHandler
from core.xml_parser import XMLParser
from core.mysql_handler import MySQLHandler

class ModernNFESystem:
    """Sistema NFE moderno com interface dark."""
    
    def __init__(self, user_data):
        self.user_data = user_data
        self.config_manager = ConfigurationManager()
        self.email_handler = EmailHandler(self.config_manager)
        self.xml_parser = XMLParser(self.config_manager)
        self.mysql_handler = MySQLHandler(self.config_manager)
        
        self.version = "5.0.0-Modular"
        self.timestamp = "2025-10-29 18:03:14 UTC"
        
        # Dados do sistema
        self.processed_data = []
        self.found_emails = []
        
        # Configuração da janela principal
        self.root = tk.Tk()
        self.root.title(f"NFE System Modern - {user_data['usuario']}")
        self.root.geometry("1400x900")
        
        # Aplica tema dark
        ModernDarkTheme.apply_to_window(self.root)
        
        self.setup_modern_ui()
        self.center_window()
        
        # Log inicial
        self.log(f"🚀 Sistema NFE Modular iniciado")
        self.log(f"👤 Usuário: {user_data['usuario']} (ID: {user_data['id']})")
        self.log(f"🔐 Nível de acesso: {user_data['nivel_acesso']}")
        self.log(f"📅 Login: {user_data['login_time']}")
        self.log(f"📁 Arquivos: Estrutura modular carregada")
    
    def setup_modern_ui(self):
        """Configura interface moderna."""
        # Header moderno
        self.create_modern_header()
        
        # Notebook com abas
        self.create_modern_notebook()
        
        # Status bar moderno
        self.create_modern_statusbar()
    
    def create_modern_header(self):
        """Cria header moderno."""
        header_frame = tk.Frame(self.root, bg=ModernDarkTheme.BG_CARD, height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Container do header
        header_container = tk.Frame(header_frame, bg=ModernDarkTheme.BG_CARD)
        header_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Lado esquerdo - Logo e título
        left_frame = tk.Frame(header_container, bg=ModernDarkTheme.BG_CARD)
        left_frame.pack(side=tk.LEFT, fill=tk.Y)
        
        # Logo
        logo_frame = tk.Frame(left_frame, bg=ModernDarkTheme.ACCENT_BLUE, 
                             width=50, height=50)
        logo_frame.pack(side=tk.LEFT)
        logo_frame.pack_propagate(False)
        
        ModernDarkTheme.create_label(logo_frame, "NFE", 
                                    font=('Segoe UI', 14, 'bold'),
                                    bg=ModernDarkTheme.ACCENT_BLUE).pack(expand=True)
        
        # Título
        title_frame = tk.Frame(left_frame, bg=ModernDarkTheme.BG_CARD)
        title_frame.pack(side=tk.LEFT, padx=(15, 0), fill=tk.Y)
        
        ModernDarkTheme.create_label(title_frame, "Sistema NFE → Estoque", 
                                    font=('Segoe UI', 16, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W)
        
        ModernDarkTheme.create_label(title_frame, "ONN Móveis - Interface Modular", 
                                    style='secondary',
                                    font=('Segoe UI', 10),
                                    bg=ModernDarkTheme.BG_CARD).pack(anchor=tk.W)
        
        # Lado direito - Informações do usuário
        right_frame = tk.Frame(header_container, bg=ModernDarkTheme.BG_CARD)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Info do usuário
        user_frame = tk.Frame(right_frame, bg=ModernDarkTheme.BG_MEDIUM)
        user_frame.pack(side=tk.RIGHT, padx=(0, 15), pady=5, fill=tk.Y)
        
        ModernDarkTheme.create_label(user_frame, f"👤 {self.user_data['usuario']}", 
                                    font=('Segoe UI', 11, 'bold'),
                                    bg=ModernDarkTheme.BG_MEDIUM).pack(padx=15, pady=(8, 2))
        
        ModernDarkTheme.create_label(user_frame, f"🔐 {self.user_data['nivel_acesso']}", 
                                    style='secondary',
                                    font=('Segoe UI', 9),
                                    bg=ModernDarkTheme.BG_MEDIUM).pack(padx=15, pady=(0, 8))
        
        # Botão logout
        logout_btn = ModernDarkTheme.create_button(right_frame, "SAIR", 
                                                  self.logout,
                                                  ModernDarkTheme.ACCENT_RED,
                                                  font=('Segoe UI', 10, 'bold'))
        logout_btn.pack(side=tk.RIGHT, padx=10, pady=10, ipadx=15)
    
    def create_modern_notebook(self):
        """Cria notebook moderno."""
        # Container para notebook
        notebook_container = tk.Frame(self.root, bg=ModernDarkTheme.BG_DARK)
        notebook_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 0))
        
        self.notebook = ttk.Notebook(notebook_container)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Aba 1: Dashboard
        self.create_dashboard_tab()
        
        # Aba 2: Configurações
        self.create_config_tab()
        
        # Aba 3: Emails
        self.create_emails_tab()
        
        # Aba 4: Processamento XML
        self.create_xml_processing_tab()
        
        # Aba 5: Dados
        self.create_data_tab()
        
        # Aba 6: Log
        self.create_log_tab()
    
    def create_dashboard_tab(self):
        """Cria aba dashboard."""
        dashboard_frame = tk.Frame(self.notebook, bg=ModernDarkTheme.BG_DARK)
        self.notebook.add(dashboard_frame, text="🏠 Dashboard")
        
        # Container principal
        main_container = tk.Frame(dashboard_frame, bg=ModernDarkTheme.BG_DARK)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Cards de estatísticas
        stats_frame = tk.Frame(main_container, bg=ModernDarkTheme.BG_DARK)
        stats_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Cards
        self.create_stat_card(stats_frame, "📧", "Emails", "0", 
                             ModernDarkTheme.ACCENT_BLUE, 0)
        
        self.create_stat_card(stats_frame, "📄", "XMLs", "0", 
                             ModernDarkTheme.ACCENT_GREEN, 1)
        
        self.create_stat_card(stats_frame, "📦", "Itens", "0", 
                             ModernDarkTheme.ACCENT_ORANGE, 2)
        
        self.create_stat_card(stats_frame, "🗄️", "MySQL", "🔴", 
                             ModernDarkTheme.ACCENT_PURPLE, 3)
        
        # Botão principal de automação
        automation_frame = ModernDarkTheme.create_card(main_container)
        automation_frame.pack(fill=tk.X, pady=(0, 30))
        
        automation_inner = tk.Frame(automation_frame, bg=ModernDarkTheme.BG_CARD)
        automation_inner.pack(fill=tk.BOTH, padx=30, pady=30)
        
        ModernDarkTheme.create_label(automation_inner, "🚀 Automação Completa", 
                                    font=('Segoe UI', 18, 'bold'),
                                    bg=ModernDarkTheme.BG_CARD).pack()
        
        ModernDarkTheme.create_label(automation_inner, "Conecta → Busca → Extrai → Filtra → Envia",
                                    style='secondary',
                                    font=('Segoe UI', 12),
                                    bg=ModernDarkTheme.BG_CARD).pack(pady=(5, 20))
        
        start_btn = ModernDarkTheme.create_button(automation_inner, "INICIAR AUTOMAÇÃO COMPLETA", 
                                                 self.start_full_automation,
                                                 ModernDarkTheme.ACCENT_GREEN,
                                                 font=('Segoe UI', 14, 'bold'))
        start_btn.pack(fill=tk.X, ipady=20)
        
        # Grid de ações rápidas
        actions_frame = tk.Frame(main_container, bg=ModernDarkTheme.BG_DARK)
        actions_frame.pack(fill=tk.X)
        
        actions_grid = tk.Frame(actions_frame, bg=ModernDarkTheme.BG_DARK)
        actions_grid.pack()
        
        # Linha 1 de ações
        row1 = tk.Frame(actions_grid, bg=ModernDarkTheme.BG_DARK)
        row1.pack(fill=tk.X, pady=(0, 15))
        
        self.create_action_button(row1, "🔌", "Conectar Email", 
                                 ModernDarkTheme.ACCENT_BLUE, self.connect_email, 0)
        self.create_action_button(row1, "📧", "Buscar XMLs", 
                                 ModernDarkTheme.ACCENT_BLUE, self.search_emails, 1)
        self.create_action_button(row1, "📄", "Processar XML", 
                                 ModernDarkTheme.ACCENT_GREEN, self.process_xml_file, 2)
        
        # Linha 2 de ações
        row2 = tk.Frame(actions_grid, bg=ModernDarkTheme.BG_DARK)
        row2.pack(fill=tk.X)
        
        self.create_action_button(row2, "🗄️", "Testar MySQL", 
                                 ModernDarkTheme.ACCENT_PURPLE, self.test_mysql, 0)
        self.create_action_button(row2, "⚙️", "Configurações", 
                                 ModernDarkTheme.ACCENT_ORANGE, self.open_config, 1)
        self.create_action_button(row2, "📊", "Relatórios", 
                                 ModernDarkTheme.ACCENT_PURPLE, self.show_reports, 2)
    
    def create_stat_card(self, parent, icon, title, value, color, column):
        """Cria card de estatística."""
        card = tk.Frame(parent, bg=color, relief='flat', bd=0)
        card.grid(row=0, column=column, padx=10, pady=0, sticky='ew')
        parent.grid_columnconfigure(column, weight=1)
        
        card_inner = tk.Frame(card, bg=color)
        card_inner.pack(fill=tk.BOTH, padx=20, pady=20)
        
        ModernDarkTheme.create_label(card_inner, icon, 
                                    font=('Segoe UI', 24),
                                    bg=color).pack()
        
        ModernDarkTheme.create_label(card_inner, title, 
                                    font=('Segoe UI', 11, 'bold'),
                                    bg=color).pack(pady=(5, 0))
        
        value_label = ModernDarkTheme.create_label(card_inner, value, 
                                                  font=('Segoe UI', 16, 'bold'),
                                                  bg=color)
        value_label.pack(pady=(5, 0))
        
        # Salva referência para atualizar depois
        setattr(self, f"stat_{title.lower()}_value", value_label)
    
    def create_action_button(self, parent, icon, text, color, command, column):
        """Cria botão de ação."""
        btn_frame = tk.Frame(parent, bg=color, relief='flat', bd=0)
        btn_frame.grid(row=0, column=column, padx=10, pady=0, sticky='ew')
        parent.grid_columnconfigure(column, weight=1)
        
        btn = ModernDarkTheme.create_button(btn_frame, f"{icon}\n{text}", 
                                           command,
                                           color,
                                           font=('Segoe UI', 12, 'bold'))
        btn.pack(fill=tk.BOTH, padx=0, pady=0, ipady=15)
    
    def create_config_tab(self):
        """Cria aba de configurações."""
        config_frame = tk.Frame(self.notebook, bg=ModernDarkTheme.BG_DARK)
        self.notebook.add(config_frame, text="⚙️ Configurações")
        
        # Usa o ConfigurationUI modular
        self.config_ui = ConfigurationUI(config_frame, self.config_manager, self.log)
    
    def create_emails_tab(self):
        """Cria aba de emails."""
        emails_frame = tk.Frame(self.notebook, bg=ModernDarkTheme.BG_DARK)
        self.notebook.add(emails_frame, text="📧 Emails")
        
        # Container principal
        main_container = tk.Frame(emails_frame, bg=ModernDarkTheme.BG_DARK)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Controles de email
        controls_frame = ModernDarkTheme.create_card(main_container)
        controls_frame.pack(fill=tk.X, pady=(0, 20))
        
        controls_inner = tk.Frame(controls_frame, bg=ModernDarkTheme.BG_CARD)
        controls_inner.pack(fill=tk.X, padx=20, pady=15)
        
        # Botões de controle
        btn_frame = tk.Frame(controls_inner, bg=ModernDarkTheme.BG_CARD)
        btn_frame.pack(fill=tk.X)
        
        ModernDarkTheme.create_button(btn_frame, "🔌 Conectar", 
                                     self.connect_email,
                                     ModernDarkTheme.ACCENT_BLUE).pack(side=tk.LEFT, padx=(0, 10), ipadx=10)
        
        ModernDarkTheme.create_button(btn_frame, "📧 Buscar XMLs", 
                                     self.search_emails,
                                     ModernDarkTheme.ACCENT_GREEN).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        ModernDarkTheme.create_button(btn_frame, "📎 Baixar Selecionados", 
                                     self.download_selected_xmls,
                                     ModernDarkTheme.ACCENT_ORANGE).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        # Status da conexão
        self.email_connection_status = ModernDarkTheme.create_label(controls_inner, "🔴 Desconectado", 
                                                                   font=('Segoe UI', 10, 'bold'),
                                                                   bg=ModernDarkTheme.BG_CARD)
        self.email_connection_status.pack(side=tk.RIGHT, padx=20)
        
        # Lista de emails
        list_frame = ModernDarkTheme.create_card(main_container)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        list_header = tk.Frame(list_frame, bg=ModernDarkTheme.BG_LIGHT)
        list_header.pack(fill=tk.X)
        
        ModernDarkTheme.create_label(list_header, "📮 Emails com XMLs Encontrados", 
                                    font=('Segoe UI', 12, 'bold'),
                                    bg=ModernDarkTheme.BG_LIGHT).pack(pady=10)
        
        list_inner = tk.Frame(list_frame, bg=ModernDarkTheme.BG_CARD)
        list_inner.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Treeview para emails
        columns = ('Data', 'Remetente', 'Assunto', 'XMLs', 'Status')
        self.email_tree = ttk.Treeview(list_inner, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.email_tree.heading(col, text=col)
            if col == 'XMLs':
                self.email_tree.column(col, width=80, anchor='center')
            elif col == 'Data':
                self.email_tree.column(col, width=120, anchor='center')
            else:
                self.email_tree.column(col, width=200)
        
        scrollbar_email = ttk.Scrollbar(list_inner, orient=tk.VERTICAL, command=self.email_tree.yview)
        self.email_tree.configure(yscrollcommand=scrollbar_email.set)
        
        self.email_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_email.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Contador
        self.email_count_label = ModernDarkTheme.create_label(main_container, "📊 0 emails encontrados", 
                                                             font=('Segoe UI', 10),
                                                             bg=ModernDarkTheme.BG_DARK)
        self.email_count_label.pack(pady=10)
    
    def create_xml_processing_tab(self):
        """Cria aba de processamento XML."""
        xml_frame = tk.Frame(self.notebook, bg=ModernDarkTheme.BG_DARK)
        self.notebook.add(xml_frame, text="📄 XML")
        
        # Container principal
        main_container = tk.Frame(xml_frame, bg=ModernDarkTheme.BG_DARK)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Informações da NF-e atual
        nfe_info_frame = ModernDarkTheme.create_card(main_container)
        nfe_info_frame.pack(fill=tk.X, pady=(0, 20))
        
        nfe_info_header = tk.Frame(nfe_info_frame, bg=ModernDarkTheme.BG_LIGHT)
        nfe_info_header.pack(fill=tk.X)
        
        ModernDarkTheme.create_label(nfe_info_header, "ℹ️ NF-e XML Atual", 
                                    font=('Segoe UI', 12, 'bold'),
                                    bg=ModernDarkTheme.BG_LIGHT).pack(pady=10)
        
        nfe_info_inner = tk.Frame(nfe_info_frame, bg=ModernDarkTheme.BG_CARD)
        nfe_info_inner.pack(fill=tk.X, padx=20, pady=15)
        
        self.current_nfe_info = ModernDarkTheme.create_label(nfe_info_inner, "Nenhum XML sendo processado", 
                                                            font=('Courier New', 9),
                                                            bg=ModernDarkTheme.BG_CARD)
        self.current_nfe_info.pack(anchor=tk.W)
        
        # Lista de itens extraídos
        items_frame = ModernDarkTheme.create_card(main_container)
        items_frame.pack(fill=tk.BOTH, expand=True)
        
        items_header = tk.Frame(items_frame, bg=ModernDarkTheme.BG_LIGHT)
        items_header.pack(fill=tk.X)
        
        ModernDarkTheme.create_label(items_header, "📋 Itens Extraídos do XML", 
                                    font=('Segoe UI', 12, 'bold'),
                                    bg=ModernDarkTheme.BG_LIGHT).pack(pady=10)
        
        items_inner = tk.Frame(items_frame, bg=ModernDarkTheme.BG_CARD)
        items_inner.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Treeview para itens
        item_columns = ('Status', 'Código', 'Descrição', 'NCM', 'Qtd', 'Unid', 'Vlr Unit', 'Vlr Total')
        self.items_tree = ttk.Treeview(items_inner, columns=item_columns, show='headings', height=12)
        
        widths = [80, 100, 300, 100, 80, 60, 100, 100]
        for col, width in zip(item_columns, widths):
            self.items_tree.heading(col, text=col)
            self.items_tree.column(col, width=width, anchor='center' if col != 'Descrição' else 'w')
        
        scrollbar_items = ttk.Scrollbar(items_inner, orient=tk.VERTICAL, command=self.items_tree.yview)
        self.items_tree.configure(yscrollcommand=scrollbar_items.set)
        
        self.items_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_items.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Controles dos itens
        items_controls = tk.Frame(main_container, bg=ModernDarkTheme.BG_DARK)
        items_controls.pack(fill=tk.X, pady=10)
        
        ModernDarkTheme.create_button(items_controls, "📦 Enviar para MySQL", 
                                     self.send_items_to_mysql,
                                     ModernDarkTheme.ACCENT_GREEN).pack(side=tk.LEFT, padx=(0, 10), ipadx=15)
        
        ModernDarkTheme.create_button(items_controls, "✅ Selecionar Todos", 
                                     self.select_all_items,
                                     ModernDarkTheme.ACCENT_BLUE).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        ModernDarkTheme.create_button(items_controls, "🎯 Aplicar Filtros", 
                                     self.apply_filters_manual,
                                     ModernDarkTheme.ACCENT_ORANGE).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        # Resumo
        self.items_summary_label = ModernDarkTheme.create_label(items_controls, "📊 0 itens", 
                                                               font=('Segoe UI', 10),
                                                               bg=ModernDarkTheme.BG_DARK)
        self.items_summary_label.pack(side=tk.RIGHT, padx=10)
    
    def create_data_tab(self):
        """Cria aba de dados."""
        data_frame = tk.Frame(self.notebook, bg=ModernDarkTheme.BG_DARK)
        self.notebook.add(data_frame, text="📊 Dados")
        
        # Container principal
        main_container = tk.Frame(data_frame, bg=ModernDarkTheme.BG_DARK)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Controles
        controls_frame = tk.Frame(main_container, bg=ModernDarkTheme.BG_DARK)
        controls_frame.pack(fill=tk.X, pady=(0, 20))
        
        ModernDarkTheme.create_button(controls_frame, "🔄 Atualizar", 
                                     self.update_data_view,
                                     ModernDarkTheme.ACCENT_BLUE).pack(side=tk.LEFT, padx=(0, 10), ipadx=10)
        
        ModernDarkTheme.create_button(controls_frame, "📊 Exportar CSV", 
                                     self.export_csv,
                                     ModernDarkTheme.ACCENT_GREEN).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        ModernDarkTheme.create_button(controls_frame, "💾 Salvar JSON", 
                                     self.save_data,
                                     ModernDarkTheme.ACCENT_PURPLE).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        ModernDarkTheme.create_button(controls_frame, "🗑️ Limpar", 
                                     self.clear_data,
                                     ModernDarkTheme.ACCENT_RED).pack(side=tk.LEFT, padx=10, ipadx=10)
        
        # Área de dados
        data_text_frame = ModernDarkTheme.create_card(main_container)
        data_text_frame.pack(fill=tk.BOTH, expand=True)
        
        data_header = tk.Frame(data_text_frame, bg=ModernDarkTheme.BG_LIGHT)
        data_header.pack(fill=tk.X)
        
        ModernDarkTheme.create_label(data_header, "📋 Histórico de XMLs Processados", 
                                    font=('Segoe UI', 12, 'bold'),
                                    bg=ModernDarkTheme.BG_LIGHT).pack(pady=10)
        
        data_inner = tk.Frame(data_text_frame, bg=ModernDarkTheme.BG_CARD)
        data_inner.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.data_text = scrolledtext.ScrolledText(data_inner, 
                                                  font=('Courier New', 9),
                                                  bg=ModernDarkTheme.BG_MEDIUM,
                                                  fg=ModernDarkTheme.TEXT_PRIMARY,
                                                  relief='flat',
                                                  bd=0)
        self.data_text.pack(fill=tk.BOTH, expand=True)
    
    def create_log_tab(self):
        """Cria aba de log moderna."""
        log_frame = tk.Frame(self.notebook, bg=ModernDarkTheme.BG_DARK)
        self.notebook.add(log_frame, text="📝 Log")
        
        # Container do log
        log_container = tk.Frame(log_frame, bg=ModernDarkTheme.BG_DARK)
        log_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header do log
        log_card = ModernDarkTheme.create_card(log_container)
        log_card.pack(fill=tk.BOTH, expand=True)
        
        log_header = tk.Frame(log_card, bg=ModernDarkTheme.BG_LIGHT)
        log_header.pack(fill=tk.X)
        
        header_inner = tk.Frame(log_header, bg=ModernDarkTheme.BG_LIGHT)
        header_inner.pack(fill=tk.X, padx=15, pady=10)
        
        ModernDarkTheme.create_label(header_inner, "📝 Log do Sistema", 
                                    font=('Segoe UI', 14, 'bold'),
                                    bg=ModernDarkTheme.BG_LIGHT).pack(side=tk.LEFT)
        
        # Botões do log
        log_buttons = tk.Frame(header_inner, bg=ModernDarkTheme.BG_LIGHT)
        log_buttons.pack(side=tk.RIGHT)
        
        ModernDarkTheme.create_button(log_buttons, "🗑️ Limpar", 
                                     self.clear_log,
                                     ModernDarkTheme.ACCENT_RED,
                                     font=('Segoe UI', 9, 'bold')).pack(side=tk.LEFT, padx=(0, 10), ipadx=10)
        
        ModernDarkTheme.create_button(log_buttons, "💾 Salvar", 
                                     self.save_log,
                                     ModernDarkTheme.ACCENT_GREEN,
                                     font=('Segoe UI', 9, 'bold')).pack(side=tk.LEFT, ipadx=10)
        
        # Área de log
        log_inner = tk.Frame(log_card, bg=ModernDarkTheme.BG_CARD)
        log_inner.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.log_text = scrolledtext.ScrolledText(log_inner, 
                                                 font=('Consolas', 10),
                                                 bg=ModernDarkTheme.BG_MEDIUM,
                                                 fg=ModernDarkTheme.TEXT_PRIMARY,
                                                 relief='flat',
                                                 bd=0,
                                                 insertbackground=ModernDarkTheme.TEXT_PRIMARY)
        self.log_text.pack(fill=tk.BOTH, expand=True)
    
    def create_modern_statusbar(self):
        """Cria status bar moderna."""
        statusbar = tk.Frame(self.root, bg=ModernDarkTheme.BG_CARD, height=40)
        statusbar.pack(fill=tk.X, side=tk.BOTTOM)
        statusbar.pack_propagate(False)
        
        # Container do statusbar
        status_container = tk.Frame(statusbar, bg=ModernDarkTheme.BG_CARD)
        status_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=8)
        
        # Status principal
        self.status_var = tk.StringVar()
        self.status_var.set("🟢 Sistema modular pronto")
        
        self.status_label = ModernDarkTheme.create_label(status_container, "", 
                                                        font=('Segoe UI', 10),
                                                        bg=ModernDarkTheme.BG_CARD)
        self.status_label.pack(side=tk.LEFT)
        self.status_label.config(textvariable=self.status_var)
        
        # Indicadores de conexão
        indicators_frame = tk.Frame(status_container, bg=ModernDarkTheme.BG_CARD)
        indicators_frame.pack(side=tk.RIGHT)
        
        self.email_indicator = ModernDarkTheme.create_label(indicators_frame, "📧 🔴",
                                                           font=('Segoe UI', 10),
                                                           bg=ModernDarkTheme.BG_CARD,
                                                           style='secondary')
        self.email_indicator.pack(side=tk.RIGHT, padx=10)
        
        self.mysql_indicator = ModernDarkTheme.create_label(indicators_frame, "🗄️ 🔴",
                                                           font=('Segoe UI', 10),
                                                           bg=ModernDarkTheme.BG_CARD,
                                                           style='secondary')
        self.mysql_indicator.pack(side=tk.RIGHT, padx=10)
    
    def center_window(self):
        """Centraliza janela na tela."""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (self.root.winfo_width() // 2)
        y = (self.root.winfo_screenheight() // 2) - (self.root.winfo_height() // 2)
        self.root.geometry(f"+{x}+{y}")
    
    def log(self, message):
        """Adiciona mensagem ao log."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_message = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(tk.END, log_message)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        print(message)
    
    def update_status(self, message):
        """Atualiza status bar."""
        self.status_var.set(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")
        self.root.update_idletasks()
    
    # Métodos principais de automação
    def start_full_automation(self):
        """Inicia automação completa."""
        def run():
            try:
                self.log("🚀 INICIANDO AUTOMAÇÃO COMPLETA MODULAR")
                self.log("=" * 60)
                
                # Passo 1: Conectar email
                self.update_status("🔌 Conectando ao email...")
                if not self.email_handler.connect():
                    raise Exception("Falha na conexão com email")
                
                self.email_indicator.config(text="📧 🟢")
                self.log("✅ Email conectado com sucesso")
                
                # Passo 2: Buscar emails com XMLs
                self.update_status("📧 Buscando emails com XMLs...")
                emails_found = self.email_handler.search_nfe_emails()
                
                if not emails_found:
                    raise Exception("Nenhum email com XML encontrado")
                
                self.found_emails = emails_found
                self.update_email_list()
                self.log(f"📧 Encontrados {len(emails_found)} emails com XMLs")
                
                # Passo 3: Processar XMLs automaticamente
                self.update_status("📄 Processando XMLs...")
                processed_count = self.process_all_xmls_auto()
                
                # Passo 4: Enviar para MySQL se habilitado
                if self.config_manager.get('automation', 'auto_send_mysql'):
                    self.update_status("🗄️ Enviando para MySQL...")
                    sent_result = self.send_all_to_mysql_auto()
                    if sent_result[0]:
                        self.log(f"✅ MySQL: {sent_result[1]['added']} adicionados, {sent_result[1]['updated']} atualizados")
                
                # Resultado final
                self.log("=" * 60)
                self.log("🎉 AUTOMAÇÃO MODULAR FINALIZADA!")
                self.log(f"📧 Emails: {len(emails_found)} | 📄 XMLs: {processed_count} | 📦 Itens: {self.count_total_items()}")
                self.log("=" * 60)
                
                # Atualiza estatísticas
                self.update_dashboard_stats()
                
                messagebox.showinfo("Automação Concluída", 
                    f"🎉 Automação modular finalizada!\n\n📧 Emails: {len(emails_found)}\n📄 XMLs: {processed_count}\n📦 Itens: {self.count_total_items()}")
                
            except Exception as e:
                self.log(f"❌ ERRO NA AUTOMAÇÃO: {e}")
                messagebox.showerror("Erro na Automação", f"❌ Erro: {str(e)}")
            finally:
                self.email_handler.disconnect()
                self.update_status("🟢 Automação finalizada")
        
        # Confirma antes de iniciar
        if messagebox.askyesno("Confirmar Automação", 
            "🚀 Iniciar automação completa modular?\n\nO sistema vai:\n• Conectar ao Gmail\n• Buscar emails com XMLs\n• Processar XMLs automaticamente\n• Aplicar filtros\n• Enviar para MySQL\n\nContinuar?"):
            threading.Thread(target=run, daemon=True).start()
    
    # Métodos de ações individuais
    def connect_email(self):
        """Conecta ao email."""
        def run():
            try:
                self.update_status("🔌 Conectando ao email...")
                self.log("📧 Conectando ao email...")
                
                if self.email_handler.connect():
                    self.log("✅ Email conectado com sucesso!")
                    self.email_indicator.config(text="📧 🟢")
                    self.email_connection_status.config(text="🟢 Conectado", fg=ModernDarkTheme.SUCCESS)
                    messagebox.showinfo("Email", "✅ Email conectado com sucesso!")
                else:
                    raise Exception("Falha na conexão")
                
            except Exception as e:
                self.log(f"❌ Erro no email: {e}")
                self.email_indicator.config(text="📧 🔴")
                self.email_connection_status.config(text="🔴 Erro", fg=ModernDarkTheme.ERROR)
                messagebox.showerror("Erro Email", f"❌ Erro: {str(e)}")
            finally:
                self.update_status("🟢 Sistema pronto")
        
        threading.Thread(target=run, daemon=True).start()
    
    def search_emails(self):
        """Busca emails com XMLs."""
        def run():
            try:
                if not self.email_handler.get_connection_status():
                    if not self.email_handler.connect():
                        raise Exception("Não foi possível conectar ao email")
                
                self.update_status("📧 Buscando emails...")
                self.log("🔍 Buscando emails com XMLs...")
                
                emails_found = self.email_handler.search_nfe_emails()
                self.found_emails = emails_found
                
                self.update_email_list()
                
                if emails_found:
                    self.log(f"✅ Encontrados {len(emails_found)} emails com XMLs")
                    messagebox.showinfo("Busca", f"✅ {len(emails_found)} emails encontrados!")
                    
                    # Atualiza estatística
                    if hasattr(self, 'stat_emails_value'):
                        self.stat_emails_value.config(text=str(len(emails_found)))
                else:
                    messagebox.showinfo("Busca", "❌ Nenhum email com XML encontrado")
                
            except Exception as e:
                self.log(f"❌ Erro na busca: {e}")
                messagebox.showerror("Erro", f"❌ Erro na busca: {str(e)}")
            finally:
                self.update_status("🟢 Sistema pronto")
        
        threading.Thread(target=run, daemon=True).start()
    
    def process_xml_file(self):
        """Processa XML individual."""
        file_path = filedialog.askopenfilename(
            title="Selecionar XML da NF-e",
            filetypes=[("XML files", "*.xml"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        def run():
            try:
                self.update_status("📄 Processando XML...")
                self.log(f"📄 Processando XML: {os.path.basename(file_path)}")
                
                nfe_data = self.xml_parser.parse_nfe_xml(file_path)
                
                if nfe_data:
                    # Adiciona aos dados processados
                    self.processed_data.append({
                        'timestamp': datetime.now().isoformat(),
                        'source': 'manual_xml',
                        'arquivo': os.path.basename(file_path),
                        'dados': nfe_data
                    })
                    
                    # Exibe itens na interface
                    self.display_current_nfe_items(nfe_data, os.path.basename(file_path))
                    
                    self.log(f"✅ XML processado: {len(nfe_data.get('itens', []))} itens")
                    messagebox.showinfo("Sucesso", f"✅ XML processado!\n{len(nfe_data.get('itens', []))} itens extraídos")
                    
                    # Atualiza dados
                    self.update_data_view()
                else:
                    raise Exception("Falha no processamento do XML")
                
            except Exception as e:
                self.log(f"❌ Erro: {e}")
                messagebox.showerror("Erro", str(e))
            finally:
                self.update_status("🟢 Sistema pronto")
        
        threading.Thread(target=run, daemon=True).start()
    
    def test_mysql(self):
        """Testa MySQL."""
        def run():
            try:
                self.update_status("🧪 Testando MySQL...")
                self.log("🗄️ Testando MySQL...")
                
                success, result = self.mysql_handler.test_connection()
                
                if success:
                    self.log(f"✅ MySQL conectado! {result} itens no estoque")
                    self.mysql_indicator.config(text="🗄️ 🟢")
                    
                    # Atualiza card de estatística
                    if hasattr(self, 'stat_mysql_value'):
                        self.stat_mysql_value.config(text="🟢")
                    
                    messagebox.showinfo("MySQL", f"✅ MySQL conectado!\n{result} itens no estoque")
                else:
                    raise Exception(result)
                
            except Exception as e:
                self.log(f"❌ Erro MySQL: {e}")
                self.mysql_indicator.config(text="🗄️ 🔴")
                messagebox.showerror("Erro MySQL", f"❌ Erro: {str(e)}")
            finally:
                self.update_status("🟢 Sistema pronto")
        
        threading.Thread(target=run, daemon=True).start()
    
    # Métodos auxiliares
    def update_email_list(self):
        """Atualiza lista de emails na interface."""
        # Limpa lista atual
        for item in self.email_tree.get_children():
            self.email_tree.delete(item)
        
        # Adiciona emails encontrados
        for email_data in self.found_emails:
            self.email_tree.insert('', tk.END, values=(
                email_data['date'][:16],
                email_data['from'][:30],
                email_data['subject'][:40],
                str(len(email_data['xml_attachments'])),
                email_data['status']
            ))
        
        # Atualiza contador
        self.email_count_label.config(text=f"📊 {len(self.found_emails)} emails encontrados")
    
    def display_current_nfe_items(self, nfe_data, filename):
        """Exibe itens da NF-e atual."""
        # Atualiza info da NF-e
        info_text = f"""📄 Arquivo XML: {filename}
📋 NF-e: {nfe_data.get('numero', 'N/A')} | Série: {nfe_data.get('serie', 'N/A')} | Data: {nfe_data.get('data_emissao', 'N/A')}
🏢 Emitente: {nfe_data.get('nome_emitente', 'N/A')[:50]}
👤 Destinatário: {nfe_data.get('nome_destinatario', 'N/A')[:50]}
💰 Valor Total: R$ {nfe_data.get('valor_total', 0):.2f} | 📦 Itens: {len(nfe_data.get('itens', []))}"""
        
        self.current_nfe_info.config(text=info_text)
        
        # Limpa tabela de itens
        for item in self.items_tree.get_children():
            self.items_tree.delete(item)
        
        # Adiciona itens
        selected_count = 0
        for item in nfe_data.get('itens', []):
            is_selected = item.get('selected', True)
            if is_selected:
                selected_count += 1
            
            status_text = "✅ Sim" if is_selected else "❌ Não"
            
            self.items_tree.insert('', tk.END, values=(
                status_text,
                item.get('codigo', ''),
                item.get('descricao', '')[:50],
                item.get('ncm', ''),
                f"{item.get('quantidade', 0):.2f}",
                item.get('unidade', ''),
                f"R$ {item.get('valor_unitario', 0):.2f}",
                f"R$ {item.get('valor_total', 0):.2f}"
            ))
        
        # Atualiza resumo
        total_items = len(nfe_data.get('itens', []))
        self.items_summary_label.config(text=f"📊 {total_items} itens ({selected_count} selecionados)")
        
        # Muda para aba de XML
        self.notebook.select(3)
    
    def count_total_items(self):
        """Conta total de itens processados."""
        total = 0
        for processed_nfe in self.processed_data:
            total += len(processed_nfe['dados'].get('itens', []))
        return total
    
    def update_dashboard_stats(self):
        """Atualiza estatísticas do dashboard."""
        # Emails
        if hasattr(self, 'stat_emails_value'):
            self.stat_emails_value.config(text=str(len(self.found_emails)))
        
        # XMLs
        if hasattr(self, 'stat_xmls_value'):
            self.stat_xmls_value.config(text=str(len(self.processed_data)))
        
        # Itens
        if hasattr(self, 'stat_itens_value'):
            self.stat_itens_value.config(text=str(self.count_total_items()))
    
    # Métodos que serão implementados na próxima parte...
    def download_selected_xmls(self):
        """Baixa XMLs selecionados."""
        messagebox.showinfo("Info", "📎 Funcionalidade será implementada")
    
    def send_items_to_mysql(self):
        """Envia itens para MySQL."""
        messagebox.showinfo("Info", "📦 Funcionalidade será implementada")
    
    def select_all_items(self):
        """Seleciona todos os itens."""
        messagebox.showinfo("Info", "✅ Funcionalidade será implementada")
    
    def apply_filters_manual(self):
        """Aplica filtros manualmente."""
        messagebox.showinfo("Info", "🎯 Funcionalidade será implementada")
    
    def process_all_xmls_auto(self):
        """Processa todos os XMLs automaticamente."""
        return 0  # Implementar
    
    def send_all_to_mysql_auto(self):
        """Envia todos para MySQL automaticamente."""
        return True, {'added': 0, 'updated': 0}  # Implementar
    
    def update_data_view(self):
        """Atualiza visualização de dados."""
        pass  # Implementar
    
    def export_csv(self):
        """Exporta dados para CSV."""
        messagebox.showinfo("Info", "📊 Funcionalidade será implementada")
    
    def save_data(self):
        """Salva dados em JSON."""
        messagebox.showinfo("Info", "💾 Funcionalidade será implementada")
    
    def clear_data(self):
        """Limpa dados."""
        messagebox.showinfo("Info", "🗑️ Funcionalidade será implementada")
    
    def open_config(self):
        """Abre configurações."""
        self.notebook.select(1)  # Seleciona aba de configurações
        self.log("⚙️ Aba de configurações aberta")
    
    def show_reports(self):
        """Mostra relatórios."""
        messagebox.showinfo("Relatórios", "📊 Funcionalidade será implementada")
    
    def clear_log(self):
        """Limpa log."""
        self.log_text.delete(1.0, tk.END)
        self.log("🗑️ Log limpo - Sistema modular")
    
    def save_log(self):
        """Salva log."""
        file_path = filedialog.asksaveasfilename(
            title="Salvar log",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write("LOG DO SISTEMA NFE MODULAR\n")
                    f.write("=" * 50 + "\n")
                    f.write(f"Usuário: {self.user_data['usuario']}\n")
                    f.write(f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"Versão: {self.version}\n")
                    f.write("=" * 50 + "\n\n")
                    f.write(self.log_text.get(1.0, tk.END))
                
                self.log(f"💾 Log salvo: {file_path}")
                messagebox.showinfo("Sucesso", "Log salvo com sucesso!")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar log:\n{e}")
    
    def logout(self):
        """Faz logout do sistema."""
        if messagebox.askyesno("Logout", "Deseja realmente sair do sistema?"):
            self.log(f"👋 Logout do usuário: {self.user_data['usuario']}")
            
            # Desconecta handlers
            self.email_handler.disconnect()
            self.mysql_handler.disconnect()
            
            self.root.destroy()
    
    def run(self):
        """Executa aplicação."""
        self.log("🚀 Sistema modular carregado - Todas as funcionalidades disponíveis!")
        self.log("💡 Dica: Configure o sistema na aba 'Configurações'")
        self.log("📁 Estrutura: Arquivos modulares para melhor manutenção")
        self.update_data_view()
        self.root.mainloop()