import random

def gerar_arquivo(nome, quantidade):
    with open(nome, "w") as f:
        for _ in range(quantidade):
            num = random.randint(-10, 10)
            f.write(f"{num}\n")


gerar_arquivo("numero1.txt", 1_000_000)


gerar_arquivo("numero2.txt", 10_000_000)

print("Arquivos gerados com sucesso!")