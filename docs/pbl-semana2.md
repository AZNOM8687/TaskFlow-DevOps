# PagaFácil

## Correção de emergência

Parta da referência da versão que está rodando em produção. Se a correção já estiver isolada em um commit, aplique só esse commit à branch de hotfix.

```bash
git fetch origin --tags
git switch -c hotfix/login TAG_EM_PRODUCAO
git cherry-pick SHA_DA_CORRECAO
git push -u origin hotfix/login
```

Valide o login com revisão e testes de regressão no hotfix. Depois da aprovação, publique essa revisão pelo fluxo emergencial e confirme o resultado em produção. Abra um PR para incorporar a correção também à `main` e à `develop`, evitando que uma release futura reintroduza o problema.

## Diagnóstico

| Problema | Consequência |
| --- | --- |
| Branches de 2 a 4 semanas | Aumentam a distância entre versões e dificultam a integração. |
| Releases mensais em lotes grandes | Atrasam correções pequenas e tornam mais difícil localizar regressões. |
| Uma semana de testes manuais no fim | Adia o feedback e torna a validação menos repetível. |

## Estratégia

Adotaria GitHub Flow com branches curtas saindo da `main`. Cada PR teria escopo pequeno, revisão e CI obrigatória. A equipe poderia publicar uma correção assim que ela passasse pelas verificações, com uma versão identificável para rollback.

## Transição

Automatize primeiro os testes de login e dos fluxos críticos. Proteja a `main`, torne a CI obrigatória e valide o procedimento de publicação e rollback em homologação antes de aumentar a frequência de deploy.
