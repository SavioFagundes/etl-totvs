"""Transformation logic for the ETL pipeline."""

from __future__ import annotations

import pandas as pd


def build_personalized_message(row: pd.Series) -> str:
    """Generate a friendly and personalized message for a user."""
    name = str(row["Nome"]).strip()
    account = str(row["Conta"]).strip()
    card = str(row["Cartao"]).strip()

    return (
        f"Olá {name}, sua conta {account} está ativa e seu cartão "
        f"{card} está disponível para uso."
    )


def transform_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Add the personalized message column to the dataframe."""
    transformed = dataframe.copy()
    transformed["Mensagem"] = transformed.apply(build_personalized_message, axis=1)
    return transformed
