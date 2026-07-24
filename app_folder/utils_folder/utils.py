from time import sleep

def escrever(texto: str):
    for letra in texto:
        print(letra, end="", flush=True)
        sleep(0.05)
    print()
def carregando():
    for i in range(101):
        print(f"\rCarregando: {i}%", end="", flush=True)
        sleep(0.05)
    print(f"\rConcluído!")
    sleep(0.5)
