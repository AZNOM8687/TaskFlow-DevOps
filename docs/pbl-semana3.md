# EduTech Saber

## Diagnóstico

| Problema | Prática de CI |
| --- | --- |
| Build depende do notebook do líder técnico | Executar o build em um ambiente limpo, com versões de ferramentas declaradas. |
| Testes manuais variam a cada entrega | Automatizar os testes e verificar cada PR. |
| Integração e validação se concentram na sexta-feira | Integrar mudanças pequenas com verificações a cada push e pull request. |
| A revisão aprovou uma regressão com notas decimais | Adicionar teste de regressão para esse comportamento e exigir CI verde na branch principal. |

## Pipeline proposto

1. Baixar o código e instalar as dependências para reproduzir o ambiente.
2. Rodar lint para detectar problemas básicos rapidamente.
3. Rodar testes unitários, testes de integração e o limite mínimo de cobertura.
4. Gerar e guardar um artefato identificado pelo commit após as verificações.

## Teste de regressão

```python
import pytest


def nota_final(n1: float, n2: float) -> float:
    return (n1 + n2) / 2


def test_nota_final_com_decimal():
    assert nota_final(7.5, 8.0) == pytest.approx(7.75)
```

## Adoção

Comece pelo teste da nota decimal e pelos bugs recorrentes que chegam ao suporte. Rode a CI nos PRs desde o primeiro teste. Amplie a cobertura por funcionalidade enquanto o time continua entregando. Torne as verificações obrigatórias após estabilizar o pipeline.
