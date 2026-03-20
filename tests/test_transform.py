"""Tests for the transformation step."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.transform import build_personalized_message, transform_data


class TestTransform(unittest.TestCase):
    def test_build_personalized_message_returns_expected_text(self) -> None:
        row = pd.Series(
            {
                "Nome": "Savio",
                "Conta": "12345-6",
                "Cartao": "9999-8888-7777-6666",
            }
        )

        message = build_personalized_message(row)

        self.assertEqual(
            message,
            (
                "Olá Savio, sua conta 12345-6 está ativa e seu cartão "
                "9999-8888-7777-6666 está disponível para uso."
            ),
        )

    def test_transform_data_adds_message_column(self) -> None:
        dataframe = pd.DataFrame(
            [
                {
                    "Nome": "Maria",
                    "Conta": "98765-4",
                    "Cartao": "1111-2222-3333-4444",
                }
            ]
        )

        transformed = transform_data(dataframe)

        self.assertIn("Mensagem", transformed.columns)
        self.assertEqual(len(transformed), 1)
        self.assertTrue(transformed.loc[0, "Mensagem"].startswith("Olá Maria"))

    def test_transform_data_keeps_original_columns(self) -> None:
        dataframe = pd.DataFrame(
            [
                {
                    "Nome": "Joao",
                    "Conta": "45678-9",
                    "Cartao": "5555-6666-7777-8888",
                }
            ]
        )

        transformed = transform_data(dataframe)

        self.assertEqual(transformed.loc[0, "Nome"], "Joao")
        self.assertEqual(transformed.loc[0, "Conta"], "45678-9")
        self.assertEqual(transformed.loc[0, "Cartao"], "5555-6666-7777-8888")


if __name__ == "__main__":
    unittest.main()
