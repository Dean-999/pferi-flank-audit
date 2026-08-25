from __future__ import annotations

import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.verify_public_results import (
    EXPECTED_PRIMARY,
    calculate_weighted_brier,
    verify_checksums,
    verify_release,
)


ROOT = Path(__file__).resolve().parents[1]


class PublicResultsTests(unittest.TestCase):
    def test_primary_result_recomputes_from_anonymized_losses(self) -> None:
        result = calculate_weighted_brier(
            ROOT / "results/primary/anonymized_external_pair_losses.csv"
        )
        self.assertEqual(result["record_count"], 252)
        for name, expected in EXPECTED_PRIMARY.items():
            self.assertAlmostEqual(result[name], expected, places=12)

    def test_checksums_cover_and_match_every_public_payload_file(self) -> None:
        verified = verify_checksums(ROOT)
        self.assertGreater(verified, 30)

    def test_frozen_sensitivity_and_retrieval_invariants_match(self) -> None:
        result = verify_release(ROOT)
        self.assertEqual(result["sensitivities"]["endpoint_harmonized"], -0.198444192310)
        self.assertEqual(result["sensitivities"]["endpoint_harmonized_raw_scale"], -0.037223961673)
        self.assertEqual(result["retrieval_information"]["joint_weighted_auroc"], 0.569151844631)

    def test_checksum_mismatch_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            payload = root / "payload.txt"
            payload.write_text("public payload\n", encoding="utf-8")
            digest = hashlib.sha256(payload.read_bytes()).hexdigest()
            (root / "CHECKSUMS.sha256").write_text(
                f"{digest}  payload.txt\n", encoding="utf-8"
            )
            payload.write_text("changed payload\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "checksum mismatch"):
                verify_checksums(root)

    def test_release_contains_no_restricted_file_types_or_names(self) -> None:
        prohibited_suffixes = {".tif", ".tiff", ".svg", ".zip"}
        prohibited_names = {"frozen_predictions.csv", "photo_rights_manifest.csv"}
        payload_paths = [
            path.relative_to(ROOT)
            for path in ROOT.rglob("*")
            if path.is_file() and ".git" not in path.parts
        ]
        self.assertFalse(
            [path for path in payload_paths if path.suffix.lower() in prohibited_suffixes]
        )
        self.assertFalse([path for path in payload_paths if path.name in prohibited_names])


if __name__ == "__main__":
    unittest.main()
