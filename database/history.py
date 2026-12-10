"""SQLite storage and CSV export for Quantum Lab experiment history."""

from __future__ import annotations

from contextlib import contextmanager
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

import pandas as pd

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "quantum_experiments.db"


class DatabaseError(RuntimeError):
    """Raised when a database operation fails."""


class ExperimentHistoryDB:
    """Lightweight SQLite repository for storing and querying quantum experiments."""

    def __init__(self, db_path: str | Path = DEFAULT_DB_PATH) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn: sqlite3.Connection | None = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            yield conn
        except sqlite3.Error as exc:
            raise DatabaseError(f"SQLite database error: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        try:
            with self._connect() as conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS experiments (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        experiment_type TEXT NOT NULL,
                        created_at TEXT NOT NULL,
                        num_qubits INTEGER NOT NULL,
                        shots INTEGER NOT NULL,
                        counts_json TEXT NOT NULL,
                        result_summary TEXT NOT NULL,
                        backend_name TEXT NOT NULL,
                        zeros_count INTEGER NOT NULL DEFAULT 0,
                        ones_count INTEGER NOT NULL DEFAULT 0,
                        details_json TEXT NOT NULL DEFAULT '{}'
                    )
                    """
                )
                conn.commit()
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to initialize experiment table: {exc}") from exc

    def record_experiment(
        self,
        experiment_type: str,
        num_qubits: int,
        shots: int,
        counts: dict[str, int],
        result_summary: str,
        backend_name: str,
        zeros_count: int = 0,
        ones_count: int = 0,
        details: dict[str, Any] | None = None,
    ) -> int:
        """Insert a completed quantum experiment and return its assigned ID."""
        timestamp = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with self._connect() as conn:
                cursor = conn.execute(
                    """
                    INSERT INTO experiments (
                        experiment_type,
                        created_at,
                        num_qubits,
                        shots,
                        counts_json,
                        result_summary,
                        backend_name,
                        zeros_count,
                        ones_count,
                        details_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        experiment_type,
                        timestamp,
                        int(num_qubits),
                        int(shots),
                        json.dumps(counts),
                        result_summary,
                        backend_name,
                        int(zeros_count),
                        int(ones_count),
                        json.dumps(details or {}),
                    ),
                )
                conn.commit()
                return int(cursor.lastrowid)
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to record experiment: {exc}") from exc

    def list_experiments(self, limit: int | None = None) -> list[dict[str, Any]]:
        """Return experiments ordered from newest to oldest."""
        query = "SELECT * FROM experiments ORDER BY id DESC"
        params: tuple[Any, ...] = ()
        if limit is not None:
            query += " LIMIT ?"
            params = (int(limit),)

        try:
            with self._connect() as conn:
                rows = conn.execute(query, params).fetchall()
                return [self._row_to_dict(row) for row in rows]
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to fetch experiments: {exc}") from exc

    def get_experiment(self, experiment_id: int) -> dict[str, Any] | None:
        """Fetch a single experiment by ID, or None if not found."""
        try:
            with self._connect() as conn:
                row = conn.execute(
                    "SELECT * FROM experiments WHERE id = ?", (int(experiment_id),)
                ).fetchone()
                return self._row_to_dict(row) if row else None
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to retrieve experiment {experiment_id}: {exc}") from exc

    def delete_experiment(self, experiment_id: int) -> bool:
        """Delete a single experiment record by ID. Returns True if deleted."""
        try:
            with self._connect() as conn:
                cursor = conn.execute(
                    "DELETE FROM experiments WHERE id = ?", (int(experiment_id),)
                )
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to delete experiment {experiment_id}: {exc}") from exc

    def clear_all(self) -> int:
        """Delete all experiment records and return the number removed."""
        try:
            with self._connect() as conn:
                cursor = conn.execute("DELETE FROM experiments")
                conn.commit()
                return int(cursor.rowcount)
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to clear experiment history: {exc}") from exc

    def get_aggregate_stats(self) -> dict[str, Any]:
        """Compute aggregate statistics directly from stored experiments."""
        try:
            with self._connect() as conn:
                row = conn.execute(
                    """
                    SELECT
                        COUNT(*) AS total_experiments,
                        COALESCE(SUM(num_qubits), 0) AS total_qubits_used,
                        COALESCE(SUM(shots), 0) AS total_shots,
                        COALESCE(SUM(zeros_count), 0) AS total_zeros,
                        COALESCE(SUM(ones_count), 0) AS total_ones
                    FROM experiments
                    """
                ).fetchone()
                zeros = int(row["total_zeros"])
                ones = int(row["total_ones"])
                total_bits = zeros + ones
                zero_pct = round((zeros / total_bits) * 100.0, 2) if total_bits else 0.0
                one_pct = round((ones / total_bits) * 100.0, 2) if total_bits else 0.0
                return {
                    "total_experiments": int(row["total_experiments"]),
                    "total_qubits_used": int(row["total_qubits_used"]),
                    "total_shots": int(row["total_shots"]),
                    "total_measurements": total_bits if total_bits else int(row["total_shots"]),
                    "total_zeros": zeros,
                    "total_ones": ones,
                    "zero_percentage": zero_pct,
                    "one_percentage": one_pct,
                }
        except sqlite3.Error as exc:
            raise DatabaseError(f"Failed to compute aggregate stats: {exc}") from exc

    def export_to_csv(self, output_path: str | Path | None = None) -> str:
        """Return CSV text of all experiments and optionally write it to `output_path`."""
        experiments = self.list_experiments()
        records = [
            {
                "id": exp["id"],
                "experiment_type": exp["experiment_type"],
                "created_at": exp["created_at"],
                "num_qubits": exp["num_qubits"],
                "shots": exp["shots"],
                "counts": json.dumps(exp["counts"]),
                "result_summary": exp["result_summary"],
                "backend_name": exp["backend_name"],
                "zeros_count": exp["zeros_count"],
                "ones_count": exp["ones_count"],
            }
            for exp in experiments
        ]
        df = pd.DataFrame(
            records,
            columns=[
                "id",
                "experiment_type",
                "created_at",
                "num_qubits",
                "shots",
                "counts",
                "result_summary",
                "backend_name",
                "zeros_count",
                "ones_count",
            ],
        )
        csv_text = df.to_csv(index=False, lineterminator="\n")
        if output_path is not None:
            out = Path(output_path)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(csv_text, encoding="utf-8", newline="\n")
        return csv_text

    @staticmethod
    def _row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
        return {
            "id": row["id"],
            "experiment_type": row["experiment_type"],
            "created_at": row["created_at"],
            "num_qubits": row["num_qubits"],
            "shots": row["shots"],
            "counts": json.loads(row["counts_json"]),
            "result_summary": row["result_summary"],
            "backend_name": row["backend_name"],
            "zeros_count": row["zeros_count"],
            "ones_count": row["ones_count"],
            "details": json.loads(row["details_json"]),
        }
