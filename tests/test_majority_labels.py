"""Üç etiketçili çoğunluk oyu ve Fleiss kappa (uydurma etiketlerle; veri gerekmez)."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("majority_labels", ROOT / "scripts" / "majority_labels.py")
ml = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ml)


def test_majority_needs_two_yes():
    a = {"m1": "evet", "m2": "evet", "m3": "emin_degilim"}
    b = {"m1": "evet", "m2": "hayir", "m3": "evet"}
    c = {"m1": "hayir", "m2": "hayir", "m3": "evet"}
    out = ml.majority([a, b, c], ["m1", "m2", "m3"], "memnuniyetsiz")
    assert out == {"m1": "evet", "m2": "hayir", "m3": "evet"}


def test_fleiss_perfect_and_chance():
    assert ml.fleiss_kappa([["evet"] * 3, ["hayir"] * 3]) == 1.0
    # Her maddede iki "evet" bir "hayır" ve tersi: uyum tesadüften kötü
    assert ml.fleiss_kappa([["evet", "evet", "hayir"], ["hayir", "hayir", "evet"]]) < 0
    assert ml.fleiss_kappa([]) is None
