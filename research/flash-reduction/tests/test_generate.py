import cv2
import numpy as np
import pytest

import generate
from flashlab.sequences import SEQUENCES


def frames_of(path):
    video = cv2.VideoCapture(str(path))
    assert video.get(cv2.CAP_PROP_FPS) == 60
    while True:
        ok, frame = video.read()
        if not ok:
            return
        yield frame[..., ::-1]


def test_dangerous_sequences_are_not_written_by_default(tmp_path, capsys):
    generate.main(["--out", str(tmp_path), "--only", "toggle-calm", "count-over"])
    assert [p.name for p in tmp_path.glob("*.avi")] == ["toggle-calm.avi"]
    output = capsys.readouterr().out
    assert "count-over" in output and "--allow-hazardous" in output


def test_dangerous_files_say_so_in_their_name_and_folder(tmp_path, capsys):
    generate.main(["--out", str(tmp_path), "--only", "count-over", "--allow-hazardous"])
    assert [p.name for p in tmp_path.glob("*.avi")] == ["HAZARD-DO-NOT-WATCH_count-over.avi"]
    assert "seizure" in (tmp_path / "WARNING.txt").read_text("utf-8").lower()
    assert "seizure" in capsys.readouterr().out.lower()


def test_the_warning_is_there_even_for_calm_sequences(tmp_path):
    generate.main(["--out", str(tmp_path), "--only", "toggle-calm"])
    assert (tmp_path / "WARNING.txt").exists()


def test_the_video_holds_exactly_the_generated_frames(tmp_path):
    # Moving image with many colors: any lossy step would show.
    generate.main(["--out", str(tmp_path), "--only", "pan-scenery"])
    read_back = frames_of(tmp_path / "pan-scenery.avi")
    for written, read in zip(SEQUENCES["pan-scenery"](), read_back, strict=True):
        assert np.array_equal(written, read)


def test_list_writes_nothing(tmp_path, capsys):
    out = tmp_path / "out"
    generate.main(["--out", str(out), "--list"])
    assert not out.exists()
    assert set(SEQUENCES) <= set(capsys.readouterr().out.split())


def test_unknown_sequences_are_refused(tmp_path):
    with pytest.raises(SystemExit):
        generate.main(["--out", str(tmp_path), "--only", "no-such-sequence"])
