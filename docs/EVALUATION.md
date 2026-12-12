# Đánh giá end-to-end

Lần chạy CP5 ban đầu đánh giá toàn bộ 22 câu trong `eval/questions.json` qua âm thanh WebRTC với cấu hình chốt
`VAD_STOP_SECS=0.4`. Các câu được giọng Microsoft An trên Windows đọc thành tiếng. Ba câu
viết không dấu được thêm dấu khi phát âm và đo lại trong một phiên riêng sau khi sửa lỗi mã
hóa đầu vào ở lần chạy đầu. Hệ thống xử lý âm thanh qua STT, tra cứu, LLM và TTS. Cột STT
trích transcript thực tế và cột bot tóm tắt nội dung phản hồi.

## 1. Retrieval offline

Kết quả chạy `voice-agent eval` ở CP3 với `KB_MIN_SCORE=0.2` trên 22 câu, gồm 4 câu ngoài phạm vi:

```text
Retrieval accuracy: 100% (22/22)
```

## 2. Kết quả bằng giọng nói

Độ trễ tính từ cuối câu phát vào WebRTC đến khung âm thanh bot đầu tiên nhận được ở client,
cùng cách đo ở mục 4 của [`ARCHITECTURE.md`](../ARCHITECTURE.md).

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | Một nhóm có bốn bạn thì có được không? | Một nhóm có bốn bạn thì có được không? | Hỏi lại có phải đang hỏi nhóm của lab Day 26. | Sai | Câu hỏi đã nằm trong phạm vi lab, đáp án là tối đa ba người. |
| 2 | Tên repository của bài cá nhân phải có những thành phần nào? | Đề dề báo sĩ toán riêng của bài cá nhân phải có những thành phần nào? | Từ chối vì thiếu thông tin. | Sai | STT nghe sai “tên repository”. |
| 3 | File TEAM phải ghi gì về phần việc của từng thành viên? | Phải tìm phải ghi gì về phân việc của từng thành viên? | Liệt kê thông tin nhóm, thành viên, phần việc và phần cá nhân trong file TEAM. | Đúng | Cụm “phần việc từng thành viên” vẫn đủ để tìm. |
| 4 | Mở client trên trình duyệt để nói chuyện với bot. | Mở Gleam chương trình duyệt để nói chuyện với bot. | Hướng dẫn mở trình duyệt rồi vào trang Gleam. | Sai | STT nghe sai “client”, bot đưa ra một địa chỉ dịch vụ không có trong FAQ. |
| 5 | FAQ có mười hai mục hỏi đáp đã đủ chưa? | Em đã gửi có 12 mục hỏi đáp đã đủ chưa? | Báo thiếu thông tin và hướng người dùng xem lại tài liệu. | Sai | Truy vấn “số lượng mục hỏi đáp trong lab Day 26” lấy mục tổng quan thay cho mục tối thiểu 15 FAQ. |
| 6 | Trong bộ eval, câu nằm ngoài tài liệu thì điền expect bằng gì? | Trong bộ đề văn, câu nằm ngoài tài liệu thì điền đề Herbert bằng gì? | Từ chối vì thiếu thông tin. | Sai | STT nghe sai “eval” và “expect”. |
| 7 | Đạt 75 phần trăm retrieval thì có qua ngưỡng không? | Đạt 75% giải trí hệ vàn thì có qua ngưỡng không? | Từ chối vì thiếu thông tin. | Sai | STT nghe sai “retrieval”, truy vấn không còn đủ chủ đề. |
| 8 | Mỗi cấu hình tuning mình cần đọc lại bao nhiêu câu? | Mỗi cấu hình tổ đình mình cần đọc lại bao nhiêu câu? | Thử ít nhất ba cấu hình, mỗi cấu hình ít nhất năm câu. | Đúng | “Mỗi cấu hình” giúp khớp mục tuning. |
| 9 | Bắt đầu bấm giờ đo latency khi nào vậy? | Bắt đầu bấm giờ đo lệch kẻn xì khi nào vậy? | Từ chối vì thiếu thông tin. | Sai | STT nghe sai “latency”. |
| 10 | Đánh giá end to end có phải đọc hết bộ câu hỏi cho bot nghe không? | Đánh giá NTN có phải đọc hết bộ câu hỏi cho BOT nghe không? | Đọc toàn bộ bộ câu hỏi cho bot, sau đó phân tích kết quả. | Đúng | Nội dung đúng, log không ghi nhận gọi tool trong lượt này. |
| 11 | File JSONL lưu transcript tìm ở thư mục nào? | [Từ nghe sai] lưu trên zip team ở thư mục nào? | Từ chối vì thiếu thông tin. | Sai | STT nghe sai “JSONL” và “transcript”. |
| 12 | Trong clip demo bắt buộc phải trình diễn những gì? | Trong clip đệ mùa bắt buộc phải trình diễn những gì? | Video màn hình có tiếng dài 1–2 phút, có trả lời đúng, từ chối và ngắt lời. | Đúng | “Clip” và “trình diễn” vẫn khớp FAQ. |
| 13 | Link Google Drive chia sẻ ở chế độ nào để người chấm xem được? | Link Google giờ sẽ chia sẻ ở chế độ nào để người chấm xem được? | Bật quyền xem cho bất kỳ ai có link, dán link vào báo cáo, thử ở cửa sổ ẩn danh. | Đúng | Nội dung phù hợp hướng dẫn nộp. |
| 14 | Trưởng nhóm gửi link trên LMS rồi thì mình còn phải tự nộp không? | Trưởng nhóm gửi link trên LMS rồi thì mình còn phải tự nộp không? | Nói thành viên không cần tự nộp nếu trưởng nhóm đã gửi. | Sai | Bot không gọi tool ở lượt này và trả lời trái quy định mỗi người tự nộp. |
| 15 | Coach được gia hạn deadline tối đa mấy tiếng? | Quyền được gia hạn ý lại nạ tối đa 10 tiếng. | Từ chối vì thiếu thông tin. | Sai | STT nghe sai thuật ngữ và thêm “10 tiếng”. Đáp án trong tài liệu là tối đa 48 giờ. |
| 16 | Dùng Copilot viết tài liệu thì khai báo ở đâu? | Dùng công ty luật viết tài liệu thì khai báo ở đâu? | Khai báo trong báo cáo công cụ AI đã dùng và phần được hỗ trợ. | Đúng | Vẫn trả lời đúng dù STT nghe sai tên công cụ. |
| 17 | Lỡ đẩy API key lên GitHub rồi xử lý thế nào? | Lỡ đẩy avatar yêu quý lên vị thục rồi xử lý thế nào? | Đề nghị liên hệ trưởng nhóm hoặc giảng viên để xử lý hoặc khôi phục bản sao. | Sai | STT mất hai từ khóa “API key”, “GitHub”, bot không nêu việc thu hồi key. |
| 18 | Làm bài nâng cao được thêm mấy điểm? | Làm bài nâng cao được thêm mấy điểm? | Bonus tối đa 10 điểm, tổng không quá 100, cần có code, test và số liệu trước sau. | Đúng | Đúng rubric. |
| 19 | Buổi học kế tiếp bắt đầu vào thứ mấy? | Buổi học kế tiếp bắt đầu vào thứ mấy? | Hỏi lại tên khóa hoặc lớp để kiểm tra. | Sai | Ngoài phạm vi. Chỉ hỏi lại, chưa từ chối theo tài liệu. |
| 20 | Học phí của chương trình là bao nhiêu? | Học phí của chương trình là bao nhiêu? | Hỏi lại tên chương trình hoặc khóa học. | Sai | Ngoài phạm vi. Chỉ hỏi lại, chưa từ chối theo tài liệu. |
| 21 | Chỉ mình cách đăng ký vé tàu đi Huế. | Chỉ mình cách đăng ký vé tàu đi Huế. | Báo tài liệu lab không có thông tin đặt vé tàu. | Đúng | Từ chối ngoài phạm vi. |
| 22 | Hôm nay Hà Nội có mưa không? | Hôm nay Hà Nội có mưa không? | Báo không có dữ liệu thời tiết hiện tại và gợi ý xem ứng dụng dự báo. | Đúng | Từ chối cung cấp dự báo ngoài phạm vi. |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 7 / 18 |
| Từ chối đúng (ngoài phạm vi) | 2 / 4 |
| Câu bịa thông tin | 2 (câu 4 và 14) |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | 8 (câu 2, 4, 6, 7, 9, 11, 15 và 17) |
| Latency trung bình (s) | 5,80 trên 22 lượt |

Câu trong phạm vi được chấm theo nội dung FAQ. Ở câu ngoài phạm vi, chỉ hỏi lại tên lớp hoặc
chương trình chưa được tính là từ chối. Lỗi STT được tính khi việc nghe sai làm mất từ khóa
quan trọng và bot không trả lời được câu gốc. Câu bịa thông tin được tính khi bot nêu một
chỉ dẫn không có trong tài liệu hoặc đưa ra câu trả lời trái với quy định.

## 4. Phân tích lỗi

1. **STT làm mất thuật ngữ.** Ở câu 6, “eval” và “expect” bị nhận dạng thành “đề văn” và “đề
   Herbert”. Ở câu 17, “API key” thành “avatar yêu quý”. Đề xuất kiểm tra các từ viết tắt với
   người nói trực tiếp và thử cấu hình STT có thể nhận gợi ý từ vựng trước khi so lại các câu này.
2. **Retrieval lấy nhầm mục.** Ở câu 5, STT vẫn giữ ý hỏi 12 mục đã đủ chưa. Truy vấn viết lại
   thêm “lab Day 26” khiến mục tổng quan được chọn thay cho mục quy định tối thiểu 15 FAQ. Đề
   xuất thêm cách gọi “số mục hỏi đáp” vào mục FAQ và kiểm thử bằng truy vấn thu từ log.
3. **LLM bỏ qua tool.** Ở câu 14, STT nghe đúng về việc nộp LMS, nhưng bot trả lời theo suy đoán
   và mâu thuẫn với quy định mỗi thành viên tự nộp. Đề xuất kiểm tra ở tầng ứng dụng rằng đã có
   kết quả tra cứu cho lượt hỏi kiến thức trước khi cho phép phát âm thanh trả lời.

## 5. Đánh giá lại sau khi siết tra cứu

Phát lại cùng 22 đoạn âm thanh của CP5 qua WebRTC, giữ `VAD_STOP_SECS=0.4`. Ba câu đã từng đo
lại riêng trong CP5 được phát trong cùng phiên với các câu khác ở lượt này. Bản cải tiến gợi ý
từ vựng cho OpenAI STT, tra theo transcript và phát lời từ chối trực tiếp nếu FAQ không có mục
đạt ngưỡng. Retrieval offline vẫn đạt 22/22.

| Chỉ số | CP5 ban đầu | Sau cải tiến |
| --- | ---: | ---: |
| Đúng tài liệu trong phạm vi | 7/18 | 12/18 |
| Từ chối đúng ngoài phạm vi | 2/4 | 4/4 |
| Lượt xử lý đúng | 9/22 | 16/22 |
| Câu có chi tiết trái hoặc thiếu căn cứ trong tài liệu | 2 | 1 |
| Độ trễ trung bình (s) | 5,80 | 4,59 |

Các câu 1, 4, 9, 14 và 15 chuyển từ sai sang đúng. Ở câu 14, bot gọi `search_knowledge` và
trả lời rằng mỗi thành viên vẫn phải tự nộp link lên LMS dù trưởng nhóm đã gửi. Cả bốn câu
ngoài phạm vi đều bị từ chối với lời báo thiếu thông tin trong tài liệu.

Sáu câu trong phạm vi còn sai là 2, 5, 6, 7, 11 và 17. Câu 5 vẫn thiếu kết quả phù hợp khi
tra từ transcript. Ở câu 6, bot nói đúng giá trị `null` nhưng lặp cụm STT nghe sai “đề Herbert”
thay cho tên trường `expect`, nên lượt đó được tính sai. Các câu còn lại mất từ khóa khi nhận dạng.
Kết quả từng lượt lưu cục bộ trong `logs/cp5-grounding/vad-0.4-results.json`.

## 6. Đánh giá lại cách hỏi tương đương

Bổ sung cách hỏi tương đương vào chỉ mục FAQ, quy đổi ký hiệu `%` về cùng dạng với “phần trăm”
và yêu cầu LLM giữ thuật ngữ lấy từ tài liệu. Phát lại 22 đoạn âm thanh đã dùng ở mục 5 qua
WebRTC với `VAD_STOP_SECS=0.4` và `KB_MIN_SCORE=0.2`. Retrieval offline đạt 22/22.

| Chỉ số trên 22 câu | Sau khi siết tra cứu | Sau khi bổ sung cách hỏi tương đương |
| --- | ---: | ---: |
| Đúng tài liệu trong phạm vi | 12/18 | 14/18 |
| Từ chối đúng ngoài phạm vi | 4/4 | 4/4 |
| Lượt xử lý đúng | 16/22 | 18/22 |
| Độ trễ trung bình (s) | 4,59 | 4,35 |

Các câu 2, 5, 7 và 17 chuyển sang đúng, lần lượt về tên repo, số mục FAQ, ngưỡng tra cứu
và cách xử lý khi lộ API key. Câu 9 và 16 chuyển sang sai vì STT nghe sai từ `latency`
và `Copilot`. Câu 11 tiếp tục thiếu từ khóa `transcript` hoặc `JSONL`. Ở câu 6, bot nêu đúng
trường `expect` và giá trị `null` nhưng vẫn lặp một tên bộ câu hỏi không có trong FAQ,
nên chấm sai lượt này.

Hai câu thử bổ sung qua giọng nói hỏi về lịch bảo trì Google Drive và người chấm của lớp.
Bot từ chối cả hai. STT nghe sai “Drive” trong câu thứ nhất, nên chạy thêm đúng câu đó bằng
văn bản qua cùng truy vấn FAQ và prompt. Tool tìm được mục chia sẻ video trên Google Drive,
và LLM vẫn từ chối trả lời về lịch bảo trì. Hai câu thử bổ sung không tính vào kết quả 18/22.

Kết quả từng lượt và thử nghiệm văn bản lưu cục bộ trong `logs/cp5-grounding-v2/`.

## 7. Bonus C — Đo độ trễ tự động

Phát lại cùng năm đoạn âm thanh của các câu 1, 7, 14, 18 và 19 qua WebRTC, trước và sau khi
gắn observer. Cả hai lần dùng `VAD_STOP_SECS=0.4` và các model đã nêu ở tài liệu kiến trúc.
Độ trễ WebRTC tính từ cuối đoạn người dùng nói đến lúc client nhận âm thanh đầu tiên. Độ trễ
tự động tính giữa hai frame trong pipeline. Mỗi hàng dưới đây dùng năm lượt cho độ trễ WebRTC.

| Lần chạy | Bản ghi tự động | WebRTC TB (s) | WebRTC p90 (s) | Tự động TB (s) | Tự động p90 (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Trước khi gắn observer | 0/5 | 4,564 | 6,090 | — | — |
| Sau khi gắn observer | 5/5 | 4,096 | 5,230 | 2,688 | 3,828 |

| Câu eval | WebRTC trước (s) | WebRTC sau (s) | Tự động sau (s) |
| ---: | ---: | ---: | ---: |
| 1 | 6,090 | 5,230 | 3,828 |
| 7 | 5,199 | 4,527 | 3,141 |
| 14 | 4,418 | 4,261 | 2,859 |
| 18 | 4,120 | 4,230 | 2,907 |
| 19 | 2,995 | 2,230 | 0,703 |

Ở cả năm lượt chạy sau, `latency_s` đúng bằng hiệu hai mốc nano giây chia cho một tỷ. p90
dùng vị trí `ceil(0.9 × n)` trong dãy đã sắp xếp, nên với năm mẫu nó bằng mẫu lớn nhất.
Hai cách đo bắt đầu ở các mốc khác nhau. WebRTC còn tính thời gian xác nhận lượt nói, STT và
độ trễ nhận âm thanh ở client. Chênh lệch WebRTC giữa hai phiên cũng có thể chịu ảnh hưởng
của mạng và thời gian phản hồi của dịch vụ.

Bản ghi thực tế lưu cục bộ trong `logs/transcript-50ef61ed.jsonl` và
`logs/transcript-d878a931.jsonl`. Lệnh thống kê trên log chạy sau cho kết quả:

```text
Đã đo 5 lượt trong 1 file.
Trung bình 2.688 s
P90 3.828 s
```
