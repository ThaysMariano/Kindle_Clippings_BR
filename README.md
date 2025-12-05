# 📚 Kindle_Clippings_BR
Programa para formatação personalizada dos clippings do Kindle (pt-BR).

Este projeto surgiu da necessidade de melhorar a formatação do meu próprio arquivo de recortes do Kindle, sendo uma solução 100% personalizada. O arquivo padrão costuma trazer datas extensas, frases desnecessariamente longas e informações pouco relevantes, o que acaba prejudicando a leitura.

Este sistema aplica uma padronização mais limpa e alinhada ao meu fluxo de uso, resultando em um arquivo final mais organizado, direto e legível.

> Kindle Touch (4° Gen)

## Alteração de data

**Original:** "Adicionado na data domingo, 14 de setembro de 2025, 12:48:00"

**Formatado:** "Salvo em 14 de setembro de 2025, às 12h:48min."

```bash
padrao_data = r"Adicionado na data (.+)" 
formato_entrada = "%A, %d de %B de %Y, %H:%M:%S"
formato_saida = "%d de %B de %Y, às %Hh:%Mmin."
```

## Alteração em Títulos

**Original:** "Taylor-Jenkins-Reid-Os-Sete-Maridos-de-Evelyn-Hugo (Taylor Jenkins Reid)"

**Formatado:** "Taylor Jenkins Reid Os Sete Maridos de Evelyn Hugo (Taylor Jenkins Reid)"