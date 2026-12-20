
from cryptography.fernet import Fernet


def cria_chave(caminho_chave="chave.key"):
    """
    Função para criar uma chave de criptografia.

    caminho_chave = recebe o caminho ou nome do arquivo.
    "chave.key" = nome padrão do arquivo.

    with = abre o arquivo e garante que seja fechado
    automaticamente.

    open = abre ou cria um arquivo.

    wb = abre o arquivo para escrita em formato binário.

    as f = associa o arquivo aberto à variável f.

    write() = escreve a chave dentro do arquivo.

    return = devolve a chave gerada.
    """

    chave = Fernet.generate_key()

    with open(caminho_chave, "wb") as f:
        f.write(chave)

    return chave


def carregar_chave(caminho_chave="chave.key"):
    """
    Função para carregar uma chave já existente.

    with = abre o arquivo e garante seu fechamento
    automático.

    open = abre o arquivo.

    rb = abre para leitura em formato binário.

    as f = associa o arquivo aberto à variável f.

    read() = lê todo o conteúdo do arquivo.

    return = devolve o conteúdo lido.
    """

    with open(caminho_chave, "rb") as f:
        return f.read()


# GERAR OU CARREGAR A CHAVE

try:
    chave = carregar_chave()

except FileNotFoundError:
    chave = cria_chave()


# CRIAR O OBJETO DE CRIPTOGRAFIA

fernet = Fernet(chave)


# ARQUIVOS QUE SERÃO CRIPTOGRAFADOS

arquivos = ["documentos", "senha.txt"]


# CRIPTOGRAFAR ARQUIVOS

for arquivo in arquivos:
    with open(arquivo, "rb") as f:
        dados = f.read()

    dados_criptografados = fernet.encrypt(dados)

    with open(arquivo + ".enc", "wb") as f:
        f.write(dados_criptografados)

    print(f"{arquivo} criptografado com sucesso!")
