"""Tests for data module."""

import pandas as pd

from ai_project.data import preprocess


def test_preprocess_remains_dataframe() -> None:
    df = pd.DataFrame({"text": ["hello"], "label": [1]})
    result = preprocess(df)
    assert isinstance(result, pd.DataFrame)
