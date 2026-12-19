# Análise de Vulnerabilidades com DIO Agent

## Sobre o Projeto

Este projeto foi desenvolvido como parte do desafio prático da DIO, com o objetivo de evoluir o **DIO Agent**, adicionando uma especialização voltada à análise de vulnerabilidades em aplicações e ambientes computacionais.

A proposta foi desenvolver uma habilidade (*Skill*) que permita ao agente atuar como um especialista em segurança de aplicações (AppSec), identificando possíveis vulnerabilidades, avaliando os riscos envolvidos e orientando sobre medidas de correção.

Diferentemente de uma resposta direta, o agente deve compreender o contexto apresentado, investigar as possíveis falhas e considerar fatores como impacto, probabilidade e severidade antes de recomendar qualquer ação.

## Objetivos

- Desenvolver uma skill especializada em análise de vulnerabilidades.
- Identificar falhas de segurança em aplicações e sistemas.
- Avaliar riscos considerando impacto, probabilidade e severidade.
- Orientar sobre medidas de correção e boas práticas de segurança.
- Incentivar uma abordagem contextualizada antes da execução de comandos.
- Incorporar conhecimentos fundamentais de segurança da informação ao agente.

## Estrutura do Projeto

A evolução do agente envolve a criação e modificação de arquivos responsáveis por definir suas habilidades, conhecimentos e comportamento.

```text
dio-agent/
│
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   │
│   └── persona.md
│
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
│
├── AGENTS.md
│
└── README.md
```

### Arquivos desenvolvidos

| Arquivo | Descrição |
|---|---|
| `SKILL.md` | Define as instruções e o fluxo de análise de vulnerabilidades que o agente deve seguir. |
| `README.md` (da skill) | Apresenta a finalidade, os objetivos e o funcionamento da habilidade. |
| `security-basics.md` | Reúne conceitos fundamentais de segurança da informação, como vulnerabilidade, ameaça, risco e tríade CIA. |
| `persona.md` | Atualiza a personalidade e o comportamento do agente, orientando sua atuação como especialista em segurança. |
| `AGENTS.md` | Registra a nova skill na tabela de habilidades disponíveis, indicando quando deve ser utilizada. |

## Desenvolvimento

### 1. Criação da Skill de Análise de Vulnerabilidades

Foi desenvolvida a skill `vulnerability-analysis`, responsável por orientar o agente durante o processo de identificação e avaliação de vulnerabilidades.

O fluxo de análise considera:

- Compreensão do contexto e do ambiente analisado.
- Identificação de possíveis vulnerabilidades.
- Avaliação de impacto e probabilidade.
- Classificação da severidade dos riscos.
- Apresentação de recomendações para correção.
- Validação das medidas de segurança implementadas.

A habilidade foi estruturada para que o agente siga um processo de análise, em vez de apenas fornecer respostas prontas.

### 2. Base de Conhecimento em Segurança da Informação

Foi criado o arquivo `security-basics.md`, dentro de `agent/knowledge/`, com conceitos essenciais para auxiliar o agente em suas análises.

Entre os assuntos abordados estão:

- Vulnerabilidade, ameaça e risco.
- Tríade CIA: confidencialidade, integridade e disponibilidade.
- Boas práticas de segurança da informação.
- Princípios de proteção de aplicações e sistemas.

### 3. Personalização do Agente

O arquivo `agent/persona.md` foi atualizado para incorporar orientações relacionadas à análise de segurança.

Também foi realizada a inclusão da nova habilidade na tabela de skills do `AGENTS.md`, permitindo que o agente reconheça os cenários em que deve utilizar a especialização desenvolvida.

### 4. Testes e Validação

Para verificar o funcionamento da especialização, a proposta do desafio contempla testes em um ambiente controlado, utilizando uma aplicação Python com uma vulnerabilidade de SQL Injection.

O processo de validação envolve:

1. Analisar o código vulnerável e identificar a falha.
2. Compreender os riscos e as possíveis consequências da vulnerabilidade.
3. Relacionar a técnica identificada à base MITRE ATT&CK, quando aplicável.
4. Obter recomendações para corrigir o problema.
5. Substituir a consulta vulnerável por uma consulta parametrizada.
6. Executar uma nova análise para verificar se a vulnerabilidade foi mitigada.

Os testes devem ser realizados exclusivamente em aplicações e ambientes próprios ou autorizados.

## Como Executar o Projeto

Para utilizar o agente e testar a nova especialização, é necessário ter o Hermes instalado e o repositório do DIO Agent disponível localmente.

**1. Clonar o repositório**

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

**2. Acessar a pasta do projeto**

```bash
cd dio-agent
```

**3. Abrir o terminal na pasta do projeto**

É importante executar o Hermes dentro do diretório do DIO Agent, permitindo que ele acesse os arquivos e as instruções da especialização.

**4. Iniciar o agente**

```bash
hermes
```

Após a inicialização, é possível interagir com o agente e solicitar análises de vulnerabilidades, utilizando a nova skill.

## Resultados Esperados

Com a implementação dessa especialização, espera-se que o DIO Agent seja capaz de:

- Reconhecer possíveis falhas de segurança em aplicações.
- Explicar os riscos associados às vulnerabilidades identificadas.
- Avaliar impacto, probabilidade e severidade.
- Apresentar recomendações de correção.
- Verificar se as medidas implementadas foram suficientes.
- Solicitar informações adicionais sobre o ambiente antes de recomendar comandos ou procedimentos.

## Possibilidades de Evolução

Como possibilidade de melhoria, o projeto pode receber novas especializações e funcionalidades, como:

- Skill para realização de testes de segurança.
- Skill para criação de trilhas de estudos em cibersegurança.
- Análise de configurações inseguras em servidores e infraestruturas.
- Padronização dos relatórios de análise de riscos.
- Integração de verificações de segurança ao fluxo de desenvolvimento, seguindo os princípios de DevSecOps.

## Conclusão

O desenvolvimento deste projeto proporcionou a oportunidade de explorar a personalização de agentes de IA por meio de skills e bases de conhecimento em Markdown, aplicando esses recursos a um contexto de segurança da informação.

Além da identificação de vulnerabilidades, a proposta busca desenvolver um agente capaz de compreender cenários, avaliar riscos e orientar processos de correção de maneira estruturada.

O projeto também contribuiu para aprofundar conhecimentos sobre segurança de aplicações, análise de vulnerabilidades e boas práticas de proteção de sistemas.
