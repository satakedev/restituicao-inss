# Restituição de INSS acima do teto

Tem **mais de uma renda no mesmo mês**? Você pode estar pagando INSS a mais. Esta skill para o [Claude Code](https://claude.com/claude-code) confere isso com você e prepara os pedidos de restituição na Receita Federal.

## Por que isso acontece

O INSS tem um teto: em 2026, o desconto máximo no salário CLT é de **R$ 988,07 por mês**. Mas cada empresa desconta sem saber da outra. Quem passa do teto paga a mais, e o dinheiro **não volta sozinho**, nem pelo imposto de renda. Dá para pedir de volta os últimos 5 anos.

**Exemplo em 2026:** salário CLT de R$ 10.000 + pró-labore de R$ 2.000. O CLT já atingiu o teto, então os R$ 220 descontados do pró-labore podem ser pedidos de volta, todo mês.

## Para quem serve

| Sua situação | Pode ter direito? |
|---|---|
| CLT + pró-labore do seu PJ | ✅ Sim |
| CLT + trabalho autônomo | ✅ Sim |
| Dois empregos CLT | ✅ Sim |
| CLT + MEI | ✅ Sim, mas o pedido é por outro formulário: a skill só explica o caminho |
| Uma renda só | ❌ Normalmente não |

O direito só existe nos meses em que a soma das rendas passou do teto.

## Como funciona

1. **Você faz login** no Meu INSS e nos portais da Receita.
2. **O Claude confere** cada mês e calcula o que foi pago a mais.
3. **Você vê a tabela** com os meses e valores e decide.
4. **O Claude preenche e envia** um pedido por mês, só depois do seu "sim".

## Instalação

Você precisa de:

- Claude Code com a extensão [Claude in Chrome](https://claude.com/chrome)
- Conta gov.br Prata ou Ouro
- Python 3 e `pdftotext` (no Mac: `brew install poppler`)

```bash
git clone https://github.com/satakedev/restituicao-inss.git ~/.claude/skills/restituicao-inss
```

Abra uma sessão nova do Claude Code e digite:

```
/restituicao-inss
```

Ou só pergunte: *"trabalho CLT e tenho PJ, será que pago INSS a mais?"*

Para atualizar: `git -C ~/.claude/skills/restituicao-inss pull`

## Antes de usar

- **Suas senhas ficam com você.** O Claude não digita senha nem código. Já os dados de renda que ele lê passam pela sua conversa com o Claude.
- **Confira os valores.** O pedido é uma declaração oficial no seu nome. Esta ferramenta não é da Receita nem do INSS e não substitui um contador.
- **É um projeto novo.** As regras e telas foram conferidas em dezembro de 2026, mas a skill ainda não foi testada do zero por outras pessoas. Se algo mudou, [abra uma issue](https://github.com/satakedev/restituicao-inss/issues), sem colocar CPF, salário ou documentos.

## Licença

[MIT](LICENSE)
