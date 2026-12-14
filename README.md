# Agendamento de salas com árvore AVL

**C++17 · Estrutura de Dados II · DSM · Fatec Porto Ferreira**

Programa de terminal para organizar a agenda diária de uma sala. As reservas ficam em memória e a agenda volta ao estado inicial quando o programa é reaberto.

## Decisão de conflito

```mermaid
flowchart TD
 A{Existe reserva no nó?} -->|Não| B[Horário livre]
 A -->|Sim| C{Há sobreposição?}
 C -->|Sim| D[Recusar]
 C -->|Não| E{Termina antes ou no início da reserva?}
 E -->|Sim| F[Buscar à esquerda]
 E -->|Não| G[Buscar à direita]
 F --> A
 G --> A
```

## Testes automatizados

Com Python 3 e g++ disponíveis, execute `python -m unittest -v test_agenda` na raiz. Os [testes](test_agenda.py) compilam o programa em pasta temporária e verificam sobreposições, horários inválidos, reservas consecutivas e a ordem da listagem.

[Ver execuções no GitHub Actions](https://github.com/WallaceLeaal/agendamento-salas-avl/actions/workflows/verificar.yml)

## Quando duas reservas entram em conflito?

A reserva das 10h às 11h ocupa a sala até o início das 11h. Por isso, uma reunião às 11h pode entrar na agenda. Uma às 10h30 precisa ser recusada.

O [código em C++](agendamento_avl.cpp) ordena as reservas pelo início. Como elas nunca se sobrepõem, a busca pode descartar uma subárvore a cada comparação. A AVL mantém a busca e a inserção em **O(log n)**. O percurso em ordem lista as **n** reservas em **O(n)**.

## Compilar e executar

Com Git e g++ instalados, execute no PowerShell.

```powershell
git clone https://github.com/WallaceLeaal/agendamento-salas-avl.git
cd agendamento-salas-avl
g++ -std=c++17 -Wall -Wextra -o agendamento_avl agendamento_avl.cpp
.\agendamento_avl.exe
```

No Linux e macOS, use `./agendamento_avl` na última linha.

## Reproduzir os cenários

Escolha **2** para conferir as reservas iniciais, Daily Standup (10h–11h) e Planejamento Trimestral (15h–17h). Use **1** para cada tentativa abaixo.

| Nome | Início | Fim | Resultado esperado |
| --- | --- | --- | --- |
| Revisão | 10:30 | 11:30 | Conflito com a Daily Standup |
| Demonstração | 11:00 | 12:00 | Reserva aceita |
| Oficina | 14:00 | 14:00 | Horário inválido |

Use **2** para conferir a ordem cronológica e **3** para sair.

## Material da atividade

O prompt de apoio e a análise crítica são identificados como `01_prompt_utilizado.txt` e `04_analise_critica.txt`.
