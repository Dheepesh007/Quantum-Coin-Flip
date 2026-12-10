"""Automated tests for statistical analysis, Shannon entropy, and SQLite history."""

from __future__ import annotations

from pathlib import Path

import pytest

from analysis.statistics import (
    analyze_bit_counts,
    analyze_bitstream,
    calculate_shannon_entropy,
)
from database.history import ExperimentHistoryDB


def test_shannon_entropy_values() -> None:
    """Verify Shannon entropy for balanced, pure, and empty distributions."""
    assert calculate_shannon_entropy(50, 50) == 1.0
    assert calculate_shannon_entropy(100, 0) == 0.0
    assert calculate_shannon_entropy(0, 100) == 0.0
    assert calculate_shannon_entropy(0, 0) == 0.0

    skewed = calculate_shannon_entropy(75, 25)
    assert 0.80 < skewed < 0.82


def test_analyze_bit_counts_and_bitstream() -> None:
    """Verify frequency, percentage, difference, and run-length calculations."""
    stats = analyze_bit_counts(48, 52)
    assert stats["total_observations"] == 100
    assert stats["zero_frequency"] == 48
    assert stats["one_frequency"] == 52
    assert stats["zero_percentage"] == 48.0
    assert stats["one_percentage"] == 52.0
    assert stats["frequency_difference"] == 4

    stream_stats = analyze_bitstream("0001101")
    assert stream_stats["zero_frequency"] == 4
    assert stream_stats["one_frequency"] == 3
    assert stream_stats["longest_run_zeros"] == 3
    assert stream_stats["longest_run_ones"] == 2

    with pytest.raises(ValueError):
        analyze_bitstream("0102")


def test_database_crud_and_csv_export(tmp_path: Path) -> None:
    """Verify SQLite experiment recording, querying, deletion, and CSV export."""
    db_file = tmp_path / "test_history.db"
    csv_file = tmp_path / "export.csv"
    db = ExperimentHistoryDB(db_path=db_file)

    exp_id = db.record_experiment(
        experiment_type="Batch Generator",
        num_qubits=4,
        shots=25,
        counts={"0": 49, "1": 51},
        result_summary="100 bits (49 zeros, 51 ones)",
        backend_name="aer_simulator",
        zeros_count=49,
        ones_count=51,
        details={"note": "unit test"},
    )
    assert exp_id == 1

    fetched = db.get_experiment(exp_id)
    assert fetched is not None
    assert fetched["experiment_type"] == "Batch Generator"
    assert fetched["zeros_count"] == 49
    assert fetched["ones_count"] == 51

    agg = db.get_aggregate_stats()
    assert agg["total_experiments"] == 1
    assert agg["total_zeros"] == 49
    assert agg["total_ones"] == 51

    csv_text = db.export_to_csv(output_path=csv_file)
    assert csv_file.exists()
    assert "Batch Generator" in csv_text

    assert db.delete_experiment(exp_id) is True
    assert db.get_experiment(exp_id) is None
    assert db.list_experiments() == []
