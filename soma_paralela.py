import time
from concurrent.futures import ThreadPoolExecutor

def soma_parcial(linhas):
    return sum(int(l.strip()) for l in linhas)

def soma_paralela(arquivo, num_threads):
    inicio = time.time()

    with open(arquivo, 'r') as f:
        linhas = f.readlines()

    tamanho = len(linhas) // num_threads
    partes = []

    for i in range(num_threads):
        inicio_idx = i * tamanho
        fim_idx = len(linhas) if i == num_threads - 1 else (i + 1) * tamanho
        partes.append(linhas[inicio_idx:fim_idx])

    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        resultados = list(executor.map(soma_parcial, partes))

    soma_total = sum(resultados)
    fim = time.time()

    return soma_total, fim - inicio

if __name__ == "__main__":
    arquivo = "numero1.txt"  

    for t in [2, 4, 8, 12]:
        resultado, tempo = soma_paralela(arquivo, t)
        print(f"Threads: {t} | Soma: {resultado} | Tempo: {tempo:.4f} segundos")