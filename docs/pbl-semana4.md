# ShopRápido

## Diagnóstico

| Ambiente | Estratégia de deploy |
| --- | --- |
| Biblioteca em versão diferente no servidor e no ambiente de desenvolvimento | O servidor é atualizado com a aplicação parada. |
| Dependências e código são atualizados diretamente no servidor | A restauração depende de reinstalação manual e levou duas horas no cenário. |

## Estratégia

Usaria blue-green para o período da Black Friday. O ambiente blue continua servindo os clientes enquanto a versão green recebe testes de carrinho e checkout. A troca de tráfego exige dois ambientes durante a janela da publicação. Se a nova revisão tiver um defeito que escapou dos testes, os usuários encaminhados para green poderão ser afetados até a reversão.

## Rollback

Mantenha blue implantado, saudável e com capacidade para receber o tráfego. Defina o rollback como a troca do destino no balanceador, seguida de uma verificação do checkout. Para atingir a meta de um minuto, ensaie o procedimento e meça o tempo da troca antes da campanha. Alterações de banco precisam ser compatíveis com ambas as versões.

## Simulação

Execute o procedimento de rollout no README com um cluster de laboratório. Registre a saída de `kubectl get pods` após o deploy e a recuperação após `kubectl rollout undo`.
