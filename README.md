# TaskFlow DevOps

[![CI](https://github.com/AZNOM8687/TaskFlow-DevOps/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/AZNOM8687/TaskFlow-DevOps/actions/workflows/ci.yml)

API REST de tarefas em Python com FastAPI. Projeto da disciplina DevOps Tools do curso de Análise e Desenvolvimento de Sistemas da UNIPAR.

## Endpoints

| Método | Rota | Comportamento |
| --- | --- | --- |
| GET | `/tasks` | Lista todas as tarefas. |
| GET | `/tasks?done=true` | Filtra tarefas concluídas. Use `done=false` para listar as pendentes. |
| GET | `/tasks/{id}` | Busca a tarefa pelo ID. Retorna 404 se ela não existir. |
| POST | `/tasks` | Cria uma tarefa e retorna 201. |
| PUT | `/tasks/{id}` | Atualiza uma tarefa existente. |
| DELETE | `/tasks/{id}` | Exclui uma tarefa e retorna 204. |

Exemplo de corpo para POST ou PUT.

```json
{"title": "Estudar integração contínua", "done": false}
```

O título deve ter entre 1 e 120 caracteres. O campo `done` é opcional e assume `false`. Os dados ficam na memória de um único processo e são descartados quando a aplicação reinicia.

## Executar localmente

Requer Python 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

No Linux ou macOS, crie o ambiente com `python3.12 -m venv .venv` e use `.venv/bin/python` nos dois últimos comandos. Abra [a documentação interativa da API](http://127.0.0.1:8000/docs).

## Integração contínua

O workflow `CI` roda em pushes para a `main` e em PRs destinados a ela. O job `testes` instala as dependências, verifica o código com Ruff e executa os nove testes com cobertura mínima de 70% para `app`.

Com o ambiente virtual ativo, rode as verificações localmente.

```bash
python -m ruff check .
python -m pytest --cov=app --cov-report=term-missing --cov-fail-under=70
```

| Critério | GitHub Actions | Jenkins |
| --- | --- | --- |
| Configuração | Arquivos YAML em `.github/workflows` | Pipeline definido em um `Jenkinsfile` |
| Infraestrutura | Runners hospedados pelo GitHub ou próprios | Controlador e agentes administrados pela equipe |
| Revisão de PR | Checks integrados ao pull request | Integração com GitHub por plugin ou webhook |
| Uso no TaskFlow | Roda lint e testes no mesmo ambiente em cada PR | Poderia executar os mesmos comandos em um agente configurado com Python 3.12 |

## Atividades

- [Semana 1 — EntregaJá](docs/pbl-semana1.md)
- [Semana 2 — PagaFácil](docs/pbl-semana2.md)
- [Semana 3 — EduTech Saber](docs/pbl-semana3.md)

O histórico pode ser consultado com `git log --graph --oneline --all`.

## Integrantes

- [@AZNOM8687](https://github.com/AZNOM8687)
