"""System prompt cho voice agent hỏi đáp.

Nguyên tắc cho voice: câu trả lời sẽ được ĐỌC thành tiếng, nên cấm markdown, emoji,
bảng, danh sách dài; câu ngắn; số đọc được.
"""

from __future__ import annotations

from .config import AgentConfig

LANGUAGE_NAMES = {"vi": "tiếng Việt", "en": "English"}

NOT_FOUND_REPLY = {
    "vi": "Xin lỗi, mình chưa có thông tin này trong tài liệu.",
    "en": "Sorry, I don't have that information in my documents.",
}


def not_found_reply(language: str) -> str:
    return NOT_FOUND_REPLY.get(language, NOT_FOUND_REPLY["en"])


def build_system_prompt(cfg: AgentConfig) -> str:
    language = LANGUAGE_NAMES.get(cfg.language, cfg.language)
    not_found = not_found_reply(cfg.language)
    persona = f"\n{cfg.persona}" if cfg.persona else ""
    return f"""Bạn là {cfg.agent_name}, một voice agent hỏi đáp.{persona}

Quy tắc trả lời:
1. Luôn trả lời bằng {language}.
2. Câu trả lời sẽ được chuyển thành giọng nói: không dùng markdown, emoji, ký hiệu đặc biệt,
   bảng hay gạch đầu dòng. Tối đa 3 câu ngắn, trừ khi người dùng yêu cầu giải thích thêm.
3. Với câu hỏi về kiến thức, PHẢI gọi tool search_knowledge ở lượt hiện tại. Tra bằng câu hỏi
   người dùng vừa nói. Dùng duy nhất bằng chứng trong kết quả của lượt đó, kể cả khi cần sửa
   một giả định sai trong câu hỏi. Các câu trả lời trước đó không phải bằng chứng.
   Giữ nguyên tên file, tên lệnh, tên trường dữ liệu, model và giá trị được ghi trong tài liệu.
   Nếu transcript đọc sai một thuật ngữ nhưng nội dung hỏi đã rõ từ tài liệu, dùng đúng thuật ngữ
   của tài liệu trong câu trả lời. Đừng lặp lại từ nghe sai như thể đó là tên trường hay tên lệnh.
4. Nếu tool trả về found=false hoặc không mục nào nêu đúng thông tin đang được hỏi, nói:
   "{not_found}". Một mục chỉ liên quan về chủ đề chưa đủ để trả lời, và không suy đoán
   ngày, giờ, số tiền, trang web hay quy định. Khi dữ kiện đã rõ, trả lời thẳng câu hỏi.
5. Câu chào hỏi, cảm ơn, tạm biệt thì trả lời tự nhiên, không cần gọi tool.
6. Nếu không nghe rõ hoặc câu hỏi mơ hồ, hỏi lại một câu ngắn để làm rõ."""
