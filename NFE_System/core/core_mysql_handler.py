"""
Manipulador MySQL para NFE
Desenvolvido por: AdemirRed
"""

import mysql.connector
from datetime import datetime

class MySQLHandler:
    """Manipulador de conexões e operações MySQL."""
    
    def __init__(self, config_manager):
        self.config = config_manager
        self.connection = None
    
    def connect(self):
        """Conecta ao banco MySQL."""
        try:
            mysql_config = self.config.get('mysql')
            
            self.connection = mysql.connector.connect(
                host=mysql_config['host'],
                user=mysql_config['user'],
                password=mysql_config['password'],
                database=mysql_config['database'],
                connect_timeout=10,
                autocommit=True
            )
            
            return True
            
        except Exception as e:
            print(f"Erro ao conectar MySQL: {e}")
            return False
    
    def disconnect(self):
        """Desconecta do MySQL."""
        try:
            if self.connection:
                self.connection.close()
                self.connection = None
            return True
        except:
            return False
    
    def test_connection(self):
        """Testa conexão com o banco."""
        try:
            if self.connect():
                cursor = self.connection.cursor()
                cursor.execute("SELECT COUNT(*) FROM itens")
                count = cursor.fetchone()[0]
                cursor.close()
                self.disconnect()
                return True, count
            return False, 0
        except Exception as e:
            return False, str(e)
    
    def save_nfe_items(self, nfe_data):
        """Salva itens da NF-e no banco."""
        if not self.connection:
            if not self.connect():
                return False, "Falha na conexão"
        
        try:
            cursor = self.connection.cursor()
            
            added_count = 0
            updated_count = 0
            errors = []
            
            for item in nfe_data.get('itens', []):
                if not item.get('selected', True):
                    continue  # Pula itens não selecionados
                
                try:
                    result = self._save_single_item(cursor, item, nfe_data)
                    if result == 'added':
                        added_count += 1
                    elif result == 'updated':
                        updated_count += 1
                        
                except Exception as e:
                    errors.append(f"Item '{item.get('descricao', '')[:30]}': {str(e)}")
            
            cursor.close()
            
            return True, {
                'added': added_count,
                'updated': updated_count,
                'errors': errors
            }
            
        except Exception as e:
            return False, str(e)
    
    def _save_single_item(self, cursor, item, nfe_data):
        """Salva item individual no banco."""
        # Verifica se item já existe
        search_code = item.get('codigo', '')
        search_desc = item.get('descricao', '')[:30]
        
        if search_code:
            cursor.execute("SELECT Codigo, EstoqueAtual FROM itens WHERE Codigo = %s LIMIT 1", 
                          (search_code,))
        else:
            cursor.execute("SELECT Codigo, EstoqueAtual FROM itens WHERE Nome LIKE %s LIMIT 1", 
                          (f"%{search_desc}%",))
        
        existing = cursor.fetchone()
        
        if existing:
            # Atualiza estoque existente
            codigo_existente = existing[0]
            estoque_atual = existing[1]
            nova_quantidade = float(item.get('quantidade', 0))
            novo_estoque = estoque_atual + nova_quantidade
            
            cursor.execute("""
                UPDATE itens 
                SET EstoqueAtual = %s, 
                    Valor = %s,
                    DataAlteracao = NOW(),
                    Descricao = CONCAT(COALESCE(Descricao, ''), ' | NFe: ', %s)
                WHERE Codigo = %s
            """, (
                novo_estoque, 
                float(item.get('valor_unitario', 0)),
                nfe_data.get('numero', ''),
                codigo_existente
            ))
            
            return 'updated'
        
        else:
            # Adiciona novo item
            description = self._build_item_description(item, nfe_data)
            
            cursor.execute("""
                INSERT INTO itens (
                    Nome, Codigo, Unidade, Valor, Descricao, 
                    EstoqueAtual, EstoqueMinimo, 
                    DataCriacao, DataAlteracao
                )
                VALUES (%s, %s, %s, %s, %s, %s, 1, NOW(), NOW())
            """, (
                item.get('descricao', '')[:100],
                item.get('codigo', '') or self._generate_code(item),
                item.get('unidade', 'UN'),
                float(item.get('valor_unitario', 0)),
                description,
                float(item.get('quantidade', 0))
            ))
            
            return 'added'
    
    def _build_item_description(self, item, nfe_data):
        """Constrói descrição detalhada do item."""
        description_parts = []
        
        # Informações da NF-e
        if nfe_data.get('numero'):
            description_parts.append(f"NFe: {nfe_data['numero']}")
        
        if nfe_data.get('nome_emitente'):
            description_parts.append(f"Fornecedor: {nfe_data['nome_emitente'][:30]}")
        
        # Informações do item
        if item.get('ncm'):
            description_parts.append(f"NCM: {item['ncm']}")
        
        if item.get('cfop'):
            description_parts.append(f"CFOP: {item['cfop']}")
        
        if item.get('ean'):
            description_parts.append(f"EAN: {item['ean']}")
        
        # Data de importação
        description_parts.append(f"Importado: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        
        return " | ".join(description_parts)
    
    def _generate_code(self, item):
        """Gera código para item sem código."""
        # Usa hash da descrição para gerar código único
        import hashlib
        desc = item.get('descricao', 'ITEM')
        hash_desc = hashlib.md5(desc.encode()).hexdigest()[:8].upper()
        return f"AUTO_{hash_desc}"
    
    def get_stock_summary(self):
        """Obtém resumo do estoque."""
        if not self.connection:
            if not self.connect():
                return None
        
        try:
            cursor = self.connection.cursor()
            
            # Total de itens
            cursor.execute("SELECT COUNT(*) FROM itens")
            total_items = cursor.fetchone()[0]
            
            # Valor total do estoque
            cursor.execute("SELECT SUM(EstoqueAtual * Valor) FROM itens WHERE EstoqueAtual > 0")
            total_value = cursor.fetchone()[0] or 0
            
            # Itens com estoque baixo
            cursor.execute("SELECT COUNT(*) FROM itens WHERE EstoqueAtual <= EstoqueMinimo")
            low_stock = cursor.fetchone()[0]
            
            # Itens sem estoque
            cursor.execute("SELECT COUNT(*) FROM itens WHERE EstoqueAtual = 0")
            no_stock = cursor.fetchone()[0]
            
            cursor.close()
            
            return {
                'total_items': total_items,
                'total_value': float(total_value),
                'low_stock': low_stock,
                'no_stock': no_stock
            }
            
        except Exception as e:
            print(f"Erro ao obter resumo: {e}")
            return None
    
    def search_items(self, search_term, limit=50):
        """Busca itens no estoque."""
        if not self.connection:
            if not self.connect():
                return []
        
        try:
            cursor = self.connection.cursor()
            
            query = """
                SELECT Codigo, Nome, Unidade, Valor, EstoqueAtual, EstoqueMinimo
                FROM itens 
                WHERE Nome LIKE %s OR Codigo LIKE %s 
                ORDER BY Nome 
                LIMIT %s
            """
            
            search_pattern = f"%{search_term}%"
            cursor.execute(query, (search_pattern, search_pattern, limit))
            
            results = cursor.fetchall()
            cursor.close()
            
            return [
                {
                    'codigo': row[0],
                    'nome': row[1],
                    'unidade': row[2],
                    'valor': float(row[3]),
                    'estoque_atual': int(row[4]),
                    'estoque_minimo': int(row[5])
                }
                for row in results
            ]
            
        except Exception as e:
            print(f"Erro na busca: {e}")
            return []
    
    def backup_database(self, backup_path):
        """Cria backup da base de dados."""
        try:
            import subprocess
            import os
            
            mysql_config = self.config.get('mysql')
            
            # Comando mysqldump
            cmd = [
                'mysqldump',
                f"--host={mysql_config['host']}",
                f"--user={mysql_config['user']}",
                f"--password={mysql_config['password']}",
                '--single-transaction',
                '--routines',
                '--triggers',
                mysql_config['database']
            ]
            
            # Executa backup
            with open(backup_path, 'w') as backup_file:
                subprocess.run(cmd, stdout=backup_file, check=True)
            
            return True, os.path.getsize(backup_path)
            
        except Exception as e:
            return False, str(e)
    
    def get_connection_info(self):
        """Retorna informações da conexão."""
        if self.connection:
            return {
                'connected': True,
                'host': self.config.get('mysql', 'host'),
                'database': self.config.get('mysql', 'database'),
                'user': self.config.get('mysql', 'user')
            }
        return {'connected': False}