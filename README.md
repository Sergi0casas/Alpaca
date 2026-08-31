# SPY Spread Sentinel

Agente autónomo de **paper trading** para el hackatón Alpaca AI Trading Agents. El agente analizará SPY, propondrá spreads verticales de opciones y solo ejecutará órdenes que pasen controles deterministas de riesgo.

> Este proyecto es exclusivamente para el entorno Paper Trading y no constituye asesoramiento financiero.

## Objetivo del MVP

1. Leer datos de mercado y la cadena de opciones de SPY.
2. Generar una propuesta de spread de riesgo definido o `NO_TRADE`.
3. Validar tamaño, pérdida máxima, liquidez y límites diarios.
4. Ejecutar en Alpaca Paper Trading y registrar cada decisión.
5. Mostrar estado, posiciones y P&L en un dashboard sencillo.

## Requisitos del hackatón cubiertos

- Agente autónomo: lógica de señal, riesgo, ejecución y monitoreo.
- Opciones: spreads verticales con pérdida máxima definida.
- Alpaca: Trading API y, posteriormente, CLI o MCP.
- Paper Trading: sin capital real.

## Inicio rápido

1. Crea una cuenta **Alpaca Paper Trading** y genera sus claves de Trading API.
2. Copia `.env.example` como `.env` y completa las dos claves.
3. Crea y activa un entorno virtual:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -e ".[dev]"
   ```

4. Comprueba que la configuración se lee correctamente:

   ```powershell
   python -m src.main check-config
   ```

## Estructura

```text
src/
  config.py       # Variables de entorno y límites operativos
  market_data.py  # Datos, cotizaciones y cadena de opciones
  strategy.py     # Señal y propuesta de spread / NO_TRADE
  risk.py         # Reglas deterministas que autorizan o bloquean
  execution.py    # Órdenes hacia Alpaca Paper Trading
  monitor.py      # Seguimiento de posiciones y salidas
  main.py         # Punto de entrada
tests/            # Pruebas de estrategia y riesgo
data/             # Datos locales no versionados
logs/             # Auditoría local no versionada
```

## Siguientes pasos

1. Instalar `alpaca-py` y comprobar la cuenta paper desde `market_data.py`.
2. Implementar la búsqueda de contratos líquidos de SPY.
3. Programar primero las reglas de `risk.py`; la IA nunca puede saltárselas.
4. Añadir una orden de prueba y logging estructurado.
5. Integrar Alpaca CLI o MCP y documentarlo en este README.

## Reglas iniciales de riesgo

- Un solo subyacente: SPY.
- Una posición abierta como máximo.
- Riesgo máximo por operación: 0.5% del equity.
- Pérdida diaria máxima: 2% del equity.
- Sin datos suficientes, mala liquidez o cualquier error: `NO_TRADE`.

## Antes de entregar

La cuenta utilizada para la entrega debe ser una cuenta paper **nueva**, con saldo inicial de **$100,000**. Incluye en la entrega el ID de esa cuenta, el repositorio público, URL de demo, vídeo, presentación y la explicación de una página sobre IA, riesgo e integración Alpaca.
