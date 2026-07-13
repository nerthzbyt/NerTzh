# Ejemplos de Uso: Qwen en el Proyecto

## 1. Análisis de Métricas

```python
from qwen_integration import analyze_market_metrics

metrics = {
    "combined": 7.28,
    "pio": 0.97,
    "ild": 0.64,
    "volatility": 0.0007
}

análisis = analyze_market_metrics(metrics)
print(análisis)
```

## 2. Decisión de Trade con Razonamiento

```python
from qwen_integration import reasoning_trade_decision

análisis = {
    "símbolo": "BTCUSDT",
    "precio": 62775,
    "señal": "compra",
    "riesgo": 0.01,
    "tp": 1.5,
    "sl": 0.5
}

decisión = reasoning_trade_decision(análisis)
print(decisión)
```

## 3. Usar diferentes modelos

```python
from qwen_integration import QwenClient

# Análisis rápido
client_rápido = QwenClient("qwen3.5-plus-2026-02-15")
resultado = client_rápido.chat("¿Es buen momento para BTC?")

# Análisis profundo
client_profundo = QwenClient("qwen3-max")
resultado = client_profundo.chat("Análisis técnico de BTCUSDT")

# Razonamiento avanzado
client_reasoning = QwenClient("qwen3-235b-a22b-thinking-2507")
resultado = client_reasoning.chat("¿Debo abrir posición?")
```

## 4. Desde línea de comandos

```bash
# Chat rápido
qwen-chat "Analiza el mercado"

# Usar modelo específico
qwen_use qwen3-235b-a22b-thinking-2507

# Ver modelos
qwen_list_models

# Ver quota
qwen_quota
```

## Modelos Disponibles

| Modelo | Caso de Uso | Velocidad |
|--------|----------|-----------|
| qwen3.6-plus | Chat general, rápido | ⚡⚡⚡ |
| qwen3.7-max | Máxima calidad | ⚡⚡ |
| qwen3-max | Código y análisis | ⚡⚡ |
| qwen3-235b-a22b-thinking | Razonamiento avanzado | ⚡ |
| qwen-vl | Análisis de imágenes | ⚡⚡ |
| qwen3-omni-flash | Voz y texto | ⚡⚡⚡ |
