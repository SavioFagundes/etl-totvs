"""Load step of the ETL pipeline."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def load_data(dataframe: pd.DataFrame, output_path: str | Path) -> None:
    """Persist transformed data into a CSV file."""
    target = Path(output_path)
    logger.info("Iniciando carregamento dos dados em %s", target)

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        dataframe.to_csv(target, index=False, encoding="utf-8-sig")
    except OSError as exc:
        raise OSError(f"Erro ao salvar o arquivo de saída: {target}") from exc

    logger.info("Carregamento concluído com sucesso")
