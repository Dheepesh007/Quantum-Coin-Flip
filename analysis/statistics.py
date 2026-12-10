"""Statistical analysis for quantum measurement outcomes."""

from __future__ import annotations

import math
from typing import Any


def calculate_shannon_entropy(zeros: int, ones: int) -> float:
    """
    Compute binary Shannon entropy H(X) = -sum(P(x) * log2(P(x))) in bits.

    For a perfectly balanced binary distribution (50% 0s, 50% 1s), H(X) = 1.0 bit.
    """
    if zeros < 0 or ones < 0:
        raise ValueError("Counts cannot be negative.")
    total = zeros + ones
    if total == 0:
        return 0.0

    entropy = 0.0
    for count in (zeros, ones):
        if count > 0:
            p = count / total
            entropy -= p * math.log2(p)
    return round(entropy, 6)


def analyze_bit_counts(zeros: int, ones: int) -> dict[str, Any]:
    """Compute comprehensive binary statistics from zero and one frequencies."""
    if zeros < 0 or ones < 0:
        raise ValueError("Counts cannot be negative.")

    total = zeros + ones
    if total == 0:
        return {
            "total_observations": 0,
            "zero_frequency": 0,
            "one_frequency": 0,
            "zero_percentage": 0.0,
            "one_percentage": 0.0,
            "p_zero": 0.0,
            "p_one": 0.0,
            "frequency_difference": 0,
            "signed_difference": 0,
            "shannon_entropy": 0.0,
            "deviation_from_ideal_pct": 0.0,
        }

    p_zero = zeros / total
    p_one = ones / total
    zero_pct = round(p_zero * 100.0, 2)
    one_pct = round(p_one * 100.0, 2)

    return {
        "total_observations": total,
        "zero_frequency": zeros,
        "one_frequency": ones,
        "zero_percentage": zero_pct,
        "one_percentage": one_pct,
        "p_zero": round(p_zero, 4),
        "p_one": round(p_one, 4),
        "frequency_difference": abs(zeros - ones),
        "signed_difference": zeros - ones,
        "shannon_entropy": calculate_shannon_entropy(zeros, ones),
        "deviation_from_ideal_pct": round(abs(zero_pct - 50.0), 2),
    }


def _longest_run(bitstream: str, target: str) -> int:
    """Return the longest consecutive run of `target` in `bitstream`."""
    best = 0
    current = 0
    for ch in bitstream:
        if ch == target:
            current += 1
            if current > best:
                best = current
        else:
            current = 0
    return best


def analyze_bitstream(bitstream: str) -> dict[str, Any]:
    """Validate a binary string and compute its frequency and entropy statistics."""
    cleaned = bitstream.strip()
    if not cleaned:
        raise ValueError("Bitstream cannot be empty.")
    if any(ch not in ("0", "1") for ch in cleaned):
        raise ValueError("Bitstream must contain only '0' and '1' characters.")

    zeros = cleaned.count("0")
    ones = cleaned.count("1")
    stats = analyze_bit_counts(zeros, ones)
    stats["longest_run_zeros"] = _longest_run(cleaned, "0")
    stats["longest_run_ones"] = _longest_run(cleaned, "1")
    return stats
