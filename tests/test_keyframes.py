import runpy
from pathlib import Path
from unittest.mock import patch

import pytest

EXAMPLE = Path(__file__).parents[1] / "examples" / "lite_start_end_to_video.py"


def test_frame_order(capsys):
    args = [str(EXAMPLE), "first.png", "last.png", "--prompt", "Pan right"]
    with patch("sys.argv", args), patch(
        "wavespeed.run", return_value={"outputs": ["clip.mp4"]}
    ) as run:
        runpy.run_path(str(EXAMPLE))
        assert run.call_args.args == (
            "google/veo3.1-lite/start-end-to-video",
            {"image": "first.png", "last_image": "last.png", "prompt": "Pan right"},
        )
        assert capsys.readouterr().out.strip() == "clip.mp4"


def test_missing_frame():
    with patch("sys.argv", [str(EXAMPLE), "first.png", "--prompt", "Pan"]), patch(
        "wavespeed.run"
    ) as run:
        with pytest.raises(SystemExit) as error:
            runpy.run_path(str(EXAMPLE))
        assert error.value.code == 2
        run.assert_not_called()
