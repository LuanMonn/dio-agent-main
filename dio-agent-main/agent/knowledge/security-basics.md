
# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais de segurança da informação para orientar o DIO Agent durante análises de vulnerabilidades, avaliações de riscos e recomendações de correção.

## 1. O que é segurança da informação?

Segurança da informação é o conjunto de práticas, políticas e tecnologias utilizadas para proteger informações contra acessos não autorizados, alterações indevidas, perdas e indisponibilidade.

Seu objetivo é preservar a confidencialidade, integridade e disponibilidade das informações.

## 2. Vulnerabilidade, ameaça e risco

### Vulnerabilidade

É uma fraqueza em um sistema, aplicação, processo ou configuração que pode ser explorada e comprometer a segurança.

Exemplo: uma aplicação que utiliza consultas SQL sem parametrização adequada.

### Ameaça

É uma situação, evento ou agente capaz de explorar uma vulnerabilidade e causar danos.

Exemplo: um invasor tentando explorar uma falha de SQL Injection.

### Risco

É a possibilidade de uma ameaça explorar uma vulnerabilidade e provocar impactos negativos.

A avaliação de risco deve considerar:
- Probabilidade de ocorrência.
- Impacto potencial.
- Condições do ambiente.
- Controles de segurança existentes.

## 3. Tríade CIA

A tríade CIA representa três princípios fundamentais da segurança da informação.

### Confidencialidade (Confidentiality)

Garante que informações sejam acessadas somente por pessoas ou sistemas autorizados.

Boas práticas:
- Controle de acesso.
- Autenticação segura.
- Criptografia.
- Gerenciamento de permissões.

### Integridade (Integrity)

Garante que as informações permaneçam corretas e não sejam modificadas indevidamente.

Boas práticas:
- Validação de dados.
- Controle de alterações.
- Hashes criptográficos.
- Registros de auditoria.

### Disponibilidade (Availability)

Garante que sistemas e informações estejam acessíveis quando necessário.

Boas práticas:
- Backups periódicos.
- Redundância.
- Monitoramento.
- Atualizações e manutenção.
- Proteção contra negação de serviço.

## 4. Principais vulnerabilidades

### SQL Injection

Ocorre quando entradas fornecidas pelo usuário são incorporadas indevidamente em consultas SQL.

Prevenção:
- Utilizar consultas parametrizadas.
- Validar entradas.
- Aplicar o princípio do menor privilégio ao banco de dados.

### Cross-Site Scripting (XSS)

Ocorre quando conteúdo malicioso é inserido em páginas web e executado no navegador de outros usuários.

Prevenção:
- Codificação de saída conforme o contexto.
- Sanitização adequada de HTML quando necessária.
- Utilização de políticas de segurança de conteúdo (CSP).

### Broken Authentication

Ocorre quando mecanismos de autenticação são implementados de forma inadequada.

Prevenção:
- Armazenar senhas utilizando funções específicas para hash de senhas.
- Implementar autenticação multifator.
- Utilizar gerenciamento seguro de sessões.
- Aplicar políticas adequadas de senhas.

### Controle de acesso inadequado

Ocorre quando usuários conseguem acessar recursos ou executar operações sem a autorização necessária.

Prevenção:
- Verificar permissões no servidor.
- Aplicar o princípio do menor privilégio.
- Validar a autorização em cada operação sensível.

### Exposição de informações sensíveis

Ocorre quando dados confidenciais são armazenados, transmitidos ou disponibilizados sem proteção adequada.

Prevenção:
- Utilizar criptografia.
- Proteger credenciais e chaves.
- Evitar informações sensíveis em logs.
- Restringir o acesso aos dados.

## 5. Princípios de segurança

### Princípio do menor privilégio

Cada usuário ou sistema deve possuir somente as permissões necessárias para executar suas atividades.

### Defesa em profundidade

Utilizar múltiplas camadas de proteção para reduzir a possibilidade de comprometimento.

### Segurança desde a concepção (Security by Design)

Considerar requisitos de segurança desde o planejamento e desenvolvimento de sistemas.

### Atualizações de segurança

Manter sistemas, bibliotecas e dependências atualizados para corrigir vulnerabilidades conhecidas.

## 6. Referências de segurança

O agente pode utilizar as seguintes referências:

- OWASP: orientações e riscos relacionados à segurança de aplicações.
- CWE: catálogo de tipos de fraquezas de software.
- CVSS: sistema de avaliação da severidade de vulnerabilidades.
- MITRE ATT&CK: base de conhecimento sobre táticas e técnicas de adversários.
- NIST: publicações e orientações sobre segurança cibernética.

As referências devem ser utilizadas conforme sua finalidade. Nem toda vulnerabilidade possui correspondência direta com uma técnica MITRE ATT&CK.

## 7. Diretrizes para análise de riscos

Durante uma análise, o agente deve:

1. Identificar as vulnerabilidades com base em evidências.
2. Avaliar a probabilidade de exploração.
3. Estimar os impactos sobre confidencialidade, integridade e disponibilidade.
4. Considerar os controles de segurança existentes.
5. Classificar a severidade e justificar a classificação.
6. Recomendar medidas de correção.
7. Orientar testes de validação em ambientes autorizados.

Não atribuir classificações definitivas sem informações suficientes.

## 8. Boas práticas de desenvolvimento seguro

- Utilizar consultas parametrizadas.
- Validar entradas e tratar saídas corretamente.
- Implementar autenticação e autorização adequadas.
- Proteger senhas e credenciais.
- Evitar exposição de informações sensíveis.
- Manter dependências atualizadas.
- Registrar eventos relevantes sem armazenar dados confidenciais.
- Realizar testes de segurança durante o desenvolvimento.
- Manter backups e planos de recuperação.
- Executar testes somente em ambientes próprios ou autorizados.

## 9. Objetivo da base de conhecimento

Este documento serve como referência para que o DIO Agent consiga explicar conceitos de segurança, reconhecer vulnerabilidades, avaliar riscos e orientar estudantes na adoção de práticas seguras de desenvolvimento.
