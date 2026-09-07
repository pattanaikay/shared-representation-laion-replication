"""Small local smoke test for the upstream RSA implementation."""

import sys
from pathlib import Path

import torch


UPSTREAM = Path(__file__).parents[1] / "external" / "shared-representations"
sys.path.insert(0, str(UPSTREAM))

from convergence.metrics import rsa  # noqa: E402


def main() -> None:
    torch.manual_seed(7)
    features = torch.randn(12, 8)
    identical = rsa(features, features)

    permutation = torch.tensor([2, 7, 0, 9, 4, 11, 1, 8, 5, 3, 10, 6])
    permuted = rsa(features, features[permutation])

    assert abs(identical - 1.0) < 1e-6
    assert permuted < 0.5, f"fixed stimulus permutation preserved too much RSA: {permuted}"

    torch.manual_seed(7)
    replay = torch.randn(12, 8)
    assert torch.equal(features, replay)
    assert rsa(replay, replay) == identical


if __name__ == "__main__":
    main()
    print("synthetic RSA smoke test passed")
