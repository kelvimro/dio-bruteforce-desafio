# GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto desenvolvido como parte do **Bootcamp de Cibersegurança da DIO**, com o objetivo de especializar o **DIO Agent** (baseado em `digitalinnovationone/dio-agent`) para atuar como um mentor de cibersegurança capaz de conduzir análises de vulnerabilidades de forma estruturada e defensiva.

> **Aviso Educacional e Ético:** Todo o conteúdo deste projeto tem finalidade estritamente educacional e foi testado exclusivamente em código e cenários próprios de laboratório, com foco em práticas defensivas e aprendizado seguro.

---

## 1. Especialização do Agente e Motivação

Por padrão, agentes genéricos costumam responder diretamente com comandos ou trechos prontos sem entender o ambiente envolvido. Neste desafio, o agente foi especializado apenas por meio de arquivos Markdown — sem treinamento de modelo — para atuar como um profissional de segurança:

- **Coleta de contexto antes de agir:** o agente faz perguntas sobre o ambiente, exposição e objetivo antes de recomendar qualquer ação.
- **Avaliação estruturada de risco:** analisa **impacto**, **probabilidade** e **severidade** com base em fundamentos de segurança.
- **Postura defensiva e didática:** orienta a correção e a mitigação de falhas em vez de apenas fornecer respostas prontas.

---

## 2. Arquivos Criados e Alterados

A especialização foi estruturada sobre a base do repositório `dio-agent` com os seguintes arquivos:

| Arquivo | Ação | Descrição |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Define o roteiro da skill (`name` e `description`), regras defensivas e etapas que o agente deve seguir para analisar vulnerabilidades. |
| `skills/vulnerability-analysis/README.md` | Criado | Documentação voltada para humanos explicando o propósito, o funcionamento e os exemplos de uso da skill. |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com conceitos essenciais: vulnerabilidade, ameaça, risco, tríade **CID** (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas. |
| `agent/persona.md` | Alterado | Adição de diretrizes de comportamento para que o agente atue como mentor de cibersegurança e AppSec, priorizando perguntas de contexto. |
| `AGENTS.md` | Alterado | Inclusão da skill `vulnerability-analysis` na tabela de skills disponíveis, indicando quando o agente deve acioná-la. |

---

## 3. Como Rodar o Agente no Harness

Para executar o agente localmente utilizando o **Hermes** pelo terminal (como no VS Code):

1. Instale o **Hermes** seguindo a documentação oficial indicada no repositório base (`digitalinnovationone/dio-agent`).
2. Clone ou baixe este repositório em sua máquina local:
   ```bash
   git clone <url-do-repositorio>
   cd <pasta-do-repositorio>
   ```
3. Abra o terminal **diretamente na pasta raiz do projeto** (para que o harness reconheça o `AGENTS.md`, a persona, os arquivos de conhecimento e as skills) e inicie o agente:
   ```bash
   hermes
   ```

---

## 4. Testes e Validações em Laboratório

### 4.1 Análise e Mitigação de SQL Injection (`app.py`)
- **Cenário vulnerável:** Criação de um arquivo `app.py` simples simulando um fluxo de login que concatenava diretamente a entrada do usuário na consulta SQL.
- **Análise do agente:** Atuando como especialista em AppSec, o agente identificou a falha de **SQL Injection**, explicou o vetor de exploração, relacionou à técnica do **MITRE ATT&CK (T1190 - Exploit Public-Facing Application)** e propôs a reescrita segura.
- **Correção e revalidação:** O código foi ajustado para utilizar **consultas parametrizadas** (*prepared statements*) e submetido a uma nova análise, confirmando a mitigação da vulnerabilidade.

### 4.2 Cenário de Infraestrutura de Laboratório
- **Cenário testado:** Simulação de conversa descrevendo um servidor **Ubuntu de laboratório exposto à internet**.
- **Comportamento validado:** Seguindo a nova skill e persona, o agente não sugeriu comandos imediatos; primeiro questionou o contexto (serviços ativos, portas expostas, regras de firewall e finalidade do servidor) para então orientar a análise de risco e o endurecimento (*hardening*).

---

## 5. Melhoria Implementada

Como evolução adicional ao roteiro base, foi adotada a **padronização do formato de saída da análise de vulnerabilidades**. Com isso, todas as análises conduzidas pela skill seguem uma mesma estrutura objetiva:

1. **Contexto do Cenário**
2. **Impacto** (considerando a tríade CID)
3. **Probabilidade**
4. **Severidade** (Baixa, Média, Alta ou Crítica)
5. **Recomendações de Correção e Mitigação**

Essa padronização facilita a leitura, a documentação e a comparação entre diferentes cenários avaliados no laboratório.

---

## 6. Referências

- Repositório Base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)
- [MITRE ATT&CK Framework](https://attack.mitre.org/)
