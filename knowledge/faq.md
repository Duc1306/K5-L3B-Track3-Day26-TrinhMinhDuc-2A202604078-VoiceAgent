# Hướng dẫn làm và nộp lab Day 26 — Voice Agent

FAQ cho học viên Track 3 xây dựng trợ lý hỏi đáp bằng giọng nói. Tổng hợp từ
[README](../README.md), [các checkpoint](../CHECKPOINTS.md), [hướng dẫn nộp bài](../SUBMISSION.md),
[quy định](../RULES.md), [tiêu chí chấm](../RUBRIC.md) và [hướng dẫn tuning](../docs/02-tuning.md).

## Mục tiêu của lab Day 26 là gì?
<!-- aliases: mục tiêu của bài lab | cách bot hoạt động | trợ lý hỏi đáp hoạt động thế nào -->
Bạn xây dựng trợ lý hỏi đáp bằng giọng nói tiếng Việt trên trình duyệt. Bot chuyển giọng nói thành văn bản, tra tài liệu rồi đọc câu trả lời. Bot từ chối lịch sự nếu tài liệu thiếu thông tin và cho phép người dùng nói chen ngang.

## Lab cho phép làm nhóm mấy người?
Bạn có thể làm cá nhân hoặc lập nhóm hai đến ba người. Nếu làm nhóm, cả nhóm dùng một repo của trưởng nhóm.

## Đặt tên repo cá nhân theo mẫu nào?
<!-- aliases: các thành phần của tên repo cá nhân | định dạng tên kho mã nguồn GitHub -->
Tên repo, tức repository của bài cá nhân, gồm K5, mã lớp L3A hoặc L3B, Track3, Day26, họ tên, mã số sinh viên và VoiceAgent, theo đúng thứ tự đó. Viết họ tên không dấu, không khoảng trắng và dùng dấu gạch nối giữa các phần.

## Làm nhóm điền thông tin thành viên ở đâu?
Điền tên nhóm, lớp, họ tên, mã sinh viên, vai trò và phần việc của từng người vào file TEAM. Mỗi thành viên tự viết phần cá nhân, ghi công việc, commit hoặc file chính và điều học được.

## Chạy bot trên trình duyệt và kết nối micro thế nào?
Chạy lệnh voice agent run, rồi mở trang client của localhost ở cổng 7860 trên Chrome hoặc Edge. Bấm Connect, cấp quyền micro và nói thử năm câu để kiểm tra cấu hình gốc.

## Knowledge base cần tối thiểu bao nhiêu mục FAQ?
<!-- aliases: số mục hỏi đáp cần viết | mục hỏi đáp đã đủ chưa | số lượng câu trong FAQ -->
Số lượng mục hỏi đáp tối thiểu là mười lăm. Chọn một chủ đề có tài liệu thật và viết FAQ của riêng bạn. Mỗi mục có một tiêu đề câu hỏi và phần trả lời bên dưới.

## Viết bộ câu hỏi eval bao nhiêu câu, đánh dấu ngoài phạm vi thế nào?
Viết ít nhất mười lăm câu, trong đó ít nhất ba câu ngoài phạm vi. Với câu trong phạm vi, trường expect chứa đúng tiêu đề FAQ mong đợi. Với câu ngoài phạm vi, đặt expect bằng null.

## Retrieval accuracy tối thiểu phải đạt bao nhiêu phần trăm?
<!-- aliases: ngưỡng tỷ lệ tra cứu đúng | bao nhiêu phần trăm thì qua ngưỡng retrieval -->
Chạy voice agent eval để kiểm tra kết quả tra cứu từ câu hỏi dạng văn bản. Tỷ lệ đúng phải đạt ít nhất tám mươi phần trăm, tính cả việc tìm đúng mục và việc không trả kết quả cho câu ngoài phạm vi.

## Tuning phải thử mấy cấu hình và hỏi mấy câu mỗi cấu hình?
Thử ít nhất ba cấu hình và hỏi cùng một bộ ít nhất năm câu ở mỗi cấu hình. Mỗi lần nên đổi một tham số để dễ thấy tác động, rồi ghi số liệu và lý do chọn cấu hình cuối vào mục bốn của tài liệu kiến trúc.

## Đo độ trễ latency từ lúc nào đến lúc nào?
Đo từ lúc bạn ngừng nói đến lúc nghe âm thanh đầu tiên của bot. Có thể bấm giờ, hoặc dùng log TTFB để xem từng dịch vụ đóng góp bao nhiêu vào thời gian chờ.

## Đánh giá end-to-end bằng giọng nói cần làm gì?
Với cấu hình cuối, đọc thành tiếng toàn bộ câu hỏi trong bộ eval. Dựa vào transcript để ghi câu hệ thống nghe được, tóm tắt câu bot trả lời và đối chiếu với tài liệu, rồi phân tích các lỗi đáng chú ý.

## Transcript được lưu ở đâu và đưa vào báo cáo ra sao?
<!-- aliases: thư mục lưu bản chép lời | vị trí lưu nhật ký hội thoại -->
Mỗi phiên có một file transcript định dạng JSONL trong thư mục logs. Chỉ đưa trích đoạn cần thiết vào tài liệu đánh giá và xoá thông tin cá nhân trước khi đưa vào.

## Clip demo bắt buộc trình diễn những tình huống nào, dài bao lâu?
Quay video màn hình có tiếng trong một đến hai phút. Cho thấy một câu được trả lời đúng theo tài liệu, một câu ngoài phạm vi bị từ chối và một lần người dùng ngắt lời khi bot đang nói.

## Đăng video lên Google Drive và chia sẻ link thế nào?
Tải video lên Google Drive và bật quyền bất kỳ ai có đường liên kết đều xem được. Dán đường liên kết trực tiếp đến file vào README trong thư mục report và mở thử bằng cửa sổ ẩn danh.

## Nộp link repo lên LMS ở đâu và ai phải nộp?
Mỗi học viên tự nộp link repo GitHub vào bài tập tương ứng trên LMS. Nếu làm nhóm, mọi thành viên nộp cùng một link và ai chưa tự nộp được tính là chưa nộp bài.

## Deadline nộp bài lúc mấy giờ, coach có thể gia hạn bao lâu?
Hạn nộp là hai mươi ba giờ năm mươi chín phút ngày làm lab, theo giờ Việt Nam. Coach có thể gia hạn tối đa bốn mươi tám giờ.

## Chạy lệnh nào để kiểm tra trước khi nộp?
Chạy ruff check chấm, pytest gạch ngang q và voice agent submission check ở thư mục dự án. Kiểm tra thêm GitHub Actions xanh, tên repo đúng mẫu và video mở được bằng cửa sổ ẩn danh.

## Dùng ChatGPT hoặc công cụ AI có cần khai báo không?
Bạn được dùng công cụ AI như ChatGPT, Copilot hoặc Claude để viết code và tài liệu. Ghi công cụ nào đã hỗ trợ phần nào trong mục khai báo sử dụng AI của báo cáo nộp bài. Bạn phải giải thích được phần mình nộp. Số liệu độ trễ, transcript và kết quả đánh giá phải đến từ lần đo thật.

## API key và bản ghi âm có được commit lên GitHub không?
<!-- aliases: lỡ đẩy khóa API lên GitHub | xử lý khóa OpenAI bị lộ | thu hồi API key -->
Chỉ lưu API key trong file môi trường chấm env trên máy. Không commit file này, API key, ghi âm hay video. Nếu đã lỡ commit key, thu hồi key đó ngay ở trang của nhà cung cấp.

## Bài nâng cao bonus được cộng tối đa bao nhiêu điểm?
Phần nâng cao có tối đa mười điểm bonus và tổng điểm sau khi cộng không quá một trăm. Để được xét bonus, làm ít nhất một bài nâng cao, có code, test mới và số liệu trước và sau.

## Có được lấy bài mẫu Thủ thư ảo để nộp không?
Bài Thủ thư ảo trong thư mục ví dụ dùng để tham khảo cách trình bày. Bạn tự viết tài liệu và bộ câu hỏi cho chủ đề của mình, rồi dùng số liệu và video từ lần chạy của chính mình.
