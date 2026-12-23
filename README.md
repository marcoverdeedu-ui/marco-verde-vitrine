# Vitrine da Marco Verde

Três projetos próprios, explicados por dentro. Aqui você vê o problema, como a solução funciona e as telas. O código do produto é fechado.

> Tudo está em teste na minha própria empresa. As telas usam números de exemplo.

1. [Painéis por departamento](#1-painéis-por-departamento)
2. [Assistente de WhatsApp](#2-assistente-de-whatsapp)
3. [Integrações entre sistemas](#3-integrações-entre-sistemas)

---

## 1. Painéis por departamento

**O problema:** o dono pergunta quanto vendeu no mês e alguém precisa abrir três planilhas para responder.

**A solução:** um painel por departamento, com a visão geral para o diretor. Existem quatro modelos: venda recorrente, varejo, serviços e indústria.

![Painel do diretor, com números de exemplo](imagens/painel-diretor.png)

![Painel de vendas, com números de exemplo](imagens/painel-vendas.png)

```mermaid
flowchart LR
  A[Planilha ou sistema do cliente] --> B[n8n]
  B --> C[(PostgreSQL)]
  C --> D[Conta dos indicadores]
  D --> E[Painel do departamento]
  L[Login da pessoa] --> C
```

**Decisões que fizeram diferença**

- **Sem dado, a tela escreve "aguardando".** Zero parece resposta, e decisão em cima de número errado custa caro.
- **Quem corta o dado é o banco, não a tela.** Cada pessoa entra com o próprio login: o dono vê tudo, o operador vê a carteira dele e o cliente vê só a própria empresa.
- **Número de exemplo e número real nunca se misturam.** São caminhos separados.

---

## 2. Assistente de WhatsApp

**O problema:** robô que não tem de onde tirar a informação pode completar com o que parece certo. O cliente recebe preço errado.

**A solução:** um assistente na API oficial da Meta que consulta o banco da empresa antes de responder. Entende texto, áudio e imagem.

```mermaid
flowchart TD
  A[Cliente manda mensagem] --> B{Texto, áudio ou imagem?}
  B --> C[Entende a mensagem]
  C --> D[(Informações da empresa)]
  D --> E{Encontrou a resposta?}
  E -- Sim --> F[Responde]
  E -- Não --> G[Diz que não sabe e chama uma pessoa]
  G --> H[Robô fica em silêncio enquanto a pessoa atende]
```

**Decisões que fizeram diferença**

- **Limite de respostas por contato.** Uma vez o meu robô ficou dias conversando com o robô de um provedor de internet. Hoje existe trava.
- **Botão de pausar.** A pessoa assume a conversa e devolve quando quiser.
- **Não repete pergunta.** Se o cliente já contou quantas pessoas trabalham lá, o assistente segue para a próxima.

---

## 3. Integrações entre sistemas

**O problema:** a mesma informação é digitada no formulário, na planilha, no CRM e no e-mail.

**A solução:** um fluxo que leva o dado de um lugar para o outro, com aprovação de uma pessoa antes de enviar qualquer coisa para fora.

```mermaid
flowchart LR
  A[Negócio fechado no CRM] --> B[Cadastro do cliente]
  B --> C[Lista do que falta para começar]
  B --> D[Formulários por e-mail]
  D --> E[Resposta chega]
  E --> F[Aviso para o responsável]
```

**Decisões que fizeram diferença**

- **Aviso quando falha**, em vez de silêncio.
- **Cópia antes de mudar** e registro de cada alteração.
- **Nome de cliente não circula sem precisar.** O painel de vendas recebe só a contagem de cada etapa do funil.

---

## Quer conversar?

[marcoverde.ia.br](https://marcoverde.ia.br) · marcoverde.edu@gmail.com

Vinicius | Marco Verde

<sub>Textos, desenhos e telas: © 2026 Marco Vinicius Pereira, Marco Verde. Todos os direitos reservados.</sub>
