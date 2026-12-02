# EntregaJá

## Diagnóstico

| Problema | Relação com DevOps |
| --- | --- |
| Arquivos ZIP circulam por e-mail e pendrive, causando sobrescritas | Cultura (CALMS). Um repositório compartilhado dá à equipe uma fonte comum. |
| A cópia manual por FTP depende de uma pessoa | Automação (CALMS). Uma entrega repetível reduz trabalho manual e erros de cópia. |
| A equipe desconhece a versão ativa e demora a recuperar uma funcionalidade | Segundo Caminho. Registrar a versão implantada e validar a entrega encurta o retorno sobre falhas. |

## Fluxo mínimo

1. Cada integrante clona o repositório compartilhado e atualiza a `main`.
2. Cria uma branch a partir da `main` e implementa uma mudança pequena.
3. Testa, registra a mudança em commits e envia a branch ao GitHub.
4. Abre um pull request para revisão e resolve conflitos antes do merge.
5. Após o merge, identifica a revisão aprovada com uma tag.
6. Publica a revisão identificada, registra a versão ativa e testa frete e cupons.

## Recuperação

Localize o commit da Carla com `git log --oneline -- caminho/da/tela`. Crie uma branch de recuperação a partir da `main`. Se a sobrescrita ocorreu em um commit isolado, use `git revert`. Se o commit também contém a correção de frete, use `git restore --source SHA_DA_CARLA -- caminho/da/tela` e preserve os ajustes do Bruno. Valide as duas funcionalidades antes de abrir o PR.

## Risco restante

O FTP ainda pode deixar uma publicação parcial. Um pipeline de deploy com artefato versionado, verificação pós-deploy e rollback reduz esse risco.
