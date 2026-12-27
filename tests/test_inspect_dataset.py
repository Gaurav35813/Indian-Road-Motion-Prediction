import json

from scripts.inspect_dataset import inventory


def test_inventory_counts_files(tmp_path):
    (tmp_path / "seq01").mkdir()
    (tmp_path / "seq01" / "frame_001.jpg").write_bytes(b"image")
    (tmp_path / "seq01" / "frame_001.json").write_text("{}", encoding="utf-8")
    (tmp_path / "clip.mp4").write_bytes(b"video")

    report = inventory(tmp_path)

    assert report["total_files"] == 3
    assert report["image_files"] == 1
    assert report["video_files"] == 1
    assert report["possible_annotation_files"] == 1
    assert report["extension_counts"][".jpg"] == 1


def test_inventory_rejects_missing_directory(tmp_path):
    missing = tmp_path / "missing"
    try:
        inventory(missing)
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Expected FileNotFoundError")
