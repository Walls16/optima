# Optima — Plataforma Profesional de Optimizacion de Portafolios

## Instalacion y Ejecucion

### 1. Descomprimir y entrar a la carpeta
```bash
unzip portfolio_platform.zip
cd portfolio_platform
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar la app (siempre desde dentro de esta carpeta)
```bash
streamlit run app.py
```

La app abrira automaticamente en `http://localhost:8501`

---

## Estructura del Proyecto

```
portfolio_platform/
├── app.py                     ← App principal Streamlit
├── requirements.txt
└── modules/
    ├── optimization.py        ← 19 estrategias de optimizacion
    ├── backtesting.py         ← Motor walk-forward con rebalanceo
    ├── stress_testing.py      ← Stress testing sobre crisis historicas
    ├── efficient_frontier.py  ← Frontera Markowitz + Monte Carlo
    ├── risk_metrics.py        ← Sharpe, Sortino, VaR, CVaR, Calmar...
    ├── data_loader.py         ← Yahoo Finance (precios + cotizaciones live)
    └── charts.py              ← Graficos Plotly (tema oscuro)
```

---

## Funcionalidades

### 21 Estrategias de Optimizacion
1.  Equal Weight (1/N)
2.  Maximo Sharpe Ratio
3.  Minima Varianza (GMV)
4.  Paridad de Riesgo (ERC)
5.  Inverso a Volatilidad
6.  Inverso a Varianza
7.  Maxima Diversificacion
8.  Minimo CVaR
9.  Maximo Sortino
10. Maximo Calmar
11. Hierarchical Risk Parity (HRP)
12. Maxima Decorrelacion
13. Minimo CDaR
14. Volatilidad Objetivo (10%)
15. Maximo Retorno
16. Minimo Skewness Negativo
17. Kelly Fraction
18. Black-Litterman (equilibrio de mercado)
19. Minima Kurtosis de Cola
20. Maximo Omega Ratio
21. Maxima Entropia

### Mejor Estrategia Segun tu Criterio
En la pestaña "Comparar Estrategias" se puede elegir el criterio de exito:
mayor Sharpe, mayor retorno, menor volatilidad, mayor Sortino, mayor Calmar,
menor drawdown o menor CVaR. La plataforma resalta automaticamente la
estrategia ganadora con un grafico de barras (Sharpe por estrategia con la
ganadora en dorado), una curva de retorno acumulado comparando ganadora vs
tu seleccion vs Equal Weight, y una tabla resumen de metricas clave.

### Backtesting Walk-Forward
- Rebalanceo mensual, trimestral o anual
- Ventana de lookback configurable (63-504 dias)
- Sin sesgo look-ahead
- Benchmark automatico (Equal Weight Buy & Hold)

### Stress Testing Historico
- Crisis Financiera 2008 (Lehman Brothers)
- COVID-19 (Feb-Abr 2020)
- Burbuja Dot-com (2000-2002)
- Subida de Tasas Fed 2022

### Frontera Eficiente
- Optimizacion analitica Markowitz (60 puntos)
- Simulacion Monte Carlo (3,000 portafolios)
- Marcadores de estrategias destacadas

### Datos en Tiempo Real
- Ticker bar con auto-refresh cada 60 segundos
- Compatible con: acciones, ETFs, bonos, commodities, cripto

### Visualizacion de Pesos
- Barras horizontales (mejor lectura de tickers largos)
- Barras verticales (comparacion rapida de magnitudes)
- Sin graficos de pastel — priorizando legibilidad sobre estetica

---

## Requisitos
- Python 3.10+
- streamlit >= 1.32
- yfinance >= 0.2.40
- numpy, pandas, scipy, plotly

---

> Solo con fines educativos. No constituye asesoramiento financiero.
