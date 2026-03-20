"""Main entry point for the ETL pipeline."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from extract import extract_data
    from load import load_data
    from logger_config import configure_logging
    from transform import transform_data
    from validate import validate_dataframe
else:
    from .extract import extract_data
    from .load import load_data
    from .logger_config import configure_logging
    from .transform import transform_data
    from .validate import validate_dataframe


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser for the ETL pipeline."""
    project_root = Path(__file__).resolve().parents[1]

    parser = argparse.ArgumentParser(
        description="Executa um pipeline ETL local com leitura, transformação e gravação em CSV."
    )
    parser.add_argument(
        "--input",
        default=str(project_root / "data" / "input.csv"),
        help="Caminho do arquivo CSV de entrada.",
    )
    parser.add_argument(
        "--output",
        default=str(project_root / "data" / "output.csv"),
        help="Caminho do arquivo CSV de saída.",
    )
    return parser


def run_pipeline(input_path: str, output_path: str) -> None:
    """Orchestrate the full ETL pipeline."""
    logger = logging.getLogger(__name__)
    logger.info("Pipeline ETL iniciado")

    dataframe = extract_data(input_path)
    validate_dataframe(dataframe)

    logger.info("Iniciando transformação dos dados")
    transformed_dataframe = transform_data(dataframe)

    load_data(transformed_dataframe, output_path)
    logger.info("Pipeline ETL finalizado com sucesso")


def main() -> int:
    """Program entry point."""
    configure_logging()
    parser = build_argument_parser()
    args = parser.parse_args()

    try:
        run_pipeline(args.input, args.output)
    except Exception as exc:  # pragma: no cover
        logging.getLogger(__name__).exception("Falha na execução do pipeline: %s", exc)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
