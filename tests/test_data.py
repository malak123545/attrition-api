"""Consistency tests on the three raw HR extracts of project 4."""

from pathlib import Path

import pandas as pd
import pytest

RAW_DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
FILES = ["extrait_sirh.csv", "extrait_eval.csv", "extrait_sondage.csv"]


@pytest.fixture(scope="module")
def extracts():
    # Load the three CSV files once for the whole module, keyed by file name.
    return {name: pd.read_csv(RAW_DATA_DIR / name) for name in FILES}


@pytest.mark.parametrize("name", FILES)
def test_extract_file_exists(name):
    # Each raw extract must be versioned in data/raw/, otherwise the notebook cannot run.
    assert (RAW_DATA_DIR / name).is_file()


def test_extracts_have_the_same_number_of_rows(extracts):
    # One row per employee in each file: a different count means a file is truncated or duplicated.
    row_counts = {len(frame) for frame in extracts.values()}

    assert len(row_counts) == 1


def test_extracts_describe_the_same_employees(extracts):
    # The three files are joined on the employee id, so they must contain exactly the same ids.
    # The evaluation file stores the id as "E_<number>", which is converted back to an integer.
    sirh_ids = set(extracts["extrait_sirh.csv"]["id_employee"])
    evaluation_ids = set(extracts["extrait_eval.csv"]["eval_number"].str.replace("E_", "").astype(int))
    survey_ids = set(extracts["extrait_sondage.csv"]["code_sondage"])

    assert sirh_ids == evaluation_ids == survey_ids


def test_target_only_contains_yes_or_no(extracts):
    # The target column is later encoded as 1 ("Oui") or 0 ("Non"): any other value would be silently mislabelled.
    assert set(extracts["extrait_sondage.csv"]["a_quitte_l_entreprise"]) <= {"Oui", "Non"}
