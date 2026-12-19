# Estudo de Malwares com Python — Ransomware e Keylogger

## Sobre o projeto

Este repositório foi desenvolvido como parte de um desafio prático da **Digital Innovation One (DIO)**, com o objetivo de estudar o funcionamento de malwares utilizando Python em um ambiente controlado.

O projeto aborda dois tipos de ameaças digitais:

- **Ransomware:** malware que utiliza criptografia para impedir o acesso aos dados de uma vítima.
- **Keylogger:** software capaz de registrar eventos de teclado, podendo ser utilizado de maneira maliciosa para coletar informações digitadas.

Além da análise técnica, o projeto busca compreender os riscos associados a essas ameaças e estudar medidas de prevenção, detecção e mitigação.

## Objetivos

- Compreender o funcionamento de Ransomware e Keylogger.
- Explorar conceitos de programação em Python aplicados à segurança da informação.
- Estudar o uso de criptografia e manipulação de arquivos.
- Entender os riscos relacionados à captura e exposição de informações.
- Identificar medidas de proteção contra softwares maliciosos.
- Documentar os experimentos e conhecimentos adquiridos.

## Tecnologias utilizadas

- **Python 3**
- Bibliotecas de criptografia e manipulação de arquivos.
- Bibliotecas de interface e eventos de teclado, conforme os experimentos.
- Git e GitHub para versionamento e documentação.

## Estrutura do projeto

```text
.
├── ransomware/
│   ├── ransomware.py
│   ├── descriptografar.py
│   └── test-files/
│
├── keylogger/
│   ├── keylogger.pyw
│   └── keylogger_email.pyw
│
└── README.md
```


## 1. Ransomware Simulado

### Conceito

Ransomware é uma categoria de malware que utiliza criptografia para tornar arquivos inacessíveis. Em ataques reais, os responsáveis geralmente exigem um pagamento para supostamente recuperar os dados.

### Experimento

O experimento tem como finalidade compreender os conceitos envolvidos no processo de criptografia e descriptografia de arquivos.

As atividades estudadas incluem:

- Criação de arquivos fictícios para testes.
- Utilização de bibliotecas de criptografia em Python.
- Criptografia de arquivos dentro de um diretório específico de testes.
- Recuperação dos arquivos por meio do processo de descriptografia.
- Simulação de uma mensagem informativa sobre o ocorrido.

## 2. Keylogger Simulado

### Conceito

Keylogger é um tipo de software que registra eventos de teclado. Dependendo de sua implementação, pode ser utilizado para monitorar atividades e coletar informações digitadas.

Esse tipo de ameaça representa um risco à privacidade e à segurança, especialmente quando utilizado sem o conhecimento ou consentimento do usuário.

### Experimento

O estudo aborda os conceitos de:

- Eventos de teclado e tratamento de entradas.
- Diferenças entre teclas comuns e teclas especiais.
- Registro de informações em arquivos de texto.
- Organização e separação de responsabilidades no código Python.
- Comunicação por e-mail e os riscos relacionados à transmissão de informações.

## 3. Medidas de prevenção e defesa

O estudo dessas ameaças também permite identificar medidas importantes para proteger sistemas e informações.

| Medida | Finalidade |
|---|---|
| Antivírus e antimalware | Identificar e bloquear softwares maliciosos. |
| Firewall | Controlar conexões de entrada e saída da rede. |
| Atualizações | Corrigir vulnerabilidades conhecidas. |
| Backups | Permitir a recuperação de arquivos em caso de incidentes. |
| Sandboxing | Executar programas suspeitos em ambientes isolados. |
| Menor privilégio | Reduzir permissões desnecessárias de aplicações e usuários. |
| Conscientização | Evitar downloads e execuções de arquivos suspeitos. |
| Autenticação multifator | Dificultar o acesso indevido a contas. |

### Recomendações específicas

**Contra Ransomware:**
- Manter backups periódicos e desconectados do ambiente principal.
- Evitar executar arquivos de origem desconhecida.
- Manter sistemas e aplicações atualizados.
- Utilizar soluções de proteção contra alterações suspeitas em arquivos.

**Contra Keyloggers:**
- Evitar instalar programas de fontes desconhecidas.
- Verificar permissões concedidas às aplicações.
- Utilizar autenticação multifator.
- Monitorar processos e programas iniciados com o sistema.
- Manter soluções de segurança atualizadas.

## 4. Ambiente e responsabilidade

Este projeto possui finalidade exclusivamente educacional.

Os experimentos devem ser executados em ambientes controlados, utilizando arquivos fictícios e dados próprios, sem afetar sistemas, dispositivos ou informações de terceiros.

Não utilize os exemplos para monitoramento não autorizado, coleta de credenciais, ocultação de processos ou transmissão de informações privadas.

## 5. Aprendizados

Durante o desenvolvimento deste projeto, são explorados conceitos importantes de Python e segurança da informação, como:

- Manipulação e leitura de arquivos.
- Tratamento de exceções.
- Utilização de bibliotecas externas.
- Criptografia e recuperação de dados.
- Eventos e entradas de teclado.
- Comunicação por protocolos de rede.
- Organização e reutilização de código.
- Prevenção e mitigação de ameaças digitais.

O principal aprendizado é compreender que o conhecimento sobre o funcionamento de ameaças digitais também é essencial para desenvolver mecanismos de proteção.