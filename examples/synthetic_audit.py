"""Run the identity-by-flank audit and side-direction erasure on synthetic embeddings.

No photographs, model weights or private data are needed. Each synthetic animal has an identity vector shared by
both flanks and a separate pattern for each flank; every image also carries a common "which side is shown"
component. That side component plays the part of MiewID's flank bonus: it makes two strangers photographed on
the same flank look alike. The script scores pairs by cosine similarity, runs the audit from
pferi.flank_shortcut, erases the side direction and runs the audit again.

    python examples/synthetic_audit.py
"""

from __future__ import annotations

import argparse
import itertools

import numpy as np

from pferi.flank_shortcut import DIFFERENT_IDENTITY, SAME_IDENTITY, decomposition, project, side_direction, side_means
from pferi.p1_check import OPPOSITE_FLANK, SAME_FLANK

SIDES = ("LEFT", "RIGHT")
CONTRASTS = (
    ("flank_among_strangers", "Flank bonus, P(DS > DO)"),
    ("cross_flank_identity", "Cross-flank identity, P(SO > DO)"),
    ("shortcut", "Cross-flank matching, P(SO > DS)"),
    ("recognition_control", "Within-flank recognition, P(SS > DS)"),
)


def synthetic_embeddings(rng: np.random.Generator, animals: int, images_per_side: int, dimension: int,
                         identity: float, flank_pattern: float, side: float, noise: float):
    """Image vectors = identity + flank pattern + side component + noise, with sides and identities."""
    side_axis = rng.standard_normal(dimension)
    side_axis /= np.linalg.norm(side_axis)
    vectors, sides, identities = [], [], []
    for animal in range(animals):
        shared = rng.standard_normal(dimension)
        for sign, name in zip((1.0, -1.0), SIDES):
            pattern = rng.standard_normal(dimension)
            for _ in range(images_per_side):
                vectors.append(identity * shared + flank_pattern * pattern + side * sign * side_axis * np.sqrt(dimension)
                               + noise * rng.standard_normal(dimension))
                sides.append(name)
                identities.append(f"animal_{animal:03d}")
    return np.array(vectors), np.array(sides), np.array(identities)


def cosine_pairs(vectors: np.ndarray, sides: np.ndarray, identities: np.ndarray):
    """Every image pair with its cosine score, identity class and flank relation."""
    unit = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
    pairs, categories = [], []
    for a, b in itertools.combinations(range(len(vectors)), 2):
        same = identities[a] == identities[b]
        pairs.append({"identity_a": str(identities[a]), "identity_b": str(identities[b]),
                      "pair_class": SAME_IDENTITY if same else DIFFERENT_IDENTITY,
                      "score": float(unit[a] @ unit[b])})
        categories.append(SAME_FLANK if sides[a] == sides[b] else OPPOSITE_FLANK)
    return pairs, categories


def audit(vectors, sides, identities, replicates: int, seed: int) -> dict:
    pairs, categories = cosine_pairs(vectors, sides, identities)
    return decomposition(pairs, categories, threshold=None, seed=seed, replicates=replicates)["rank"]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--animals", type=int, default=40)
    parser.add_argument("--images-per-side", type=int, default=3)
    parser.add_argument("--side-strength", type=float, default=0.25,
                        help="size of the shared side component; 0 gives a matcher without a flank bonus")
    parser.add_argument("--replicates", type=int, default=200, help="identity-bootstrap replicates")
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args(argv)

    rng = np.random.default_rng(args.seed)
    vectors, sides, identities = synthetic_embeddings(
        rng, args.animals, args.images_per_side, dimension=64,
        identity=0.35, flank_pattern=0.5, side=args.side_strength, noise=1.0)
    raw = audit(vectors, sides, identities, args.replicates, args.seed)
    direction = side_direction(side_means(vectors, sides, identities))
    erased = audit(project(vectors, direction), sides, identities, args.replicates, args.seed)

    print(f"{len(vectors)} synthetic images of {args.animals} animals; 0.5 means chance.\n")
    print(f"{'Rank contrast':<38}{'raw matcher':>22}{'side erased':>22}")
    for key, label in CONTRASTS:
        cells = []
        for result in (raw, erased):
            low, high = result[key]["interval_95"]
            cells.append(f"{result[key]['point']:.2f} [{low:.2f}, {high:.2f}]")
        print(f"{label:<38}{cells[0]:>22}{cells[1]:>22}")
    print("\nWith the side component, a stranger on the same flank competes with the same animal's other flank:"
          "\ncross-flank matching P(SO > DS) sits near 0.5. Erasing one direction removes the bonus and lets the"
          "\nidentity signal through.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
