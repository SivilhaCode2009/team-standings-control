# Campeonato de Times de Futebol

 
Programa em Python que cadastra times de futebol, registra os pontos das últimas 5 partidas e mostra os destaques da classificação final.
 
> Projeto desenvolvido no 2º bimestre do Curso Técnico em Informática, na disciplina de POOI no 2º ano do ensino médio dos colégios UNIVAP.
 
## Tecnologias
 
- Python 3
 
## Funcionalidades
 
- Cadastra quantos times o usuário quiser
- Valida o nome do time (apenas letras e espaços)
- Aceita somente 0 (derrota), 1 (empate) ou 3 (vitória) em cada partida
- Mostra a estrutura completa de dados
- Mostra as vitórias e o aproveitamento de cada time
- Mostra o campeão, o vice, o time com mais vitórias e o time com menos pontos
 
O aproveitamento é calculado por `total de pontos / 15 × 100`. Em caso de empate, fica na frente o time cadastrado primeiro.
 
## Estrutura de dados
 
Uma lista de dicionários, um por time, com os pontos das partidas em uma tupla:
 
```python
times = [
    {
        "nome": "Leões FC",
        "pontos_partidas": (3, 1, 3, 0, 3),
        "total": 10,
        "vitorias": 3
    }
]
```
 
## Como executar
 
```bash
python projeto.py
```
 
## Conceitos aplicados
 
Listas, tuplas, dicionários, laços `while` e `for`, condicionais `if`/`elif`, validação de entradas e f-strings. Conforme as regras do projeto, não usa funções nem `try`/`except`.




# Football Team Championship
 
Python program that registers football teams, records the points from their last 5 matches and shows the final standings highlights.
 
> Project developed in the 2nd two-month term of the IT Technical Course, for the POOI subject, in the 2nd year of high school at the UNIVAP schools.
 
## Technologies
 
- Python 3
 
## Features
 
- Registers as many teams as the user wants
- Validates team names (letters and spaces only)
- Accepts only 0 (loss), 1 (draw) or 3 (win) for each match
- Shows the complete data structure
- Shows each team’s wins and performance percentage
- Shows the champion, runner-up, team with most wins and team with fewest points
 
Performance is calculated as `total points / 15 × 100`. In case of a tie, the team registered first comes ahead. The program’s messages are in Portuguese.
 
## Data structure
 
A list of dictionaries, one per team, with the match points stored in a tuple:
 
```python
times = [
    {
        "nome": "Leões FC",
        "pontos_partidas": (3, 1, 3, 0, 3),
        "total": 10,
        "vitorias": 3
    }
]
```
 
## How to run
 
```bash
python projeto.py
```
 
## Concepts applied
 
Lists, tuples, dictionaries, `while` and `for` loops, `if`/`elif` conditionals, input validation and f-strings. As required by the assignment, it uses no functions or `try`/`except`.
 