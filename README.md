# Projeto de Estudos em Python — Monitoramento e Criptografia

## 1. Sobre o projeto

Este projeto foi desenvolvido com Python para fins educacionais, com o objetivo de estudar conceitos de programação, monitoramento de eventos de entrada, manipulação de arquivos e criptografia de dados.

O projeto está dividido em duas partes principais:

1. Monitoramento de eventos do teclado.
2. Criptografia e descriptografia de arquivos.

Todos os arquivos utilizados nos testes contêm informações fictícias, criadas exclusivamente para fins de aprendizado.

---

## 2. Estrutura do projeto

```text
ciber/
│
├── keylogger/
│   ├── keylogger.py
│   └── digito.txt
│
├── criptografia/
│   ├── criptografar.py
│   ├── descriptografar.py
│   ├── chave.key
│   ├── documentos
│   ├── documentos.enc
│   ├── senha.txt
│   └── senha.txt.enc
│
└── README.md
```

*Observação: a estrutura acima representa a organização sugerida para os arquivos.*

---

# 3. Primeira parte — Monitoramento do teclado

## Objetivo

Estudar como identificar eventos de pressionamento do teclado utilizando a biblioteca `pynput`.

## Biblioteca utilizada

- `pynput`: biblioteca Python que permite trabalhar com eventos de teclado e mouse.

## Arquivo: keylogger.py

O script utiliza um Listener para receber eventos de pressionamento do teclado.

### Principais recursos estudados

- Importação de bibliotecas.
- Criação de funções.
- Parâmetros e argumentos.
- Tratamento de exceções com `try` e `except`.
- Identificação de caracteres.
- Identificação de teclas especiais.
- Manipulação de arquivos TXT.
- Utilização de `open()`, `write()` e `with`.

## Arquivo: digito.txt

Arquivo de texto utilizado nos testes de armazenamento de informações.

---

# 4. Segunda parte — Criptografia e descriptografia

## Objetivo

Estudar como proteger arquivos utilizando criptografia simétrica com a biblioteca `cryptography`, através do módulo `Fernet`.

## Biblioteca utilizada

- `cryptography`: biblioteca Python que oferece recursos de criptografia.
- `Fernet`: mecanismo de criptografia simétrica autenticada.

## Arquivo: criptografar.py

Responsável pelo processo de criptografia.

### Funções utilizadas

**cria_chave()**

Gera uma chave criptográfica utilizando:

`Fernet.generate_key()`

A chave é armazenada no arquivo `chave.key`.

**carregar_chave()**

Abre o arquivo de chave existente e recupera seu conteúdo utilizando `read()`.

**Tratamento de exceções**

Utiliza `try` e `except FileNotFoundError` para verificar se a chave existe.

Se não existir, uma nova chave é criada.

**Criação do objeto Fernet**

`fernet = Fernet(chave)`

Cria o objeto responsável por realizar as operações criptográficas.

**Criptografia dos arquivos**

O script utiliza:

- `open()`: abertura dos arquivos.
- `read()`: leitura dos dados.
- `fernet.encrypt()`: criptografia.
- `write()`: gravação dos dados criptografados.

Os arquivos criptografados recebem a extensão `.enc`.

## Arquivo: descriptografar.py

Responsável por recuperar os dados originais utilizando a chave criptográfica correspondente.

### Função: descriptografar()

Recebe dois parâmetros:

- `fernet`: objeto responsável pela descriptografia.
- `arquivos`: lista dos arquivos que serão recuperados.

### Principais comandos

- `for`: percorre a lista de arquivos.
- `open()`: abre os arquivos.
- `read()`: lê os dados criptografados.
- `fernet.decrypt()`: recupera os dados originais.
- `write()`: grava os dados recuperados.

---

# 5. Arquivos utilizados nos testes

Foram criados dois arquivos fictícios para testar o funcionamento da criptografia.

| Arquivo | Conteúdo |
|---|---|
| documentos | Nome, CPF e data fictícios |
| senha.txt | Senha fictícia |

Durante os testes, os arquivos são utilizados como entrada para o processo de criptografia.

São geradas cópias criptografadas com a extensão `.enc`.

**Importante:** nenhum dos dados utilizados representa informações pessoais ou senhas reais.

---

# 6. Conceitos de Python estudados

Durante o desenvolvimento foram utilizados os seguintes conceitos:

| Comando ou recurso | Finalidade |
|---|---|
| `import` | Importar bibliotecas |
| `def` | Criar funções |
| `try` | Tentar executar instruções |
| `except` | Tratar exceções |
| `if` | Criar condições |
| `for` | Criar laços de repetição |
| `with` | Gerenciar abertura e fechamento de arquivos |
| `open()` | Abrir arquivos |
| `read()` | Ler arquivos |
| `write()` | Escrever arquivos |
| `return` | Retornar valores |
| `encoding` | Definir codificação de caracteres |

---

# 7. Segurança e observações

- Projeto desenvolvido exclusivamente para fins educacionais.
- Os arquivos utilizados nos testes possuem conteúdo fictício.
- O monitoramento de teclado deve ser limitado a ambientes controlados, com autorização explícita.
- A chave `chave.key` deve ser protegida e não deve ser publicada em repositórios públicos.
- Sem a chave correta, não é possível recuperar normalmente os arquivos protegidos pelo Fernet.
- Os arquivos originais não são apagados pelo script de criptografia apresentado.

---

# 8. Conclusão

O projeto permitiu estudar conceitos importantes de Python, incluindo manipulação de arquivos, tratamento de exceções, funções, eventos de teclado e criptografia.

A divisão em duas partes possibilitou trabalhar com diferentes recursos da linguagem e compreender melhor como os dados podem ser manipulados e protegidos.

**Finalidade: estudo, aprendizado e prática de programação e fundamentos de segurança da informação.**
