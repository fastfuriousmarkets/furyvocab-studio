# Ngành nghề gọn lại (17/12/2026), đồng bộ toàn web English

23 gói thành 18 gói (cộng "Giao dịch tài chính" là 19 ngành hiển thị):
- front: Khách sạn, Airbnb & Chăm sóc khách hàng (gốc là file Joy gửi, gộp thêm cs và hotel): 131 từ, 535 câu, 23 nhóm tình huống
- office: Văn phòng & Trợ lý (office + asst)
- sales: Bán hàng & Quản lý cửa hàng (sales + store)
- beauty: Làm đẹp: trang điểm, da, tóc, móng (beauty + mua)
- data đổi icon 🧮 để không trùng biz 📊

Đã đồng bộ: mảng JB (app2), nhóm ngành trong data3, số đếm động (app0, data2, ff67, app3), từ điển 13 ngôn ngữ (lang/*.json, tr.py), trang SEO /careers/ và /careers/{front,office,sales,beauty}/, chuyển hướng 301 cs, hotel → front; asst → office; store → sales; mua → beauty, sitemap-main.xml.

Đang chạy qua worker fastfurious-english-yt: trang chủ đổi tên file JS theo map.json; mọi đường dẫn trong ov.json được phục vụ từ KV ff-english-html, khóa "ov:<path>".
QUAN TRỌNG: lần build web English tiếp theo từ mã nguồn phải lấy JB_final.json, các thay đổi trong build_js.py, khóa dịch trong tr.py, sinh lại trang careers theo 18 gói, rồi bỏ JSMAP, OV, RD trong worker.

## Gõ câu giao tiếp cho khóa ngoại ngữ (17/12/2026)
lxtype.js: chế độ gõ câu cho mọi khóa ngoại ngữ (ưu tiên Trung, Tây Ban Nha, Mã Lai, Hàn). Worker chèn file vào danh sách script trang chủ (LXT). Lần build tiếp theo: đưa lxtype.js vào bộ JS chính.
