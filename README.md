# DIO Agent – Mentor de Segurança da Informação

## Sobre o Projeto

Este projeto foi desenvolvido como parte do desafio do curso de Cibersegurança do Zero a prática, uma parceria da DIO com o Santander.

Teve como objetivo evoluir o DIO Agent e transformá-lo em um mentor de Segurança da Informação.
A proposta foi especializar o agente por meio de uma skill, uma base de conhecimento e ajustes na sua persona, permitindo que ele analise vulnerabilidades, compreenda o contexto de cada cenário e oriente o usuário, estudante e/ou iniciante na área, de maneira clara e didática.


## Objetivos

- Desenvolver uma especialização voltada para Segurança da Informação.
- Ensinar o agente a identificar e analisar vulnerabilidades.
- Avaliar riscos considerando impacto, probabilidade e severidade.
- Apresentar recomendações preventivas e corretivas.
- Explicar conceitos de segurança de maneira didática.
- Incentivar o aprendizado e o raciocínio sobre segurança cibernética.

## Especialização Desenvolvida

A principal funcionalidade adicionada foi a skill **security-learning-coach**, criada para atuar como um mentor de Segurança da Informação.

A skill orienta o agente a:

- Compreender o cenário antes de iniciar uma análise.
- Fazer perguntas para identificar características do ambiente.
- Identificar vulnerabilidades e possíveis ameaças.
- Avaliar impacto, probabilidade e severidade dos riscos.
- Apresentar recomendações de segurança.
- Explicar os conceitos envolvidos de maneira clara.
- Priorizar orientações preventivas e boas práticas.

## Estrutura do Projeto

Os principais arquivos criados e modificados foram:

| Arquivo | Finalidade |
|---|---|
| `skills/security-learning-coach/SKILL.md` | Define as instruções e o processo que o agente deve seguir. |
| `skills/security-learning-coach/README.md` | Documenta a finalidade e o funcionamento da skill. |
| `agent/knowledge/security_basics.md` | Reúne conceitos fundamentais de Segurança da Informação. |
| `agent/persona.md` | Define o comportamento e a atuação do agente como mentor. |
| `AGENTS.md` | Integra a nova skill à estrutura do DIO Agent. |
| `app.py`, `app_senhas_com_vulnerabilidade.py`, `app_senhas.py`  | Demonstra um exemplo de aplicação com vulnerabilidade e sua correção. |

## Conhecimentos de Segurança Abordados

A base de conhecimento foi criada para fornecer ao agente referências sobre:

- Vulnerabilidade, ameaça e risco.
- Tríade CIA (Confidencialidade, Integridade e Disponibilidade).
- Controle de acesso e princípio do menor privilégio.
- Boas práticas de segurança.
- Prevenção e mitigação de vulnerabilidades.

## Testes Realizados

### 1. Análise de SQL Injection

Foi desenvolvido um exemplo em Python utilizando SQLite para demonstrar uma vulnerabilidade de SQL Injection em uma funcionalidade de login.

Após a identificação do problema, o código foi corrigido utilizando consultas parametrizadas, reduzindo o risco de manipulação da instrução SQL por entradas não confiáveis.

O agente foi utilizado para analisar o código, identificar a vulnerabilidade, explicar seus riscos e avaliar a correção implementada.

### 2. Armazenamento e verificação de senhas

Foram desenvolvidos os arquivos app_senhas.py e app_senhas_com_vulnerabilidades.py, com uma implementação simples de cadastro e verificação de usuários em memória e sua correção proposta.

A implementação demonstra a importância de não armazenar senhas em texto puro e de utilizar mecanismos apropriados para proteger credenciais.

### 3. Análise de um cenário de infraestrutura

Também foi realizado um teste com um cenário fictício de uma empresa que utiliza um servidor Ubuntu para armazenar arquivos internos.

O cenário apresentava possíveis problemas relacionados a:

- Serviços que talvez não fossem necessários.
- Contas com privilégios administrativos.
- Política de atualização pouco definida.
- Controle de acesso aos arquivos.
- Acesso remoto ao servidor.

O agente foi orientado a fazer perguntas para compreender o ambiente antes de apresentar sua análise, sem executar comandos ou alterar configurações.

O objetivo foi avaliar sua capacidade de investigar o contexto, identificar riscos e apresentar recomendações preventivas de maneira didática.

## Evidências dos Testes


### Análise de armazenamento de senhas

Demonstração da análise do exemplo de cadastro e verificação de senhas, identificando problemas de segurança e apresentando orientações para melhorar a proteção das credenciais.
<img width="1325" height="673" alt="testando o agent" src="https://github.com/user-attachments/assets/f25b1a19-d7e2-4bff-8908-aa00670f4013" />



### Análise de SQL Injection

Demonstração da análise do código Python com consulta SQL parametrizada e das orientações de segurança apresentadas pelo agente.
<img width="1290" height="647" alt="teste de código" src="https://github.com/user-attachments/assets/a53f50e9-af4c-4460-8482-02bef8d79aca" />



### Análise de infraestrutura – Servidor Ubuntu

O agente apresenta os riscos identificados no cenário fictício, considerando impacto, probabilidade, severidade e recomendações preventivas.
<img width="1051" height="649" alt="testando o agent - segunda opção" src="https://github.com/user-attachments/assets/f79a5119-6694-4b28-9d85-7e86762d9917" />




## Como Executar

O projeto utiliza o **DIO Agent integrado ao Hermes**, que funciona como harness para executar o agente e interpretar as instruções, conhecimentos e skills definidos nos arquivos do projeto.

### Pré-requisitos

- Python instalado.
- Hermes Agent instalado e configurado.
- Visual Studio Code.

### Passo a passo

1. Clone o repositório ou baixe o projeto.
2. Abra a pasta do projeto no Visual Studio Code.
3. Abra o terminal integrado do VS Code.
4. Certifique-se de que o terminal está na pasta raiz do projeto, onde se encontra o arquivo `AGENTS.md`.
5. Execute o comando:

```powershell
hermes
```

6. Após a inicialização, envie suas solicitações ao agente.

### Exemplo de utilização

```text
Atue como um mentor de Segurança da Informação.

Analise o código de uma aplicação Python,
identifique possíveis vulnerabilidades e explique
os riscos envolvidos.

Considere impacto, probabilidade e severidade.

Antes de recomendar alterações, procure entender
o contexto da aplicação e apresente orientações
de correção de maneira didática.
```

### Documentação e repositório base

- [DIO Agent – GitHub](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent – Documentação](https://hermes-agent.nousresearch.com/)
