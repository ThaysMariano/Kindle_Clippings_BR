# 📚 Kindle_Clippings_BR
Programa para formatação personalizada dos clippings do Kindle (pt-BR).

## Alteração de data

**Original:** "Adicionado na data domingo, 14 de setembro de 2025, 12:48:00"

**Formatado:** "Salvo em 14 de setembro de 2025, às 12h:48min."

```bash
padrao_data = r"Adicionado na data (.+)" 
formato_entrada = "%A, %d de %B de %Y, %H:%M:%S"
formato_saida = "%d de %B de %Y, às %Hh:%Mmin."
```