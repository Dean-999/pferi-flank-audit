#!/usr/bin/env python3
"""Verify the public PF-ERI v2 release without restricted source records."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any


EXPECTED_PRIMARY = {
    "p3_weighted_brier": 0.307245886211,
    "p5_weighted_brier": 0.509115667784,
    "p3_minus_p5": -0.201869781573,
}
EXPECTED_SENSITIVITIES = {
    "endpoint_harmonized": -0.198444192310,
    "endpoint_harmonized_raw_scale": -0.037223961673,
}
EXPECTED_JOINT_WEIGHTED_AUROC = 0.569151844631


def repository_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_json(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def calculate_weighted_brier(loss_path: Path) -> dict[str, float | int]:
    with loss_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError("anonymized loss table is empty")

    total_weight = 0.0
    total_p3_loss = 0.0
    total_p5_loss = 0.0
    for row in rows:
        inclusion_probability = float(row["first_order_inclusion_probability"])
        if not 0.0 < inclusion_probability <= 1.0:
            raise ValueError("invalid inclusion probability")
        weight = 1.0 / inclusion_probability
        total_weight += weight
        total_p3_loss += weight * float(row["p3_brier_loss"])
        total_p5_loss += weight * float(row["p5_brier_loss"])

    p3_weighted_brier = total_p3_loss / total_weight
    p5_weighted_brier = total_p5_loss / total_weight
    return {
        "record_count": len(rows),
        "p3_weighted_brier": p3_weighted_brier,
        "p5_weighted_brier": p5_weighted_brier,
        "p3_minus_p5": p3_weighted_brier - p5_weighted_brier,
    }


def _payload_files(root: Path) -> set[Path]:
    return {
        path.relative_to(root)
        for path in root.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and path.name != "CHECKSUMS.sha256"
        and "__pycache__" not in path.parts
    }


def _manifest_entries(checksum_path: Path) -> dict[Path, str]:
    entries: dict[Path, str] = {}
    for line in checksum_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, relative_name = line.split(maxsplit=1)
        relative_path = Path(relative_name.strip())
        if relative_path in entries:
            raise ValueError(f"duplicate checksum entry: {relative_path}")
        entries[relative_path] = digest
    return entries


def verify_checksums(root: Path) -> int:
    entries = _manifest_entries(root / "CHECKSUMS.sha256")
    payload_files = _payload_files(root)
    manifest_files = set(entries)
    missing = sorted(payload_files - manifest_files)
    unexpected = sorted(manifest_files - payload_files)
    if missing:
        raise ValueError(f"checksum manifest omits files: {', '.join(map(str, missing))}")
    if unexpected:
        raise ValueError(f"checksum manifest names missing files: {', '.join(map(str, unexpected))}")

    for relative_path, expected_digest in entries.items():
        actual_digest = hashlib.sha256((root / relative_path).read_bytes()).hexdigest()
        if actual_digest != expected_digest:
            raise ValueError(f"checksum mismatch: {relative_path}")
    return len(entries)


def _assert_close(observed: float, expected: float, label: str) -> None:
    if not math.isclose(observed, expected, rel_tol=0.0, abs_tol=5e-13):
        raise ValueError(f"frozen value mismatch for {label}: {observed:.12f} != {expected:.12f}")


def verify_release(root: Path) -> dict[str, Any]:
    primary = calculate_weighted_brier(root / "results/primary/anonymized_external_pair_losses.csv")
    if primary["record_count"] != 252:
        raise ValueError(f"unexpected anonymized loss record count: {primary['record_count']}")
    for name, expected in EXPECTED_PRIMARY.items():
        _assert_close(float(primary[name]), expected, name)

    sensitivity_summary = load_json(root / "results/sensitivities/frozen_sensitivity_summary.json")
    sensitivities = {
        name: float(sensitivity_summary["comparisons"][name]["p3_minus_p5"])
        for name in EXPECTED_SENSITIVITIES
    }
    for name, expected in EXPECTED_SENSITIVITIES.items():
        _assert_close(sensitivities[name], expected, name)

    retrieval_summary = load_json(
        root / "results/retrieval_information/all_889_retrieval_information_summary.json"
    )
    joint_weighted_auroc = float(
        retrieval_summary["apparent_discrimination_metrics"]["joint_mean_strength"]["weighted_auroc"]
    )
    _assert_close(joint_weighted_auroc, EXPECTED_JOINT_WEIGHTED_AUROC, "joint_weighted_auroc")

    return {
        "primary": primary,
        "sensitivities": sensitivities,
        "retrieval_information": {"joint_weighted_auroc": joint_weighted_auroc},
    }


def main() -> int:
    root = repository_root()
    try:
        checksum_count = verify_checksums(root)
        result = verify_release(root)
    except (OSError, ValueError, KeyError, csv.Error, json.JSONDecodeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1

    primary = result["primary"]
    print("PASS: public release verified")
    print(f"checksums: {checksum_count}")
    print(
        "primary weighted Brier: "
        f"P3={primary['p3_weighted_brier']:.12f}, "
        f"P5={primary['p5_weighted_brier']:.12f}, "
        f"P3-P5={primary['p3_minus_p5']:.12f}"
    )
    print(
        "sensitivities: "
        f"endpoint_harmonized={result['sensitivities']['endpoint_harmonized']:.12f}, "
        f"raw_scale={result['sensitivities']['endpoint_harmonized_raw_scale']:.12f}"
    )
    print(
        "retrieval information: "
        f"joint_weighted_auroc={result['retrieval_information']['joint_weighted_auroc']:.12f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
