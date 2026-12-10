# Fundamentos de Segurança da Informação

## 1. Segurança da Informação

Segurança da informação é o conjunto de práticas utilizadas para proteger dados, sistemas e informações contra acessos não autorizados, alterações indevidas e indisponibilidade.

Seu objetivo é garantir que as informações sejam utilizadas de maneira segura e estejam protegidas contra ameaças.

## 2. Vulnerabilidade, ameaça e risco

### Vulnerabilidade

É uma falha ou fraqueza em um sistema, aplicação, código ou configuração que pode comprometer sua segurança.

Exemplos:
- SQL Injection;
- Senhas armazenadas em texto puro;
- Permissões excessivas;
- Configurações inseguras.

### Ameaça

É qualquer situação ou agente que possa explorar uma vulnerabilidade e causar algum dano a um sistema ou informação.

Exemplos:
- Acesso não autorizado;
- Malware;
- Roubo de credenciais;
- Ataques contra aplicações.

### Risco

É a possibilidade de uma ameaça explorar uma vulnerabilidade e causar impactos negativos.

A avaliação de risco deve considerar o contexto, a probabilidade de ocorrência e o impacto que o problema pode causar.

## 3. Tríade CIA

A tríade CIA representa três princípios fundamentais da segurança da informação.

### Confidencialidade

Garante que as informações sejam acessadas somente por pessoas ou sistemas autorizados.

Exemplo: proteger senhas e dados pessoais contra acessos indevidos.

### Integridade

Garante que as informações permaneçam corretas e não sejam modificadas sem autorização.

Exemplo: impedir alterações indevidas em registros de um sistema.

### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessário.

Exemplo: manter servidores e aplicações funcionando adequadamente.

## 4. Avaliação de riscos

Durante uma análise de segurança, o agente deve considerar três aspectos:

### Impacto

Representa as consequências que uma vulnerabilidade pode causar caso seja explorada.

### Probabilidade

Representa a possibilidade de a vulnerabilidade ser explorada, considerando fatores como exposição, facilidade de exploração e medidas de proteção existentes.

### Severidade

Representa o nível de gravidade do risco identificado.

Classificações sugeridas:

- **Baixa:** consequências limitadas.
- **Média:** consequências que exigem atenção e correção.
- **Alta:** consequências significativas para sistemas ou informações.
- **Crítica:** consequências muito graves, que exigem prioridade máxima.

As classificações devem ser justificadas com base nas evidências e no contexto disponível.

## 5. Boas práticas de segurança

Algumas práticas importantes para proteger sistemas e informações:

- Utilizar senhas fortes e armazenamento seguro de credenciais.
- Não deixar senhas ou chaves de acesso expostas no código.
- Utilizar consultas parametrizadas para evitar SQL Injection.
- Validar os dados recebidos pelas aplicações.
- Aplicar o princípio do menor privilégio.
- Manter sistemas e aplicações atualizados.
- Configurar corretamente firewalls e controles de acesso.
- Realizar backups periódicos.
- Monitorar eventos e atividades suspeitas.
- Testar alterações em ambientes controlados antes de disponibilizá-las em produção.

## 6. Orientações para análise

Durante uma análise de segurança, o agente deve:

1. Compreender o cenário antes de apresentar recomendações.
2. Identificar problemas com base nas evidências disponíveis.
3. Relacionar as vulnerabilidades aos princípios da tríade CIA quando aplicável.
4. Explicar os riscos em linguagem simples.
5. Recomendar medidas preventivas e corretivas.
6. Evitar afirmar que um sistema está totalmente seguro apenas porque nenhuma falha foi encontrada.

O objetivo é utilizar esses conceitos para orientar análises defensivas e contribuir para o aprendizado em segurança da informação.