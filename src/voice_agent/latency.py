"""Đo thời gian từ cuối lượt người dùng tới khi bot bắt đầu phát tiếng."""

from __future__ import annotations

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    InterruptionFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed
from pipecat.processors.frame_processor import FrameDirection

from .transcript import TranscriptLogger


class LatencyObserver(BaseObserver):
    def __init__(self, transcript: TranscriptLogger):
        super().__init__(observe_every_push=False)
        self._transcript = transcript
        self._user_stopped_ns: int | None = None

    async def on_push_frame(self, data: FramePushed) -> None:
        # Các frame nói được phát cả hai chiều, rồi đi qua nhiều processor.
        if data.direction != FrameDirection.DOWNSTREAM or not data.first_push:
            return

        if isinstance(data.frame, (UserStartedSpeakingFrame, InterruptionFrame)):
            self._user_stopped_ns = None
        elif isinstance(data.frame, UserStoppedSpeakingFrame):
            self._user_stopped_ns = data.timestamp
        elif isinstance(data.frame, BotStartedSpeakingFrame):
            user_stopped_ns = self._user_stopped_ns
            if user_stopped_ns is not None and data.timestamp >= user_stopped_ns:
                self._user_stopped_ns = None
                self._transcript.write_latency(user_stopped_ns, data.timestamp)
