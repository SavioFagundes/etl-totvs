"""Extraction step of the ETL pipeline."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def extract_data(input_path: str | Path) -> pd.DataFrame:
    """Read input data from a CSV file and return it as a dataframe."""
    source = Path(input_path)
    logger.info("Iniciando extração dos dados de %s", source)

    if not source.exists():
        raise FileNotFoundError(f"Arquivo de entrada não encontrado: {source}")

    try:
        dataframe = pd.read_csv(source, dtype=str, encoding="utf-8-sig")
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"O arquivo de entrada está vazio: {source}") from exc
    except pd.errors.ParserError as exc:
        raise ValueError(f"Falha ao interpretar o CSV de entrada: {source}") from exc
    except OSError as exc:
        raise OSError(f"Erro ao acessar o arquivo de entrada: {source}") from exc

    dataframe.columns = dataframe.columns.str.strip()
    object_columns = dataframe.select_dtypes(include="object").columns
    dataframe[object_columns] = dataframe[object_columns].apply(lambda column: column.str.strip())

    logger.info("Extração concluída com %s registro(s)", len(dataframe))
    return dataframe
