"""Smoke tests for subject-specific standard-library modules."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = [
    ("libraries/statistics-tools/weighted_median.py", "weighted_median"),
    ("libraries/statistics-tools/trimmed_mean.py", "trimmed_mean"),
    ("libraries/statistics-tools/root_mean_square.py", "root_mean_square"),
    ("libraries/statistics-tools/standard_error.py", "standard_error"),
    ("libraries/statistics-tools/z_scores.py", "z_scores"),
    ("libraries/statistics-tools/linear_interpolate.py", "linear_interpolate"),
    ("libraries/statistics-tools/histogram_bins.py", "histogram_bins"),
    ("libraries/statistics-tools/geometric_mean.py", "geometric_mean"),
    ("libraries/statistics-tools/harmonic_mean.py", "harmonic_mean"),
    ("libraries/statistics-tools/normalize_minmax.py", "normalize_minmax"),
    ("libraries/collections-tools/chunked.py", "chunked"),
    ("libraries/collections-tools/rotate_sequence.py", "rotate_sequence"),
    ("libraries/collections-tools/flatten_once.py", "flatten_once"),
    ("libraries/collections-tools/stable_unique.py", "stable_unique"),
    ("libraries/collections-tools/partition_by.py", "partition_by"),
    ("libraries/collections-tools/transpose_matrix.py", "transpose_matrix"),
    ("libraries/collections-tools/pairwise_cycle.py", "pairwise_cycle"),
    ("libraries/collections-tools/dict_invert.py", "dict_invert"),
    ("libraries/collections-tools/merge_sorted.py", "merge_sorted"),
    ("libraries/collections-tools/sliding_windows.py", "sliding_windows"),
    ("libraries/path-tools/directory_size.py", "directory_size"),
    ("libraries/path-tools/find_empty_files.py", "find_empty_files"),
    ("libraries/path-tools/extension_counts.py", "extension_counts"),
    ("libraries/path-tools/safe_child_path.py", "safe_child_path"),
    ("libraries/path-tools/newest_file.py", "newest_file"),
    ("libraries/path-tools/relative_paths.py", "relative_paths"),
    ("libraries/path-tools/sanitize_filename.py", "sanitize_filename"),
    ("libraries/path-tools/duplicate_file_hashes.py", "duplicate_file_hashes"),
    ("libraries/path-tools/tree_manifest.py", "tree_manifest"),
    ("libraries/path-tools/recent_files.py", "recent_files"),
    ("libraries/encoding-tools/base64_encode_text.py", "base64_encode_text"),
    ("libraries/encoding-tools/base64_decode_text.py", "base64_decode_text"),
    ("libraries/encoding-tools/url_encode_component.py", "url_encode_component"),
    ("libraries/encoding-tools/url_decode_component.py", "url_decode_component"),
    ("libraries/encoding-tools/hex_encode.py", "hex_encode"),
    ("libraries/encoding-tools/hex_decode.py", "hex_decode"),
    ("libraries/encoding-tools/utf8_byte_length.py", "utf8_byte_length"),
    ("libraries/encoding-tools/unicode_codepoints.py", "unicode_codepoints"),
    ("libraries/encoding-tools/csv_cell_escape.py", "csv_cell_escape"),
    ("libraries/encoding-tools/json_canonical_text.py", "json_canonical_text"),
]


def test_subject_modules_import_and_expose_callable():
    for relative_path, function_name in MODULES:
        path = ROOT / relative_path
        spec = importlib.util.spec_from_file_location(path.stem, path)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        assert callable(getattr(module, function_name, None)), relative_path
