"""
Módulo Core do Sistema NFE
Desenvolvido por: AdemirRed
"""

from .config_manager import ConfigurationManager
from .email_handler import EmailHandler
from .xml_parser import XMLParser
from .mysql_handler import MySQLHandler

__all__ = ['ConfigurationManager', 'EmailHandler', 'XMLParser', 'MySQLHandler']