"""Kiểm tra tài liệu theo lời STT trước khi cho LLM trả lời kiến thức."""

from __future__ import annotations

from pipecat.frames.frames import Frame, LLMContextFrame, TTSSpeakFrame
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor

from .config import AgentConfig
from .knowledge import KnowledgeBase, normalize
from .prompts import not_found_reply
from .tools import search_knowledge

SOCIAL_UTTERANCES = frozenset(
    {
        "chao", "chao ban", "xin chao", "hello", "hi", "cam on", "cam on ban", "thanks",
        "thank you", "tam biet", "chao tam biet", "bye", "goodbye",
    }
)


class GroundingGuard(FrameProcessor):
    def __init__(self, kb: KnowledgeBase, cfg: AgentConfig):
        super().__init__()
        self._kb = kb
        self._cfg = cfg

    async def process_frame(self, frame: Frame, direction: FrameDirection):
        await super().process_frame(frame, direction)
        if isinstance(frame, LLMContextFrame) and direction == FrameDirection.DOWNSTREAM:
            messages = frame.context.get_messages()
            last = messages[-1] if messages else None
            if isinstance(last, dict) and last.get("role") == "user":
                text = last.get("content")
                if isinstance(text, str) and normalize(text) not in SOCIAL_UTTERANCES:
                    result = search_knowledge(self._kb, self._cfg, text)
                    if not result["found"]:
                        await self.push_frame(TTSSpeakFrame(not_found_reply(self._cfg.language)))
                        return
                    if self._cfg.llm_provider == "openai" and not self._cfg.llm_base_url:
                        frame.context.set_tool_choice("required")
                else:
                    frame.context.set_tool_choice("auto")
        await self.push_frame(frame, direction)
