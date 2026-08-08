from datetime import datetime
import locale
import platform

#Para configuração de data
if platform.system() == 'Windows':
    locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.1252')
else:
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')


#Separar os recortes
def separar_recortes(caminho):
    with open(caminho, "r", encoding="utf-8-sig") as arquivo:
        conteudo = arquivo.read()

    recortes = conteudo.split("==========")

    recortes = [
        recorte
        for recorte in recortes
        if recorte.strip()
    ]

    return recortes

#Separar os dados dentro dos recortes
def separar_partes_recorte(recorte):
    linhas = recorte.strip().splitlines()

    autor_inicio = linhas[0].rfind("(")
    autor_final = linhas[0].rfind(")")

    data_inicio = linhas[1].rfind("|")

    titulo = linhas[0][:autor_inicio]
    autor = linhas[0][autor_inicio+1:autor_final]
    data = linhas[1][data_inicio+2:]
    texto = linhas[3]

    return [titulo, autor, data, texto]


#Agrupar cada recorte dentro do seu livro
def agrupar_por_livro(recortes):

    livros = {}

    for r in recortes:

        titulo, autor, data, texto = separar_partes_recorte(r)

        if titulo not in livros:
            livros[titulo]= {
                "autor":autor,
                "recortes": []
            }

        livros[titulo]["recortes"].append({
            "data": corrigir_data(data),
            "texto": texto
        })

    return livros


#Reescrita da data (Reaproveitado da versão anterior)
def corrigir_data(data_encontrada):
    formato_entrada = "Adicionado na data %A, %d de %B de %Y, %H:%M:%S"
    formato_saida = "%d de %B de %Y, às %Hh%Mmin."

    data = datetime.strptime(data_encontrada, formato_entrada)

    return data.strftime(formato_saida)
    
        

