Phân tích và thiết kế GrabFood Combo Advisor CLI

Mỗi món gồm mã, tên và giá nguyên không âm tính bằng đồng. Một combo gồm ít nhất một món. Mỗi vị trí trong thực đơn được chọn nhiều nhất một lần. Hai món khác nhau có thể có cùng giá.

Chức năng 1 – Xem thực đơn

Người dùng chọn mục 1. Chương trình in mã, tên và giá của từng món theo thứ tự trong thực đơn. Ví dụ, món đầu tiên hiển thị CT01 | Cơm tấm sườn | 55.000đ.

Chức năng 2 – Gợi ý combo sát ngân sách

Người dùng nhập ngân sách theo đơn vị đồng. Hàm best_combo nhận thực đơn và ngân sách, trả danh sách các món của combo theo thứ tự thực đơn. Hàm chọn combo có tổng cao nhất trong giới hạn. Nếu tổng bằng nhau, hàm ưu tiên combo ít món hơn. Nếu vẫn bằng, hàm so chỉ số các món theo thứ tự và chọn combo có chỉ số nhỏ hơn ở vị trí khác nhau đầu tiên.

Với ngân sách 100.000đ, chương trình in Combo 100.000đ (3 món): Cơm tấm sườn, Chả trứng thêm, Sườn thêm. Nếu ngân sách nhỏ hơn giá món rẻ nhất, best_combo trả danh sách rỗng và menu in Không có món nào vừa ngân sách.

Chức năng 3 – Đếm số combo

Người dùng chọn 1 hoặc 2 ở menu phụ rồi nhập ngân sách. Hai hàm nhận danh sách giá và ngân sách, trả cùng số nguyên và giữ nguyên thứ tự danh sách giá. Với thực đơn mẫu và 100.000đ, chương trình in Có 56 combo trong 100.000đ. Thực đơn rỗng hoặc ngân sách thấp hơn giá món rẻ nhất cho kết quả 0.

Gọi trực tiếp hàm đếm với 5.000đ cho kết quả 1 vì chỉ chọn được Trà đá. Mức nhập tối thiểu của menu là 10.000đ. Khi nhập 10.000đ vào chức năng gợi ý, combo được in có giá 5.000đ vì Trà đá là món duy nhất vừa ngân sách.

Chức năng 4 – Đo hai giải pháp

Người dùng chọn mục 4. Chương trình tạo thực đơn giả lập với 16, 18 và 20 món, đặt ngân sách 150.000đ rồi dùng timeit đo thời gian của mỗi hàm đếm. Bảng kết quả có số món và thời gian mỗi lần gọi tính bằng mili giây. Phép đo bắt đầu sau khi đã tạo danh sách giá.

Chức năng 5 – Thoát

Người dùng chọn mục 5. Chương trình in Chúc ngon miệng! rồi kết thúc.

Luồng chương trình và xử lý lỗi

Tạo thực đơn mẫu rồi lặp menu chính. Với mục 2 và 3, đọc ngân sách dưới dạng văn bản và chuyển thành số nguyên. Nếu giá trị ngoài đoạn từ 10.000 đến 2.000.000 hoặc không phải số nguyên, in Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000. Menu phụ sai in Lựa chọn không hợp lệ. Menu chính sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Sau mỗi thao tác, chương trình quay lại menu chính cho đến khi chọn thoát.

Giải pháp 1 – Duyệt toàn bộ tập món bằng đệ quy

Tại mỗi món có hai nhánh, bỏ hoặc chọn. Hai nhánh đều chuyển đến món tiếp theo, nhánh chọn cộng giá vào tổng hiện tại. Khi đã xét hết món, đóng góp một cách nếu tổng vừa ngân sách. Trừ một ở kết quả cuối để loại tập rỗng.

Mã giả

Đếm(i, tổng) trả 1 nếu i = n và tổng không vượt ngân sách, ngược lại trả 0 nếu i = n.

Nếu i < n, trả Đếm(i + 1, tổng) cộng Đếm(i + 1, tổng + giá[i]).

Trả Đếm(0, 0) trừ 1. Nếu ngân sách âm, trả 0 ngay.

Với n món, cây có 2^n lá, tương ứng với toàn bộ các tập con gồm cả tập rỗng. Cây nhị phân đầy đủ có 2^(n + 1) − 1 lời gọi. Hàm kiểm tra ngân sách ở lá, dùng O(2^n) thời gian và O(n) bộ nhớ phụ cho ngăn xếp.

Cây lời gọi với A giá 5k, B giá 5k, C giá 10k và ngân sách 10k

Đếm từ món A, tổng ban đầu 0k.

├─ Bỏ A, tổng 0k.

│  ├─ Bỏ B → bỏ C cho tập rỗng 0k, chọn C cho 10k.

│  └─ Chọn B → bỏ C cho 5k, chọn C cho 15k.

└─ Chọn A, tổng 5k.

　 ├─ Bỏ B → bỏ C cho 5k, chọn C cho 15k.

　 └─ Chọn B → bỏ C cho 10k, chọn C cho 20k.

Có tám lá. Năm lá vừa ngân sách kể cả tập rỗng. Sau khi loại tập rỗng, còn bốn combo là A, B, C và A cùng B.

Giải pháp 2 – Đệ quy trên bản sao đã sắp xếp và lưu kết quả

Sắp xếp bản sao danh sách giá tăng dần. Tại trạng thái gồm chỉ số món và phần ngân sách còn lại, tính số cách chọn từ các món chưa xét, kể cả cách bỏ hết. Lưu kết quả theo trạng thái để hai nhánh đến cùng một trạng thái có thể dùng lại kết quả.

Nếu món rẻ nhất còn lại vượt phần ngân sách, mọi món sau nó cũng vượt. Hàm trả 1 cho cách bỏ hết, bỏ qua toàn bộ nhánh chọn ở phần còn lại. Nếu ngay từ đầu tổng giá cả thực đơn vừa ngân sách thì cả 2^n tập con đều vừa, nên có thể trả thẳng 2^n − 1 combo. Việc sắp xếp chỉ đổi thứ tự xét các món, nên không làm đổi tập các combo.

Mã giả

Trả 0 nếu ngân sách âm. Tạo bản sao giá tăng dần. Nếu tổng giá không vượt ngân sách, trả 2^n − 1.

Đếm(i, còn_lại) trả kết quả đã lưu nếu gặp lại cùng trạng thái.

Nếu i = n hoặc giá[i] > còn_lại, trả 1 và lưu kết quả.

Ngược lại, cộng Đếm(i + 1, còn_lại) với Đếm(i + 1, còn_lại − giá[i]), lưu rồi trả tổng.

Trả Đếm(0, ngân_sách) trừ 1 để bỏ tập rỗng.

Cây lời gọi đã cắt nhánh với cùng ba món

Đếm(0, 10k) = 3 + 2 = 5.

├─ Bỏ A → Đếm(1, 10k) = 3.

│  ├─ Bỏ B → Đếm(2, 10k) = 2, vì có thể bỏ hoặc chọn C.

│  └─ Chọn B → Đếm(2, 5k) = 1, bỏ qua nhánh chọn C.

└─ Chọn A → Đếm(1, 5k) = 2.

　 ├─ Bỏ B → Đếm(2, 5k) = 1, dùng kết quả đã lưu.

　 └─ Chọn B → Đếm(2, 0k) = 1, bỏ qua nhánh chọn C.

Trừ cách bỏ hết cho kết quả 4. Trạng thái còn C với 5k xuất hiện hai lần vì có thể chọn A hoặc B. Tái sử dụng kết quả chỉ tránh tính lại số cách chọn phần còn lại. Hai cách đã chọn trước đó vẫn là hai combo khác nhau.

So sánh theo năm tiêu chí

Tiêu chí | Giải pháp 1 | Giải pháp 2

Thời gian | O(2^n) vì xét toàn bộ tập con | O(n log n + n(B + 1)) với B là ngân sách nguyên không âm, vì có tối đa O(n(B + 1)) trạng thái.

Bộ nhớ phụ | O(n) cho ngăn xếp | O(n(B + 1)) cho bộ nhớ đệm cùng O(n) cho bản sao giá và ngăn xếp.

Độ dễ đọc | Dễ theo dõi hai nhánh chọn và bỏ | Cần hiểu ý nghĩa của ngân sách còn lại, thứ tự giá và điều kiện cắt nhánh.

Dễ bảo trì | Dùng được làm bản đối chiếu ngắn cho thực đơn nhỏ | Tách được việc sắp xếp, cắt nhánh và lưu kết quả, nhưng quy tắc cắt nhánh dựa vào giá không âm.

Phù hợp bối cảnh | Phù hợp chạy tay hoặc đối chiếu lô nhỏ | Phù hợp đếm combo trên thực đơn lớn trong ngân sách giới hạn.

Số đo trên máy chạy bài

Máy đo dùng Windows 64 bit và CPython 3.12.14. Với mỗi cỡ thực đơn và ngân sách 150.000đ, số dưới đây là trung vị của bảy phép đo timeit, mỗi phép đo gọi hàm một lần.

Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms)

16 | 25,3509 | 0,2355

18 | 96,6065 | 0,3108

20 | 357,6252 | 0,6064

Chọn giải pháp 2 cho thực đơn lớn. Với 40 món giả lập và ngân sách 200.000đ, giải pháp này đếm được 314.597 combo trong khoảng 7,94 ms mỗi lần gọi trên máy đo, dưới giới hạn 1 giây. So với việc xét mọi tập con, cắt nhánh loại phần không còn mua được và bộ nhớ đệm tránh đếm lại cùng phần thực đơn với cùng số tiền còn lại.
