"""Check download outcomes without contacting AWS or using real price files."""

import hashlib
import io
from urllib.error import URLError

import download_data


def test_network_failure_is_reported(tmp_path, monkeypatch, capsys):
    target = tmp_path / "bedrock.csv"
    expected_bytes = b"price\n1\n"

    def unavailable(url, method):
        raise URLError("simulated network failure")

    monkeypatch.setattr(download_data, "open_url", unavailable)
    result = download_data.download_one(
        "https://example.invalid/bedrock.csv",
        target,
        len(expected_bytes),
        hashlib.sha256(expected_bytes).hexdigest(),
    )
    output = capsys.readouterr().out

    assert result is False
    assert not target.exists()
    assert "FAILED" in output
    assert "simulated network failure" in output


def test_changed_snapshot_is_saved_with_checksum_warning(tmp_path, monkeypatch, capsys):
    target = tmp_path / "bedrock.csv"
    old_snapshot = b"price\n1\n"
    new_snapshot = b"price\n2\n"
    monkeypatch.setattr(
        download_data, "open_url", lambda url, method: io.BytesIO(new_snapshot)
    )

    result = download_data.download_one(
        "https://example.invalid/bedrock.csv",
        target,
        len(old_snapshot),
        hashlib.sha256(old_snapshot).hexdigest(),
    )
    output = capsys.readouterr().out

    assert result is True
    assert target.read_bytes() == new_snapshot
    assert "checksum differs" in output
    assert "checksum ok" not in output
