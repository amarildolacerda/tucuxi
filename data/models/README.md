# Modelo de detecção

`detector.onnx` é o modelo de detecção de objetos usado pelo Tucuxi Monitor
(formato ONNX, inferência local). As classes detectadas são as 80 do COCO,
listadas em `DETECTOR_CLASSES` em `src/config.py` — a ordem da lista deve
corresponder à saída do modelo.

## Integridade

| Arquivo | Tamanho (bytes) | SHA-256 |
| --- | ---: | --- |
| `detector.onnx` | 12851049 | `b2bc52f40e8e1c532427d5bde3575a5d5b571b739fab2c6df443733ed1589cbd` |

Conferência manual:

```bash
sha256sum data/models/detector.onnx
```

Se o hash não bater com o registrado acima, o arquivo foi alterado ou
corrompido — não use em produção até confirmar a origem.

## Origem

- Registrado em 2027-01-01 a partir do arquivo já versionado no repositório.
- Origem/treinamento e versão do modelo: **a confirmar pelo mantenedor**
  (framework de origem, pesos base e data de exportação para ONNX).

Ao substituir o modelo, atualize tamanho, SHA-256 e origem neste arquivo
no mesmo commit.
