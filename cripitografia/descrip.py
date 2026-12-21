
from cryptography.fernet import Fernet

# DESCRIPTOGRAFAR ARQUIVOS
def descriptografar(fernet, arquivos):
    """
    fernet = recebe o objeto responsável pela criptografia
    e descriptografia.

    arquivos = recebe a lista de arquivos que serão recuperados.

    for arquivo in arquivos = cria um laço de repetição
    que percorre a lista, pegando um arquivo por vez.

    arquivo = recebe o nome de cada arquivo da lista.

    with = abre o arquivo e garante seu fechamento automático.

    open = abre um arquivo.

    + = concatena (junta) dois textos.

    .enc = extensão utilizada para identificar o arquivo
    criptografado.

    rb = abre o arquivo para leitura em formato binário.

    as f = associa o arquivo aberto à variável f.

    f.read() = lê todo o conteúdo do arquivo.

    fernet.decrypt() = método que descriptografa os dados
    utilizando a chave.

    wb = abre o arquivo para escrita em formato binário.

    f.write() = grava os dados no arquivo.
    """

    for arquivo in arquivos:
        with open(arquivo + ".enc", "rb") as f:
            dados = f.read()

        dados_originais = fernet.decrypt(dados)

        with open(arquivo, "wb") as f:
            f.write(dados_originais)

        print(f"{arquivo} descriptografado!")
