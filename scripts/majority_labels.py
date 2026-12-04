"""Üç etiketçili dayanıklılık kontrolü (makale hakem istekleri 3a ve 4).

Asıl sonuç iki bağımsız etiketçiden gelir (analyze_labels.py). Bu betik, kalibrasyon turundaki
geliştirici etiketlerini üçüncü etiketçi olarak ekler ve iki şeyi üretir:

    outputs/etiketler/cogunluk_<dil>.csv          üç kişiden en az ikisinin "evet" dediği maddeler "evet",
                                                  kalanlar "hayir" (analyze_labels.py --uzlasma ile okunur)
    outputs/insan_etiketi_uc_etiketci_<dil>.json  üç kişinin uyumu (Fleiss kappa), ikili uyumlar ve
                                                  yalnızca üçüncü etiketçinin "evet" dediği madde sayısı

Dosyalarda mesaj metni yoktur; yalnızca madde kimliği ve etiket.

Çalıştırma:
    python scripts/majority_labels.py --lang en \
        --files outputs/etiketler/etiketler_en-1.csv outputs/etiketler/etiketler_en-2.csv \
                outputs/etiketler/etiketler_en-kalibrasyon.csv
    python scripts/analyze_labels.py --lang en \
        --a outputs/etiketler/etiketler_en-1.csv --b outputs/etiketler/etiketler_en-2.csv \
        --uzlasma outputs/etiketler/cogunluk_en.csv --out outputs/insan_etiketi_en_cogunluk.json
"""

import argparse
import csv
import importlib.util
import json
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Kappa ve CSV okuma analyze_labels.py ile aynı olsun diye oradan alınır.
_spec = importlib.util.spec_from_file_location("analyze_labels", ROOT / "scripts" / "analyze_labels.py")
al = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(al)


def fleiss_kappa(rows):
    """Her madde için etiketçilerin etiket listesi verilir (hepsinde aynı sayıda etiketçi)."""
    if not rows:
        return None
    raters = len(rows[0])
    cats = sorted({c for row in rows for c in row})
    n_items = len(rows)
    agree = [(sum(row.count(c) ** 2 for c in cats) - raters) / (raters * (raters - 1)) for row in rows]
    p_bar = sum(agree) / n_items
    shares = [sum(row.count(c) for row in rows) / (n_items * raters) for c in cats]
    p_e = sum(s * s for s in shares)
    return None if p_e == 1 else round((p_bar - p_e) / (1 - p_e), 4)


def majority(labels, items, question):
    """Üç kişiden en az ikisi "evet" dediyse "evet", yoksa "hayir"."""
    out = {}
    for m in items:
        yes = sum(person[m] == al.YES for person in labels)
        out[m] = al.YES if yes * 2 > len(labels) else al.NO
    return out


def main():
    ap = argparse.ArgumentParser(description="Üç etiketçili çoğunluk oyu ve uyum")
    ap.add_argument("--lang", choices=["en", "tr"], required=True)
    ap.add_argument("--files", type=Path, nargs=3, required=True,
                    help="iki asıl etiketçinin ve kalibrasyon etiketçisinin CSV dosyaları, bu sırayla")
    args = ap.parse_args()

    questions = ["memnuniyetsiz"] + (["tekrar"] if args.lang == "tr" else [])
    rows = [al.read_csv(p) for p in args.files]
    names = ["etiketci_1", "etiketci_2", "kalibrasyon"]

    result = {"dil": args.lang, "etiketciler": names, "sorular": {}}
    votes = {}
    for q in questions:
        labels = [al.labels_by_item(r, q) for r in rows]
        items = sorted(set.intersection(*(set(lab) for lab in labels)))
        votes[q] = majority(labels, items, q)
        three = [[lab[m] for lab in labels] for m in items]
        binary = [[int(x == al.YES) for x in row] for row in three]
        pairs = {}
        for (i, a), (j, b) in combinations(enumerate(labels), 2):
            pairs[f"{names[i]}__{names[j]}"] = al.kappa([a[m] for m in items], [b[m] for m in items])
        main_yes = lambda m: labels[0][m] == al.YES or labels[1][m] == al.YES  # noqa: E731
        result["sorular"][q] = {
            "madde": len(items),
            "fleiss_kappa_uc_sinif": fleiss_kappa(three),
            "fleiss_kappa_evet_digeri": fleiss_kappa(binary),
            "ikili_cohen_kappa": pairs,
            "cogunluk_evet": sum(v == al.YES for v in votes[q].values()),
            # Kalibrasyon etiketçisinin "evet" dediği, iki asıl etiketçinin de "evet" demediği maddeler.
            "yalniz_kalibrasyon_evet": sum(labels[2][m] == al.YES and not main_yes(m) for m in items),
            "asillar_evet_kalibrasyon_degil": sum(labels[0][m] == al.YES and labels[1][m] == al.YES
                                                  and labels[2][m] != al.YES for m in items),
        }

    out_csv = ROOT / "outputs" / "etiketler" / f"cogunluk_{args.lang}.csv"
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["madde"] + questions)
        for m in sorted(votes[questions[0]]):
            w.writerow([m] + [votes[q].get(m, "") for q in questions])

    out_json = ROOT / "outputs" / f"insan_etiketi_uc_etiketci_{args.lang}.json"
    result["not"] = ("Çoğunluk: üç kişiden en az ikisi 'evet'. Fleiss kappa üç sınıfta 'emin değilim'i ayrı sınıf, "
                     "evet/diğeri sürümünde 'hayır' sayar. Asıl sonuç iki bağımsız etiketçiden gelir; bu dosya "
                     "dayanıklılık kontrolüdür.")
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"Yazıldı: {out_csv.relative_to(ROOT)} ve {out_json.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
