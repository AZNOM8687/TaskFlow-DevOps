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

O workflow `CI` roda em pushes para a `main` e em PRs destinados a ela. O job `testes` instala as dependências, verifica o código com Ruff e executa os testes com cobertura mínima de 70% para `app`.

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

## Etapas da entrega

| Etapa | Arquivos e validação |
| --- | --- |
| 1. Versionamento | Histórico de commits, `.gitignore` e atividade EntregaJá. |
| 2. Colaboração | Template de PR, busca por ID, filtro por status e atividade PagaFácil. |
| 3. Integração contínua | Workflow `ci.yml`, Ruff, testes e atividade EduTech Saber. |
| 4. Containers e deploy | Dockerfile multi-stage, workflow `cd.yml`, manifestos em `k8s/` e [atividade ShopRápido](docs/pbl-semana4.md). |
| 5. Infraestrutura como código | Configuração Terraform em `terraform/`, reutilizando os manifestos do Kubernetes. |
| 6. Monitoramento | Verificação de saúde, métricas HTTP e alertas do Prometheus. |

## Como rodar com Docker

```bash
docker compose up --build -d
docker compose ps
```

| Serviço | Endereço |
| --- | --- |
| Swagger | [localhost:8000/docs](http://localhost:8000/docs) |
| Saúde da API | [localhost:8000/healthz](http://localhost:8000/healthz) |
| Métricas | [localhost:8000/metrics](http://localhost:8000/metrics) |
| Prometheus | [localhost:9090](http://localhost:9090) |

Use `docker compose down` para parar o ambiente. O volume do Prometheus mantém suas séries entre execuções.

## Publicar imagem no GHCR

Após revisão, merge e CI verde, publique uma tag para iniciar o workflow de CD. Exemplo para a versão final.

```bash
git switch main
git pull --ff-only
git tag -a v0.6 -m "TaskFlow v0.6"
git push origin v0.6
```

Confirme a execução de **CD** em **Actions**. No repositório original, a imagem será `ghcr.io/aznom8687/taskflow-devops:v0.6`. Deixe o pacote público para o laboratório fazer pull sem credenciais. Em outro repositório, ajuste a imagem em `k8s/deployment.yaml` ou informe `image` ao Terraform.

## Kubernetes

Em um cluster de laboratório, após publicar a imagem.

```bash
kubectl apply -f k8s/
kubectl rollout status deployment/taskflow --timeout=120s
kubectl get pods -l app=taskflow
kubectl port-forward service/taskflow 8000:8000
```

Abra o Swagger em [localhost:8000/docs](http://localhost:8000/docs). Os três Pods demonstram o rollout. Como as tarefas ficam em memória, cada réplica tem seus próprios dados. Para testar o fluxo de tarefas com armazenamento coerente durante a sessão, use o Compose ou reduza o Deployment a uma réplica com `kubectl scale deployment/taskflow --replicas=1`.

Para demonstrar um rollback no cluster de laboratório, pare o port-forward e execute o bloco abaixo. O primeiro comando usa uma tag propositalmente ausente.

```bash
kubectl set image deployment/taskflow api=ghcr.io/aznom8687/taskflow-devops:tag-inexistente
kubectl rollout status deployment/taskflow --timeout=60s
kubectl get pods -l app=taskflow
kubectl rollout undo deployment/taskflow
kubectl rollout status deployment/taskflow --timeout=120s
```

O primeiro `rollout status` deve atingir o timeout. Capture os Pods após o deploy e após a recuperação para a entrega da atividade.

## Infraestrutura como código

Use o Terraform como forma de gerenciar o Deployment e o Service a partir de um cluster existente. Para testar em um cluster que já recebeu o deploy manual, use outro contexto de laboratório ou remova os recursos do deploy manual antes de aplicar pelo Terraform.

```bash
kubectl config get-contexts -o name
terraform -chdir=terraform init
terraform -chdir=terraform validate
terraform -chdir=terraform plan -var="kube_context=CONTEXTO_DO_LAB" -out=taskflow.tfplan
terraform -chdir=terraform apply taskflow.tfplan
```

Substitua `CONTEXTO_DO_LAB` pelo contexto correto. Se necessário, configure `kubeconfig_path` e `image` com opções `-var`. O Terraform precisa acessar a API do cluster no planejamento. Use `kubectl rollout status deployment/taskflow` e `kubectl get service taskflow` para conferir o resultado.

## Monitoramento

Com o Compose em execução, acesse [Targets](http://localhost:9090/targets) e confirme que o job `taskflow` está **UP**. Faça algumas chamadas em `/tasks` pelo Swagger e aguarde a coleta, que ocorre a cada 15 segundos.

| Consulta PromQL | Resultado |
| --- | --- |
| `up{job="taskflow"}` | Disponibilidade da coleta. |
| `sum by (status) (rate(taskflow_http_requests_total[5m]))` | Requisições por segundo, por código HTTP. |
| `histogram_quantile(0.95, sum by (le) (rate(taskflow_http_request_duration_seconds_bucket[5m])))` | Latência do percentil 95 em segundos. |

Veja as regras em [Alerts](http://localhost:9090/alerts). Para testar a indisponibilidade, rode `docker compose stop taskflow`, aguarde pelo menos um minuto após a primeira coleta com falha e confira o alerta. Em seguida, recupere o serviço com `docker compose start taskflow`. Os alertas ficam visíveis no Prometheus.

## Evidências da entrega acadêmica

Complete no repositório os dados da dupla, as revisões reais de PR, a proteção de `main` exigindo o job `testes`, as tags dos checkpoints e as capturas do histórico, da CI e do Kubernetes. Registre o conflito do checkpoint 2 conforme a execução da atividade em dupla. A execução desses passos depende do repositório e do cluster usados na entrega.
