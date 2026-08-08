from parser import separar_recortes, agrupar_por_livro
import sys

#Terminal
sys.stdout.reconfigure(encoding="utf-8")

recortes = separar_recortes("./txt/teste-original.txt")

livros = agrupar_por_livro(recortes)


#Nova estrutura
for titulo, livro in livros.items():

    print()
    print(titulo)
    print(livro["autor"])

    for recorte in livro["recortes"]:

        print()
        print("\t", recorte["data"])
        print("\t >", recorte["texto"])

