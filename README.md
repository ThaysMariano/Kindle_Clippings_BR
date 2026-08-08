# 📚 Kindle_Clippings_BR

Programa em Python para organização e formatação personalizada dos recortes do Kindle (pt-BR).

O projeto surgiu da necessidade de melhorar a formatação do arquivo de recortes do Kindle, o `My Clippings`. O formato original contém informações extensas e pouco relevantes para a leitura dos recortes, tornando o arquivo difícil de consultar e organizar.

A proposta do projeto é transformar esses dados em uma estrutura mais limpa, organizada e adequada para leitura, mantendo as informações realmente importantes de cada recorte.

> Kindle Touch (4° Gen)

## Alteração Principal: Organização Por Livros

Agora os recortes são salvos dentro de cada livro, facilitando a leitura e exibição. 

Estrutura original do My Clippings:
```bash
Título (Autor)
Posição/Página | Data
Recorte

==========

Título (Autor)
Posição/Página | Data
Recorte

=========

[...]
```

Nova estrutura:
```bash
Titulo
Autor

    Data
    > Recorte

    Data 
    > Recorte

    [...]

Titulo
Autor

    Data
    > Recorte

    [...]


[...]
```


## Alterações Secundárias: 

### Exibição das Datas

**Original:** "Adicionado na data domingo, 14 de setembro de 2025, 12:48:00"

**Formatado:** "Salvo em 14 de setembro de 2025, às 12h:48min."

```bash
padrao_data = r"Adicionado na data (.+)" 
formato_entrada = "%A, %d de %B de %Y, %H:%M:%S"
formato_saida = "%d de %B de %Y, às %Hh:%Mmin."
```

