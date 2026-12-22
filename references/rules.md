# Regras

Conferidas em dezembro de 2026. Se uma regra decide o caso e já passou tempo, confira a fonte de novo.

## Quanto era devido

| Situação | Valor devido no mês |
|---|---|
| Dois ou mais empregos CLT | Tabela progressiva sobre a soma dos salários, até o teto |
| CLT + pró-labore ou autônomo | O CLT ocupa o teto primeiro. A outra renda deve 11% só sobre o espaço que sobrar |
| CLT já no teto | Tudo o que foi descontado da outra renda é excesso |
| Só pró-labore ou trabalho autônomo | 11% sobre a soma, até o teto |

Fonte: IN RFB 2.110/2022, arts. 36 a 39 e art. 49, § 2º.

- **Excesso = tudo o que foi descontado - valor devido.** As folhas cortam os centavos em cada faixa, então diferenças abaixo de R$ 1 são arredondamento.
- **Alíquota de 20%:** trabalho por conta própria e serviços a entidades beneficentes usam 20%, não 11%. Preencha `rate`.
- **13º salário** tem um teto próprio, separado. Deixe fora da remuneração mensal. No termo de rescisão, "INSS 13º" é uma linha separada. O script não cobre dois 13º salários.
- **Férias e aviso prévio:** use a base mensal que aparece no CNIS em vez de somar linhas do holerite.
- **Servidores com regime próprio (RPPS)** e previdência privada não dividem este teto.
- **Parte da empresa** (como os 20% sobre a folha) não entra na restituição da pessoa.

## Quem pede, e como

- O que foi descontado da pessoa é pedido **pela pessoa, no CPF dela**, mesmo que uma empresa tenha pago a guia.
- **GPS paga pelo usuário** (carnê do INSS) também vai pelo PER/DCOMP Web, em "Detalhamento GPS".
- **MEI:** a parte do INSS no DAS pode ser restituída quando outro trabalho já atingiu o teto (Solução de Consulta Cosit 258/2017). Usa um formulário entregue por processo digital, **não** o PER/DCOMP Web. Explique o caminho e confira a página atual da Receita.
- **DAE do empregador doméstico** tem pedido próprio no e-CAC.
- Se o empregador já devolveu o dinheiro, não há restituição daquele mês.
- Para um empregado comum, quem responde por recolher o que descontou é o empregador. Quando o usuário é dono da empresa, uma guia não paga enfraquece o pedido, então deixe esse mês em espera.
- Multa e juros que a empresa pagou em guias atrasadas não fazem parte do valor descontado.

## Prazo

5 anos a partir da data do desconto, ou da data do pagamento no caso da GPS (CTN, art. 168; Solução de Consulta Cosit 125/2021). Cada mês vence separadamente.

## Correção pela Selic

- **Descontado por fonte pagadora:** a partir do **2º mês após o mês trabalhado**, mesmo que a empresa tenha pago a guia com atraso.
- **GPS paga pelo usuário:** a partir do mês seguinte ao pagamento.
- Vai até o mês anterior ao da restituição, mais 1% no mês da restituição. As taxas são somadas, não compostas.

O formulário recebe o valor original, sem Selic.

## Fontes

- Manual da Receita para este pedido (PDF, julho de 2026): https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/restituicao-ressarcimento-reembolso-e-compensacao/per_dcomp-web_-contribuicao-previdenciaria-indevida-ou-a-maior-pessoa-fisica-segurado-da-previdencia-social.pdf
- Tabela atual do INSS: https://www.gov.br/inss/pt-br/direitos-e-deveres/inscricao-e-contribuicao/tabela-de-contribuicao-mensal
- Selic: série 4390 do Banco Central (o script baixa sozinho)
