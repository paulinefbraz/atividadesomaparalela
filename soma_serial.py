import time

def soma_serial(arquivo):
    inicio = time.time()
    soma = 0
    with open(arquivo, 'r') as f:
        for linha in f:
            soma += int(linha.strip())
    fim = time.time()
    return soma, fim - inicio

if __name__ == "__main__":
    resultado, tempo = soma_serial("numero1.txt")  

    print(f"Soma: {resultado}")
    print(f"Tempo (serial): {tempo:.4f} segundos")