"""Data checks on the three splits: text length, PhoBERT token length, OOV, leakage.

Run: python -m src.data_checks
In : data/processed/train.csv, val.csv, test.csv; models/phobert_best (tokenizer), models/vncorenlp
Out: results/metrics/data_checks.json
     results/metrics/data_lengths.csv   (length of every review, for the histogram in the report)
Nothing is trained and no existing result is changed. The TF-IDF here only measures text
similarity between splits; it is not used by any model.
"""
import json
import os

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

from src.config import MODELS, PROCESSED, RESULTS

MAX_LEN = 128  # PhoBERT max_len in notebooks/02_phobert_colab.ipynb
NEAR_DUP = 0.9  # same threshold as src/clean_label.py
SPLITS = ("train", "val", "test")


def describe(n: pd.Series) -> dict:
    return {"median": float(n.median()), "mean": round(float(n.mean()), 2),
            "p95": float(n.quantile(0.95)), "max": int(n.max())}


def lengths(d: dict) -> dict:
    for v in d.values():
        v["words_raw"] = v["text"].str.split().str.len()
        v["tokens_clean"] = v["text_clean"].fillna("").str.split().str.len()
    return {k: {"n": len(v), "words_raw": describe(v["words_raw"]), "tokens_clean": describe(v["tokens_clean"])}
            for k, v in d.items()}


def phobert_tokens(d: dict) -> dict:
    """Same input as the notebook: text_seg re-segmented by RDRSegmenter, then the PhoBERT tokenizer."""
    import py_vncorenlp
    from transformers import AutoTokenizer

    cwd = os.getcwd()
    rdr = py_vncorenlp.VnCoreNLP(annotators=["wseg"], save_dir=str((MODELS / "vncorenlp").resolve()))
    os.chdir(cwd)  # VnCoreNLP changes the working directory
    tok = AutoTokenizer.from_pretrained(MODELS / "phobert_best")
    out = {}
    for k, v in d.items():
        raw = v["text_seg"].fillna("").str.replace("_", " ").str.strip()
        seg = [" ".join(rdr.word_segment(t)) if t else "" for t in raw]
        n = pd.Series([len(ids) for ids in tok(seg)["input_ids"]])
        v["tokens_phobert"] = n.to_numpy()
        out[k] = {**describe(n), "n_over_max_len": int((n > MAX_LEN).sum()),
                  "pct_over_max_len": round(float((n > MAX_LEN).mean()), 4)}
    return out


def oov(d: dict) -> dict:
    """Vocabulary = tokens of text_clean in train (what BoW / TF-IDF / Word2Vec can see)."""
    toks = {k: v["text_clean"].fillna("").str.split() for k, v in d.items()}
    vocab = set(toks["train"].explode().dropna())
    out = {"train_vocab": len(vocab)}
    for k in ("val", "test"):
        flat = toks[k].explode().dropna()
        types = set(flat)
        out[k] = {"pct_types_oov": round(len(types - vocab) / len(types), 4),
                  "pct_tokens_oov": round(float((~flat.isin(vocab)).mean()), 4),
                  "reviews_with_oov": int(toks[k].map(lambda t: any(w not in vocab for w in t)).sum()),
                  "reviews_all_oov": int(toks[k].map(lambda t: len(t) > 0 and all(w not in vocab for w in t)).sum())}
    return out


def leakage(d: dict) -> dict:
    vec = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b").fit(pd.concat(v["text"] for v in d.values()).str.lower())
    X = {k: vec.transform(v["text"].str.lower()) for k, v in d.items()}  # L2 rows -> dot = cosine
    out = {}
    for a, b in (("test", "train"), ("test", "val"), ("val", "train")):
        best = (X[a] @ X[b].T).max(axis=1).toarray().ravel()
        out[f"{a}_vs_{b}"] = {
            "same_review_id": len(set(d[a]["review_id"]) & set(d[b]["review_id"])),
            "same_text": len(set(d[a]["text"]) & set(d[b]["text"])),
            "same_text_clean": len(set(d[a]["text_clean"].dropna()) & set(d[b]["text_clean"].dropna())),
            "rows_with_same_text_clean": int(d[a]["text_clean"].isin(set(d[b]["text_clean"].dropna())).sum()),
            "rows_with_same_text_clean_median_tokens": float(
                d[a].loc[d[a]["text_clean"].isin(set(d[b]["text_clean"].dropna())), "text_clean"]
                .str.split().str.len().median()),
            f"near_dup_cos_gt_{NEAR_DUP}": int((best > NEAR_DUP).sum()),
            "max_cosine": round(float(best.max()), 3),
            "pct_reviews_with_shared_product": round(float(d[a]["product_id"].isin(d[b]["product_id"]).mean()), 4),
        }
    out["n_products"] = {k: int(v["product_id"].nunique()) for k, v in d.items()}
    return out


def main() -> None:
    d = {k: pd.read_csv(PROCESSED / f"{k}.csv") for k in SPLITS}
    out = {"lengths": lengths(d), "phobert_tokens": {"max_len": MAX_LEN, **phobert_tokens(d)},
           "oov": oov(d), "leakage": leakage(d),
           "note": "near-duplicate = TF-IDF cosine on lower-cased raw text, measured only"}
    cols = ["review_id", "words_raw", "tokens_clean", "tokens_phobert"]
    pd.concat([v[cols].assign(split=k) for k, v in d.items()]).to_csv(
        RESULTS / "metrics" / "data_lengths.csv", index=False, encoding="utf-8")
    (RESULTS / "metrics" / "data_checks.json").write_text(json.dumps(out, ensure_ascii=False, indent=2),
                                                         encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
