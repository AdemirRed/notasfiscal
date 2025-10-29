"""
Manipulador de Emails para NFE
Desenvolvido por: AdemirRed
"""

import imaplib
import email
from datetime import datetime
import tempfile
import os

class EmailHandler:
    """Manipulador de emails para busca de XMLs de NF-e."""
    
    def __init__(self, config_manager):
        self.config = config_manager
        self.connection = None
        self.found_emails = []
    
    def connect(self):
        """Conecta ao servidor de email."""
        try:
            email_config = self.config.get('email')
            
            self.connection = imaplib.IMAP4_SSL(
                email_config['server'],
                email_config['port']
            )
            self.connection.login(
                email_config['email'],
                email_config['password']
            )
            self.connection.select('INBOX')
            
            return True
        except Exception as e:
            print(f"Erro ao conectar email: {e}")
            return False
    
    def disconnect(self):
        """Desconecta do servidor de email."""
        try:
            if self.connection:
                self.connection.close()
                self.connection.logout()
                self.connection = None
            return True
        except:
            return False
    
    def search_nfe_emails(self):
        """Busca emails com NF-e."""
        if not self.connection:
            return []
        
        try:
            self.found_emails.clear()
            
            # Critérios de busca baseados na configuração
            search_criteria = self.config.get('search_criteria')
            max_emails = self.config.get('email', 'max_emails')
            
            all_email_ids = set()
            
            # Busca por cada critério
            for criteria in search_criteria:
                try:
                    status, messages = self.connection.search(None, f'(SUBJECT "{criteria}")')
                    if status == 'OK' and messages[0]:
                        email_ids = messages[0].split()
                        all_email_ids.update(email_ids)
                except Exception as e:
                    print(f"Erro no critério '{criteria}': {e}")
            
            # Busca por remetentes específicos
            nfe_senders = ['nfe@', 'fiscal@', 'contabilidade@', 'tributario@']
            for sender in nfe_senders:
                try:
                    status, messages = self.connection.search(None, f'(FROM "{sender}")')
                    if status == 'OK' and messages[0]:
                        email_ids = messages[0].split()
                        all_email_ids.update(email_ids)
                except:
                    continue
            
            # Limita quantidade se configurado
            email_ids = list(all_email_ids)
            if max_emails > 0:
                email_ids = email_ids[-max_emails:]
            
            # Processa emails
            for email_id in email_ids:
                try:
                    email_data = self._process_email(email_id)
                    if email_data and email_data['xml_attachments']:
                        self.found_emails.append(email_data)
                except Exception as e:
                    print(f"Erro ao processar email {email_id}: {e}")
            
            return self.found_emails
            
        except Exception as e:
            print(f"Erro na busca de emails: {e}")
            return []
    
    def _process_email(self, email_id):
        """Processa email individual."""
        try:
            status, msg_data = self.connection.fetch(email_id, '(RFC822)')
            if status != 'OK':
                return None
            
            email_body = msg_data[0][1]
            email_message = email.message_from_bytes(email_body)
            
            # Obtém anexos XML
            xml_attachments = self._get_xml_attachments(email_message)
            
            if xml_attachments:  # Só processa se tem XMLs
                return {
                    'id': email_id.decode(),
                    'message': email_message,
                    'date': self._parse_date(email_message.get('Date', '')),
                    'from': self._decode_header(email_message.get('From', '')),
                    'subject': self._decode_header(email_message.get('Subject', '')),
                    'xml_attachments': xml_attachments,
                    'status': 'XML Encontrado'
                }
            
            return None
            
        except Exception as e:
            print(f"Erro ao processar email: {e}")
            return None
    
    def _get_xml_attachments(self, email_message):
        """Obtém anexos XML do email."""
        xml_attachments = []
        
        for part in email_message.walk():
            if part.get_content_disposition() == 'attachment':
                filename = part.get_filename()
                if filename:
                    filename = self._decode_header(filename)
                    
                    # Apenas arquivos XML
                    if filename.lower().endswith('.xml'):
                        content = part.get_payload(decode=True)
                        size = len(content) if content else 0
                        
                        xml_attachments.append({
                            'filename': filename,
                            'size': size,
                            'content_type': part.get_content_type(),
                            'part': part
                        })
        
        return xml_attachments
    
    def _decode_header(self, header_value):
        """Decodifica cabeçalho do email."""
        if not header_value:
            return ""
        try:
            decoded_parts = email.header.decode_header(header_value)
            decoded_string = ""
            for part, encoding in decoded_parts:
                if isinstance(part, bytes):
                    if encoding:
                        decoded_string += part.decode(encoding, errors='ignore')
                    else:
                        decoded_string += part.decode('utf-8', errors='ignore')
                else:
                    decoded_string += part
            return decoded_string
        except:
            return str(header_value)
    
    def _parse_date(self, date_string):
        """Converte data do email."""
        try:
            from email.utils import parsedate_to_datetime
            dt = parsedate_to_datetime(date_string)
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        except:
            return date_string
    
    def download_xml_attachments(self, email_data, download_dir):
        """Baixa anexos XML de um email."""
        downloaded_files = []
        
        try:
            for attachment in email_data['xml_attachments']:
                try:
                    filename = attachment['filename']
                    content = attachment['part'].get_payload(decode=True)
                    
                    if content:
                        file_path = os.path.join(download_dir, filename)
                        with open(file_path, 'wb') as f:
                            f.write(content)
                        
                        downloaded_files.append(file_path)
                        
                except Exception as e:
                    print(f"Erro ao baixar {attachment['filename']}: {e}")
            
            return downloaded_files
            
        except Exception as e:
            print(f"Erro no download: {e}")
            return []
    
    def save_xml_to_temp(self, xml_attachment):
        """Salva XML em arquivo temporário."""
        try:
            content = xml_attachment['part'].get_payload(decode=True)
            temp_file = tempfile.NamedTemporaryFile(
                suffix='.xml',
                delete=False
            )
            temp_file.write(content)
            temp_file.close()
            
            return temp_file.name
            
        except Exception as e:
            print(f"Erro ao salvar XML temporário: {e}")
            return None
    
    def get_connection_status(self):
        """Retorna status da conexão."""
        return self.connection is not None
    
    def test_connection(self):
        """Testa conexão com o servidor."""
        try:
            if self.connect():
                self.disconnect()
                return True
            return False
        except:
            return False