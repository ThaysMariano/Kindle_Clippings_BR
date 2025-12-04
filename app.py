#Personalização do 'Meus Recortes' do Kindle - pt-BR

import codecs 
import re
from datetime import datetime 
import locale
import platform

#Para configuração de data
if platform.system() == 'Windows':
    locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.1252')
else:
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')


#Funcao para reescrever o campo de data
def corrigir_data(recorte_original):
    #Exemplo: "Adicionado na data domingo, 14 de setembro de 2025, 12:48:00"

    padrao_data = r"Adicionado na data (.+)" 

    #procura no texto o padrão passado
    resultado_busca = re.search(padrao_data, recorte_original)

    if resultado_busca:

        trecho_completo_data = resultado_busca.group(0)
        data_encontrada = resultado_busca.group(1).strip() #domingo, 14 de setembro de 2025, 12:48:00

        formato_entrada = "%A, %d de %B de %Y, %H:%M:%S"
        formato_saida = "%d de %B de %Y, às %Hh:%Mmin."

        #pega a string informando como está e transforma como eu quero
        try:
            data_convertida = datetime.strptime(data_encontrada, formato_entrada)
        except ValueError as e:
            print("Erro na conversão:", e)
            return recorte_original
        
        data_final = data_convertida.strftime(formato_saida)

        data_formatada = f"Salvo em {data_final}"

        recorte_atualizado = recorte_original.replace(trecho_completo_data, data_formatada)
    
        return recorte_atualizado
    else: 
        return recorte_original


#função principal
def manipular_clippings(caminho_arquivo):

    #variavies
    lista_recortes = []

    #abre no modo leitura
    with codecs.open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        conteudo_completo = arquivo.read()
    
    #separar os recortes
    recortes = conteudo_completo.split("==========")

    for r in recortes:
        if not r.strip():
            continue

        recorte_tratado = corrigir_data(r)
        lista_recortes.append(recorte_tratado)
    
    conteudo_final = "==========".join(lista_recortes)

    #sobrescrever
    with codecs.open(caminho_arquivo, 'w', encoding='utf-8') as arquivo_saida:
        arquivo_saida.write(conteudo_final)


caminho_arquivo_clippings = './teste.txt'
manipular_clippings(caminho_arquivo_clippings)