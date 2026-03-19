## Análise dos Resultados

Para os arquivos com 1 milhão e 10 milhões de números, observamos:

- A versão paralela com threads apresentou desempenho inferior ou similar à versão serial.
- O speedup ficou menor que 1 na maioria dos casos, indicando que o paralelismo não trouxe ganho.
- O GIL (Global Interpreter Lock) do Python impede execução real de threads em tarefas CPU-bound.
- O overhead de criação e gerenciamento das threads impactou o tempo total.
- A eficiência diminui conforme aumenta o número de threads, mostrando baixa escalabilidade.

Conclusão: para problemas CPU-bound em Python, o uso de `multiprocessing` é mais indicado do que threads.
