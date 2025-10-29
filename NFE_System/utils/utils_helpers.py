"""
Funções Auxiliares do Sistema NFE
Desenvolvido por: AdemirRed
"""

import os
import json
import hashlib
from datetime import datetime
import tempfile

def format_currency(value):
    """Formata valor como moeda brasileira."""
    try:
        return f"R$ {float(value):,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    except:
        return "R$ 0,00"

def format_datetime(dt_string):
    """Formata string de data/hora."""
    try:
        if 'T' in dt_string:
            dt = datetime.fromisoformat(dt_string.replace('Z', '+00:00'))
        else:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S')
        return dt.strftime('%d/%m/%Y %H:%M')
    except:
        return dt_string

def format_date(date_string):
    """Formata string de data."""
    try:
        if '-' in date_string:
            dt = datetime.strptime(date_string, '%Y-%m-%d')
            return dt.strftime('%d/%m/%Y')
        return date_string
    except:
        return date_string

def validate_email(email):
    """Valida formato de email."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_cnpj(cnpj):
    """Valida formato de CNPJ."""
    import re
    # Remove formatação
    cnpj = re.sub(r'[^0-9]', '', cnpj)
    return len(cnpj) == 14

def sanitize_filename(filename):
    """Sanitiza nome de arquivo."""
    import re
    # Remove caracteres inválidos
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    return filename[:255]  # Limita tamanho

def generate_hash(text):
    """Gera hash MD5 de texto."""
    return hashlib.md5(text.encode()).hexdigest()

def create_backup_filename(base_name):
    """Cria nome de arquivo de backup com timestamp."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    name, ext = os.path.splitext(base_name)
    return f"{name}_backup_{timestamp}{ext}"

def ensure_directory(path):
    """Garante que diretório existe."""
    if not os.path.exists(path):
        os.makedirs(path)
    return path

def get_file_size_mb(file_path):
    """Retorna tamanho do arquivo em MB."""
    try:
        size_bytes = os.path.getsize(file_path)
        return size_bytes / (1024 * 1024)
    except:
        return 0

def safe_json_loads(json_string, default=None):
    """Carrega JSON de forma segura."""
    try:
        return json.loads(json_string)
    except:
        return default or {}

def safe_float(value, default=0.0):
    """Converte para float de forma segura."""
    try:
        return float(value)
    except:
        return default

def safe_int(value, default=0):
    """Converte para int de forma segura."""
    try:
        return int(value)
    except:
        return default

def truncate_text(text, max_length=50):
    """Trunca texto com reticências."""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."

def clean_xml_text(text):
    """Limpa texto extraído de XML."""
    if not text:
        return ""
    return text.strip().replace('\n', ' ').replace('\t', ' ')

def extract_numbers_only(text):
    """Extrai apenas números de string."""
    import re
    return re.sub(r'[^0-9]', '', text)

def is_valid_xml_file(file_path):
    """Verifica se arquivo é XML válido."""
    try:
        import xml.etree.ElementTree as ET
        ET.parse(file_path)
        return True
    except:
        return False

def create_temp_file(content, suffix='.tmp'):
    """Cria arquivo temporário com conteúdo."""
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix=suffix, delete=False)
    temp_file.write(content)
    temp_file.close()
    return temp_file.name

def log_error(error, context=""):
    """Registra erro em arquivo de log."""
    log_dir = ensure_directory("logs")
    log_file = os.path.join(log_dir, f"errors_{datetime.now().strftime('%Y%m%d')}.log")
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f"[{timestamp}] {context}: {str(error)}\n"
    
    try:
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry)
    except:
        pass  # Falha silenciosa

def compress_json(data):
    """Comprime dados JSON."""
    try:
        import gzip
        json_str = json.dumps(data, ensure_ascii=False)
        return gzip.compress(json_str.encode('utf-8'))
    except:
        return None

def decompress_json(compressed_data):
    """Descomprime dados JSON."""
    try:
        import gzip
        json_str = gzip.decompress(compressed_data).decode('utf-8')
        return json.loads(json_str)
    except:
        return None

class ProgressTracker:
    """Rastreador de progresso simples."""
    
    def __init__(self, total, callback=None):
        self.total = total
        self.current = 0
        self.callback = callback
    
    def update(self, increment=1):
        self.current += increment
        if self.callback:
            progress = (self.current / self.total) * 100
            self.callback(self.current, self.total, progress)
    
    def is_complete(self):
        return self.current >= self.total
    
    def get_percentage(self):
        return (self.current / self.total) * 100 if self.total > 0 else 0

def get_system_info():
    """Obtém informações do sistema."""
    import platform
    import psutil
    
    return {
        'os': platform.system(),
        'os_version': platform.version(),
        'python_version': platform.python_version(),
        'cpu_count': psutil.cpu_count(),
        'memory_total': psutil.virtual_memory().total,
        'memory_available': psutil.virtual_memory().available,
        'disk_usage': psutil.disk_usage('/').percent if platform.system() != 'Windows' else psutil.disk_usage('C:').percent
    }