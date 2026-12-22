# Portais

Abra cada portal em sua própria aba e deixe o usuário entrar com o gov.br. O e-CAC exige conta Prata ou Ouro. As sessões expiram: se a página voltar para o login, peça que ele entre de novo.

## 1. Meu INSS: https://meu.inss.gov.br/

Abra "Extrato de Contribuição (CNIS)". A página pode mostrar um vínculo sem nome ou sem valores, muitas vezes o PJ do próprio usuário. O PDF traz os detalhes: com a permissão do usuário, clique em "Baixar Documento" e escolha a versão com "Vínculos, Contribuições e Remunerações". Leia com `pdftotext -layout`.

Anote de cada fonte pagadora: nome, CNPJ, tipo e remuneração por mês. Anote também o **NIT** que aparece nesses vínculos, pedido no formulário. Ele pode ser diferente do PIS do holerite; use o do CNIS.

## 2. e-CAC, perfil pessoal: https://cav.receita.fazenda.gov.br/

"Declarações e Demonstrativos" > consulta de rendimentos informados por fontes pagadoras. Mostra, por ano, a remuneração e o INSS que cada fonte informou, com detalhe mensal. Segue a data de pagamento, então o salário de dezembro pode aparecer no ano seguinte. O ano atual normalmente não aparece.

## 3. e-CAC, perfil da empresa

O usuário clica em "Alterar perfil de acesso", informa o CNPJ como representante legal e avisa quando terminar. Abra a DCTFWeb e liste as declarações. A pesquisa aceita no máximo 12 meses por vez.

O "Saldo a pagar" dali é o valor declarado. Não prova que a guia está paga nem em aberto.

## 4. Portal de serviços da Receita: https://servicos.receitafederal.gov.br/

Tem login próprio. No menu da conta, escolha representar o CNPJ da empresa e confirme na janela.

- `/servico/pagamentos/`: filtre por data e abra cada pagamento. Um pagamento pode cobrir vários meses e incluir multa, então leia os itens, não só o total.
- `/servico/pendencias/`: débitos em aberto por mês.

Um pagamento recente pode levar horas para baixar o débito. "Saldo disponível" igual ao valor total significa que ele ainda não foi usado. Avise o usuário para não pagar de novo.

## Armadilha do perfil

O portal de serviços e o e-CAC **compartilham o perfil ativo**. Mudar um para a empresa muda o outro também. Aí o PER/DCOMP diz "Documento rascunho não encontrado" e lista os documentos da empresa em vez dos do usuário.

Termine todas as consultas da empresa antes de abrir o PER/DCOMP. Para voltar, abra o menu da conta, clique em "Encerrar representação" e confirme em "Encerrar". Depois confira se o topo do e-CAC mostra o CPF do usuário como "Titular".
