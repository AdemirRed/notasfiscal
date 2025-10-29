"""
Parser de XML para NFE
Desenvolvido por: AdemirRed
"""

import xml.etree.ElementTree as ET
import os

class XMLParser:
    """Parser de arquivos XML de NF-e."""
    
    def __init__(self, config_manager):
        self.config = config_manager
    
    def parse_nfe_xml(self, xml_path):
        """Analisa arquivo XML de NF-e."""
        try:
            if not os.path.exists(xml_path):
                raise Exception(f"Arquivo não encontrado: {xml_path}")
            
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            # Detecta namespace automaticamente
            namespace = ''
            if root.tag.startswith('{'):
                namespace = root.tag.split('}')[0] + '}'
            
            ns = {'nfe': 'http://www.portalfiscal.inf.br/nfe'} if not namespace else {}
            
            # Extrai dados básicos
            nfe_data = self._extract_basic_info(root, namespace, ns)
            
            # Extrai itens
            nfe_data['itens'] = self._extract_items(root, namespace, ns)
            
            # Aplica filtros se configurado
            if self.config.get('automation', 'auto_filter_items'):
                nfe_data['itens'] = self._apply_filters(nfe_data['itens'])
            
            return nfe_data
            
        except Exception as e:
            print(f"Erro ao analisar XML {os.path.basename(xml_path)}: {e}")
            return None
    
    def _extract_basic_info(self, root, namespace, ns):
        """Extrai informações básicas da NF-e."""
        def find_element(parent, tag_name):
            if namespace:
                full_tag = namespace + tag_name
                return parent.find('.//' + full_tag)
            else:
                return parent.find('.//nfe:' + tag_name, ns)
        
        # Elementos principais
        ide = find_element(root, 'ide')
        emit = find_element(root, 'emit')
        dest = find_element(root, 'dest')
        total = find_element(root, 'ICMSTot')
        
        return {
            'numero': self._get_element_text(find_element(ide, 'nNF')) if ide else '',
            'serie': self._get_element_text(find_element(ide, 'serie')) if ide else '',
            'data_emissao': self._get_element_text(find_element(ide, 'dhEmi'))[:10] if ide else '',
            'chave_acesso': self._get_element_text(find_element(root, 'chNFe')) or '',
            'cnpj_emitente': self._get_element_text(find_element(emit, 'CNPJ')) if emit else '',
            'nome_emitente': self._get_element_text(find_element(emit, 'xNome')) if emit else '',
            'cnpj_destinatario': self._get_element_text(find_element(dest, 'CNPJ')) if dest else '',
            'nome_destinatario': self._get_element_text(find_element(dest, 'xNome')) if dest else '',
            'valor_total': float(self._get_element_text(find_element(total, 'vNF')) or 0) if total else 0.0,
            'valor_produtos': float(self._get_element_text(find_element(total, 'vProd')) or 0) if total else 0.0
        }
    
    def _extract_items(self, root, namespace, ns):
        """Extrai itens da NF-e."""
        items = []
        
        # Busca elementos de detalhes
        if namespace:
            det_elements = root.findall('.//' + namespace + 'det')
        else:
            det_elements = root.findall('.//nfe:det', ns)
        
        for det in det_elements:
            item = self._extract_single_item(det, namespace, ns)
            if item:
                items.append(item)
        
        return items
    
    def _extract_single_item(self, det, namespace, ns):
        """Extrai dados de um item individual."""
        def find_element(parent, tag_name):
            if namespace:
                full_tag = namespace + tag_name
                return parent.find('.//' + full_tag)
            else:
                return parent.find('.//nfe:' + tag_name, ns)
        
        prod = find_element(det, 'prod')
        if prod is None:
            return None
        
        # Impostos
        imposto = find_element(det, 'imposto')
        icms = find_element(imposto, 'ICMS') if imposto else None
        
        return {
            'codigo': self._get_element_text(find_element(prod, 'cProd')) or '',
            'ean': self._get_element_text(find_element(prod, 'cEAN')) or '',
            'descricao': self._get_element_text(find_element(prod, 'xProd')) or '',
            'ncm': self._get_element_text(find_element(prod, 'NCM')) or '',
            'cfop': self._get_element_text(find_element(prod, 'CFOP')) or '',
            'unidade': self._get_element_text(find_element(prod, 'uCom')) or '',
            'quantidade': float(self._get_element_text(find_element(prod, 'qCom')) or 0),
            'valor_unitario': float(self._get_element_text(find_element(prod, 'vUnCom')) or 0),
            'valor_total': float(self._get_element_text(find_element(prod, 'vProd')) or 0),
            'peso_liquido': float(self._get_element_text(find_element(prod, 'qTrib')) or 0),
            'selected': True  # Por padrão, selecionado
        }
    
    def _apply_filters(self, items):
        """Aplica filtros aos itens."""
        filter_config = self.config.get('filters')
        produtos_incluir = filter_config['produtos_incluir']
        produtos_excluir = filter_config['produtos_excluir']
        valor_minimo = filter_config['valor_minimo']
        valor_maximo = filter_config['valor_maximo']
        
        filtered_items = []
        
        for item in items:
            descricao_upper = item.get('descricao', '').upper()
            valor_item = item.get('valor_total', 0)
            
            # Filtro por valor
            if valor_item < valor_minimo or valor_item > valor_maximo:
                item['selected'] = False
                continue
            
            # Filtro por produtos incluir
            incluir = False
            for palavra in produtos_incluir:
                if palavra.upper() in descricao_upper:
                    incluir = True
                    break
            
            if not incluir:
                item['selected'] = False
                continue
            
            # Filtro por produtos excluir
            excluir = False
            for palavra in produtos_excluir:
                if palavra.upper() in descricao_upper:
                    excluir = True
                    break
            
            if excluir:
                item['selected'] = False
                continue
            
            # Item passou por todos os filtros
            item['selected'] = True
            filtered_items.append(item)
        
        return items  # Retorna todos, mas com flag 'selected'
    
    def _get_element_text(self, element):
        """Obtém texto de elemento XML de forma segura."""
        if element is not None and element.text:
            return element.text.strip()
        return ''
    
    def validate_xml(self, xml_path):
        """Valida se é um XML de NF-e válido."""
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            # Verifica se contém elementos básicos de NF-e
            if 'nfe' in root.tag.lower() or 'NFe' in root.tag:
                return True
            
            # Procura por elementos característicos
            for child in root.iter():
                if any(tag in child.tag.lower() for tag in ['nfe', 'infnfe', 'emit', 'dest']):
                    return True
            
            return False
            
        except:
            return False
    
    def get_xml_summary(self, xml_path):
        """Obtém resumo rápido do XML."""
        try:
            nfe_data = self.parse_nfe_xml(xml_path)
            if nfe_data:
                return {
                    'arquivo': os.path.basename(xml_path),
                    'numero': nfe_data.get('numero', 'N/A'),
                    'emitente': nfe_data.get('nome_emitente', 'N/A')[:30],
                    'valor': nfe_data.get('valor_total', 0),
                    'itens': len(nfe_data.get('itens', []))
                }
            return None
        except:
            return None