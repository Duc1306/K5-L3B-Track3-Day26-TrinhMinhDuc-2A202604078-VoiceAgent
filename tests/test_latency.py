from __future__ import annotations

import pytest
from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    Frame,
    InterruptionFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor

from voice_agent.cli import main
from voice_agent.latency import LatencyObserver
from voice_agent.transcript import TranscriptLogger, read_transcript


def pushed(
    frame: Frame,
    timestamp: int,
    *,
    direction: FrameDirection = FrameDirection.DOWNSTREAM,
    first_push: bool = True,
) -> FramePushed:
    return FramePushed(FrameProcessor(), FrameProcessor(), frame, direction, timestamp, first_push)


async def test_observer_records_first_bot_start_once_per_user_turn(tmp_path):
    transcript = TranscriptLogger("session", tmp_path)
    observer = LatencyObserver(transcript)
    user_stop = UserStoppedSpeakingFrame()
    bot_start = BotStartedSpeakingFrame()

    await observer.on_push_frame(pushed(BotStartedSpeakingFrame(), 40))
    assert not transcript.path.exists()
    await observer.on_push_frame(pushed(user_stop, 200_000_000))
    await observer.on_push_frame(pushed(user_stop, 220_000_000, first_push=False))
    await observer.on_push_frame(pushed(bot_start, 800_000_000, direction=FrameDirection.UPSTREAM))
    await observer.on_push_frame(pushed(bot_start, 950_000_000))
    await observer.on_push_frame(pushed(bot_start, 960_000_000, first_push=False))
    await observer.on_push_frame(pushed(BotStartedSpeakingFrame(), 1_000_000_000))

    records = read_transcript(transcript.path)
    assert len(records) == 1
    assert records[0]["role"] == "metric"
    assert records[0]["event"] == "latency"
    assert records[0]["user_stopped_ns"] == 200_000_000
    assert records[0]["bot_started_ns"] == 950_000_000
    assert records[0]["latency_s"] == 0.75


@pytest.mark.parametrize("reset", [UserStartedSpeakingFrame(), InterruptionFrame()])
async def test_observer_discards_an_abandoned_turn(tmp_path, reset):
    transcript = TranscriptLogger("session", tmp_path)
    observer = LatencyObserver(transcript)

    await observer.on_push_frame(pushed(UserStoppedSpeakingFrame(), 10))
    await observer.on_push_frame(pushed(reset, 20))
    await observer.on_push_frame(pushed(BotStartedSpeakingFrame(), 30))
    assert not transcript.path.exists()

    await observer.on_push_frame(pushed(UserStoppedSpeakingFrame(), 50))
    await observer.on_push_frame(pushed(BotStartedSpeakingFrame(), 40))
    await observer.on_push_frame(pushed(BotStartedSpeakingFrame(), 1_000_000_050))
    assert [record["latency_s"] for record in read_transcript(transcript.path)] == [1.0]


def test_latency_cli_expands_globs_and_skips_older_logs(tmp_path, capsys):
    measured = TranscriptLogger("measured", tmp_path)
    for second in range(1, 11):
        measured.write_latency(0, second * 1_000_000_000)
    TranscriptLogger("old", tmp_path).write("assistant", "Chào bạn")

    exit_code = main(["latency", str(tmp_path / "transcript-*.jsonl"), str(measured.path)])

    assert exit_code == 0
    assert capsys.readouterr().out.splitlines() == [
        "Đã đo 10 lượt trong 2 file.",
        "Trung bình 5.500 s",
        "P90 9.000 s",
    ]


def test_latency_cli_reports_when_old_log_has_no_measurement(tmp_path, capsys):
    transcript = TranscriptLogger("old", tmp_path)
    transcript.write("user", "Chào bạn")

    assert main(["latency", str(transcript.path)]) == 1
    assert "Chưa có số đo" in capsys.readouterr().err


def test_latency_cli_reports_invalid_measurement(tmp_path, capsys):
    path = tmp_path / "transcript-invalid.jsonl"
    path.write_text('{"role":"metric","event":"latency","latency_s":-1}\n', encoding="utf-8")

    assert main(["latency", str(path)]) == 1
    assert "latency_s không hợp lệ" in capsys.readouterr().err
