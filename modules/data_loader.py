"""
data_loader.py
================
Módulo encargado de obtener datos de mercado desde Yahoo Finance
(precios históricos para optimización/backtesting y precios "en vivo"
para la barra de tickers).

Funciona con cualquier activo soportado por Yahoo Finance: acciones,
ETFs, bonos, commodities (futuros) y criptomonedas (ej. BTC-USD).
"""

from __future__ import annotations

import datetime as dt
from typing import Iterable

import numpy as np
import pandas as pd
import streamlit as st
import yfinance as yf


# ---------------------------------------------------------------------------
# Descarga de precios históricos
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False, ttl=60 * 60)
def download_prices(
    tickers: tuple[str, ...],
    start: str | dt.date,
    end: str | dt.date,
) -> pd.DataFrame:
    """Descarga precios de cierre ajustados para una lista de tickers.

    Parameters
    ----------
    tickers: tupla de strings con los símbolos (ej. ("AAPL", "MSFT", "BTC-USD"))
    start, end: rango de fechas

    Returns
    -------
    DataFrame con columnas = tickers, índice = fechas, valores = precio
    de cierre ajustado. Las filas con NaN para TODOS los tickers se eliminan.
    """
    tickers = tuple(t.strip().upper() for t in tickers if t.strip())
    if not tickers:
        return pd.DataFrame()

    raw = yf.download(
        list(tickers),
        start=start,
        end=end,
        auto_adjust=True,
        progress=False,
        group_by="ticker",
        threads=True,
    )

    if raw.empty:
        return pd.DataFrame()

    # yfinance devuelve estructuras distintas según el número de tickers
    if isinstance(raw.columns, pd.MultiIndex):
        closes = {}
        for t in tickers:
            try:
                closes[t] = raw[t]["Close"]
            except (KeyError, TypeError):
                continue
        prices = pd.DataFrame(closes)
    else:
        # un solo ticker -> columnas simples (Open, High, Low, Close, ...)
        col = "Close" if "Close" in raw.columns else raw.columns[0]
        prices = raw[[col]].copy()
        prices.columns = tickers

    prices = prices.dropna(how="all")
    prices = prices.sort_index()
    return prices


def get_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Convierte precios en retornos simples diarios, eliminando NaNs."""
    if prices.empty:
        return prices
    returns = prices.pct_change().dropna(how="all")
    return returns.dropna()


# ---------------------------------------------------------------------------
# Precios "en vivo" para la barra de tickers
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False, ttl=30)
def get_live_quotes(tickers: tuple[str, ...]) -> pd.DataFrame:
    """Obtiene el último precio y variación diaria para cada ticker.

    Se usa para la barra de cotizaciones en tiempo real (refrescada cada
    30 segundos vía cache TTL + streamlit-autorefresh).
    """
    tickers = tuple(t.strip().upper() for t in tickers if t.strip())
    if not tickers:
        return pd.DataFrame()

    rows = []
    # Descarga 5 días de histórico intradía/diario para calcular variación
    data = yf.download(
        list(tickers),
        period="5d",
        interval="1d",
        auto_adjust=True,
        progress=False,
        group_by="ticker",
        threads=True,
    )

    for t in tickers:
        try:
            if isinstance(data.columns, pd.MultiIndex):
                series = data[t]["Close"].dropna()
            else:
                series = data["Close"].dropna()

            if len(series) >= 2:
                last_price = float(series.iloc[-1])
                prev_price = float(series.iloc[-2])
            elif len(series) == 1:
                last_price = float(series.iloc[-1])
                prev_price = last_price
            else:
                continue

            change = last_price - prev_price
            pct_change = (change / prev_price) * 100 if prev_price != 0 else 0.0

            rows.append(
                {
                    "Ticker": t,
                    "Precio": last_price,
                    "Cambio": change,
                    "Cambio %": pct_change,
                }
            )
        except Exception:
            continue

    return pd.DataFrame(rows)


def validate_tickers(tickers: Iterable[str]) -> list[str]:
    """Limpia y normaliza una lista de tickers ingresados por el usuario."""
    cleaned = []
    for t in tickers:
        t = t.strip().upper()
        if t and t not in cleaned:
            cleaned.append(t)
    return cleaned
