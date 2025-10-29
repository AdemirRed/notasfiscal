"""
Tema Dark Moderno Profissional
Desenvolvido por: AdemirRed
"""

import tkinter as tk
from tkinter import ttk

class ModernDarkTheme:
    """Tema dark moderno profissional."""
    
    # Cores principais
    BG_DARK = '#1e1e1e'
    BG_MEDIUM = '#2d2d2d'
    BG_LIGHT = '#3e3e3e'
    BG_CARD = '#252525'
    
    # Cores de texto
    TEXT_PRIMARY = '#ffffff'
    TEXT_SECONDARY = '#b0b0b0'
    TEXT_MUTED = '#808080'
    
    # Cores de destaque
    ACCENT_BLUE = '#0078d4'
    ACCENT_GREEN = '#107c10'
    ACCENT_RED = '#d13438'
    ACCENT_ORANGE = '#ff8c00'
    ACCENT_PURPLE = '#5c2d91'
    
    # Cores de status
    SUCCESS = '#107c10'
    WARNING = '#ff8c00'
    ERROR = '#d13438'
    INFO = '#0078d4'
    
    # Bordas e separadores
    BORDER_COLOR = '#404040'
    HOVER_COLOR = '#404040'
    
    @staticmethod
    def apply_to_window(root):
        """Aplica tema dark à janela."""
        root.configure(bg=ModernDarkTheme.BG_DARK)
        
        style = ttk.Style()
        style.theme_use('clam')
        
        # Notebook
        style.configure('TNotebook', 
                       background=ModernDarkTheme.BG_DARK,
                       borderwidth=0)
        style.configure('TNotebook.Tab',
                       background=ModernDarkTheme.BG_MEDIUM,
                       foreground=ModernDarkTheme.TEXT_SECONDARY,
                       padding=[15, 8],
                       borderwidth=0)
        style.map('TNotebook.Tab',
                 background=[('selected', ModernDarkTheme.BG_LIGHT)],
                 foreground=[('selected', ModernDarkTheme.TEXT_PRIMARY)])
        
        # Frame
        style.configure('TFrame', background=ModernDarkTheme.BG_DARK)
        
        # Treeview
        style.configure('Treeview',
                       background=ModernDarkTheme.BG_MEDIUM,
                       foreground=ModernDarkTheme.TEXT_PRIMARY,
                       fieldbackground=ModernDarkTheme.BG_MEDIUM,
                       borderwidth=0)
        style.configure('Treeview.Heading',
                       background=ModernDarkTheme.BG_LIGHT,
                       foreground=ModernDarkTheme.TEXT_PRIMARY,
                       font=('Segoe UI', 9, 'bold'))
    
    @staticmethod
    def create_card(parent, color=None):
        """Cria um card com estilo moderno."""
        if color is None:
            color = ModernDarkTheme.BG_CARD
        
        card = tk.Frame(parent, bg=color, relief='flat', bd=1)
        return card
    
    @staticmethod
    def create_button(parent, text, command, color=None, **kwargs):
        """Cria botão com estilo moderno."""
        if color is None:
            color = ModernDarkTheme.ACCENT_BLUE
        
        defaults = {
            'font': ('Segoe UI', 10, 'bold'),
            'bg': color,
            'fg': ModernDarkTheme.TEXT_PRIMARY,
            'relief': 'flat',
            'bd': 0,
            'cursor': 'hand2'
        }
        defaults.update(kwargs)
        
        btn = tk.Button(parent, text=text, command=command, **defaults)
        return btn
    
    @staticmethod
    def create_entry(parent, **kwargs):
        """Cria campo de entrada com estilo moderno."""
        defaults = {
            'font': ('Segoe UI', 11),
            'bg': ModernDarkTheme.BG_LIGHT,
            'fg': ModernDarkTheme.TEXT_PRIMARY,
            'relief': 'flat',
            'bd': 0,
            'insertbackground': ModernDarkTheme.TEXT_PRIMARY
        }
        defaults.update(kwargs)
        
        entry = tk.Entry(parent, **defaults)
        return entry
    
    @staticmethod
    def create_label(parent, text, style='primary', **kwargs):
        """Cria label com estilo moderno."""
        colors = {
            'primary': ModernDarkTheme.TEXT_PRIMARY,
            'secondary': ModernDarkTheme.TEXT_SECONDARY,
            'muted': ModernDarkTheme.TEXT_MUTED
        }
        
        defaults = {
            'font': ('Segoe UI', 10),
            'bg': kwargs.get('bg', ModernDarkTheme.BG_DARK),
            'fg': colors.get(style, ModernDarkTheme.TEXT_PRIMARY)
        }
        defaults.update(kwargs)
        
        label = tk.Label(parent, text=text, **defaults)
        return label