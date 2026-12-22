# Formulário PER/DCOMP Web

No e-CAC, no **CPF do usuário**: "Restituição e Compensação" > "Acessar PER/DCOMP Web". Link direto depois do login: https://cav.receita.fazenda.gov.br/ecac/Aplicacao.aspx?id=10006&origem=menu

Os nomes podem mudar. Leia a tela primeiro e use isto como guia.

## Como lidar com a página

- O formulário fica em um iframe de outra origem, então as ferramentas de leitura de página e de script não o enxergam. Use capturas de tela, zoom e coordenadas.
- Listas abertas não aparecem nas capturas. Clique no campo, aperte Escape, digite as primeiras letras da opção e use o zoom para conferir o que foi selecionado.
- Cada etapa leva cerca de 5 segundos para carregar.
- As posições se repetem entre os meses enquanto o tamanho da janela for o mesmo. Depois de fazer um mês passo a passo, você pode agrupar os cliques do próximo, com uma captura antes de cada salvamento e de cada envio. Recarregar a página pode deslocar os botões do rodapé em alguns pixels.

## Campos

**Identificar Documento**

| Campo | Valor |
|---|---|
| Tipo | Pedido de Restituição |
| Documento retificador? | Não |
| Tipo de Crédito | Contribuição Previdenciária Indevida ou a Maior (não é "Pagamento Indevido ou a Maior") |
| Pessoa física equiparada à empresa? | Não |
| Detalhamento do Crédito | O crédito será detalhado neste documento |
| Apelido | INSS acima do teto MM-AAAA |

"Prosseguir" abre a pergunta sobre crédito baseado em lei **inconstitucional**. Para excesso de teto, a resposta normalmente é "Não", porque o pedido aplica a lei em vez de contestá-la. O usuário confirma na primeira vez.

**Informar Crédito > Identificação do Crédito**

| Campo | Valor |
|---|---|
| Situação especial? | Não, a menos que o titular tenha falecido, seja menor ou tenha saído do Brasil |
| Ano / Mês da Competência | O mês **trabalhado**, não o do pagamento. Um por pedido |
| NIT | Do CNIS, 11 dígitos |
| Categoria do Segurado | Contribuinte Individual se alguma renda for desse tipo, mesmo com emprego CLT. Empregado se todas forem CLT |
| Justificativa | Contribuição acima do limite máximo |

**Informar Crédito > Contribuições Descontadas**

Inclua **todas** as fontes pagadoras do mês, não só a que gerou o excesso: CNPJ, entidade beneficente? (normalmente Não), remuneração cheia e INSS descontado cheio. Deixe "Detalhamento GPS" vazio, a menos que o próprio usuário tenha pago uma GPS.

**Informar Crédito > Demonstrativo do Crédito**

Informe só o excesso, sem Selic. Salve.

**Informar Dados Gerais**

O Pix paga na chave CPF do usuário e não tem mais nada a preencher. Conta bancária precisa estar no nome do usuário, e é ele quem digita.

**Verificar Pendências**

Erros impedem o envio; alertas não. Leia cada um. Dois são esperados:
- lembrete para incluir todas as fontes pagadoras: confira se incluiu;
- GPS não preenchida: normal quando tudo foi descontado pelas fontes pagadoras.

## Envio

1. "Visualizar Documentos" > "Rascunhos" > ícone de lápis. Confira o apelido.
2. Vá até a etapa 3 e clique em "Prosseguir" para ver o resumo. Confira CPF, mês e valor.
3. "Enviar". Se houver alertas, uma janela pergunta se quer revisá-los: "Não" continua.
4. Anote o número do documento e clique em OK.
5. O OK leva a **"Documentos Entregues"**, onde o mesmo ponto da tela tem "Retificar" e "Cancelar". Volte para "Rascunhos" e confirme em uma captura antes de clicar em qualquer ícone.

Se a lista disser "Nenhum registro encontrado" cedo demais, a página pode estar desatualizada. Recarregue pelo link direto antes de concluir qualquer coisa.

## Corrigir um pedido enviado

Use "Retificar" em "Documentos Entregues". Não dá para retificar depois que a Receita analisou o pedido ou enviou intimação sobre ele. Não faça um segundo pedido original para o mesmo mês. Pergunte ao usuário antes de retificar ou cancelar.

Andamento: e-CAC > "Restituição e Compensação" > "Consulta Processamento PER/DCOMP".
