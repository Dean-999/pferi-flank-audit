import numpy as np

from synthetic_audit import audit, synthetic_embeddings
from pferi.flank_shortcut import project, side_direction, side_means


def _contrasts(side_strength: float):
    rng = np.random.default_rng(7)
    vectors, sides, identities = synthetic_embeddings(rng, 20, 3, 64, identity=0.35, flank_pattern=0.5,
                                                      side=side_strength, noise=1.0)
    raw = audit(vectors, sides, identities, replicates=20, seed=7)
    erased = audit(project(vectors, side_direction(side_means(vectors, sides, identities))), sides, identities,
                   replicates=20, seed=7)
    return raw, erased


def test_side_component_creates_a_flank_bonus_that_erasure_removes():
    raw, erased = _contrasts(0.25)
    assert raw["flank_among_strangers"]["point"] > 0.6
    assert abs(raw["shortcut"]["point"] - 0.5) < 0.1
    assert abs(erased["flank_among_strangers"]["point"] - 0.5) < 0.05
    assert erased["shortcut"]["point"] > raw["shortcut"]["point"] + 0.15


def test_no_side_component_means_no_flank_bonus():
    raw, _ = _contrasts(0.0)
    assert abs(raw["flank_among_strangers"]["point"] - 0.5) < 0.05
    assert raw["shortcut"]["point"] > 0.6
