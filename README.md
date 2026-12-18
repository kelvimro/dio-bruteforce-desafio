# Laboratório de Segurança: Simulação de Auditoria de Credenciais em Ambiente Controlado

Projeto desenvolvido como parte do **Bootcamp de Cibersegurança da DIO**, com o objetivo de documentar um laboratório prático em ambiente isolado para compreender riscos associados a credenciais fracas e aplicar medidas de mitigação e defesa.

> **Aviso Legal e Ético:** Todo o conteúdo deste repositório tem finalidade estritamente educacional e foi concebido para execução exclusiva em ambiente de laboratório local, isolado e autorizado (máquinas virtuais em rede *Host-Only*).

---

## 1. Objetivo

- Compreender o funcionamento de testes de força bruta e *password spraying* em serviços comuns (FTP, aplicações Web e SMB).
- Documentar a configuração de um laboratório seguro com máquinas virtuais.
- Identificar vulnerabilidades ligadas à autenticação fraca e propor controles defensivos eficazes.

---

## 2. Configuração do Ambiente de Laboratório

O ambiente foi estruturado no **VirtualBox** utilizando uma rede isolada (**Host-Only / Rede Interna**), garantindo que nenhum tráfego saia para redes externas:

| Máquina Virtual | Sistema / Função | Rede |
| :--- | :--- | :--- |
| **VM 1 (Auditoria)** | Kali Linux (ferramentas de análise e auditoria) | Host-Only (`192.168.0.x`) |
| **VM 2 (Alvo Controlado)** | Metasploitable 2 / DVWA (ambiente intencionalmente vulnerável para treino) | Host-Only (`192.168.0.y`) |

### Etapas de Preparação
1. Instalação do VirtualBox e criação de uma interface de rede *Host-Only*.
2. Importação das imagens do **Kali Linux** e do **Metasploitable 2**.
3. Validação da conectividade local entre as duas VMs com `ping` e reconhecimento inicial de portas abertas no laboratório com `nmap`.

---

## 3. Cenários Estudados

Os testes práticos do desafio abordam três superfícies comuns de autenticação em ambientes corporativos e de laboratório:

### 3.1 Serviço FTP
- **Contexto:** O protocolo FTP tradicional trafega credenciais em texto claro e frequentemente aceita múltiplas tentativas consecutivas sem bloqueio.
- **Abordagem no laboratório:** Uso de listas simples de usuários e senhas didáticas (`wordlists/users.txt` e `wordlists/passwords.txt`) contra o serviço FTP do Metasploitable 2 para verificar a exposição de credenciais padrão.
- **Validação:** Confirmação de acesso controlado utilizando apenas as credenciais padrão do laboratório.

### 3.2 Formulário Web (DVWA)
- **Contexto:** Aplicações web sem controle de tentativas (*rate limiting*) ou CAPTCHA ficam expostas a testes automatizados de login.
- **Abordagem no laboratório:** Análise do formulário de autenticação da aplicação educacional **DVWA (Damn Vulnerable Web Application)** no nível *Low*, observando como a ausência de proteções facilita a validação automatizada de credenciais fracas.

### 3.3 Serviço SMB e Enumeração de Usuários
- **Contexto:** Compartilhamentos SMB mal configurados podem permitir a identificação de contas válidas e testes de senhas comuns (*password spraying*).
- **Abordagem no laboratório:** Verificação dos usuários existentes no ambiente controlado e análise do impacto do uso de senhas repetidas ou fracas em serviços de rede interna.

---

## 4. Medidas de Mitigação e Prevenção

A principal lição do laboratório é como defender sistemas contra tentativas automatizadas de adivinhação de credenciais:

1. **Políticas de Senhas Fortes:** Exigir comprimento mínimo adequado, complexidade e proibir o uso de senhas padrão ou presentes em listas conhecidas.
2. **Autenticação Multifator (MFA):** Adicionar uma segunda camada de verificação impede o acesso mesmo que a senha seja comprometida.
3. **Bloqueio de Conta e *Rate Limiting*:** Limitar o número de tentativas falhas por IP ou usuário em um intervalo de tempo (ex.: uso de **Fail2Ban**, WAF ou políticas de *account lockout*).
4. **Substituição de Protocolos Inseguros:** Desativar FTP tradicional e priorizar protocolos criptografados como **SFTP** ou **FTPS**; manter SMB atualizado e restrito à rede interna necessária.
5. **Monitoramento e Alertas:** Centralizar logs de autenticação (SIEM) para detectar rapidamente picos de falhas de login e agir de forma preventiva.
6. **Princípio do Menor Privilégio:** Desabilitar contas padrão, limitar permissões de usuários e manter apenas os serviços estritamente necessários expostos.

---