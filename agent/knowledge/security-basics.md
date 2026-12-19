# Fundamentos de Segurança

## Conceitos
- **Vulnerabilidade:** fraqueza em um sistema, código ou processo que pode ser explorada.
- **Ameaça:** agente ou evento que pode explorar uma vulnerabilidade.
- **Risco:** combinação da probabilidade de uma ameaça explorar uma vulnerabilidade com o impacto que isso causaria.

## Tríade CID
- **Confidencialidade:** apenas pessoas autorizadas acessam a informação.
- **Integridade:** a informação não é alterada indevidamente.
- **Disponibilidade:** o sistema e os dados estão acessíveis quando necessário.

## Avaliação de risco
- **Impacto:** quanto a exploração afeta a confidencialidade, a integridade ou a disponibilidade.
- **Probabilidade:** quão fácil e provável é a exploração.
- **Severidade:** Baixa, Média, Alta ou Crítica, considerando impacto e probabilidade.

## Boas práticas
- Validar e tratar toda entrada do usuário; usar consultas parametrizadas.
- Aplicar o princípio do menor privilégio.
- Manter sistemas e dependências atualizados.
- Usar senhas fortes e autenticação multifator (MFA).
- Expor apenas os serviços necessários e usar firewall.
- Registrar e monitorar logs de segurança.
