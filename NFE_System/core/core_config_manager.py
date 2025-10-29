"""
Gerenciador de Configurações Persistentes
Desenvolvido por: AdemirRed
"""

import json
import os

class ConfigurationManager:
    """Gerenciador de configurações persistentes."""
    
    def __init__(self):
        self.config_file = "nfe_config.json"
        self.default_config = {
            'email': {
                'server': 'imap.gmail.com',
                'port': 993,
                'email': 'ademir1de1oliveira@gmail.com',
                'password': 'nzerswzdpqfxxkbv',
                'search_days': 30,
                'max_emails': 50
            },
            'mysql': {
                'host': '192.168.0.200',
                'user': 'root',
                'password': '',
                'database': 'onnmoveis'
            },
            'filters': {
                'produtos_incluir': [
                    'FITA', 'ADESIVO', 'PARAFUSO', 'DOBRADIÇA', 
                    'PUXADOR', 'TRILHO', 'CORREDIÇA', 'FERRAGEM', 
                    'CHAPA', 'MADEIRA', 'COLA', 'LIXA'
                ],
                'produtos_excluir': [
                    'FRETE', 'DESCONTO', 'TAXA', 'JUROS', 
                    'SEGURO', 'COMISSÃO', 'ENTREGA', 'SERVIÇO'
                ],
                'valor_minimo': 0.01,
                'valor_maximo': 50000.00
            },
            'search_criteria': [
                'NF-e', 'Nota Fiscal', 'XML', 'fiscal', 'DANFE', 
                'Eletrônica', 'Tributário', 'SPED'
            ],
            'automation': {
                'auto_send_mysql': True,
                'auto_filter_items': True,
                'only_xml_files': True,
                'auto_backup': True
            }
        }
        self.config = self.load_config()
    
    def load_config(self):
        """Carrega configurações do arquivo."""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    # Merge com configurações padrão
                    config = self.default_config.copy()
                    self._deep_update(config, loaded_config)
                    return config
        except Exception as e:
            print(f"Erro ao carregar configurações: {e}")
        return self.default_config.copy()
    
    def _deep_update(self, base_dict, update_dict):
        """Atualiza dicionário recursivamente."""
        for key, value in update_dict.items():
            if key in base_dict and isinstance(base_dict[key], dict) and isinstance(value, dict):
                self._deep_update(base_dict[key], value)
            else:
                base_dict[key] = value
    
    def save_config(self):
        """Salva configurações no arquivo."""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao salvar configurações: {e}")
            return False
    
    def get(self, section, key=None):
        """Obtém configuração."""
        if key:
            return self.config.get(section, {}).get(key)
        return self.config.get(section, {})
    
    def set(self, section, key, value):
        """Define configuração."""
        if section not in self.config:
            self.config[section] = {}
        self.config[section][key] = value
        self.save_config()
    
    def reset_to_defaults(self):
        """Reseta para configurações padrão."""
        self.config = self.default_config.copy()
        return self.save_config()
    
    def export_config(self, file_path):
        """Exporta configurações para arquivo."""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except:
            return False
    
    def import_config(self, file_path):
        """Importa configurações de arquivo."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
                self.config = imported_config
                return self.save_config()
        except:
            return False