# Ngành nghề gọn lại (17/12/2026)

Gộp 3 gói trùng thành 1: "Chăm sóc khách hàng" (cs) và "Nhà hàng & Khách sạn" (hotel) vào gói từ file Joy gửi "Lễ tân khách sạn & Airbnb" (id front), đổi tên thành "Khách sạn, Airbnb & Chăm sóc khách hàng" / "Hospitality and Customer Service".
Kết quả: 21 gói ngành, gói front có 131 từ và 535 mẫu câu (20 nhóm tình huống từ file gốc + 3 nhóm mới: hỗ trợ qua điện thoại/chat/email, nhà hàng và phục vụ bàn, làm việc với quản lý và đồng nghiệp).

Cách đang chạy trên web: worker fastfurious-english-yt đổi tên 5 file JS trong trang chủ (map.json) và phục vụ bản mới từ KV ff-english-html, khóa "js:/js/<tên file>".
QUAN TRỌNG: lần build và deploy web English tiếp theo từ mã nguồn phải thay mảng JB trong mã nguồn bằng JB_new.json và sửa các số "23 ngành"/"22 ngành" thành 21, rồi bỏ JSMAP trong worker.
