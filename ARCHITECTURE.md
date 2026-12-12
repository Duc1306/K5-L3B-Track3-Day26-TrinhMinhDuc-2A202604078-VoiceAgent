# Voice Agent Architecture Record

## 1. System overview

Trợ lý Lab Day 26 hướng dẫn học viên Track 3 làm và nộp bài Voice Agent bằng tiếng Việt.
Phạm vi gồm checkpoint, tiêu chí chấm, đánh giá, video demo và quy định nộp bài trong repo.

```text
Mic ─► SmallWebRTC ─► STT ─► Bộ gom lượt nói (Silero VAD + smart-turn)
                                     │
                                     ▼
                              Kiểm tra FAQ
                               │         │
                Từ chối ◄──────┘         └──► LLM ◄──► search_knowledge ◄── FAQ
                     │                          │
                     └──────────► TTS ◄─────────┘
                                   │
                                  Loa qua SmallWebRTC
```

Pipecat gửi âm thanh vào STT và dùng VAD cùng smart-turn để xác định khi nào lượt nói kết thúc.
Bộ kiểm tra tra FAQ theo transcript trước khi chuyển câu hỏi vào LLM. TTS phát câu trả lời
hoặc lời từ chối qua WebRTC. Bộ gom lượt người dùng và
bộ gom lượt bot ghi câu nhận dạng, câu trả lời và cờ ngắt lời vào `logs/transcript-*.jsonl`.

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| STT | OpenAI `gpt-4o-transcribe` | `AGENT_LANGUAGE=vi`, `STT_PROMPT` | Gợi ý các thuật ngữ lab như LMS, FAQ, retrieval và transcript khi nhận dạng tiếng Việt. |
| LLM | OpenAI `gpt-4.1-mini` | `LLM_TEMPERATURE=0.3`, `LLM_MAX_TOKENS=300` | Hỗ trợ function calling và câu trả lời ngắn cho TTS. |
| TTS | OpenAI `gpt-realtime-2.1-mini` | `TTS_VOICE=marin`, `TTS_SPEED=1.0` | Phát giọng nói theo luồng ở tốc độ thử nghiệm. |
| VAD / turn-taking | Silero VAD và smart-turn của Pipecat | `VAD_STOP_SECS=0.4`, `VAD_CONFIDENCE=0.7`, `ALLOW_INTERRUPTIONS=true` | Kết quả đo CP4 ở mức 0,4 giây đạt 3/5 câu đúng và không tách câu ngập ngừng. |
| Knowledge base | 21 mục trong `knowledge/faq.md`, tổng hợp từ tài liệu lab | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | Tra cứu theo từ khóa đã bỏ dấu, chuẩn hóa `%` và “phần trăm”, ưu tiên tiêu đề và cách hỏi tương đương. |

## 3. Grounding và an toàn

`GroundingGuard` tra `search_knowledge` bằng transcript của lượt hiện tại. Khi không có mục đạt
`KB_MIN_SCORE`, pipeline gửi lời từ chối cố định trực tiếp tới TTS. Các câu chào, cảm ơn và
tạm biệt ngắn được chuyển tới LLM để trả lời tự nhiên.

Với mục đạt ngưỡng, API OpenAI mặc định bắt buộc LLM gọi tool trước khi trả lời. Handler tra theo
transcript của người dùng, kể cả khi LLM đã diễn đạt lại truy vấn. Lượt diễn đạt sau tool dùng
bằng chứng của lượt hiện tại và giữ đúng tên file, lệnh, trường dữ liệu và giá trị từ FAQ.
System prompt yêu cầu từ chối nếu mục tìm được thiếu dữ kiện cụ thể.
Anthropic và các endpoint tương thích OpenAI dùng hướng dẫn gọi tool trong system prompt.

JSONL lưu văn bản, vai trò và thời điểm của lượt nói. Tóm tắt cấu hình trong log terminal che
phần lớn giá trị API key. File `.env`, log thô, audio và video được giữ cục bộ. Báo cáo đánh giá
chỉ trích nội dung cần để đối chiếu từng câu.

## 4. Thí nghiệm tuning

**Cách đo ở CP4.** Chạy bot qua WebRTC với các dịch vụ OpenAI của cấu hình gốc, trước khi bổ sung
kiểm tra tài liệu và gợi ý từ vựng STT. Mỗi cấu hình
dùng cùng năm đoạn tiếng Việt do giọng Microsoft An trên Windows đọc. Câu về nộp bài nhóm
có một khoảng ngập ngừng 0,70 giây. Đây là bài đo phát lại âm thanh để đầu vào giống nhau
giữa các cấu hình. Transcript và thời gian đều thu từ pipeline chạy thật.

- **Độ trễ** tính từ cuối đoạn tiếng nói phát đi đến khung âm thanh phản hồi đầu tiên ở
  client WebRTC. Cùng một đồng hồ đo hai mốc, dùng ngưỡng RMS 200 trên hai khung liên tiếp
  để xác định âm thanh phản hồi.
- **Bị cắt lời** tính một lần nếu một câu hỏi bị chia thành nhiều lượt trong transcript
  hoặc client nhận âm thanh bot trước khi phát xong câu hỏi.
- **Đúng** khi transcript trả lời khớp FAQ về thời lượng video, việc mỗi thành viên tự nộp
  bài, tối thiểu 15 mục FAQ và ngưỡng retrieval 80%, hoặc từ chối đúng câu hỏi về lịch buổi
  học tiếp theo.

Các phép thử 0–3 chỉ thay đổi `VAD_STOP_SECS`. Phép thử 4 giữ `VAD_STOP_SECS=0.4`
như phép thử 1 và chỉ thay đổi `AGENT_PERSONA` để truy vấn theo từ khóa của câu hỏi.
Mọi cấu hình giữ `VAD_CONFIDENCE=0.7`,
`ALLOW_INTERRUPTIONS=true`, `KB_MIN_SCORE=0.2`, `KB_TOP_K=3`, `LLM_TEMPERATURE=0.3`
và `LLM_MAX_TOKENS=300`.
STT dùng `gpt-4o-transcribe`, LLM dùng `gpt-4.1-mini`, TTS dùng `gpt-realtime-2.1-mini`
với giọng `marin` ở tốc độ 1.0. Môi trường đo là Windows 11, Python 3.12.10,
Pipecat 1.18.0 và máy Intel Core i5-11300H kết nối Wi-Fi. Client và bot chạy trên cùng máy.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline, `VAD_STOP_SECS=0.2` | 5,14 | 0 | 2/5 | Đúng câu ngưỡng retrieval và từ chối đúng câu ngoài phạm vi. |
| 1 | `VAD_STOP_SECS=0.4` | 4,73 | 0 | 3/5 | Trả lời đúng thêm câu về số mục FAQ. STT nghe sai câu hỏi về video và cụm “link repo”. |
| 2 | `VAD_STOP_SECS=0.6` | 5,69 | 1 | 2/5 | Câu ngập ngừng bị tách thành hai lượt. |
| 3 | `VAD_STOP_SECS=1.0` | 6,34 | 0 | 2/5 | Độ trễ trung bình cao nhất trong các phép thử VAD. |
| 4 | Như phép thử 1, bổ sung gợi ý từ khóa vào `AGENT_PERSONA` | 4,63 | 0 | 3/5 | Trả lời đúng câu nộp bài nhóm, từ chối nhầm câu về số mục FAQ. |

**Cấu hình chốt** là `VAD_STOP_SECS=0.4` với persona gốc (phép thử 1). So với baseline,
độ trễ trung bình giảm từ 5,14 xuống 4,73 giây, số câu đúng tăng từ 2/5 lên 3/5 và câu có
khoảng dừng vẫn được ghi thành một lượt. Hai cấu hình 0,4 giây cùng đúng 3/5 câu và cùng có
0 lần bị cắt lời. Chênh lệch 0,10 giây được quan sát từ một lượt đo mỗi câu, nên chọn cấu
hình chỉ cần chỉnh một tham số.

Trong các lượt đo, STT có lúc nghe sai “video” và “link repo”. Một số truy vấn được LLM
viết lại với cụm “lab Day 26” làm mục tổng quan xếp trên mục cần tìm. Đây là hai nguồn lỗi
quan sát được khi phát cùng bộ audio qua pipeline, dù kiểm tra retrieval bằng văn bản ở
CP3 đạt 100%.

Số đo mỗi lượt và transcript của năm cấu hình được lưu cục bộ trong `logs/cp4/`.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | Từ chối lịch sự khi tài liệu thiếu dữ kiện. | Có, xem bốn câu ngoài phạm vi trong báo cáo CP5 và lượt đánh giá lại. |
| STT nghe sai / câu mơ hồ | Hỏi lại một câu ngắn | Bot hỏi lại ở câu 1. Ở câu 4 và 15, STT nghe sai nhưng bot đưa chỉ dẫn sai hoặc từ chối. |
| Người dùng ngắt lời | Dừng TTS của lượt đang phát và tiếp nhận câu hỏi mới khi `ALLOW_INTERRUPTIONS=true`. | Có. Phiên demo ghi `interrupted=true` khi người dùng nói chen, rồi bot trả lời câu hỏi mới về việc tự nộp link repo lên LMS. |
| Provider lỗi 401/429/timeout | Kiểm tra key và hạn mức bằng `voice-agent check --online`, xem log service nếu lỗi xảy ra khi đang chạy. | Truy cập thành công trong lần chạy đánh giá. Chưa thử ép lỗi 401/429/timeout. |
| Người dùng im lặng lâu | Pipeline dùng thời gian chờ mặc định 300 giây của Pipecat và kết thúc phiên khi hết thời gian chờ. | Chưa thử để phiên im lặng đủ 300 giây. |

## 6. Reproducibility

Môi trường đo dùng Python 3.12.10 và Pipecat AI 1.18.0 trên Windows 11, CPU Intel Core
i5-11300H, kết nối Wi-Fi. Model và tham số chốt nằm ở mục 2 và `.env.example`. Cài dự án
bằng `python -m pip install -e ".[dev]"`, tạo `.env` từ mẫu và điền OpenAI key cục bộ. Dùng
`voice-agent check --online` để kiểm tra truy cập, `voice-agent run` để chạy bot ở
`http://localhost:7860/client` và `voice-agent eval` để chạy bộ câu hỏi retrieval offline.

## 7. Bonus C — Đo độ trễ tự động

Mỗi phiên `PipelineWorker` có một `LatencyObserver`. Observer ghi thời điểm lần đầu đẩy
`UserStoppedSpeakingFrame` và `BotStartedSpeakingFrame` theo chiều downstream, dùng chung đồng
hồ pipeline đơn vị nano giây. Mỗi số đo cần đủ hai sự kiện từ cùng một lượt. Khi người dùng
bắt đầu nói lại hoặc pipeline bị ngắt trước lúc bot phát tiếng, observer bỏ mốc đang chờ để
tránh ghép nhầm hai lượt.

Transcript thêm dòng `role=metric`, `event=latency` với `user_stopped_ns`, `bot_started_ns` và
`latency_s`. Lệnh `voice-agent latency "logs/transcript-*.jsonl"`
đọc các bản ghi đo, in số mẫu, trung bình và p90. p90 lấy mẫu ở vị trí làm tròn lên của 90%
trong dãy giá trị đã sắp xếp.

Mốc `UserStoppedSpeakingFrame` là lúc Pipecat xác nhận kết thúc lượt. Mốc
`BotStartedSpeakingFrame` nằm ở transport đầu ra. Hai mốc này đo thời gian xử lý trong pipeline
sau khi lượt đã được xác nhận. Mục 4 dùng khoảng thời gian từ cuối đoạn audio đầu vào đến lúc
client WebRTC nhận âm thanh, nên có thêm thời gian nhận dạng, xác nhận lượt và truyền âm thanh.
Đối chiếu số đo trước và sau ở [báo cáo đánh giá](docs/EVALUATION.md).
