"""Validation utilities for ETL input data."""

from __future__ import annotations

from typing import Iterable

import pandas as pd

REQUIRED_COLUMNS = {"Nome", "Conta", "Cartao"}


def _missing_columns(columns: Iterable[str]) -> set[str]:
    return REQUIRED_COLUMNS.difference(set(columns))


def validate_dataframe(dataframe: pd.DataFrame) -> None:
    """Validate if the dataframe is ready for the ETL transformation step."""
    if dataframe is None:
        raise ValueError("O dataframe extraído é inválido.")

    if dataframe.empty:
        raise ValueError("O arquivo de entrada está vazio e não pode ser processado.")

    missing = _missing_columns(dataframe.columns)
    if missing:
        missing_columns = ", ".join(sorted(missing))
        raise ValueError(
            f"O arquivo de entrada não contém todas as colunas obrigatórias. "
            f"Colunas ausentes: {missing_columns}."
        )
