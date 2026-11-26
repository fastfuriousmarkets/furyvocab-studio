/* v28: đo tăng trưởng: POST /api/pres (khách định danh theo trình duyệt, không lưu IP, ping 2 phút, cập nhật users.last), admin/growth và khung Tăng trưởng người dùng trong trang quản trị. */
/* v27: thẻ quốc tế qua SePay Cổng thanh toán (/api/sp/init, /api/sp/ipn, /api/sp/check). */
/* v26: một câu hỏi phiên bản schema (bảng ffmeta) thay cho hàng chục lệnh khởi tạo trên mỗi lần khởi động lạnh. Đổi SCHEMA_V khi thêm bảng hoặc cột. */
/* v25: khởi động lạnh nhanh hơn: thay chuỗi ALTER TABLE nối tiếp (mỗi lệnh một vòng D1) bằng một lần PRAGMA table_info rồi chỉ thêm cột còn thiếu. */
/* v24: sửa chậm 6 giây ở mọi API cộng đồng và chợ giáo viên: frInit chạy 15 lệnh CREATE TABLE trên MỖI request, nay chỉ chạy một lần mỗi isolate (cờ frReady). Không đổi gì khác so với v23. */
/* v23: giọng AI nhanh hơn (cache biên + bỏ giới hạn khi có khoá bot để tạo sẵn). v22: GET /api/tts giọng AI Deepgram Aura 2 (Helena, Hera, Orion, Apollo), cache KV theo hash, giới hạn ký tự theo ngày và IP. v21: gói trọn đời (500 suất đầu, plan life, nội dung chuyển khoản EnglishLife+mã, USDT 59), webhook thẻ quốc tế Lemon Squeezy POST /api/ls (secret LS_SECRET, header X-Signature HMAC SHA256), GET /api/geo (quốc gia), GET /api/founding (số suất còn), thử thách 30 ngày (POST /api/chal/ping, GET /api/chal/state, POST /api/chal/claim thưởng 7 ngày một lần), POST /api/team (yêu cầu gói đội nhóm) và admin/team. */
/* v19b: affiliate 3 tầng 30% / 5% / 2% (biến AFF_RATE, AFF_RATE2, AFF_RATE3), cột commissions.tier; đặt nhiều buổi theo lịch rảnh của giáo viên (wk, tz, slots, nhóm thanh toán). */
/* v19: story VIDEO thật: POST /api/fr/storyvid (nhị phân webm hoặc mp4 tối đa 700KB, header X-Caption), GET /api/fr/storyvid?code=, POST /api/fr/storyreport (2 người báo cáo là gỡ video), danh sách story có cờ v. */
/* v18: Chợ giáo viên: bảng ftea, fbook, tpayout; API /api/tr/list, cfg, me, apply, book, act, admin/summary, admin/teacher, admin/payout, admin/resolve; thanh toán buổi học qua SePay với nội dung FFLS+mã; phí nền tảng 8% (biến TR_FEE), tỷ giá USD_VND. */
/* v17: stories 24 giờ thành mạng xã hội: GET /api/fr/stories (bảng tin, bạn bè lên đầu, tách người bị chặn), POST /api/fr/story có nền màu bg 0..5, POST /api/fr/storylike (thích story, bật tắt). Chỉ số: fprof_sat, fstlike_own. */
/* v16: thú cưng béo dần (cột pw 0..4), story 24 giờ trên bản đồ (POST /api/fr/story), đua quốc gia (GET /api/fr/countries, chỉ số tổng hợp), bạn luyện nói (GET /api/fr/partner, phòng riêng d_MÃ_MÃ chỉ hai người), chatrooms trả thêm duos. Không đổi gì khác so với v15. */
/* v15: Chat chung toàn cầu có kiểm duyệt. Bảng mới fchat, fchatrep. API: GET /api/fr/chat?room=&after=, GET /api/fr/chatrooms, POST /api/fr/chatsend, /chatrep, /chatdel. Phòng: global, l_xx (ngôn ngữ), c_XX (quốc gia). Giới hạn tốc độ, chặn link/email/số điện thoại/@tên/từ tục, tự ẩn khi 3 người báo cáo, tự cấm chat 24 giờ khi có 3 tin bị ẩn. Không đổi gì khác so với v14. */
/* v14: Bản đồ cộng đồng. Thêm cột fprof: look (nhân vật), mmode (0 ẩn, 1 gần đúng, 2 tự ghim), mlat, mlon, mat. API: GET /api/fr/map, POST /api/fr/mapset. Vị trí luôn bị làm tròn ở máy chủ (gần đúng 0,1 độ, tự ghim 0,01 độ), mặc định ẩn, có thể xóa bất cứ lúc nào. Chặn và báo cáo dùng lại của Bạn bè. */
/* v11: cầu nối bot Telegram studyenglish4ver_bot (nối tài khoản, đồng bộ tiến độ hai chiều, cộng XP, nhắc học, xếp hạng tuần, thống kê). Cần secret BOT_KEY. Không đổi gì khác so với v10. */
/* v10: nới giới hạn đồng bộ tiến độ từ 400 KB lên 1,8 MB để lưu được hàng nghìn từ học khi đọc báo. Không đổi gì khác so với v9. */
/* v9: thêm Bạn bè (mã bạn bè, lời mời, bảng xếp hạng XP tuần, nhiệm vụ cặp đôi, tin nhắn mẫu, chặn, báo cáo, xóa dữ liệu). Bảng mới tự tạo: fprof, fxp, fship, fmsg, fblock, freport, fmis. Không lưu và không lộ email. API: /api/fr/state, profile, push, add, respond, remove, msg, read, block, unblock, report, mission, bonus, leave. Admin: /api/admin/freports, /api/admin/fban.
/* v8: thêm thanh toán USDT mạng BSC (BEP20): POST /api/usdt {code,tx,plan} kiểm tra giao dịch trên chuỗi qua RPC công khai rồi mở khóa. Ví nhận 0xfc80fc0d5070121b68bafb401071c03d8dab932f. Tùy chọn: USDT_RPC (URL RPC riêng), PRICE_USDT_30, PRICE_USDT_365 (chỉ để test).
/* v7: thêm affiliate 30% trọn đời (link ?aff=MÃ, hoa hồng theo từng lần trả tiền, chọn nhận tiền ngày 10 hàng tháng hoặc giữ làm tín dụng học). Bảng mới tự tạo: aff, refs, commissions, redeems, payouts. Tùy chọn: AFF_RATE (mặc định 0.30), AFF_MIN (mặc định 100000).
/* Fast & Furious English v4 (v3 + thư viện hội viên khóa phía máy chủ + cảm nhận học viên): máy chủ thanh toán + mã học viên (HV0001...) + tài khoản email + đồng bộ tiến độ + đo phễu + trang quản trị.
   Cần: D1 binding tên DB, secret SEPAY_KEY, secret ADMIN_KEY. Tùy chọn: KV binding tên KV (chỉ để đọc dữ liệu cũ),
   PRICE_30 và PRICE_365 (chỉ để test, xóa sau khi test xong).
   Mới ở v4: GET /api/lib?id=... chỉ trả nội dung hội viên khi có token tài khoản hoặc mã thanh toán còn hạn; POST /api/fb và GET /api/fb cho cảm nhận học viên (admin duyệt).
   Tùy chọn để quên mật khẩu qua email: secret BREVO_KEY (API key v3 của Brevo) và biến MAIL_FROM (email người gửi đã xác minh trong Brevo). */
const LIB={"s_fox":{"id":"s_fox","free":false,"lvl":"A1","mins":4,"t":["Cáo và chùm nho","The Fox and the Grapes"],"src":"Ngụ ngôn Aesop","tag":["Tư duy","Chấp nhận"],"s":[["One hot day, a fox was walking in a garden.","Một ngày nóng bức, một con cáo đang đi trong khu vườn."],["He was hungry and thirsty.","Nó vừa đói vừa khát."],["Then he saw some beautiful grapes high on a vine.","Rồi nó thấy những chùm nho đẹp mắt treo cao trên giàn."],["\"Those grapes look sweet,\" he said.","\"Những chùm nho kia trông ngọt quá,\" nó nói."],["He jumped, but he could not reach them.","Nó nhảy lên nhưng không với tới."],["He tried again and again.","Nó thử đi thử lại nhiều lần."],["Every time, the grapes were still too high.","Lần nào nho cũng vẫn quá cao."],["At last the fox was tired.","Cuối cùng cáo mệt lả."],["He walked away with his nose in the air.","Nó bỏ đi với cái mũi hếch lên trời."],["\"I do not want those grapes,\" he said. \"I am sure they are sour.\"","\"Ta chẳng thèm mấy chùm nho đó,\" nó nói. \"Chắc chắn chúng chua.\""],["But in his heart, he still wanted them.","Nhưng trong lòng nó vẫn muốn có chúng."]],"moral":["It is easy to say we do not want what we cannot get.","Chúng ta dễ nói rằng mình không cần thứ mà mình không với tới."],"w":[["grapes","/ɡreɪps/","grêips","nho","I bought some green grapes.","Tôi mua ít nho xanh."],["vine","/vaɪn/","vain","giàn nho, dây leo","The vine grows on the wall.","Dây leo mọc trên tường."],["reach","/riːtʃ/","rích","với tới, đạt được","I cannot reach the top shelf.","Tôi không với tới kệ trên cùng."],["sour","/ˈsaʊər/","xao ơ","chua","This lemon is very sour.","Quả chanh này rất chua."],["thirsty","/ˈθɜːrsti/","thớxt ti","khát nước","I feel thirsty after running.","Tôi thấy khát sau khi chạy."],["tired","/ˈtaɪərd/","tai ợt","mệt","She is tired after work.","Cô ấy mệt sau giờ làm."]],"q":[["Why did the fox walk away?","Vì sao cáo bỏ đi?",["He could not reach the grapes","He was full","He saw a dog"],0],["What did the fox say about the grapes?","Cáo nói gì về chùm nho?",["They are sweet","They are sour","They are small"],1],["What does \"reach\" mean?","\"Reach\" nghĩa là gì?",["với tới","bỏ chạy","nhìn thấy"],0]],"type":"story","cat":"story"},"s_wolf":{"id":"s_wolf","free":false,"lvl":"A2","mins":5,"t":["Cậu bé chăn cừu nói dối","The Boy Who Cried Wolf"],"src":"Ngụ ngôn Aesop","tag":["Uy tín","Trung thực"],"s":[["A shepherd boy looked after the sheep near a small village.","Một cậu bé chăn cừu trông đàn cừu gần một ngôi làng nhỏ."],["The days were long and boring.","Những ngày trôi qua dài và buồn chán."],["One afternoon he decided to have some fun.","Một buổi chiều nọ, cậu quyết định tìm chút niềm vui."],["\"Wolf! Wolf!\" he shouted. \"A wolf is eating the sheep!\"","\"Sói! Sói!\" cậu hét. \"Có con sói đang ăn cừu!\""],["The villagers ran up the hill to help him.","Dân làng chạy lên đồi để giúp cậu."],["But there was no wolf, and the boy laughed at them.","Nhưng chẳng có con sói nào, và cậu bé cười họ."],["The villagers were angry and went home.","Dân làng tức giận và trở về nhà."],["A few days later, he did the same thing again.","Vài ngày sau, cậu lại làm y như vậy."],["Again the villagers ran to help, and again there was no wolf.","Dân làng lại chạy đến giúp, và lại không có sói."],["Then one evening, a real wolf came out of the forest.","Rồi một buổi tối, một con sói thật sự bước ra từ khu rừng."],["\"Wolf! Wolf!\" the boy cried. \"Please help me!\"","\"Sói! Sói!\" cậu kêu. \"Làm ơn giúp tôi!\""],["The villagers heard him, but they said, \"He is lying again.\"","Dân làng nghe thấy, nhưng họ nói: \"Nó lại nói dối nữa rồi.\""],["Nobody came, and the wolf ate many sheep.","Không ai đến, và con sói ăn mất nhiều con cừu."],["The boy learned a hard lesson that day.","Hôm đó cậu bé học được một bài học đắt giá."]],"moral":["Liars are not believed, even when they tell the truth.","Người hay nói dối sẽ không được tin, kể cả khi họ nói thật."],"w":[["shepherd","/ˈʃepərd/","shé pợt","người chăn cừu","The shepherd called his dog.","Người chăn cừu gọi con chó của mình."],["villager","/ˈvɪlɪdʒər/","ví li giơ","dân làng","The villagers met in the square.","Dân làng họp ở quảng trường."],["decide","/dɪˈsaɪd/","đi xaid","quyết định","I decided to learn English.","Tôi quyết định học tiếng Anh."],["lie","/laɪ/","lai","nói dối","Please do not lie to me.","Làm ơn đừng nói dối tôi."],["trust","/trʌst/","trấxt","tin tưởng; lòng tin","Trust takes time to build.","Lòng tin cần thời gian để xây dựng."],["lesson","/ˈlesn/","lé xờn","bài học","That was a good lesson for me.","Đó là một bài học tốt cho tôi."]],"q":[["Why did nobody help the boy at the end?","Vì sao cuối cùng không ai giúp cậu bé?",["They were sleeping","They did not believe him","They were far away"],1],["How many times did he tell a false story before the real wolf?","Cậu kể chuyện giả bao nhiêu lần trước khi sói thật xuất hiện?",["Once","Twice","Never"],1],["What does \"trust\" mean?","\"Trust\" nghĩa là gì?",["lòng tin","sự sợ hãi","tiền bạc"],0]],"type":"story","cat":"story"},"s_ant":{"id":"s_ant","free":false,"lvl":"A2","mins":5,"t":["Kiến và Châu chấu","The Ant and the Grasshopper"],"src":"Ngụ ngôn Aesop","tag":["Chuẩn bị","Kỷ luật"],"s":[["It was a warm summer day in the field.","Đó là một ngày hè ấm áp trên cánh đồng."],["A grasshopper was singing and jumping in the sun.","Một chú châu chấu đang hát và nhảy nhót dưới nắng."],["Nearby, an ant was carrying a big piece of corn.","Gần đó, một chú kiến đang mang một hạt ngô lớn."],["\"Why are you working so hard?\" asked the grasshopper. \"Come and play with me!\"","\"Sao bạn làm việc vất vả vậy?\" châu chấu hỏi. \"Lại chơi với tôi đi!\""],["\"I am getting ready for winter,\" said the ant. \"You should do the same.\"","\"Tôi đang chuẩn bị cho mùa đông,\" kiến đáp. \"Bạn cũng nên làm vậy.\""],["\"Winter is far away,\" said the grasshopper, and he went on singing.","\"Mùa đông còn xa lắm,\" châu chấu nói rồi tiếp tục hát."],["All summer, the ant collected food and stored it in her nest.","Suốt mùa hè, kiến gom thức ăn và cất vào tổ."],["Then winter came. It was cold, and the ground was white with snow.","Rồi mùa đông đến. Trời lạnh và mặt đất trắng xóa tuyết."],["The grasshopper had no food and no home.","Châu chấu không có thức ăn cũng không có nhà."],["He knocked on the ant's door. \"Please, may I have something to eat?\"","Nó gõ cửa nhà kiến. \"Làm ơn, cho tôi chút gì ăn được không?\""],["\"What did you do all summer?\" asked the ant.","\"Cả mùa hè bạn đã làm gì?\" kiến hỏi."],["\"I sang and played,\" he said quietly.","\"Tôi hát và chơi,\" nó khẽ đáp."],["The ant shared a little food, but she said, \"Next year, prepare early.\"","Kiến chia cho một ít thức ăn nhưng nói: \"Năm sau hãy chuẩn bị sớm.\""]],"moral":["Prepare today for the days that are coming.","Hãy chuẩn bị hôm nay cho những ngày sắp tới."],"w":[["grasshopper","/ˈɡræshɑːpər/","grét ha pơ","con châu chấu","The grasshopper jumped away.","Con châu chấu nhảy đi."],["collect","/kəˈlekt/","cờ léct","thu thập, gom","I collect old coins.","Tôi sưu tầm tiền xu cũ."],["store","/stɔːr/","xtor","cất giữ, tích trữ","We store rice in a big jar.","Chúng tôi cất gạo trong một cái hũ lớn."],["prepare","/prɪˈper/","pri pê","chuẩn bị","Prepare before the meeting starts.","Hãy chuẩn bị trước khi cuộc họp bắt đầu."],["winter","/ˈwɪntər/","guín tơ","mùa đông","Winter is very cold here.","Mùa đông ở đây rất lạnh."],["nest","/nest/","nést","cái tổ","The bird built a nest.","Con chim làm một cái tổ."]],"q":[["What did the ant do in summer?","Kiến làm gì vào mùa hè?",["She played","She collected food","She slept"],1],["Why did the grasshopper have no food?","Vì sao châu chấu không có thức ăn?",["He did not prepare","The ant took it","It was too hot"],0],["What does \"prepare\" mean?","\"Prepare\" nghĩa là gì?",["chuẩn bị","bỏ cuộc","quên"],0]],"type":"story","cat":"story"},"s_goose":{"id":"s_goose","free":false,"lvl":"A2","mins":5,"t":["Con ngỗng đẻ trứng vàng","The Goose That Laid the Golden Eggs"],"src":"Ngụ ngôn Aesop","tag":["Tham lam","Đầu tư dài hạn"],"s":[["A poor farmer had a goose.","Một người nông dân nghèo có một con ngỗng."],["One morning he found a shiny golden egg in the nest.","Một buổi sáng, ông thấy một quả trứng vàng sáng lấp lánh trong ổ."],["He took it to town and sold it for a lot of money.","Ông mang nó vào thị trấn và bán được rất nhiều tiền."],["The next day, there was another golden egg.","Hôm sau lại có thêm một quả trứng vàng nữa."],["Every morning the goose laid one golden egg.","Sáng nào con ngỗng cũng đẻ một quả trứng vàng."],["Soon the farmer was rich.","Chẳng bao lâu người nông dân giàu lên."],["But he wanted more, and he wanted it now.","Nhưng ông muốn nhiều hơn, và muốn ngay bây giờ."],["\"One egg a day is too slow,\" he said.","\"Một quả mỗi ngày thì chậm quá,\" ông nói."],["\"There must be a lot of gold inside the goose!\"","\"Chắc chắn bên trong con ngỗng có rất nhiều vàng!\""],["He cut open the goose, but he found nothing special inside.","Ông mổ con ngỗng ra nhưng chẳng thấy gì đặc biệt bên trong."],["The goose was dead, and there were no more golden eggs.","Con ngỗng đã chết, và không còn trứng vàng nữa."],["The farmer lost everything because he was greedy.","Người nông dân mất tất cả vì lòng tham."]],"moral":["Do not destroy the source of your income by being greedy and impatient.","Đừng phá hỏng nguồn thu nhập của mình vì tham và thiếu kiên nhẫn."],"w":[["goose","/ɡuːs/","gus","con ngỗng","The goose swam on the lake.","Con ngỗng bơi trên hồ."],["shiny","/ˈʃaɪni/","xhai ni","sáng bóng, lấp lánh","She wore a shiny ring.","Cô ấy đeo một chiếc nhẫn lấp lánh."],["rich","/rɪtʃ/","rích","giàu có","He became rich very young.","Anh ấy giàu từ khi còn rất trẻ."],["greedy","/ˈɡriːdi/","gri đi","tham lam","Greedy traders lose discipline.","Trader tham lam sẽ mất kỷ luật."],["patient","/ˈpeɪʃnt/","pêi shờnt","kiên nhẫn","Be patient and wait for the setup.","Hãy kiên nhẫn chờ điểm vào lệnh."],["income","/ˈɪnkʌm/","in kầm","thu nhập","I want a second source of income.","Tôi muốn có thêm một nguồn thu nhập."]],"q":[["What did the goose lay every morning?","Con ngỗng đẻ gì mỗi sáng?",["A silver egg","A golden egg","A big stone"],1],["Why did the farmer cut open the goose?","Vì sao ông mổ con ngỗng?",["He was hungry","He wanted all the gold at once","He was angry at the goose"],1],["What does \"greedy\" mean?","\"Greedy\" nghĩa là gì?",["tham lam","hào phóng","nhút nhát"],0]],"type":"story","cat":"story"},"s_midas":{"id":"s_midas","free":false,"lvl":"B1","mins":6,"t":["Vua Midas và bàn tay hóa vàng","King Midas and the Golden Touch"],"src":"Thần thoại Hy Lạp","tag":["Vàng","Biết đủ"],"s":[["Long ago, there was a king called Midas who loved gold more than anything.","Ngày xưa có một vị vua tên Midas, người yêu vàng hơn bất cứ thứ gì."],["He had a beautiful palace and a daughter he loved, but he always wanted more gold.","Ông có một cung điện đẹp và một cô con gái mà ông yêu thương, nhưng ông luôn muốn có thêm vàng."],["One day he helped a friend of the god Dionysus.","Một ngày nọ, ông giúp một người bạn của thần Dionysus."],["The god was pleased and said, \"I will give you one wish.\"","Vị thần hài lòng và nói: \"Ta sẽ cho nhà ngươi một điều ước.\""],["\"I wish that everything I touch turns to gold,\" said Midas.","\"Con ước mọi thứ con chạm vào đều hóa thành vàng,\" Midas nói."],["\"Are you sure?\" asked the god. \"Yes!\" said the king.","\"Ngươi chắc chứ?\" vị thần hỏi. \"Chắc ạ!\" nhà vua đáp."],["At first, Midas was very happy. He touched a table, a chair and a flower, and they all became gold.","Lúc đầu Midas vô cùng vui sướng. Ông chạm vào cái bàn, cái ghế và một bông hoa, tất cả đều hóa vàng."],["But when he tried to eat, the bread turned to gold in his hand.","Nhưng khi ông định ăn, miếng bánh mì hóa vàng ngay trong tay."],["When he drank water, it became hard gold in his mouth.","Khi ông uống nước, nước biến thành vàng rắn trong miệng."],["Then his daughter ran to hug him, and she turned into a golden statue.","Rồi cô con gái chạy tới ôm ông, và cô hóa thành một bức tượng vàng."],["Midas cried, \"I do not want this gift anymore! Please take it back!\"","Midas khóc: \"Con không muốn món quà này nữa! Xin hãy lấy lại!\""],["The god told him to wash in a river, and the power went away.","Vị thần bảo ông tắm trong dòng sông, và quyền năng biến mất."],["His daughter was alive again, and Midas hugged her tightly.","Cô con gái sống lại, và Midas ôm con thật chặt."],["From that day, he understood that love and health are worth more than gold.","Từ ngày đó, ông hiểu rằng tình yêu và sức khỏe đáng giá hơn vàng."]],"moral":["Wealth is a tool, not the goal of life.","Của cải là công cụ, không phải mục tiêu của cuộc sống."],"w":[["palace","/ˈpælɪs/","pá lít","cung điện","The king lived in a palace.","Nhà vua sống trong cung điện."],["wish","/wɪʃ/","guích","điều ước; ước","Make a wish before you blow out the candles.","Hãy ước một điều trước khi thổi nến."],["touch","/tʌtʃ/","tấch","chạm vào; sự chạm","Do not touch the screen.","Đừng chạm vào màn hình."],["turn into","/tɜːrn ˈɪntuː/","tơn in tu","biến thành","Water turns into ice at zero degrees.","Nước biến thành đá ở không độ."],["statue","/ˈstætʃuː/","xtát chu","bức tượng","There is a statue in the park.","Có một bức tượng trong công viên."],["worth","/wɜːrθ/","guốth","đáng giá","This book is worth reading.","Cuốn sách này đáng đọc."]],"q":[["What was Midas's wish?","Điều ước của Midas là gì?",["To fly","To turn everything he touched into gold","To live forever"],1],["What happened to his daughter?","Chuyện gì xảy ra với con gái ông?",["She became a golden statue","She left the palace","She became a queen"],0],["What did Midas learn?","Midas học được điều gì?",["Gold is everything","Love and health are worth more than gold","Never help friends"],1]],"type":"story","cat":"story"},"s_duckling":{"id":"s_duckling","free":false,"lvl":"B1","mins":6,"t":["Chú vịt con xấu xí","The Ugly Duckling"],"src":"Truyện của Hans Christian Andersen","tag":["Tự tin","Bản sắc"],"s":[["On a quiet farm, a mother duck sat on her eggs.","Trong một trang trại yên tĩnh, vịt mẹ đang ấp trứng."],["One by one, the eggs opened and small yellow ducklings came out.","Từng quả trứng nứt ra và những chú vịt con vàng nhỏ xíu chui ra."],["The last egg was bigger, and the duckling inside was grey and large.","Quả trứng cuối cùng to hơn, và chú vịt con bên trong có màu xám và to lớn."],["The other animals laughed. \"What an ugly duckling!\" they said.","Các con vật khác cười: \"Chú vịt con xấu làm sao!\""],["Even his brothers and sisters did not play with him.","Ngay cả anh chị em cũng không chơi với chú."],["The little duckling felt very sad and decided to leave the farm.","Chú vịt con thấy rất buồn và quyết định rời trang trại."],["He lived alone by a cold lake through the long winter.","Chú sống một mình bên hồ lạnh suốt mùa đông dài."],["It was hard, but he did not give up.","Thật khó khăn nhưng chú không bỏ cuộc."],["When spring came, he saw three beautiful white swans on the water.","Khi mùa xuân đến, chú thấy ba chú thiên nga trắng tuyệt đẹp trên mặt nước."],["\"I will swim to them,\" he thought. \"Maybe they will be kind to me.\"","\"Mình sẽ bơi đến chỗ chúng,\" chú nghĩ. \"Biết đâu chúng sẽ tử tế với mình.\""],["He looked down at the water and saw his own face.","Chú nhìn xuống nước và thấy khuôn mặt của chính mình."],["He was not an ugly duckling. He was a beautiful swan!","Chú không phải vịt con xấu xí. Chú là một con thiên nga xinh đẹp!"],["The other swans welcomed him, and he felt happy for the first time.","Những con thiên nga chào đón chú, và lần đầu tiên chú cảm thấy hạnh phúc."]],"moral":["You may be in the wrong place, not the wrong person. Keep growing and you will find where you belong.","Có thể bạn chỉ ở sai chỗ chứ không phải sai người. Hãy tiếp tục lớn lên rồi bạn sẽ tìm thấy nơi thuộc về mình."],"w":[["duckling","/ˈdʌklɪŋ/","dấc ling","vịt con","The duckling followed its mother.","Vịt con đi theo mẹ."],["ugly","/ˈʌɡli/","ấc li","xấu xí","The old house looks ugly.","Ngôi nhà cũ trông xấu xí."],["swan","/swɑːn/","xgoan","con thiên nga","A swan floated on the lake.","Một con thiên nga trôi trên hồ."],["give up","/ɡɪv ʌp/","ghiv ấp","bỏ cuộc","Never give up on your goals.","Đừng bao giờ bỏ cuộc với mục tiêu của bạn."],["welcome","/ˈwelkəm/","goen cầm","chào đón","They welcomed us warmly.","Họ chào đón chúng tôi nồng nhiệt."],["belong","/bɪˈlɔːŋ/","bi lòng","thuộc về","I feel I belong in this team.","Tôi cảm thấy mình thuộc về đội này."]],"q":[["Why did the duckling leave the farm?","Vì sao chú vịt con rời trang trại?",["He was sad because others laughed at him","He wanted to travel","He was hungry"],0],["What was the duckling really?","Thực ra chú vịt con là gì?",["A goose","A swan","A duck"],1],["What does \"belong\" mean?","\"Belong\" nghĩa là gì?",["thuộc về","rời đi","mệt mỏi"],0]],"type":"story","cat":"story"},"a_shadow":{"id":"a_shadow","type":"guide","free":false,"cat":"article","t":["Shadowing đúng cách trong 15 phút mỗi ngày","Shadowing the right way in 15 minutes a day"],"mins":6,"intro":"Shadowing là kỹ thuật nghe một câu rồi đọc nhại theo gần như đồng thời, bắt chước cả âm, nhịp và ngữ điệu. Nó luyện miệng, tai và nhịp nói cùng lúc. Nhưng làm sai cách thì chỉ như đọc lớt qua, không tiến bộ.","sec":[{"h":"Vì sao shadowing hiệu quả","p":["Khi bạn đọc nhại theo giọng chuẩn, bạn buộc não xử lý cả âm, trọng âm và nhịp ngắt câu mà mình thường bỏ qua khi chỉ nghe. Miệng được tập đúng chuyển động, nên về sau nói ra tự nhiên hơn.","Nó cũng cải thiện nghe hiểu: những gì bạn tự nói ra được, tai bạn sẽ dễ nhận ra hơn."]},{"h":"Quy trình 5 bước cho mỗi đoạn","l":["Bước 1: Nghe cả đoạn một lần, chưa nhìn chữ, để nắm ý chính.","Bước 2: Nghe lại và đọc theo văn bản. Gạch chân từ nhấn và chỗ ngắt hơi.","Bước 3: Đọc to cùng giọng mẫu ở tốc độ chậm (khoảng 0,8 lần).","Bước 4: Đọc nhại sau giọng mẫu ở tốc độ bình thường, không nhìn chữ.","Bước 5: Ghi âm, nghe lại và so với giọng mẫu. Ghi một lỗi cần sửa cho ngày mai."]},{"h":"Chọn tài liệu thế nào","l":["Đoạn dài 20 đến 40 giây, nội dung gần với công việc của bạn.","Tốc độ vừa phải, giọng rõ. Ưu tiên giọng Mỹ chuẩn trong 3 tháng đầu.","Có văn bản đi kèm để bạn kiểm tra khi nghe chưa ra.","Mỗi đoạn dùng trong 3 đến 5 ngày thay vì đổi liên tục. Lặp lại mới sinh ra tiến bộ."]},{"h":"Lịch 15 phút mỗi ngày","l":["3 phút: nghe và hiểu nội dung.","4 phút: đọc theo văn bản, đánh dấu nhấn và ngắt.","5 phút: shadowing từng câu, 3 lượt.","3 phút: ghi âm cả đoạn và nghe lại."]},{"h":"Lỗi thường gặp","l":["Đọc quá nhanh để kịp giọng mẫu: hãy giảm tốc độ, ưu tiên đúng hơn nhanh.","Chỉ bắt chước âm mà quên ngắt hơi: hãy gạch các chỗ ngừng trước khi đọc.","Không ghi âm: ghi âm là bước giúp bạn tự nghe được lỗi, đừng bỏ."]}],"tip":"Hôm nay thử với một đoạn 30 giây. Ghi âm lần đầu và lần cuối, bạn sẽ nghe thấy sự khác biệt ngay trong buổi đó.","eng":[["Say it with me, nice and slow.","Hãy nói cùng tôi, thật chậm rãi."],["Pay attention to the rhythm.","Hãy chú ý đến nhịp điệu."],["Record yourself and listen again.","Hãy ghi âm bản thân và nghe lại."]],"v":[["rhythm","/ˈrɪðəm/","rí đầm","nhịp điệu","English has a strong rhythm.","Tiếng Anh có nhịp điệu mạnh."],["intonation","/ˌɪntəˈneɪʃn/","in tờ nây shần","ngữ điệu","Intonation shows your attitude.","Ngữ điệu thể hiện thái độ của bạn."],["stress","/stres/","xtres","trọng âm; nhấn","The stress is on the first syllable.","Trọng âm ở âm tiết đầu tiên."]]},"a_pron":{"id":"a_pron","type":"guide","free":false,"cat":"article","t":["5 lỗi phát âm người Việt hay mắc nhất","5 pronunciation mistakes Vietnamese learners make"],"mins":6,"intro":"Tiếng Việt và tiếng Anh khác nhau ở những chỗ cụ thể, nên lỗi của người Việt cũng khá giống nhau. Biết đúng 5 lỗi này và sửa chúng đã đủ làm giọng bạn rõ hơn nhiều.","sec":[{"h":"Lỗi 1: Bỏ âm cuối","p":["Tiếng Việt chỉ có vài phụ âm cuối nên người Việt hay nuốt âm cuối của tiếng Anh. \"Cat\" nghe như \"ca\", \"price\" nghe như \"pri\". Nhưng trong tiếng Anh, âm cuối phân biệt nghĩa: \"bet\" và \"bed\", \"rice\" và \"rise\".","Cách sửa: đọc chậm và thật rõ âm cuối. Với t, d, p, k chỉ cần khép miệng lại, không cần bật hơi mạnh."]},{"h":"Lỗi 2: Quên s và ed","p":["Số nhiều (s) và quá khứ (ed) thường bị bỏ. \"He works\" thành \"he work\", \"I worked\" thành \"I work\". Người nghe sẽ không biết bạn nói về hiện tại hay quá khứ.","Quy tắc ed: sau âm vô thanh đọc /t/ (worked), sau âm hữu thanh đọc /d/ (played), sau t và d đọc /ɪd/ (wanted)."]},{"h":"Lỗi 3: Âm th","p":["Âm /θ/ (think) và /ð/ (this) không có trong tiếng Việt, nên hay bị đọc thành /t/, /s/ hoặc /d/. Cách đúng: đặt đầu lưỡi nhẹ giữa hai hàm răng và thổi hơi. \"Think\" khác \"sink\", \"three\" khác \"tree\".","Hãy luyện trước gương để thấy đầu lưỡi thò ra một chút."]},{"h":"Lỗi 4: Âm r","p":["R của tiếng Anh Mỹ cuộn lưỡi lên nhưng không chạm vòm miệng và môi hơi tròn, khác với r của tiếng Việt. Khi r đứng cuối từ như \"car\", \"teacher\", bạn vẫn đọc r, không bỏ như tiếng Anh Anh."]},{"h":"Lỗi 5: Trọng âm sai","p":["Trọng âm là bộ khung của từ. \"Photograph\" nhấn âm đầu, \"photography\" nhấn âm thứ hai. Đặt sai trọng âm khiến người nghe không nhận ra từ dù từng âm đều đúng.","Cách sửa: khi học từ mới, luôn học kèm trọng âm. Trong từ điển, dấu ˈ đặt trước âm tiết được nhấn."]},{"h":"Kế hoạch sửa trong 2 tuần","l":["Ngày 1 đến 4: chỉ luyện âm cuối và s, ed với 20 từ.","Ngày 5 đến 8: luyện th và r bằng cặp từ đối lập.","Ngày 9 đến 12: học trọng âm của 30 từ công việc.","Ngày 13 đến 14: ghi âm một đoạn 30 giây, tự kiểm tra 5 lỗi."]}],"tip":"Ghi âm câu \"I worked three days last week\" rồi nghe lại: kiểm tra ed, th, r trong một câu.","eng":[["I worked three days last week.","Tuần trước tôi làm việc ba ngày."],["Think about the price.","Hãy nghĩ về mức giá."],["The teacher ordered a car.","Giáo viên đã gọi một chiếc xe."]],"v":[["mistake","/mɪˈsteɪk/","mi xtêic","lỗi, sai lầm","Everyone makes mistakes.","Ai cũng mắc lỗi."],["syllable","/ˈsɪləbl/","xí lờ bồ","âm tiết","This word has three syllables.","Từ này có ba âm tiết."],["accent","/ˈæksent/","ác xent","giọng, trọng âm","She has a light American accent.","Cô ấy có giọng Mỹ nhẹ."]]},"a_nego":{"id":"a_nego","type":"guide","free":false,"cat":"article","t":["7 câu tiếng Anh đổi cục diện khi đàm phán","7 English sentences that change a negotiation"],"mins":6,"intro":"Trong đàm phán, vài câu nói đúng lúc có thể đổi hướng cả cuộc trò chuyện. Điểm chung của chúng: lịch sự, rõ ràng, và đặt đối phương vào thế phải suy nghĩ. Dưới đây là 7 câu bạn có thể dùng ngay.","sec":[{"h":"1. Hỏi để hiểu trước khi đưa số","ex":[["What matters most to you in this deal?","Điều gì quan trọng nhất với bạn trong thỏa thuận này?"]],"p":["Câu hỏi này giúp bạn biết đối phương đặt giá trị ở đâu: giá, tốc độ, rủi ro hay quan hệ. Biết điều đó, bạn đề xuất trúng chỗ hơn."]},{"h":"2. Đổi điều kiện lấy điều kiện","ex":[["If we commit to a longer term, can you improve the rate?","Nếu chúng tôi cam kết dài hạn hơn, bạn có thể cải thiện mức phí không?"]],"p":["Cấu trúc If A, then B biến yêu cầu thành trao đổi công bằng. Bạn không xin, bạn đề xuất đổi."]},{"h":"3. Hạ nhiệt khi bị ép","ex":[["I understand your position. Let me see what we can do.","Tôi hiểu quan điểm của bạn. Để tôi xem chúng ta có thể làm gì."]],"p":["Công nhận cảm xúc trước, rồi mới đưa giải pháp. Đối phương thấy được lắng nghe nên bớt phòng thủ."]},{"h":"4. Không từ chối thẳng","ex":[["That's a bit higher than we expected. Is there any flexibility?","Mức đó cao hơn chút so với kỳ vọng của chúng tôi. Còn chỗ linh hoạt không?"]],"p":["\"A bit higher\" và \"flexibility\" giữ cánh cửa mở mà vẫn đẩy giá xuống."]},{"h":"5. Mua thời gian","ex":[["Let me think it over and get back to you by Friday.","Để tôi cân nhắc và phản hồi bạn trước thứ Sáu."]],"p":["Không quyết định ngay khi chưa chắc. Luôn kèm mốc thời gian cụ thể để tạo cảm giác chuyên nghiệp."]},{"h":"6. Làm rõ khi chưa chắc","ex":[["Could you clarify that point for me?","Bạn có thể làm rõ điểm đó giúp tôi không?"]],"p":["Hỏi lại không làm bạn kém đi. Hiểu sai điều khoản mới là rủi ro lớn."]},{"h":"7. Chốt bằng văn bản","ex":[["Let me summarize what we agreed, and I'll send it in writing.","Để tôi tóm tắt những gì đã thống nhất và gửi bằng văn bản."]],"p":["Cuộc đàm phán chỉ thật sự xong khi mọi điều khoản được ghi lại, kèm thời hạn."]},{"h":"Cách luyện","l":["Đọc to mỗi câu 5 lần, chú ý ngắt câu theo cụm ý.","Tự đóng vai hai bên và đổi câu theo tình huống của bạn (giá, khối lượng, thời hạn).","Ghi âm và nghe lại. Một câu đàm phán cần nghe bình tĩnh và chắc giọng."]}],"tip":"Chọn 2 câu và dùng trong tin nhắn hoặc cuộc gọi thật trong tuần này.","eng":[["What matters most to you?","Điều gì quan trọng nhất với bạn?"],["Is there any flexibility on the price?","Giá còn linh hoạt không?"],["Let me get back to you by Friday.","Tôi sẽ phản hồi bạn trước thứ Sáu."]],"v":[["flexibility","/ˌfleksəˈbɪləti/","phlếc xờ bí lờ ti","sự linh hoạt","We need some flexibility on timing.","Chúng tôi cần linh hoạt về thời gian."],["commit","/kəˈmɪt/","cờ mít","cam kết","We commit to a six month term.","Chúng tôi cam kết kỳ hạn sáu tháng."],["clarify","/ˈklerəfaɪ/","clé rờ phai","làm rõ","Please clarify the fees.","Vui lòng làm rõ các khoản phí."],["summarize","/ˈsʌməraɪz/","xấm mờ rai","tóm tắt","Let me summarize the plan.","Để tôi tóm tắt kế hoạch."]]},"a_habit":{"id":"a_habit","type":"guide","free":false,"cat":"article","t":["Xây thói quen học bền: hệ thống thắng động lực","Build a learning habit: systems beat motivation"],"mins":6,"intro":"Hầu hết kế hoạch học tiếng Anh chết vào tuần thứ ba, không phải vì người học lười mà vì kế hoạch dựa vào động lực. Động lực lên xuống theo tâm trạng. Hệ thống thì chạy cả khi bạn không có hứng.","sec":[{"h":"Động lực là chất đốt, hệ thống là động cơ","p":["Ngày đầu bạn hào hứng và học hai tiếng. Ngày thứ tư bận việc, bỏ một buổi. Ngày thứ bảy cảm thấy mình đã tụt lại và bỏ luôn. Vấn đề không nằm ở ý chí mà ở thiết kế: kế hoạch quá nặng so với ngày bình thường của bạn.","Người học bền không nhiều ý chí hơn, họ chỉ làm cho việc học dễ bắt đầu hơn."]},{"h":"Bốn nguyên tắc của một hệ thống học","l":["Quy mô tối thiểu: đặt mức thấp đến mức không thể từ chối, ví dụ 5 phút hoặc 1 bài. Ngày tốt bạn làm nhiều hơn, ngày xấu vẫn giữ được chuỗi.","Gắn vào thói quen có sẵn: \"Sau khi pha cà phê sáng, tôi học 1 phiên 15 phút.\" Dấu hiệu rõ ràng giúp bạn khỏi phải quyết định mỗi ngày.","Giảm ma sát: mở sẵn trang học trên màn hình chính điện thoại, đặt tai nghe cạnh máy. Càng ít bước để bắt đầu, càng dễ bắt đầu.","Có đo lường: dùng chuỗi ngày và số từ đã ôn. Thấy con số tăng là phần thưởng đủ để đi tiếp."]},{"h":"Khi lỡ một ngày","p":["Luật vàng: không bỏ hai ngày liên tiếp. Bỏ một ngày là chuyện bình thường, bỏ hai ngày bắt đầu thành thói quen mới. Nếu lỡ, hôm sau chỉ làm bản tối thiểu 5 phút và quay lại guồng."]},{"h":"Thiết kế một tuần mẫu cho người đi làm","l":["Thứ Hai đến thứ Sáu: 15 phút buổi sáng (ôn từ và shadowing) cộng 5 phút buổi tối (đọc lại sổ lỗi).","Thứ Bảy: 30 phút nói thành tiếng và ghi âm, làm bài kiểm tra ngắn.","Chủ nhật: nghỉ hoặc chỉ xem lại. Nghỉ có chủ đích giúp bạn không kiệt sức."]},{"h":"Câu hỏi tự kiểm tra","l":["Nếu hôm nay tôi rất mệt, kế hoạch của tôi còn làm được không?","Tôi có dấu hiệu rõ ràng nào để biết khi nào bắt đầu học không?","Tôi đang đo bằng chuỗi ngày hay bằng cảm hứng?"]}],"tip":"Viết ra một câu: \"Sau khi tôi ____, tôi sẽ học 5 phút.\" Điền vào chỗ trống bằng việc bạn chắc chắn làm mỗi ngày.","eng":[["I show up every day, even for five minutes.","Tôi xuất hiện mỗi ngày, dù chỉ năm phút."],["Don't break the chain.","Đừng làm đứt chuỗi."],["Small steps add up.","Những bước nhỏ cộng dồn lại."]],"v":[["habit","/ˈhæbɪt/","há bít","thói quen","A small habit can change your year.","Một thói quen nhỏ có thể thay đổi cả năm của bạn."],["routine","/ruːˈtiːn/","ru tin","lịch sinh hoạt đều đặn","My morning routine is simple.","Lịch buổi sáng của tôi rất đơn giản."],["streak","/striːk/","xtrick","chuỗi ngày liên tục","I have a 30 day streak.","Tôi có chuỗi 30 ngày liên tục."]]},"a_news":{"id":"a_news","type":"guide","free":false,"cat":"article","t":["Đọc tin tài chính tiếng Anh mà không bị ngợp","Reading English financial news without feeling lost"],"mins":7,"intro":"Tin Reuters, Bloomberg hay báo cáo của ngân hàng trung ương có vẻ khó vì dày thuật ngữ và câu dài. Nhưng tin tài chính có khuôn mẫu rất rõ. Nắm khuôn mẫu, bạn đọc nhanh hơn nhiều mà không cần hiểu từng từ.","sec":[{"h":"Cấu trúc một bản tin","p":["Hầu hết tin kinh tế theo kim tự tháp ngược: câu đầu tóm cả sự việc (headline và lede), phần sau mới là chi tiết, số liệu, trích lời và bối cảnh. Chỉ cần đọc kỹ tiêu đề và 2 câu đầu, bạn đã nắm 80% ý chính."]},{"h":"Đọc tiêu đề như một lập trình viên","p":["Tiêu đề tin hay dùng thì hiện tại thay cho quá khứ và bỏ mạo từ. Ví dụ \"Gold hits record high as Fed signals cuts\" nghĩa là vàng vừa chạm đỉnh kỷ lục sau khi Fed phát tín hiệu giảm lãi suất. Hãy tìm: ai (chủ thể), làm gì (động từ), vì sao (as, after, on, amid)."]},{"h":"Bộ động từ chuyển động của thị trường","l":["Tăng: rise, climb, jump, surge, rally, edge up (nhích lên)","Giảm: fall, drop, slip, slide, tumble, plunge (lao dốc)","Đi ngang: hold steady, trade flat, little changed","Đạt mốc: hit, reach, touch, break above, fall below"]},{"h":"Quy trình đọc 10 phút","l":["Phút 1 đến 2: đọc tiêu đề và hai câu đầu, nói lại bằng tiếng Việt ý chính.","Phút 3 đến 6: gạch số liệu (giá, phần trăm, mốc thời gian) và tên các bên (Fed, ECB, OPEC).","Phút 7 đến 9: tìm 5 từ mới và ghi cả cụm quanh từ đó.","Phút 10: viết một câu tóm tắt bằng tiếng Anh theo mẫu: X rose/fell because of Y."]},{"h":"Lỗi thường gặp","l":["Tra từng từ lạ: hãy đoán nghĩa theo ngữ cảnh, chỉ tra những từ xuất hiện nhiều lần.","Đọc bản tin quá dài: bắt đầu bằng tin 150 đến 250 từ.","Không ôn lại: lưu các cụm hay vào sổ từ và ôn theo lịch."]}],"tip":"Hôm nay chọn một tin ngắn về vàng hoặc đô la Mỹ, thực hiện đúng quy trình 10 phút và viết một câu tóm tắt.","eng":[["Gold rose as the dollar weakened.","Vàng tăng khi đồng đô la yếu đi."],["Stocks slipped ahead of the Fed decision.","Cổ phiếu giảm nhẹ trước quyết định của Fed."],["Oil held steady after the OPEC meeting.","Dầu đi ngang sau cuộc họp OPEC."]],"v":[["surge","/sɜːrdʒ/","xơ gi","tăng vọt","Prices surged after the news.","Giá tăng vọt sau tin tức."],["plunge","/plʌndʒ/","plân gi","lao dốc","The market plunged on Monday.","Thị trường lao dốc vào thứ Hai."],["rally","/ˈræli/","rá li","đà tăng, hồi phục","Stocks staged a late rally.","Cổ phiếu có đợt hồi phục cuối phiên."],["volatile","/ˈvɑːlətl/","va lờ tồ","biến động mạnh","Gold is volatile this week.","Vàng biến động mạnh tuần này."]]},"g_ielts_listening":{"id":"g_ielts_listening","type":"guide","free":false,"cat":"ielts","t":["IELTS Listening: chiến lược theo từng phần","IELTS Listening: strategy by section"],"mins":9,"intro":"Listening chỉ phát một lần, nên điểm số phụ thuộc vào việc bạn chuẩn bị trước khi nghe, theo dõi được mạch và tránh các bẫy đổi ý. Đây là bộ chiến lược theo từng phần và dạng câu.","sec":[{"h":"Cấu trúc 4 phần","tbl":{"h":["Phần","Nội dung","Đặc điểm"],"r":[["1","Hội thoại hai người trong tình huống đời thường (đặt phòng, đăng ký)","Dễ nhất, nhiều câu điền thông tin: tên, số, ngày"],["2","Một người nói về chủ đề đời thường (giới thiệu địa điểm, dịch vụ)","Hay có bản đồ, sơ đồ, trắc nghiệm"],["3","Hai đến bốn người thảo luận bối cảnh học tập","Có nhiều ý kiến, dễ lẫn người nói"],["4","Một bài giảng học thuật một người nói","Khó nhất, không có giải lao, từ vựng học thuật"]]}},{"h":"Quy trình cho mỗi phần","l":["Trước khi nghe (khoảng 30 giây): đọc lướt câu hỏi, gạch từ khóa, đoán loại thông tin cần điền (số, tên, danh từ).","Khi nghe: theo dõi theo thứ tự câu hỏi. Đáp án luôn xuất hiện lần lượt theo thứ tự trong bài.","Khi bị đổi ý: người nói thường nói một thông tin rồi sửa lại (\"Tuesday, no sorry, Thursday\"). Đáp án là thông tin sau cùng.","Mất một câu thì bỏ ngay, đừng nghĩ lại. Chuyển sang câu kế để không mất cả đoạn.","Cuối bài: có 10 phút chép đáp án sang phiếu, dùng nó để kiểm tra chính tả và số ít số nhiều."]},{"h":"Các dạng câu hỏi và mẹo","tbl":{"h":["Dạng","Mẹo chính"],"r":[["Điền từ (form, note, table)","Xem giới hạn số từ. Điền đúng chính tả và đúng dạng số ít, số nhiều."],["Trắc nghiệm","Đọc cả ba lựa chọn trước. Đáp án thường được nói bằng từ đồng nghĩa."],["Nối thông tin (matching)","Đọc danh sách lựa chọn trước. Chúng thường được nhắc đến lần lượt."],["Bản đồ, sơ đồ","Xác định hướng và vị trí bắt đầu. Học trước từ chỉ hướng: opposite, next to, behind, junction."],["Câu trả lời ngắn","Chỉ cần từ khóa chính, đúng số từ giới hạn."]]}},{"h":"Những bẫy hay gặp","l":["Số và chữ dễ lẫn: 15 và 50, 13 và 30. Luyện nghe số và chép đúng.","Chính tả tên riêng: người đọc sẽ đánh vần, hãy nghe kỹ từng chữ cái.","Từ đồng nghĩa: câu hỏi dùng một từ, bài nghe dùng từ khác. Luyện bằng cách diễn đạt lại câu hỏi.","Lỗi chính tả và số ít số nhiều bị trừ điểm như trả lời sai."]},{"h":"Lịch luyện 4 tuần cho Listening","l":["Tuần 1: chỉ làm Section 1 và 2, chú ý số, tên, địa chỉ.","Tuần 2: thêm Section 3, luyện phân biệt người nói và ý kiến.","Tuần 3: Section 4, nghe bài giảng, tóm tắt từng đoạn bằng tiếng Anh.","Tuần 4: làm cả đề 40 câu có bấm giờ và chữa lỗi theo dạng câu."]}],"tip":"Mỗi ngày nghe chép 5 câu từ một đoạn thi. Lỗi chép sai chính là danh sách bạn cần luyện.","eng":[["Could you spell that, please?","Bạn đánh vần giúp tôi được không?"],["Sorry, I meant Thursday, not Tuesday.","Xin lỗi, ý tôi là thứ Năm, không phải thứ Ba."],["The library is opposite the main entrance.","Thư viện ở đối diện cổng chính."]],"v":[["opposite","/ˈɑːpəzət/","a pờ dít","đối diện","The bank is opposite the station.","Ngân hàng đối diện nhà ga."],["junction","/ˈdʒʌŋkʃn/","giang shần","ngã ba, giao lộ","Turn left at the junction.","Rẽ trái ở ngã ba."],["booking","/ˈbʊkɪŋ/","bú king","việc đặt chỗ","I'd like to make a booking.","Tôi muốn đặt chỗ."],["lecture","/ˈlektʃər/","léc chơ","bài giảng","The lecture was about climate change.","Bài giảng nói về biến đổi khí hậu."]]},"g_ielts_reading":{"id":"g_ielts_reading","type":"guide","free":false,"cat":"ielts","t":["IELTS Reading: quản lý 60 phút và các dạng câu","IELTS Reading: managing 60 minutes and question types"],"mins":9,"intro":"Reading có 3 bài, 40 câu, 60 phút và không có thời gian chép đáp án thêm. Người mất điểm chủ yếu vì quản lý thời gian và vì đọc quá kỹ những chỗ không cần. Mục tiêu là tìm thông tin, không phải đọc hiểu từng chữ.","sec":[{"h":"Phân bổ 60 phút","tbl":{"h":["Bài","Thời gian gợi ý","Ghi chú"],"r":[["Passage 1","khoảng 17 phút","Thường dễ nhất, cố gắng làm nhanh và chắc"],["Passage 2","khoảng 20 phút","Độ khó trung bình"],["Passage 3","khoảng 23 phút","Khó nhất, nhiều dạng nhiều lựa chọn"]]},"p":["Nếu một câu mất quá 1 phút, đánh dấu và bỏ qua rồi quay lại sau. Không để một câu khó lấy mất thời gian của ba câu dễ."]},{"h":"Quy trình 4 bước cho mỗi bài","l":["Đọc câu hỏi trước, gạch từ khóa (tên riêng, số, từ lạ).","Đọc lướt (skim) cả bài trong 1 đến 2 phút để biết cấu trúc: mỗi đoạn nói về gì.","Quét (scan) tìm từ khóa hoặc từ đồng nghĩa của chúng, rồi đọc kỹ quanh chỗ đó.","Kiểm tra giới hạn số từ và chép đáp án đúng chính tả từ bài đọc."]},{"h":"Các dạng câu hỏi chính","tbl":{"h":["Dạng","Cách làm"],"r":[["True, False, Not Given","True: bài nói đúng như vậy. False: bài nói ngược lại. Not Given: bài không đề cập. Đừng dùng kiến thức bên ngoài."],["Yes, No, Not Given","Giống nhưng áp dụng cho ý kiến của tác giả, không phải sự kiện."],["Matching Headings","Đọc đoạn, tóm ý chính bằng 3 từ rồi chọn tiêu đề. Làm sau cùng nếu cần."],["Matching Information","Tìm đoạn chứa thông tin. Một đoạn có thể dùng nhiều lần."],["Completion (điền chỗ trống)","Chú ý giới hạn từ, từ loại, ngữ pháp của chỗ trống."],["Multiple Choice","Gạch loại đáp án sai. Đáp án đúng thường là cách diễn đạt khác của câu trong bài."],["Short answer","Trả lời bằng từ trong bài, đúng số từ giới hạn."]]}},{"h":"Nhận biết đồng nghĩa","p":["Câu hỏi hiếm khi dùng đúng từ trong bài. Hãy luyện diễn đạt lại: \"increase\" có thể thành \"rise\", \"grow\", \"go up\"; \"cause\" thành \"lead to\", \"result in\"."]},{"h":"Lỗi hay gặp","l":["Dùng kiến thức cá nhân thay vì thông tin trong bài, nhất là ở dạng T/F/NG.","Chép sai số ít số nhiều hoặc vượt số từ cho phép.","Đọc từng từ ở đoạn đầu rồi hết giờ ở bài 3. Luôn kiểm soát đồng hồ.","Nhầm giữa False và Not Given. Hỏi: bài có nói ngược lại không, hay không nói gì?"]},{"h":"Lịch luyện 4 tuần cho Reading","l":["Tuần 1: T/F/NG và completion trên Passage 1.","Tuần 2: Matching Headings và Matching Information.","Tuần 3: Passage 2 và 3, tập skim và scan có bấm giờ.","Tuần 4: đề đầy đủ 60 phút, phân tích lỗi theo dạng câu."]}],"tip":"Mỗi ngày đọc một bài báo ngắn (Reuters, BBC) và tập skim trong 1 phút rồi tóm ý chính một câu.","eng":[["The passage does not mention that.","Bài đọc không đề cập điều đó."],["The writer disagrees with this idea.","Tác giả không đồng ý với ý này."],["This paragraph focuses on the causes.","Đoạn này tập trung vào nguyên nhân."]],"v":[["skim","/skɪm/","xkim","đọc lướt lấy ý chính","Skim the passage first.","Hãy đọc lướt bài trước."],["scan","/skæn/","xcan","quét tìm thông tin","Scan for names and dates.","Quét tìm tên và ngày tháng."],["paraphrase","/ˈpærəfreɪz/","pá rờ phrâyz","diễn đạt lại","Try to paraphrase the question.","Hãy thử diễn đạt lại câu hỏi."],["infer","/ɪnˈfɜːr/","in phơ","suy ra","We can infer that prices will rise.","Ta có thể suy ra giá sẽ tăng."]]},"g_ielts_w1":{"id":"g_ielts_w1","type":"guide","free":false,"cat":"ielts","t":["IELTS Writing Task 1: mô tả biểu đồ và viết thư","IELTS Writing Task 1: charts and letters"],"mins":10,"intro":"Task 1 chỉ chiếm khoảng một phần ba điểm Writing nhưng nhiều người mất điểm vì không có phần tổng quan (overview) hoặc mô tả mọi chi tiết thay vì chọn ý chính. Hãy làm đúng cấu trúc và dùng ngôn ngữ xu hướng chính xác.","sec":[{"h":"Cấu trúc 4 đoạn cho Academic Task 1","tbl":{"h":["Đoạn","Nội dung","Độ dài"],"r":[["1. Mở bài","Diễn đạt lại đề bài bằng từ của bạn","1 đến 2 câu"],["2. Overview","Nêu 2 đến 3 xu hướng hoặc điểm nổi bật nhất, không số liệu","2 câu"],["3. Thân bài 1","Nhóm thông tin thứ nhất, kèm số liệu chọn lọc","3 đến 4 câu"],["4. Thân bài 2","Nhóm thông tin thứ hai, so sánh","3 đến 4 câu"]]},"p":["Viết ít nhất 150 từ trong khoảng 20 phút. Đừng liệt kê mọi số liệu: chọn những điểm cao nhất, thấp nhất và thay đổi lớn."]},{"h":"Ngôn ngữ mô tả xu hướng","tbl":{"h":["Ý","Từ và cụm"],"r":[["Tăng","rise, increase, grow, climb, go up"],["Giảm","fall, decrease, decline, drop, go down"],["Mạnh","sharply, dramatically, significantly"],["Nhẹ","slightly, gradually, steadily, modestly"],["Đi ngang","remain stable, stay constant, level off"],["Cao nhất, thấp nhất","peak at, reach a high of, bottom out at"],["So sánh","twice as high as, much lower than, the highest proportion"]]}},{"h":"Ví dụ mở bài và overview","ex":[["The line graph shows how the price of gold changed between 2015 and 2025.","Biểu đồ đường cho thấy giá vàng thay đổi thế nào từ 2015 đến 2025."],["Overall, the price of gold rose steadily over the period, despite a brief fall in 2021.","Nhìn chung, giá vàng tăng đều trong cả giai đoạn, dù có một đợt giảm ngắn năm 2021."]]},{"h":"Viết thư (General Training Task 1)","l":["Xác định mục đích và người nhận: bạn bè (thân mật), cấp trên hoặc công ty (trang trọng).","Mở đầu: nêu lý do viết ngay ở câu đầu. Ví dụ: I am writing to ask about...","Thân thư: có 3 gạch đầu dòng trong đề, mỗi gạch viết một đoạn ngắn.","Kết thư: đề nghị hành động tiếp theo và chào đúng bậc.","Dùng Dear Sir or Madam ... Yours faithfully. Biết tên người nhận: Dear Mr Brown ... Yours sincerely."]},{"h":"Lỗi hay gặp","l":["Không có overview hoặc đặt overview quá muộn.","Đưa ý kiến cá nhân: Task 1 chỉ mô tả, không bàn.","Chép nhầm đơn vị hoặc năm trong biểu đồ.","Viết dưới 150 từ hoặc dùng cấu trúc câu lặp lại."]}],"tip":"Luyện 5 phút mỗi ngày: nhìn một biểu đồ bất kỳ và viết một câu overview. Sau 2 tuần, bạn sẽ tìm ý chính rất nhanh.","eng":[["Overall, the trend was upward.","Nhìn chung, xu hướng là đi lên."],["It peaked at 70 percent in 2020.","Nó đạt đỉnh 70 phần trăm vào năm 2020."],["I am writing to complain about a late delivery.","Tôi viết thư để phàn nàn về việc giao hàng trễ."]],"v":[["overview","/ˈoʊvərvjuː/","âu vờ viu","phần tổng quan","Always write an overview.","Luôn viết phần tổng quan."],["peak","/piːk/","pik","đạt đỉnh","Sales peaked in December.","Doanh số đạt đỉnh vào tháng Mười Hai."],["proportion","/prəˈpɔːrʃn/","prờ po shần","tỷ lệ","A large proportion of people agree.","Một tỷ lệ lớn người đồng ý."],["fluctuate","/ˈflʌktʃueɪt/","phlấc chu ết","dao động","Prices fluctuated during the year.","Giá dao động trong năm."]]},"g_ielts_w2":{"id":"g_ielts_w2","type":"guide","free":false,"cat":"ielts","t":["IELTS Writing Task 2: bố cục, luận điểm và bài mẫu","IELTS Writing Task 2: structure, arguments and a model"],"mins":11,"intro":"Task 2 chiếm khoảng hai phần ba điểm Writing. Bài đạt band cao có ba đặc điểm: trả lời đúng câu hỏi của đề, mỗi đoạn một ý chính được phát triển đủ, và ngôn ngữ chính xác thay vì khoa trương. Bố cục dưới đây dùng được cho hầu hết các dạng đề.","sec":[{"h":"Các dạng đề phổ biến","tbl":{"h":["Dạng","Đề hỏi","Cần làm"],"r":[["Opinion","To what extent do you agree or disagree?","Nêu quan điểm rõ ràng ngay mở bài và bảo vệ nó"],["Discussion","Discuss both views and give your opinion","Trình bày hai phía công bằng rồi nêu ý kiến"],["Advantages and disadvantages","Do the advantages outweigh the disadvantages?","Phân tích cả hai, kết luận bên nào nặng hơn"],["Problem and solution","What are the causes? What can be done?","Mỗi vấn đề một đoạn, giải pháp cụ thể"],["Two part question","Hai câu hỏi trong một đề","Trả lời đủ cả hai, mỗi câu một đoạn"]]}},{"h":"Bố cục 4 đoạn (khoảng 270 đến 300 từ)","tbl":{"h":["Đoạn","Việc cần làm"],"r":[["Mở bài (2 câu)","Diễn đạt lại đề bài, nêu quan điểm hoặc cách bạn sẽ trả lời"],["Thân bài 1 (khoảng 100 từ)","Luận điểm 1, giải thích, ví dụ cụ thể"],["Thân bài 2 (khoảng 100 từ)","Luận điểm 2 hoặc phía đối lập, giải thích, ví dụ"],["Kết bài (2 câu)","Tóm lại quan điểm, không thêm ý mới"]]},"p":["Dành 5 phút lập dàn ý, 30 phút viết, 5 phút kiểm tra. Bài chưa đủ 250 từ sẽ bị trừ điểm."]},{"h":"Công thức phát triển một đoạn thân bài (PEEL)","l":["Point: câu chủ đề nêu luận điểm.","Explain: giải thích vì sao luận điểm đúng.","Example: ví dụ cụ thể (quốc gia, ngành, tình huống), không cần số liệu thật.","Link: nối lại với câu hỏi của đề."]},{"h":"Bài mẫu: mở bài và một thân bài","p":["Đề: Some people think that learning a foreign language should be compulsory in schools. To what extent do you agree or disagree?"],"ex":[["Learning a foreign language has become a common part of school life, and I largely agree that it should be compulsory.","Học ngoại ngữ đã trở thành một phần quen thuộc trong trường học, và tôi phần lớn đồng ý rằng nó nên là môn bắt buộc."],["Firstly, a second language opens doors to better career opportunities. In a global economy, employers value workers who can communicate with clients and partners from different countries.","Thứ nhất, ngoại ngữ mở ra cơ hội nghề nghiệp tốt hơn. Trong nền kinh tế toàn cầu, nhà tuyển dụng đánh giá cao người có thể giao tiếp với khách hàng và đối tác nước ngoài."],["For example, a graduate who speaks English fluently can apply for positions in multinational companies that would otherwise be out of reach.","Ví dụ, một sinh viên tốt nghiệp nói tiếng Anh trôi chảy có thể ứng tuyển vào các công ty đa quốc gia mà nếu không thì khó với tới."],["Therefore, making language classes compulsory gives every student an equal chance to succeed.","Vì vậy, việc đưa ngoại ngữ thành môn bắt buộc mang lại cho mọi học sinh cơ hội thành công công bằng."]]},{"h":"Từ nối thường dùng","tbl":{"h":["Mục đích","Cụm từ"],"r":[["Thêm ý","Furthermore, In addition, Moreover"],["Đối lập","However, On the other hand, Nevertheless"],["Nguyên nhân, kết quả","As a result, Consequently, This leads to"],["Ví dụ","For instance, For example, A case in point is"],["Kết luận","In conclusion, To sum up, Overall"]]},"p":["Đừng lạm dụng từ nối: mỗi đoạn dùng 2 đến 3 cụm là đủ, và chúng phải thật sự nối ý."]},{"h":"Lỗi hay gặp làm mất điểm","l":["Không trả lời đúng câu hỏi: đề hỏi \"to what extent\" mà chỉ nêu hai quan điểm.","Luận điểm chung chung, thiếu ví dụ.","Dùng từ phức tạp nhưng sai ngữ cảnh. Từ đúng và đơn giản tốt hơn từ khó mà sai.","Lỗi mạo từ và số ít số nhiều lặp lại. Dành 2 phút cuối kiểm tra riêng hai lỗi này.","Đoạn kết thêm ý mới."]},{"h":"Kế hoạch luyện 3 tuần","l":["Tuần 1: mỗi ngày viết một mở bài 2 câu cho một đề khác nhau.","Tuần 2: mỗi ngày viết một đoạn thân bài theo PEEL, 10 phút.","Tuần 3: viết trọn bài trong 40 phút, 3 bài mỗi tuần, chấm theo 4 tiêu chí."]}],"tip":"Lấy một đề Task 2 bất kỳ và chỉ lập dàn ý trong 5 phút. Lập dàn ý nhanh là kỹ năng quyết định band.","eng":[["I largely agree with this statement.","Tôi phần lớn đồng ý với nhận định này."],["This leads to a significant increase in costs.","Điều này dẫn đến chi phí tăng đáng kể."],["In conclusion, the benefits outweigh the drawbacks.","Tóm lại, lợi ích lớn hơn hạn chế."]],"v":[["outweigh","/ˌaʊtˈweɪ/","aut guây","nặng hơn, vượt trội hơn","The benefits outweigh the risks.","Lợi ích vượt trội rủi ro."],["drawback","/ˈdrɔːbæk/","dro béc","nhược điểm","One drawback is the high cost.","Một nhược điểm là chi phí cao."],["extent","/ɪkˈstent/","ếch xten","mức độ","To what extent do you agree?","Bạn đồng ý đến mức nào?"],["argument","/ˈɑːrɡjumənt/","ác ghiu mần","luận điểm, lập luận","Your argument needs an example.","Luận điểm của bạn cần một ví dụ."]]},"g_ielts_speaking":{"id":"g_ielts_speaking","type":"guide","free":false,"cat":"ielts","t":["IELTS Speaking: 3 phần và thang 4 bước","IELTS Speaking: 3 parts and the 4 step ladder"],"mins":10,"intro":"Speaking là kỹ năng dễ tiến bộ nhanh nhất nếu bạn luyện đúng cách vì nó phụ thuộc vào thói quen nói thành tiếng. Giám khảo không đánh giá ý tưởng hay, họ đánh giá độ trôi chảy, từ vựng, ngữ pháp và phát âm.","sec":[{"h":"Cấu trúc bài thi","tbl":{"h":["Phần","Thời gian","Nội dung"],"r":[["Part 1","4 đến 5 phút","Câu hỏi quen thuộc về bản thân, công việc, sở thích"],["Part 2","3 đến 4 phút","Một thẻ chủ đề (cue card), chuẩn bị 1 phút, nói 1 đến 2 phút"],["Part 3","4 đến 5 phút","Thảo luận sâu, trừu tượng liên quan chủ đề Part 2"]]}},{"h":"Thang 4 bước cho mọi câu trả lời","l":["Answer: trả lời thẳng câu hỏi trong 1 câu.","Reason: nêu lý do (because, since).","Example: ví dụ cụ thể của bạn (For example, last month...).","Return: nói thêm một chi tiết hoặc hỏi lại để câu trả lời tự nhiên."],"ex":[["Do you enjoy your job? Yes, I do, mostly. I find it rewarding because I help people understand the market. For example, last week I explained gold price moves to a new trader. How about you?","Bạn có thích công việc không? Có, phần lớn là vậy. Tôi thấy nó đáng giá vì giúp mọi người hiểu thị trường. Ví dụ tuần trước tôi giải thích biến động giá vàng cho một trader mới."]]},{"h":"Part 2: khung kể chuyện 5 chặng","l":["Giới thiệu: nêu chủ đề và bối cảnh trong một câu.","Ai, cái gì, khi nào, ở đâu: thông tin chính theo các gạch trên thẻ.","Chi tiết: một câu chuyện nhỏ hoặc mô tả cụ thể.","Cảm xúc: bạn cảm thấy thế nào.","Kết: vì sao nó quan trọng với bạn."],"p":["Dùng 1 phút chuẩn bị để ghi 4 từ khóa, không viết cả câu. Cố nói đủ 1,5 đến 2 phút. Nếu cạn ý, chuyển sang phần cảm xúc."]},{"h":"Part 3: ngôn ngữ để nêu và bảo vệ ý kiến","tbl":{"h":["Mục đích","Cụm từ"],"r":[["Nêu ý kiến","I'd say that..., From my point of view..., As far as I'm concerned..."],["So sánh","Compared with the past..., On the one hand..., on the other hand..."],["Dự đoán","I think it will probably..., It's likely that..."],["Mua thời gian","That's an interesting question, Let me think..."],["Giữ lịch sự khi không đồng ý","I see your point, but..., I'm not so sure about that"]]}},{"h":"Lỗi hay gặp","l":["Trả lời quá ngắn (một câu) khiến giám khảo không đủ dữ liệu để chấm.","Học thuộc câu trả lời: giám khảo nhận ra và có thể hạ điểm.","Im lặng khi suy nghĩ: dùng cụm mua thời gian thay vì im lặng.","Nói nhanh nhưng không rõ: ưu tiên rõ, ngắt hơi đúng chỗ."]},{"h":"Kế hoạch luyện 4 tuần","l":["Tuần 1: Part 1, 5 chủ đề (công việc, nhà ở, thời gian rảnh, đồ ăn, công nghệ), ghi âm mỗi ngày.","Tuần 2: Part 2, 2 thẻ mỗi ngày, dùng khung 5 chặng và bấm giờ.","Tuần 3: Part 3, luyện nêu ý kiến và so sánh quá khứ với hiện tại.","Tuần 4: mô phỏng cả bài 12 phút, nhờ người nghe hoặc tự chấm 4 tiêu chí."]}],"tip":"Mỗi ngày chọn một câu hỏi Part 1 và trả lời đủ 4 bước trong 30 giây, ghi âm và nghe lại.","eng":[["To be honest, I've never thought about that.","Thành thật mà nói, tôi chưa từng nghĩ về điều đó."],["That's a good question. Let me think for a moment.","Câu hỏi hay đấy. Để tôi nghĩ một chút."],["I'd say that it depends on the situation.","Tôi cho rằng điều đó tùy tình huống."]],"v":[["rewarding","/rɪˈwɔːrdɪŋ/","ri uố đinh","đáng giá, mang lại thỏa mãn","Teaching is a rewarding job.","Dạy học là công việc đáng giá."],["entertaining","/ˌentərˈteɪnɪŋ/","en tơ tây ninh","giải trí, thú vị","The show was very entertaining.","Chương trình rất thú vị."],["definitely","/ˈdefɪnətli/","dé phi nợt li","chắc chắn","I'd definitely recommend it.","Tôi chắc chắn sẽ giới thiệu nó."],["as far as I'm concerned","/æz fɑːr æz aɪm kənˈsɜːrnd/","éz pha éz am cần xơn","theo tôi thì","As far as I'm concerned, it's worth it.","Theo tôi thì nó đáng giá."]]},"g_ielts_v_edu":{"id":"g_ielts_v_edu","type":"guide","free":false,"cat":"ielts","t":["Từ vựng IELTS: Giáo dục","IELTS vocabulary: Education"],"mins":8,"intro":"Giáo dục là chủ đề xuất hiện thường xuyên ở cả Writing Task 2 và Speaking. Học mỗi từ kèm cụm đi cùng để dùng được ngay.","sec":[{"h":"Hệ thống và chương trình","v":[["curriculum","/kəˈrɪkjələm/","cờ rích kiờ lầm","chương trình học","The school updated its curriculum.","Trường cập nhật chương trình học."],["compulsory","/kəmˈpʌlsəri/","cầm pấl xờ ri","bắt buộc","English is compulsory in many schools.","Tiếng Anh là môn bắt buộc ở nhiều trường."],["vocational","/voʊˈkeɪʃənl/","vâu kê shờ nồ","thuộc dạy nghề","Vocational training prepares students for jobs.","Đào tạo nghề chuẩn bị cho sinh viên đi làm."],["literacy","/ˈlɪtərəsi/","lí tờ rờ xi","khả năng đọc viết","Literacy rates have improved.","Tỷ lệ biết chữ đã cải thiện."],["qualification","/ˌkwɑːləfɪˈkeɪʃn/","quá lờ phi kê shần","bằng cấp, trình độ","A degree is a useful qualification.","Bằng đại học là một trình độ hữu ích."],["scholarship","/ˈskɑːlərʃɪp/","xca lờ ship","học bổng","She won a scholarship to study abroad.","Cô ấy giành học bổng đi du học."]]},{"h":"Học tập và kết quả","v":[["assignment","/əˈsaɪnmənt/","ờ xai mầnt","bài tập, nhiệm vụ","I have an assignment due on Friday.","Tôi có bài tập hạn vào thứ Sáu."],["tuition","/tuˈɪʃn/","tu í shần","học phí","Tuition costs are rising.","Học phí đang tăng."],["graduate","/ˈɡrædʒuət/","grá giu ợt","người tốt nghiệp","Many graduates struggle to find jobs.","Nhiều sinh viên tốt nghiệp khó tìm việc."],["dropout","/ˈdrɑːpaʊt/","drap aut","người bỏ học","The dropout rate is falling.","Tỷ lệ bỏ học đang giảm."],["academic","/ˌækəˈdemɪk/","ác cờ đé mích","thuộc học thuật","She has strong academic skills.","Cô ấy có kỹ năng học thuật vững."],["peer pressure","/pɪr ˈpreʃər/","pia pré shơ","áp lực từ bạn bè","Teenagers face peer pressure.","Thanh thiếu niên chịu áp lực bạn bè."]]}],"tip":"Chọn 3 từ và viết 3 câu về trường học của chính bạn. Dùng được trong câu của mình mới là học xong.","eng":[["Education should prepare students for real life.","Giáo dục nên chuẩn bị học sinh cho cuộc sống thực."],["Online learning has become more popular.","Học trực tuyến ngày càng phổ biến."]],"v":[]},"g_ielts_v_env":{"id":"g_ielts_v_env","type":"guide","free":false,"cat":"ielts","t":["Từ vựng IELTS: Môi trường","IELTS vocabulary: Environment"],"mins":8,"intro":"Môi trường là chủ đề kinh điển của Writing Task 2. Nhóm từ dưới đây giúp bạn nói về nguyên nhân, hậu quả và giải pháp một cách chính xác.","sec":[{"h":"Vấn đề môi trường","v":[["pollution","/pəˈluːʃn/","pờ lu shần","ô nhiễm","Air pollution is a serious problem.","Ô nhiễm không khí là vấn đề nghiêm trọng."],["emission","/ɪˈmɪʃn/","i mí shần","khí thải","Cars produce harmful emissions.","Xe hơi thải ra khí độc hại."],["deforestation","/diːˌfɔːrɪˈsteɪʃn/","di pho rí xtê shần","nạn phá rừng","Deforestation destroys habitats.","Phá rừng hủy hoại môi trường sống."],["landfill","/ˈlændfɪl/","lend phil","bãi chôn rác","Most waste ends up in landfill.","Phần lớn rác thải kết thúc ở bãi chôn."],["climate change","/ˈklaɪmət tʃeɪndʒ/","clai mịt chêin","biến đổi khí hậu","Climate change affects farming.","Biến đổi khí hậu ảnh hưởng nông nghiệp."],["endangered","/ɪnˈdeɪndʒərd/","in đên giờd","có nguy cơ tuyệt chủng","Many species are endangered.","Nhiều loài đang có nguy cơ tuyệt chủng."]]},{"h":"Giải pháp","v":[["renewable","/rɪˈnuːəbl/","ri nu ờ bồ","tái tạo được","Solar is a renewable energy source.","Mặt trời là nguồn năng lượng tái tạo."],["sustainable","/səˈsteɪnəbl/","xờ xtê nờ bồ","bền vững","We need sustainable transport.","Chúng ta cần giao thông bền vững."],["conservation","/ˌkɑːnsərˈveɪʃn/","can xơ vê shần","sự bảo tồn","Wildlife conservation needs funding.","Bảo tồn động vật hoang dã cần kinh phí."],["biodiversity","/ˌbaɪoʊdaɪˈvɜːrsəti/","bai âu đai vơ xờ ti","đa dạng sinh học","Forests protect biodiversity.","Rừng bảo vệ đa dạng sinh học."],["carbon footprint","/ˈkɑːrbən ˈfʊtprɪnt/","ca bần phút print","dấu chân carbon","Flying increases your carbon footprint.","Đi máy bay làm tăng dấu chân carbon."],["fossil fuel","/ˈfɑːsl ˈfjuːəl/","pha xồ phiu ồ","nhiên liệu hóa thạch","We should reduce fossil fuel use.","Chúng ta nên giảm dùng nhiên liệu hóa thạch."]]}],"tip":"Với mỗi nguyên nhân bạn học, hãy học luôn một giải pháp tương ứng. Task 2 dạng problem and solution cần cả hai.","eng":[["Governments should invest in renewable energy.","Chính phủ nên đầu tư vào năng lượng tái tạo."],["Individuals can reduce their carbon footprint.","Cá nhân có thể giảm dấu chân carbon."]],"v":[]},"g_ielts_v_tech":{"id":"g_ielts_v_tech","type":"guide","free":false,"cat":"ielts","t":["Từ vựng IELTS: Công nghệ","IELTS vocabulary: Technology"],"mins":8,"intro":"Công nghệ liên quan đến công việc, giáo dục, quan hệ xã hội và riêng tư. Nắm các từ dưới đây, bạn có thể tham gia hầu hết chủ đề này.","sec":[{"h":"Công nghệ và đổi mới","v":[["innovation","/ˌɪnəˈveɪʃn/","i nờ vê shần","sự đổi mới","Innovation drives economic growth.","Đổi mới thúc đẩy tăng trưởng kinh tế."],["automation","/ˌɔːtəˈmeɪʃn/","o tờ mê shần","tự động hóa","Automation may replace some jobs.","Tự động hóa có thể thay thế một số việc làm."],["breakthrough","/ˈbreɪkθruː/","brêik thru","bước đột phá","It was a medical breakthrough.","Đó là một bước đột phá y học."],["algorithm","/ˈælɡərɪðəm/","ál gờ rí đầm","thuật toán","Algorithms decide what we see online.","Thuật toán quyết định những gì ta thấy trên mạng."],["artificial intelligence","/ˌɑːrtɪˈfɪʃl ɪnˈtelɪdʒəns/","a ti phí shồ in tê lí giầnx","trí tuệ nhân tạo","Artificial intelligence is changing work.","Trí tuệ nhân tạo đang thay đổi công việc."],["device","/dɪˈvaɪs/","đi vaix","thiết bị","Everyone carries a smart device.","Ai cũng mang theo một thiết bị thông minh."]]},{"h":"Xã hội và rủi ro","v":[["privacy","/ˈpraɪvəsi/","prai vờ xi","quyền riêng tư","Online privacy is a growing concern.","Quyền riêng tư trực tuyến là mối quan ngại ngày càng lớn."],["cybersecurity","/ˌsaɪbərsɪˈkjʊrəti/","xai bơ xi kiu rờ ti","an ninh mạng","Banks invest heavily in cybersecurity.","Các ngân hàng đầu tư mạnh cho an ninh mạng."],["addiction","/əˈdɪkʃn/","ờ đíc shần","sự nghiện","Phone addiction affects sleep.","Nghiện điện thoại ảnh hưởng giấc ngủ."],["digital","/ˈdɪdʒɪtl/","đi gi tồ","kỹ thuật số","Digital skills are in demand.","Kỹ năng số đang được cần nhiều."],["remote work","/rɪˈmoʊt wɜːrk/","ri mâu guơk","làm việc từ xa","Remote work saves commuting time.","Làm việc từ xa tiết kiệm thời gian đi lại."],["online platform","/ˈɑːnlaɪn ˈplætfɔːrm/","an lain plát phom","nền tảng trực tuyến","Students use an online platform.","Sinh viên dùng một nền tảng trực tuyến."]]}],"tip":"Tập nêu hai mặt của mỗi công nghệ: một lợi ích và một rủi ro. Cấu trúc này rất cần cho dạng đề Discussion.","eng":[["Technology has made communication faster.","Công nghệ làm giao tiếp nhanh hơn."],["However, it raises concerns about privacy.","Tuy nhiên, nó làm dấy lên lo ngại về quyền riêng tư."]],"v":[]},"g_ielts_v_soc":{"id":"g_ielts_v_soc","type":"guide","free":false,"cat":"ielts","t":["Từ vựng IELTS: Sức khỏe, công việc, xã hội","IELTS vocabulary: Health, work and society"],"mins":8,"intro":"Nhóm chủ đề này gồm sức khỏe, việc làm và bất bình đẳng, rất hay gặp trong Speaking Part 3 và Task 2.","sec":[{"h":"Sức khỏe","v":[["obesity","/oʊˈbiːsəti/","âu bi xờ ti","béo phì","Obesity is linked to diet.","Béo phì liên quan đến chế độ ăn."],["sedentary","/ˈsedənteri/","xé đần te ri","ít vận động","A sedentary lifestyle harms health.","Lối sống ít vận động gây hại sức khỏe."],["balanced diet","/ˈbælənst ˈdaɪət/","bá lần xt đai ợt","chế độ ăn cân bằng","A balanced diet includes vegetables.","Chế độ ăn cân bằng có rau xanh."],["mental health","/ˈmentl helθ/","men tồ helth","sức khỏe tinh thần","Mental health deserves more attention.","Sức khỏe tinh thần đáng được quan tâm hơn."]]},{"h":"Công việc","v":[["workload","/ˈwɜːrkloʊd/","guơk lâud","khối lượng công việc","Her workload is very heavy.","Khối lượng công việc của cô ấy rất nặng."],["productivity","/ˌproʊdʌkˈtɪvəti/","prâu đắc tí vờ ti","năng suất","Rest can improve productivity.","Nghỉ ngơi có thể cải thiện năng suất."],["salary","/ˈsæləri/","xá lờ ri","lương","He negotiated a higher salary.","Anh ấy đàm phán được mức lương cao hơn."],["unemployment","/ˌʌnɪmˈplɔɪmənt/","an im ploi mầnt","thất nghiệp","Unemployment affects young people.","Thất nghiệp ảnh hưởng người trẻ."]]},{"h":"Xã hội","v":[["inequality","/ˌɪnɪˈkwɑːləti/","in i qua lờ ti","bất bình đẳng","Income inequality is growing.","Bất bình đẳng thu nhập đang tăng."],["welfare","/ˈwelfer/","guel phe","phúc lợi","The government provides welfare support.","Chính phủ cung cấp hỗ trợ phúc lợi."],["urbanization","/ˌɜːrbənəˈzeɪʃn/","ơ bờ nờ zê shần","đô thị hóa","Urbanization changes how we live.","Đô thị hóa thay đổi cách ta sống."],["work life balance","/wɜːrk laɪf ˈbæləns/","guơk lai phờ bá lầnx","cân bằng công việc và cuộc sống","I value work life balance.","Tôi coi trọng sự cân bằng công việc và cuộc sống."]]}],"tip":"Chọn một chủ đề bạn quan tâm (ví dụ làm việc từ xa) và viết 5 câu dùng ít nhất 5 từ ở trên.","eng":[["A good balance between work and life improves productivity.","Sự cân bằng tốt giữa công việc và cuộc sống cải thiện năng suất."],["Governments should reduce income inequality.","Chính phủ nên giảm bất bình đẳng thu nhập."]],"v":[]},"d_terms":{"id":"d_terms","free":false,"lvl":"B1","mins":3,"topic":"nego","t":["Thương lượng điều khoản thanh toán","Negotiating payment terms"],"r":[["Bên mua (bạn)","Buyer"],["Nhà cung cấp","Supplier"]],"ctx":["Nhà cung cấp muốn thanh toán trước toàn bộ. Bạn muốn chia đợt và có thời gian kiểm tra.","The supplier wants full payment upfront. You want installments and time to check the work."],"tag":["Thanh toán","Chia đợt"],"turns":[["A","Before we sign, I would like to go over the payment terms.","Trước khi ký, tôi muốn xem lại điều khoản thanh toán."],["B","Sure. Our standard is one hundred percent upfront.","Được. Quy định chuẩn của chúng tôi là trả trước một trăm phần trăm."],["A","That is difficult for us. We usually pay in two installments.","Điều đó khó cho chúng tôi. Thường chúng tôi trả làm hai đợt."],["B","Why two installments?","Vì sao lại hai đợt?"],["A","It lowers our risk. We pay half now and half after delivery.","Nó giảm rủi ro cho chúng tôi. Trả một nửa bây giờ và một nửa sau khi giao."],["B","I can accept sixty percent now and forty percent on delivery.","Tôi chấp nhận sáu mươi phần trăm bây giờ và bốn mươi phần trăm khi giao."],["A","Could we do fifty fifty, and I confirm the payment within seven days?","Ta chia năm mươi năm mươi được không, và tôi xác nhận thanh toán trong bảy ngày?"],["B","If you pay within seven days, I can agree to fifty fifty.","Nếu chị thanh toán trong bảy ngày, tôi đồng ý chia năm mươi năm mươi."],["A","Great. Let us also add a clause for a refund if the delivery is late.","Tốt. Ta cũng thêm một điều khoản hoàn tiền nếu giao trễ."],["B","That is fair. I will ask our legal team to update the contract.","Hợp lý. Tôi sẽ nhờ bên pháp lý cập nhật hợp đồng."]],"key":[["I would like to go over the payment terms.","Tôi muốn xem lại điều khoản thanh toán."],["It lowers our risk.","Nó giảm rủi ro cho chúng tôi."],["Could we do fifty fifty?","Ta chia năm mươi năm mươi được không?"],["Let us add a refund clause.","Ta thêm điều khoản hoàn tiền."]],"w":[["installment","/ɪnˈstɔːlmənt/","in xtố mần","đợt thanh toán","We pay in two installments.","Chúng tôi trả làm hai đợt."],["upfront","/ʌpˈfrʌnt/","ấp phrần","trả trước","The fee is paid upfront.","Phí được trả trước."],["delivery","/dɪˈlɪvəri/","đi li vờ ri","giao hàng, bàn giao","Payment is due on delivery.","Thanh toán đến hạn khi bàn giao."],["clause","/klɔːz/","clo","điều khoản trong hợp đồng","Add a clause about late fees.","Thêm điều khoản về phí trễ hạn."],["refund","/ˈriːfʌnd/","ri phần","hoàn tiền","We offer a full refund.","Chúng tôi hoàn tiền đầy đủ."]],"type":"dlg","cat":"dlg"},"d_deadline":{"id":"d_deadline","free":false,"lvl":"B1","mins":3,"topic":"nego","t":["Từ chối hạn chót quá gấp","Pushing back on a tight deadline"],"r":[["Trưởng nhóm (bạn)","Team lead"],["Quản lý","Manager"]],"ctx":["Quản lý muốn bàn giao vào thứ Sáu. Bạn cần thêm thời gian nhưng muốn giữ quan hệ tốt.","Your manager wants delivery by Friday. You need more time but want to keep the relationship strong."],"tag":["Hạn chót","Nói không lịch sự"],"turns":[["A","Thanks for meeting me. I want to talk about the Friday deadline.","Cảm ơn anh đã gặp tôi. Tôi muốn nói về hạn chót thứ Sáu."],["B","Is there a problem?","Có vấn đề gì không?"],["A","I am worried about quality. If we rush, we may miss important errors.","Tôi lo về chất lượng. Nếu gấp, ta có thể bỏ sót lỗi quan trọng."],["B","The client expects it this week.","Khách hàng mong nhận trong tuần này."],["A","I understand. Here is what I can do. I can send a first version on Friday.","Tôi hiểu. Đây là điều tôi làm được. Tôi gửi bản đầu tiên vào thứ Sáu."],["B","And the final version?","Còn bản cuối?"],["A","The final version by next Wednesday, after we test everything.","Bản cuối vào thứ Tư tuần sau, sau khi ta kiểm tra xong mọi thứ."],["B","That is a bit late, but a first version helps.","Hơi muộn, nhưng có bản đầu thì cũng ổn."],["A","Thank you. I will send daily updates, so you always know where we are.","Cảm ơn anh. Tôi sẽ gửi cập nhật hằng ngày để anh luôn biết tiến độ."],["B","Good. Let us go with that plan.","Tốt. Ta theo kế hoạch đó."]],"key":[["I am worried about quality.","Tôi lo về chất lượng."],["Here is what I can do.","Đây là điều tôi có thể làm."],["I will send daily updates.","Tôi sẽ gửi cập nhật hằng ngày."],["Let us go with that plan.","Ta theo kế hoạch đó."]],"w":[["deadline","/ˈdedlaɪn/","đét lai","hạn chót","The deadline is Friday.","Hạn chót là thứ Sáu."],["rush","/rʌʃ/","rấs","làm vội, gấp","Do not rush the final check.","Đừng làm vội bước kiểm tra cuối."],["version","/ˈvɜːrʒn/","vơ giần","phiên bản","I will send the first version.","Tôi sẽ gửi phiên bản đầu."],["update","/ˈʌpdeɪt/","áp đêt","bản cập nhật","Please send me an update.","Vui lòng gửi tôi cập nhật."],["quality","/ˈkwɑːləti/","qua lờ ti","chất lượng","Quality matters most.","Chất lượng quan trọng nhất."]],"type":"dlg","cat":"dlg"},"d_walk":{"id":"d_walk","free":false,"lvl":"B2","mins":4,"topic":"nego","t":["Từ chối hợp đồng độc quyền","Declining an exclusive deal politely"],"r":[["Bạn","You"],["Đối tác","Partner"]],"ctx":["Đối tác muốn bạn chỉ làm việc với họ. Bạn từ chối nhưng đề xuất phương án khác.","A partner wants you to work only with them. You decline but offer an alternative."],"tag":["Độc quyền","Phương án thay thế"],"turns":[["A","Thank you for the proposal. I have read it carefully.","Cảm ơn anh vì đề xuất. Tôi đã đọc kỹ."],["B","What do you think about the exclusivity clause?","Chị nghĩ sao về điều khoản độc quyền?"],["A","To be honest, I cannot agree to exclusivity right now.","Thành thật mà nói, lúc này tôi không thể đồng ý độc quyền."],["B","May I ask why?","Tôi hỏi lý do được không?"],["A","My business depends on several partners. Exclusivity would put it at risk.","Công việc của tôi dựa vào nhiều đối tác. Độc quyền sẽ đặt nó vào rủi ro."],["B","We offer higher rates in return.","Chúng tôi đưa mức giá cao hơn để đổi lại."],["A","I appreciate that. What if we agree on a priority arrangement instead?","Tôi cảm kích điều đó. Nếu ta thỏa thuận ưu tiên thay cho độc quyền thì sao?"],["B","What would that look like?","Nó sẽ như thế nào?"],["A","You get the first chance on all new clients, and I keep my other partners.","Anh được ưu tiên đầu tiên với mọi khách mới, và tôi giữ các đối tác khác."],["B","Let me discuss it internally. I cannot promise anything.","Để tôi bàn nội bộ. Tôi chưa thể hứa gì."],["A","Of course. If it does not work, I hope we can still stay in touch.","Tất nhiên. Nếu không được, tôi mong ta vẫn giữ liên lạc."]],"key":[["To be honest, I cannot agree to that.","Thành thật mà nói, tôi không thể đồng ý."],["What if we agree on this instead?","Nếu ta thỏa thuận cái này thì sao?"],["I appreciate that, but","Tôi cảm kích điều đó, nhưng"],["I hope we can still stay in touch.","Tôi mong ta vẫn giữ liên lạc."]],"w":[["exclusivity","/ˌekskluːˈsɪvəti/","éc xờ clu xí vờ ti","tính độc quyền","The contract requires exclusivity.","Hợp đồng yêu cầu độc quyền."],["proposal","/prəˈpoʊzl/","prờ pô dồ","đề xuất","I will review your proposal.","Tôi sẽ xem đề xuất của anh."],["priority","/praɪˈɔːrəti/","prai ó rờ ti","sự ưu tiên","You get priority access.","Anh được quyền truy cập ưu tiên."],["arrangement","/əˈreɪndʒmənt/","ờ rêin dợt mần","thỏa thuận, sắp xếp","This arrangement works for both sides.","Thỏa thuận này hợp với cả hai bên."],["internally","/ɪnˈtɜːrnəli/","in tơ nờ li","nội bộ","We will discuss it internally.","Chúng tôi sẽ bàn nội bộ."]],"type":"dlg","cat":"dlg"},"d_share":{"id":"d_share","free":false,"lvl":"B2","mins":4,"topic":"nego","t":["Thương lượng chia doanh thu với đối tác con","Negotiating a revenue share"],"r":[["Bạn","You"],["Đối tác con","Sub partner"]],"ctx":["Một đối tác nhỏ muốn tỷ lệ chia cao hơn. Bạn dùng mốc doanh số để đàm phán.","A smaller partner wants a bigger share. You use sales targets to negotiate."],"tag":["Chia doanh thu","Mốc doanh số"],"turns":[["A","Thanks for joining the call. Let us talk about the revenue share.","Cảm ơn bạn đã tham gia cuộc gọi. Ta nói về tỷ lệ chia doanh thu nhé."],["B","I would like forty percent instead of thirty.","Tôi muốn bốn mươi phần trăm thay vì ba mươi."],["A","I see. Can you tell me your expected monthly volume?","Tôi hiểu. Bạn cho biết khối lượng hằng tháng dự kiến được không?"],["B","About two hundred lots, and growing.","Khoảng hai trăm lot, và đang tăng."],["A","At that level, thirty percent is our standard rate.","Ở mức đó, ba mươi phần trăm là tỷ lệ chuẩn của chúng tôi."],["B","Then it is hard for me to stay motivated.","Vậy tôi khó giữ động lực."],["A","I hear you. What if we use a tiered structure?","Tôi hiểu. Nếu ta dùng cấu trúc theo bậc thì sao?"],["B","How would that work?","Nó vận hành thế nào?"],["A","Thirty percent up to three hundred lots, and thirty five percent above that.","Ba mươi phần trăm đến ba trăm lot, và ba mươi lăm phần trăm cho phần vượt."],["B","So I earn more when I grow.","Vậy tôi kiếm nhiều hơn khi tôi phát triển."],["A","Exactly. It rewards growth, and it protects our margin.","Chính xác. Nó thưởng cho tăng trưởng và bảo vệ biên lợi nhuận của chúng tôi."],["B","That is fair. Let us put it in the agreement.","Hợp lý. Ta ghi vào thỏa thuận."]],"key":[["Can you tell me your expected volume?","Bạn cho biết khối lượng dự kiến được không?"],["I hear you. What if we try this?","Tôi hiểu. Nếu ta thử cách này thì sao?"],["It rewards growth.","Nó thưởng cho tăng trưởng."],["Let us put it in the agreement.","Ta ghi vào thỏa thuận."]],"w":[["revenue","/ˈrevənuː/","rê vờ nu","doanh thu","Revenue grew ten percent.","Doanh thu tăng mười phần trăm."],["tiered","/tɪrd/","tia","theo bậc, nhiều tầng","We use a tiered rate.","Chúng tôi dùng mức theo bậc."],["margin","/ˈmɑːrdʒɪn/","ma dịn","biên lợi nhuận","Our margin is small.","Biên lợi nhuận của chúng tôi nhỏ."],["motivated","/ˈmoʊtɪveɪtɪd/","mô ti vê tịt","có động lực","I feel motivated to grow.","Tôi thấy có động lực phát triển."],["reward","/rɪˈwɔːrd/","ri uố","thưởng, khen thưởng","We reward top performers.","Chúng tôi thưởng người làm tốt nhất."]],"type":"dlg","cat":"dlg"},"d_strength":{"id":"d_strength","free":false,"lvl":"B1","mins":3,"topic":"interview","t":["Điểm mạnh và điểm yếu","Strengths and weaknesses"],"r":[["Nhà tuyển dụng","Interviewer"],["Bạn","You"]],"ctx":["Câu hỏi kinh điển: điểm mạnh và điểm yếu. Trả lời trung thực, kèm cách bạn cải thiện.","The classic question. Answer honestly and show how you improve."],"tag":["Phỏng vấn","Điểm mạnh"],"turns":[["A","What would you say is your greatest strength?","Bạn cho rằng điểm mạnh lớn nhất của mình là gì?"],["B","I am very consistent. I publish content and follow up with clients every single day.","Tôi rất đều đặn. Tôi đăng nội dung và chăm sóc khách hàng mỗi ngày."],["A","Can you give me an example?","Bạn cho tôi một ví dụ được không?"],["B","Yes. For ninety days I posted every morning, and my audience doubled.","Được. Trong chín mươi ngày tôi đăng mỗi sáng, và lượng người theo dõi tăng gấp đôi."],["A","And what is a weakness?","Còn điểm yếu là gì?"],["B","I sometimes take on too many tasks because I want to help everyone.","Đôi khi tôi nhận quá nhiều việc vì muốn giúp mọi người."],["A","How do you handle that?","Bạn xử lý điều đó thế nào?"],["B","I now plan my week on Monday and I say no to low priority tasks.","Giờ tôi lên kế hoạch tuần vào thứ Hai và từ chối việc ít ưu tiên."],["A","That sounds mature. Thank you for being honest.","Nghe rất trưởng thành. Cảm ơn bạn đã trung thực."]],"key":[["My greatest strength is consistency.","Điểm mạnh nhất của tôi là sự đều đặn."],["For example, last quarter I","Ví dụ, quý trước tôi"],["I sometimes take on too many tasks.","Đôi khi tôi nhận quá nhiều việc."],["I now plan my week on Monday.","Giờ tôi lên kế hoạch tuần vào thứ Hai."]],"w":[["strength","/streŋkθ/","xtrengk th","điểm mạnh","Communication is my strength.","Giao tiếp là điểm mạnh của tôi."],["weakness","/ˈwiːknəs/","uík nịt","điểm yếu","My weakness is saying no.","Điểm yếu của tôi là khó nói không."],["consistent","/kənˈsɪstənt/","cần xí xần","đều đặn, nhất quán","She is consistent and reliable.","Cô ấy đều đặn và đáng tin."],["audience","/ˈɔːdiəns/","ó đi ần","khán giả, người theo dõi","Our audience is growing.","Lượng người theo dõi đang tăng."],["mature","/məˈtʃʊr/","mờ chua","trưởng thành","That is a mature answer.","Đó là câu trả lời trưởng thành."]],"type":"dlg","cat":"dlg"},"d_salary":{"id":"d_salary","free":false,"lvl":"B2","mins":4,"topic":"interview","t":["Trao đổi mức lương mong muốn","Discussing salary expectations"],"r":[["Nhà tuyển dụng","Recruiter"],["Bạn","You"]],"ctx":["Nhà tuyển dụng hỏi mức lương mong muốn. Bạn đưa khoảng giá dựa trên giá trị mình mang lại.","The recruiter asks about salary. You give a range based on the value you bring."],"tag":["Lương","Thương lượng"],"turns":[["A","We would like to make you an offer. What are your salary expectations?","Chúng tôi muốn đưa ra đề nghị. Mức lương bạn mong muốn là bao nhiêu?"],["B","Thank you. Based on my experience and the results I deliver, I am looking for a range of three to four thousand dollars a month.","Cảm ơn. Dựa trên kinh nghiệm và kết quả tôi mang lại, tôi mong khoảng từ ba đến bốn nghìn đô mỗi tháng."],["A","Our budget is closer to three thousand.","Ngân sách của chúng tôi gần ba nghìn hơn."],["B","I understand. Is there flexibility if I reach my targets?","Tôi hiểu. Có linh hoạt nào nếu tôi đạt mục tiêu không?"],["A","We offer a quarterly bonus based on performance.","Chúng tôi có thưởng quý theo hiệu suất."],["B","That is helpful. What would the bonus look like for a strong quarter?","Điều đó hữu ích. Thưởng sẽ ra sao cho một quý tốt?"],["A","Up to twenty percent of your base salary.","Tối đa hai mươi phần trăm lương cơ bản."],["B","If we set the base at three thousand five hundred, I can accept the bonus structure.","Nếu lương cơ bản đặt ở ba nghìn năm trăm, tôi chấp nhận cơ cấu thưởng."],["A","Let me take that to the team and come back to you.","Để tôi trao đổi với nhóm rồi phản hồi bạn."],["B","Of course. I am excited about this role and I look forward to your reply.","Tất nhiên. Tôi rất hào hứng với vị trí này và mong phản hồi của anh chị."]],"key":[["I am looking for a range of","Tôi mong mức khoảng"],["Is there flexibility if I reach my targets?","Có linh hoạt nếu tôi đạt mục tiêu không?"],["I can accept that structure.","Tôi chấp nhận cơ cấu đó."],["I look forward to your reply.","Tôi mong phản hồi của anh chị."]],"w":[["salary","/ˈsæləri/","xe lờ ri","lương","What is the salary range?","Khoảng lương là bao nhiêu?"],["expectation","/ˌekspekˈteɪʃn/","éc xpéc tê sần","kỳ vọng","I have clear expectations.","Tôi có kỳ vọng rõ ràng."],["flexibility","/ˌfleksəˈbɪləti/","phléc xờ bí lờ ti","sự linh hoạt","We value flexibility.","Chúng tôi coi trọng sự linh hoạt."],["bonus","/ˈboʊnəs/","bô nợt","tiền thưởng","The bonus is paid quarterly.","Tiền thưởng trả theo quý."],["base","/beɪs/","bêis","mức cơ bản","Is that the base salary?","Đó là lương cơ bản phải không?"]],"type":"dlg","cat":"dlg"},"d_meet":{"id":"d_meet","free":false,"lvl":"B1","mins":3,"topic":"meeting","t":["Ngắt lời lịch sự và hỏi lại trong cuộc họp","Interrupting politely in an online meeting"],"r":[["Bạn","You"],["Đồng nghiệp","Colleague"]],"ctx":["Họp online với đối tác nước ngoài. Bạn chưa theo kịp và cần hỏi lại, xin nói chậm lại mà không bị thất lễ.","An online meeting with foreign partners. You lost the thread and need to ask politely."],"tag":["Họp online","Hỏi lại"],"turns":[["B","So, as I was saying, the onboarding flow needs a full redesign before launch.","Như tôi đang nói, quy trình đăng ký cần thiết kế lại hoàn toàn trước khi ra mắt."],["A","Sorry to interrupt. Could you say that last part again?","Xin lỗi vì ngắt lời. Anh nhắc lại phần cuối được không?"],["B","Sure. The sign up process is too long, so users leave.","Được. Quy trình đăng ký quá dài nên người dùng bỏ đi."],["A","Got it. When you say redesign, do you mean the design or the full process?","Hiểu rồi. Khi nói thiết kế lại, anh muốn nói giao diện hay toàn bộ quy trình?"],["B","The full process. We want to remove three steps.","Toàn bộ quy trình. Chúng tôi muốn bỏ ba bước."],["A","Could you speak a little slower? I want to take notes.","Anh nói chậm lại một chút được không? Tôi muốn ghi chú."],["B","No problem. I will slow down.","Không vấn đề. Tôi sẽ nói chậm lại."],["A","Let me summarize to make sure I understand. We shorten sign up by three steps.","Để tôi tóm tắt cho chắc là hiểu đúng. Ta rút ngắn đăng ký ba bước."],["B","Exactly. Can you share the timeline by Thursday?","Chính xác. Chị gửi lịch trình trước thứ Năm được không?"],["A","Yes, I will send it by Wednesday evening.","Được, tôi sẽ gửi vào chiều tối thứ Tư."]],"key":[["Sorry to interrupt. Could you say that again?","Xin lỗi ngắt lời. Anh nhắc lại được không?"],["When you say redesign, do you mean","Khi anh nói thiết kế lại, ý anh là"],["Could you speak a little slower?","Anh nói chậm lại một chút được không?"],["Let me summarize to make sure I understand.","Để tôi tóm tắt cho chắc là hiểu đúng."]],"w":[["interrupt","/ˌɪntəˈrʌpt/","in tờ rấp","ngắt lời","Sorry to interrupt.","Xin lỗi vì ngắt lời."],["redesign","/ˌriːdɪˈzaɪn/","ri đi zai","thiết kế lại","We need to redesign the page.","Chúng ta cần thiết kế lại trang."],["summarize","/ˈsʌməraɪz/","xấm mờ raiz","tóm tắt","Let me summarize the plan.","Để tôi tóm tắt kế hoạch."],["timeline","/ˈtaɪmlaɪn/","taim lai","lịch trình, tiến độ","Please share the timeline.","Vui lòng chia sẻ lịch trình."],["launch","/lɔːntʃ/","lonch","ra mắt","The launch is next month.","Đợt ra mắt vào tháng sau."]],"type":"dlg","cat":"dlg"},"d_call":{"id":"d_call","free":false,"lvl":"B1","mins":3,"topic":"meeting","t":["Gọi điện hỗ trợ xử lý sự cố tài khoản","A support call about an account issue"],"r":[["Bạn","You"],["Nhân viên hỗ trợ","Support agent"]],"ctx":["Một lệnh rút tiền của khách bị treo. Bạn gọi hỗ trợ và cần diễn đạt rõ ràng.","A client withdrawal is stuck. You call support and need to be clear and calm."],"tag":["Gọi điện","Sự cố"],"turns":[["B","Thank you for calling support. How can I help you today?","Cảm ơn đã gọi hỗ trợ. Hôm nay tôi giúp gì được cho chị?"],["A","Hello. I am calling about a withdrawal that has been pending for three days.","Xin chào. Tôi gọi về một lệnh rút tiền đã chờ xử lý ba ngày."],["B","May I have the account number, please?","Cho tôi xin số tài khoản được không?"],["A","Of course. It is one two three four five six.","Được. Số là một hai ba bốn năm sáu."],["B","Thank you. I can see the request. It is waiting for verification.","Cảm ơn. Tôi thấy yêu cầu. Nó đang chờ xác minh."],["A","What document do you need from the client?","Anh cần giấy tờ gì từ khách hàng?"],["B","A clear photo of the ID and a recent proof of address.","Ảnh rõ của giấy tờ tùy thân và giấy xác nhận địa chỉ gần đây."],["A","Understood. If I send them today, how long will it take?","Đã hiểu. Nếu hôm nay tôi gửi, mất bao lâu?"],["B","Usually within one business day.","Thường trong vòng một ngày làm việc."],["A","Could you send me a confirmation email with the reference number?","Anh gửi tôi email xác nhận kèm mã tham chiếu được không?"],["B","Certainly. You will get it in a few minutes.","Chắc chắn. Chị sẽ nhận trong vài phút."]],"key":[["I am calling about a withdrawal.","Tôi gọi về một lệnh rút tiền."],["What document do you need?","Anh cần giấy tờ gì?"],["How long will it take?","Mất bao lâu?"],["Could you send me a confirmation email?","Anh gửi email xác nhận được không?"]],"w":[["withdrawal","/wɪðˈdrɔːəl/","uýđ dro ồ","rút tiền","The withdrawal is pending.","Lệnh rút tiền đang chờ xử lý."],["pending","/ˈpendɪŋ/","pén đinh","đang chờ xử lý","The request is still pending.","Yêu cầu vẫn đang chờ."],["verification","/ˌverəfɪˈkeɪʃn/","vê rờ phi kê sần","xác minh","We need identity verification.","Chúng tôi cần xác minh danh tính."],["proof","/pruːf/","pruf","bằng chứng, giấy xác nhận","Send a proof of address.","Gửi giấy xác nhận địa chỉ."],["reference","/ˈrefrəns/","réc phrần","mã tham chiếu","Please quote the reference number.","Vui lòng nêu mã tham chiếu."]],"type":"dlg","cat":"dlg"},"d_network":{"id":"d_network","free":false,"lvl":"B1","mins":3,"topic":"meeting","t":["Trò chuyện làm quen ở sự kiện","Small talk at a networking event"],"r":[["Bạn","You"],["Người mới quen","New contact"]],"ctx":["Bạn gặp một người ở sự kiện giao dịch quốc tế. Mở chuyện, hỏi thăm, trao đổi liên lạc.","You meet someone at an international trading event. Start a chat, ask about them and exchange contacts."],"tag":["Networking","Small talk"],"turns":[["A","Hi, I am Joy. Is this your first time at this event?","Chào, tôi là Joy. Đây là lần đầu bạn đến sự kiện này phải không?"],["B","Hi Joy, I am Daniel. Actually, I come every year.","Chào Joy, tôi là Daniel. Thật ra năm nào tôi cũng đến."],["A","Nice to meet you. What do you do?","Rất vui được gặp. Bạn làm nghề gì?"],["B","I run a small fund in Singapore. And you?","Tôi điều hành một quỹ nhỏ ở Singapore. Còn bạn?"],["A","I work with traders in Vietnam and I create educational content.","Tôi làm việc với các nhà giao dịch ở Việt Nam và tạo nội dung giáo dục."],["B","That sounds interesting. What topics do you cover?","Nghe thú vị đấy. Bạn viết về chủ đề nào?"],["A","Mostly gold and risk management, in simple language.","Chủ yếu là vàng và quản trị rủi ro, bằng ngôn ngữ đơn giản."],["B","We should talk more. Are you free for coffee tomorrow?","Ta nên nói chuyện thêm. Mai bạn rảnh uống cà phê không?"],["A","I would love that. What time works for you?","Tôi rất muốn. Mấy giờ thì bạn tiện?"],["B","Ten o'clock at the lobby. Let me give you my card.","Mười giờ ở sảnh. Để tôi đưa bạn danh thiếp."],["A","Thank you. I will message you tonight so you have my number.","Cảm ơn. Tối nay tôi sẽ nhắn bạn để bạn có số của tôi."]],"key":[["Is this your first time at this event?","Đây là lần đầu bạn đến sự kiện này phải không?"],["What do you do?","Bạn làm nghề gì?"],["Are you free for coffee tomorrow?","Mai bạn rảnh uống cà phê không?"],["I will message you tonight.","Tối nay tôi sẽ nhắn bạn."]],"w":[["event","/ɪˈvent/","i vent","sự kiện","I enjoy this event every year.","Năm nào tôi cũng thích sự kiện này."],["fund","/fʌnd/","phần","quỹ","He manages a small fund.","Anh ấy quản lý một quỹ nhỏ."],["educational","/ˌedʒuˈkeɪʃənl/","e du kê sần nồ","mang tính giáo dục","We create educational content.","Chúng tôi tạo nội dung giáo dục."],["lobby","/ˈlɑːbi/","la bi","sảnh","Meet me in the lobby.","Gặp tôi ở sảnh nhé."],["contact","/ˈkɑːntækt/","can tec","liên lạc, người quen","Let us stay in contact.","Hãy giữ liên lạc."]],"type":"dlg","cat":"dlg"},"n2":{"id":"n2","free":false,"mins":8,"t":["Bài 2: Mở đầu và neo giá","Lesson 2: Opening and anchoring"],"intro":"Con số đầu tiên trên bàn đàm phán thường kéo cả cuộc trò chuyện về phía nó. Đó là hiệu ứng neo giá (anchoring). Bài này dạy cách mở đầu thân thiện, rồi nói con số đầu tiên một cách tự tin và có lý do.","sec":[{"h":"Mở đầu để tạo thiện cảm","p":["Hai phút đầu quyết định không khí. Hỏi thăm ngắn, nêu mục tiêu chung, rồi mới vào số."],"ex":[["Thanks for making time today.","Cảm ơn anh chị đã dành thời gian hôm nay."],["I would like us to find something that works for both sides.","Tôi muốn ta tìm ra điều tốt cho cả hai bên."],["Shall we start with the {item}?","Ta bắt đầu từ {item} nhé?"]]},{"h":"Neo giá đúng cách","p":["Người nói con số đầu tiên thường có lợi thế, miễn là bạn đã chuẩn bị. Mở cao hơn mục tiêu nhưng vẫn có thể giải thích được. Mở quá vô lý sẽ làm mất uy tín.","Sau khi nói con số, hãy im lặng. Đừng vội giải thích hay giảm giá. Im lặng ba đến năm giây là một công cụ."],"l":["Nói con số rõ ràng, giọng chậm, không xin lỗi.","Gắn con số với giá trị, không chỉ với chi phí.","Dùng khoảng giá thay vì một con số nếu bạn chưa chắc.","Im lặng và để họ phản hồi trước."],"ex":[["My price for the {item} is {ask}.","Giá của tôi cho {item} là {ask}."],["That includes everything we discussed.","Mức đó đã gồm mọi thứ ta bàn."],["Based on the results we deliver, the range is between {floor} and {ask}.","Dựa trên kết quả chúng tôi mang lại, khoảng giá từ {floor} đến {ask}."]]},{"h":"Cụm từ nên tránh","p":["Những cụm làm yếu neo của bạn:"],"tbl":{"h":["Tránh","Thay bằng","Vì sao"],"r":[["I think maybe around {ask}","My price is {ask}","Nói chắc chắn hơn"],["Sorry, it is a bit expensive","Here is the value you get","Không xin lỗi vì giá"],["Can you pay {ask}?","The investment is {ask}","Nói như một thông tin, không phải lời xin"]]}}],"tip":"Viết ra câu mở đầu của bạn, đọc to ba lần với giọng chậm, rồi ghi âm và nghe lại.","dlg":{"ctx":["Buổi gặp đầu tiên về {item}. Bạn mở đầu và nêu giá.","The first meeting about the {item}. You open and state your price."],"r":[["Bạn","You"],["Khách hàng","Client"]],"turns":[["A","Thanks for making time today. I would like us to find something that works for both sides.","Cảm ơn anh chị đã dành thời gian. Tôi muốn ta tìm ra điều tốt cho cả hai bên."],["B","Sure. Let us start with the {item}.","Được. Ta bắt đầu từ {item}."],["A","Before I give a number, may I ask what you need most?","Trước khi nêu số, tôi hỏi anh chị cần điều gì nhất được không?"],["B","We need it done well, and we must decide by {deadline}.","Chúng tôi cần làm thật tốt, và phải quyết định trước {deadline}."],["A","Understood. My price for the {item} is {ask}.","Đã hiểu. Giá của tôi cho {item} là {ask}."],["B","...","..."],["A","That includes everything we discussed, and I can meet your timeline.","Mức đó đã gồm mọi thứ ta bàn, và tôi đáp ứng được mốc thời gian của anh chị."],["B","That is higher than we expected. Why is it priced this way?","Cao hơn dự kiến. Vì sao giá như vậy?"],["A","Because of the results we deliver and the support you get after the start.","Vì kết quả chúng tôi mang lại và hỗ trợ bạn nhận được sau khi bắt đầu."],["B","I see. Let me think about how that compares with our budget.","Tôi hiểu. Để tôi cân nhắc so với ngân sách."]]},"key":[["My price for the {item} is {ask}.","Giá của tôi cho {item} là {ask}."],["That includes everything we discussed.","Mức đó đã gồm mọi thứ ta bàn."],["May I ask what you need most?","Tôi hỏi anh chị cần điều gì nhất được không?"],["The investment is {ask}.","Mức đầu tư là {ask}."]],"w":[["anchor","/ˈæŋkər/","eng cờ","neo, con số đầu tiên","The first number is the anchor.","Con số đầu tiên là cái neo."],["justify","/ˈdʒʌstɪfaɪ/","chấs ti phai","giải thích, chứng minh hợp lý","I can justify this price.","Tôi giải thích được mức giá này."],["range","/reɪndʒ/","rêin","khoảng giá","The range is wide.","Khoảng giá khá rộng."],["opening","/ˈoʊpnɪŋ/","ốp nình","lời mở đầu, mức mở đầu","Prepare a strong opening.","Hãy chuẩn bị lời mở đầu mạnh."],["rapport","/ræˈpɔːr/","re po","sự thân thiện, tin cậy","Build rapport first.","Hãy tạo thiện cảm trước."]],"type":"ncl","cat":"ncl"},"n3":{"id":"n3","free":false,"mins":8,"t":["Bài 3: Xử lý phản đối","Lesson 3: Handling objections"],"intro":"Nghe câu 'đắt quá' không có nghĩa là họ từ chối. Thường đó là lời mời đàm phán. Bài này dạy bốn bước: ghi nhận, hỏi lại, đưa giá trị, đề xuất.","sec":[{"h":"Bốn bước xử lý phản đối","p":["Bước một: ghi nhận cảm xúc để họ thấy được lắng nghe. Bước hai: hỏi để hiểu lý do thật. Bước ba: nhắc giá trị bằng một ví dụ cụ thể. Bước bốn: đề xuất một hướng đi tiếp theo."],"tbl":{"h":["Bước","English","Câu mẫu"],"r":[["1. Ghi nhận","Acknowledge","I understand, and that is a fair concern."],["2. Hỏi lại","Clarify","When you say it is expensive, compared to what?"],["3. Đưa giá trị","Show value","Here is what you get that others do not offer."],["4. Đề xuất","Propose","What if we adjust the scope instead?"]]}},{"h":"Ba phản đối phổ biến","p":["Mỗi phản đối có một cách trả lời riêng."],"ex":[["It is too expensive.","Quá đắt."],["Compared to what? Let me show you what is included in the {item}.","So với cái gì? Để tôi cho thấy {item} gồm những gì."],["I need to think about it.","Tôi cần suy nghĩ."],["Of course. What is the main thing you want to think through?","Tất nhiên. Điều chính anh chị muốn cân nhắc là gì?"],["Your competitor is cheaper.","Đối thủ của anh rẻ hơn."],["That may be true. Let us look at what is different in the results.","Có thể đúng. Ta xem kết quả khác nhau ở chỗ nào."]]},{"h":"Đừng giảm giá ngay","p":["Giảm giá ngay khi nghe phản đối dạy khách rằng giá của bạn vốn có thể thương lượng không lý do. Hãy tìm lý do trước, rồi đổi bằng giá trị hoặc điều kiện."],"l":["Hỏi ít nhất một câu trước khi trả lời.","Nhắc một kết quả cụ thể thay vì nói chung chung.","Nếu phải nhượng bộ, đổi bằng thứ gì đó (bài 4)."]}],"tip":"Chọn phản đối bạn hay gặp nhất, viết câu trả lời bốn bước, rồi đóng vai bên dưới.","dlg":{"ctx":["Khách thấy {item} quá đắt. Bạn xử lý mà không giảm giá vội.","The client says the {item} is too expensive. You handle it without cutting the price too soon."],"r":[["Bạn","You"],["Khách hàng","Client"]],"turns":[["B","Honestly, {ask} for the {item} is too expensive for us.","Thành thật mà nói, {ask} cho {item} là quá đắt với chúng tôi."],["A","I understand, and that is a fair concern.","Tôi hiểu, và đó là một băn khoăn hợp lý."],["B","Our budget is closer to {counter}.","Ngân sách của chúng tôi gần {counter} hơn."],["A","May I ask, compared to what do you see it as expensive?","Tôi hỏi một chút, anh chị thấy đắt so với điều gì?"],["B","Another provider quoted us less.","Một bên khác báo giá thấp hơn."],["A","That may be true. Can I show you what is different in the results?","Có thể đúng. Tôi cho anh chị xem kết quả khác nhau ở đâu được không?"],["B","Go ahead.","Mời bạn."],["A","With us you get support after the start, and that is what protects your outcome.","Với chúng tôi, anh chị được hỗ trợ sau khi bắt đầu, và đó là điều bảo vệ kết quả của anh chị."],["B","That is useful. But the number is still a problem.","Hữu ích đấy. Nhưng con số vẫn là vấn đề."],["A","What if we look at the scope together instead of only the price?","Nếu ta cùng xem phạm vi công việc thay vì chỉ xem giá thì sao?"],["B","Okay, let us try that.","Được, ta thử cách đó."]]},"key":[["I understand, and that is a fair concern.","Tôi hiểu, và đó là băn khoăn hợp lý."],["Compared to what?","So với điều gì?"],["Can I show you what is different?","Tôi cho anh chị xem điểm khác biệt được không?"],["What if we look at the scope together?","Nếu ta cùng xem phạm vi thì sao?"]],"w":[["objection","/əbˈdʒekʃn/","ớp chéc sần","sự phản đối","I can handle any objection.","Tôi xử lý được mọi phản đối."],["concern","/kənˈsɜːrn/","cần sơn","mối băn khoăn","That is a valid concern.","Đó là băn khoăn có cơ sở."],["clarify","/ˈklerəfaɪ/","cle rờ phai","làm rõ","Let me clarify the question.","Để tôi làm rõ câu hỏi."],["competitor","/kəmˈpetɪtər/","cầm pê ti tờ","đối thủ cạnh tranh","Our competitor is cheaper.","Đối thủ của chúng tôi rẻ hơn."],["scope","/skoʊp/","xcôp","phạm vi công việc","We can change the scope.","Ta có thể đổi phạm vi."]],"type":"ncl","cat":"ncl"},"n4":{"id":"n4","free":false,"mins":8,"t":["Bài 4: Nhượng bộ có điều kiện","Lesson 4: Conditional concessions"],"intro":"Nhượng bộ không phải là thua. Nhượng bộ có điều kiện là cách đổi qua đổi lại để cả hai cùng thấy mình thắng. Quy tắc vàng: không cho đi thứ gì mà không nhận lại thứ gì.","sec":[{"h":"Công thức nếu thì","p":["Công thức: Nếu bạn đồng ý với X, thì tôi có thể làm Y. Câu này giữ quyền kiểm soát vì nhượng bộ chỉ có hiệu lực khi họ đưa ra thứ bạn cần."],"ex":[["If you agree to {commit}, I can include {extra}.","Nếu anh chị đồng ý {commit}, tôi có thể gồm thêm {extra}."],["I can move on the price if we can move on the timeline.","Tôi có thể linh hoạt về giá nếu ta linh hoạt về thời gian."],["That works, as long as we confirm it in writing.","Được, miễn là ta xác nhận bằng văn bản."]]},{"h":"Cho đi thứ rẻ với bạn, quý với họ","p":["Chuẩn bị sẵn danh sách thứ bạn có thể cho đi mà ít tốn kém, và danh sách thứ bạn cần nhận lại."],"tbl":{"h":["Bạn có thể cho","Bạn cần nhận lại"],"r":[["{extra}","{commit}"],["Thời gian linh hoạt hơn","Thanh toán sớm hơn"],["Thêm hỗ trợ","Giới thiệu khách hàng khác"]]}},{"h":"Nhượng bộ nhỏ dần","p":["Mỗi lần nhượng bộ nên nhỏ hơn lần trước. Điều đó báo hiệu bạn đang gần mức thấp nhất. Đừng nhượng bộ hai lần liên tiếp mà không đổi lại gì."],"l":["Lần một: nhượng bộ vừa phải, kèm điều kiện.","Lần hai: nhỏ hơn, kèm điều kiện.","Lần ba: rất nhỏ, và nói rằng đó là mức cuối cùng.","Gói nhiều điều khoản lại thành một đề nghị thay vì từng điều lẻ."]}],"tip":"Lập bảng hai cột: thứ tôi có thể cho và thứ tôi cần nhận. Mỗi dòng bên trái phải ghép với một dòng bên phải.","dlg":{"ctx":["Hai bên gần nhau về {item}. Bạn nhượng bộ có điều kiện.","You are close on the {item}. You make a conditional concession."],"r":[["Bạn","You"],["Khách hàng","Client"]],"turns":[["B","We like the {item}, but we still need a better price.","Chúng tôi thích {item}, nhưng vẫn cần giá tốt hơn."],["A","I hear you. What price did you have in mind?","Tôi hiểu. Anh chị đang nghĩ mức giá nào?"],["B","Closer to {counter}.","Gần {counter} hơn."],["A","I cannot go that low, but I can be flexible if you can be flexible too.","Tôi không thể thấp như vậy, nhưng tôi linh hoạt nếu anh chị cũng linh hoạt."],["B","What do you mean?","Ý bạn là sao?"],["A","If you agree to {commit}, I can offer {target}.","Nếu anh chị đồng ý {commit}, tôi có thể đưa mức {target}."],["B","That is still above our number. Can you include {extra}?","Vẫn cao hơn số của chúng tôi. Bạn gồm thêm {extra} được không?"],["A","I can include {extra}, but then I need the decision by {deadline}.","Tôi gồm thêm {extra} được, nhưng khi đó tôi cần quyết định trước {deadline}."],["B","That is reasonable.","Hợp lý."],["A","Great. So the package is {commit}, {target}, and {extra}.","Tốt. Vậy gói gồm {commit}, {target}, và {extra}."],["B","Yes, that works for us.","Vâng, như vậy ổn với chúng tôi."]]},"key":[["If you agree to {commit}, I can offer {target}.","Nếu anh chị đồng ý {commit}, tôi đưa mức {target}."],["I can be flexible if you can be flexible too.","Tôi linh hoạt nếu anh chị cũng linh hoạt."],["I can include {extra}, but I need the decision by {deadline}.","Tôi gồm thêm {extra}, nhưng cần quyết định trước {deadline}."],["So the package is","Vậy gói gồm"]],"w":[["concession","/kənˈseʃn/","cần xé sần","sự nhượng bộ","We made a small concession.","Chúng tôi nhượng bộ một chút."],["condition","/kənˈdɪʃn/","cần đí sần","điều kiện","I accept on one condition.","Tôi đồng ý với một điều kiện."],["trade off","/ˈtreɪd ɔːf/","trêid óp","đánh đổi","Every deal has a trade off.","Thỏa thuận nào cũng có đánh đổi."],["package","/ˈpækɪdʒ/","pe kịch","gói đề nghị","Let me offer a package.","Để tôi đưa một gói đề nghị."],["flexible","/ˈfleksəbl/","phléc xờ bồ","linh hoạt","We can be flexible on timing.","Chúng tôi linh hoạt về thời gian."]],"type":"ncl","cat":"ncl"},"n5":{"id":"n5","free":false,"mins":8,"t":["Bài 5: Chốt và xác nhận bằng văn bản","Lesson 5: Closing and confirming in writing"],"intro":"Thỏa thuận chưa xong cho đến khi cả hai hiểu giống nhau và có chữ trên giấy. Bài này dạy cách tóm tắt, chốt bước tiếp theo và viết email xác nhận.","sec":[{"h":"Tóm tắt trước khi chốt","p":["Trước khi kết thúc, nhắc lại những điều đã đồng ý bằng lời của bạn. Việc này bắt lỗi hiểu nhầm ngay lúc còn sửa được."],"ex":[["Let me summarize what we agreed.","Để tôi tóm tắt những gì đã thống nhất."],["So the {item} is {target}, with {extra}, confirmed by {deadline}.","Vậy {item} là {target}, kèm {extra}, xác nhận trước {deadline}."],["Did I miss anything?","Tôi có bỏ sót gì không?"]]},{"h":"Chốt bước tiếp theo","p":["Mỗi bước tiếp theo cần ba thứ: ai làm, làm gì, trước khi nào."],"tbl":{"h":["Ai","Làm gì","Trước khi nào"],"r":[["Tôi","Gửi email xác nhận và điều khoản","Hôm nay"],["Bạn","Ký và gửi lại","{deadline}"],["Cả hai","Họp khởi động","Tuần sau"]]}},{"h":"Email xác nhận","p":["Gửi email trong vòng hai mươi bốn giờ. Giữ ngắn, rõ, liệt kê từng điều khoản."],"ex":[["Subject: Confirmation of our agreement","Tiêu đề: Xác nhận thỏa thuận của chúng ta"],["Hi, thank you for the productive conversation today.","Xin chào, cảm ơn vì cuộc trao đổi hiệu quả hôm nay."],["As discussed, the {item} is {target}, including {extra}.","Như đã bàn, {item} là {target}, gồm {extra}."],["Please reply to confirm by {deadline}.","Vui lòng trả lời để xác nhận trước {deadline}."],["I look forward to working with you.","Tôi mong được làm việc cùng anh chị."]]}],"tip":"Sau cuộc đàm phán thật tiếp theo, gửi email xác nhận trong vòng hai mươi bốn giờ, dùng khung bên trên.","dlg":{"ctx":["Cuối cuộc họp về {item}. Bạn tóm tắt và chốt bước tiếp theo.","At the end of the meeting about the {item}. You summarize and set next steps."],"r":[["Bạn","You"],["Khách hàng","Client"]],"turns":[["A","This was a productive conversation. Let me summarize what we agreed.","Đây là cuộc trao đổi hiệu quả. Để tôi tóm tắt những gì đã thống nhất."],["B","Please do.","Mời bạn."],["A","The {item} is {target}, with {extra}, based on {commit}.","{item} là {target}, kèm {extra}, dựa trên {commit}."],["B","That is correct.","Đúng vậy."],["A","I will send a confirmation email with the terms today.","Hôm nay tôi sẽ gửi email xác nhận kèm điều khoản."],["B","And what do you need from us?","Còn bạn cần gì từ chúng tôi?"],["A","Please review and reply to confirm by {deadline}.","Vui lòng xem lại và trả lời xác nhận trước {deadline}."],["B","We will. Is there anything else we should prepare?","Chúng tôi sẽ làm. Còn gì chúng tôi nên chuẩn bị không?"],["A","Just the signed document. Then we can schedule the kickoff.","Chỉ cần văn bản đã ký. Sau đó ta lên lịch khởi động."],["B","Great. Thank you for your flexibility.","Tuyệt. Cảm ơn sự linh hoạt của bạn."],["A","Thank you as well. I look forward to working with you.","Tôi cũng cảm ơn. Tôi mong được làm việc cùng anh chị."]]},"key":[["Let me summarize what we agreed.","Để tôi tóm tắt những gì đã thống nhất."],["Did I miss anything?","Tôi có bỏ sót gì không?"],["Please reply to confirm by {deadline}.","Vui lòng trả lời xác nhận trước {deadline}."],["I look forward to working with you.","Tôi mong được làm việc cùng anh chị."]],"w":[["confirm","/kənˈfɜːrm/","cần phơm","xác nhận","Please confirm by email.","Vui lòng xác nhận bằng email."],["agreement","/əˈɡriːmənt/","ờ gri mần","thỏa thuận","We reached an agreement.","Chúng tôi đã đạt thỏa thuận."],["milestone","/ˈmaɪlstoʊn/","mai xtôn","mốc quan trọng","The first milestone is Friday.","Mốc đầu tiên là thứ Sáu."],["kickoff","/ˈkɪkɔːf/","kích óp","buổi khởi động","We have a kickoff meeting.","Chúng tôi có buổi họp khởi động."],["productive","/prəˈdʌktɪv/","prờ dắc tịp","hiệu quả","It was a productive meeting.","Đó là cuộc họp hiệu quả."]],"type":"ncl","cat":"ncl"}};
const PLANS={"7":{days:7,price:29000},"30":{days:37,price:69000},"365":{days:395,price:468000},"life":{days:36500,price:1490000}};
const RD0={"7":7,"30":30,"365":365,"life":36500};/* ngày gốc khi đổi tín dụng, không gồm ngày tặng */
const ACCOUNT="9897999979";
const H={"Content-Type":"application/json","Cache-Control":"no-store","Access-Control-Allow-Origin":"*"};
const json=(o,s)=>new Response(JSON.stringify(o),{status:s||200,headers:H});
const today=()=>new Date(Date.now()+7*36e5).toISOString().slice(0,10);
const addDays=(d,n)=>{const x=new Date(d+"T00:00:00Z");x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
const hvName=n=>"HV"+String(n).padStart(4,"0");
function same(a,b){if(typeof a!=="string"||typeof b!=="string"||a.length!==b.length)return false;let r=0;for(let i=0;i<a.length;i++)r|=a.charCodeAt(i)^b.charCodeAt(i);return r===0}
const EMAIL=/^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,}$/;
let ready=false;
async function init(DB){
 if(ready)return;
 await DB.batch([
  DB.prepare("CREATE TABLE IF NOT EXISTS members(hv INTEGER PRIMARY KEY AUTOINCREMENT,code TEXT UNIQUE NOT NULL,email TEXT,plan TEXT,exp TEXT,total INTEGER DEFAULT 0,first_at INTEGER,last_at INTEGER,note TEXT)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS payments(tx TEXT PRIMARY KEY,code TEXT,amount INTEGER,plan TEXT,at INTEGER,status TEXT,why TEXT,content TEXT)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS emails(code TEXT PRIMARY KEY,email TEXT,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,email TEXT UNIQUE NOT NULL,salt TEXT,hash TEXT,created INTEGER,last INTEGER,fails INTEGER DEFAULT 0,lock INTEGER DEFAULT 0)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS sessions(tok TEXT PRIMARY KEY,uid INTEGER,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS sync(uid INTEGER PRIMARY KEY,data TEXT,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS resets(email TEXT PRIMARY KEY,code TEXT,exp INTEGER,tries INTEGER DEFAULT 0)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT,at INTEGER,day TEXT,sid TEXT,name TEXT,p TEXT,nat TEXT,src TEXT)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS ev_day ON events(day,name)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fb(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,text TEXT,at INTEGER,status TEXT DEFAULT 'pending',ipk TEXT)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS aff(uid INTEGER PRIMARY KEY,ref TEXT UNIQUE NOT NULL,mode TEXT DEFAULT 'cash',bank TEXT,acct TEXT,holder TEXT,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS refs(code TEXT PRIMARY KEY,ref TEXT NOT NULL,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS commissions(id INTEGER PRIMARY KEY AUTOINCREMENT,tx TEXT UNIQUE,ref TEXT NOT NULL,code TEXT,amount INTEGER,comm INTEGER,rate REAL,at INTEGER,status TEXT DEFAULT 'pending',paid_at INTEGER)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS cm_ref ON commissions(ref,status)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS redeems(id INTEGER PRIMARY KEY AUTOINCREMENT,ref TEXT NOT NULL,plan TEXT,amount INTEGER,days INTEGER,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS payouts(id INTEGER PRIMARY KEY AUTOINCREMENT,ref TEXT NOT NULL,amount INTEGER,at INTEGER,note TEXT)")
 ]);
 ready=true}
/* ghi nhận một lần trả tiền cho mã code; trả về {hv,exp} */
async function credit(DB,code,days,plan,amount,note){
 const now=Date.now();
 let m=await DB.prepare("SELECT hv,exp,email FROM members WHERE code=?").bind(code).first();
 if(!m){await DB.prepare("INSERT OR IGNORE INTO members(code,plan,total,first_at,last_at) VALUES(?,?,0,?,?)").bind(code,plan,now,now).run();
  m=await DB.prepare("SELECT hv,exp,email FROM members WHERE code=?").bind(code).first()}
 const base=m.exp&&m.exp>=today()?m.exp:today(),exp=addDays(base,days);
 let email=m.email;
 if(!email){const e=await DB.prepare("SELECT email FROM emails WHERE code=?").bind(code).first();if(e)email=e.email}
 await DB.prepare("UPDATE members SET exp=?,plan=?,total=total+?,last_at=?,email=COALESCE(email,?),note=COALESCE(?,note) WHERE code=?").bind(exp,plan,amount||0,now,email||null,note||null,code).run();
 return{hv:m.hv,exp}}
async function sepay(req,env){
 const want=String(env.SEPAY_KEY||"").trim(),got=String(req.headers.get("Authorization")||"").replace(/^\s*(apikey|bearer)\s+/i,"").trim();
 if(!want||!same(got,want))return json({success:false,error:"unauthorized"},401);
 if(!env.DB)return json({success:false,error:"no_db"},500);
 await init(env.DB);
 let p;try{p=await req.json()}catch(e){return json({success:false,error:"bad_json"},400)}
 if(p.transferType!=="in")return json({success:true});
 if(p.accountNumber&&String(p.accountNumber)!==ACCOUNT)return json({success:true});
 const tx=String(p.id),txt=(String(p.content||"")+" "+String(p.description||"")).slice(0,300),amount=Number(p.transferAmount)||0;
 const old=await env.DB.prepare("SELECT status FROM payments WHERE tx=?").bind(tx).first();
 if(old&&old.status==="ok")return json({success:true});
 const m0=/English\s*(?:(7|30|365)\s*day|(life))\s*([A-Za-z0-9]{6})/i.exec(txt),m=m0&&[m0[0],m0[1]||"life",m0[3]];
 const put=(status,why,code,plan)=>env.DB.prepare("INSERT OR REPLACE INTO payments(tx,code,amount,plan,at,status,why,content) VALUES(?,?,?,?,?,?,?,?)").bind(tx,code||null,amount,plan||null,Date.now(),status,why||null,txt).run();
 if(await trSepay(env,tx,txt,amount,put))return json({success:true});
 if(!m){await put("unmatched","no_code");return json({success:true})}
 const plan=PLANS[m[1]],price=Number(env["PRICE_"+m[1]])||plan.price,code=m[2].toUpperCase();
 if(amount<price){await put("unmatched","low_amount:"+price,code,m[1]);return json({success:true})}
 if(m[1]==="life"&&(await lifeLeft(env.DB,env))<=0){await put("unmatched","sold_out",code,"life");return json({success:true})}
 await put("new",null,code,m[1]);
 await credit(env.DB,code,plan.days,m[1],amount);
 await env.DB.prepare("UPDATE payments SET status='ok' WHERE tx=?").bind(tx).run();
 try{await affCommission(env,tx,code,Math.min(amount,price))}catch(e){}
 return json({success:true})}


/* ===== v21: suất trọn đời, thẻ quốc tế, quốc gia, thử thách, đội nhóm ===== */
async function lifeLeft(DB,env){const mx=Number(env.FOUND_MAX)||500;const r=await DB.prepare("SELECT COUNT(*) n FROM payments WHERE plan='life' AND status='ok'").first();return Math.max(0,mx-((r&&r.n)||0))}
async function foundingApi(req,env){if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);const mx=Number(env.FOUND_MAX)||500;return json({ok:true,max:mx,left:await lifeLeft(env.DB,env)})}
async function geoApi(req){const cc=String((req.cf&&req.cf.country)||"").toUpperCase();return json({ok:true,cc:/^[A-Z]{2}$/.test(cc)?cc:""})}
const LS_MIN={"30":250,"365":1500,"life":3500};
async function lsHook(req,env){
 const secret=String(env.LS_SECRET||"").trim();if(!secret)return json({ok:false,error:"off"},503);
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const raw=await req.text();if(raw.length>200000)return json({ok:false,error:"big"},413);
 const key=await crypto.subtle.importKey("raw",TE.encode(secret),{name:"HMAC",hash:"SHA-256"},false,["sign"]);
 const mac=hex(await crypto.subtle.sign("HMAC",key,TE.encode(raw)));
 if(!same(mac,String(req.headers.get("X-Signature")||"").trim().toLowerCase()))return json({ok:false,error:"sig"},401);
 let b;try{b=JSON.parse(raw)}catch(e){return json({ok:false,error:"bad_json"},400)}
 const ev=String((b.meta&&b.meta.event_name)||req.headers.get("X-Event-Name")||""),d=b.data||{},a=d.attributes||{},cu=(b.meta&&b.meta.custom_data)||{};
 const tx="ls_"+String(d.id||"");
 if(ev==="order_refunded"){await env.DB.prepare("UPDATE payments SET status='refunded' WHERE tx=?").bind(tx).run();return json({ok:true,refunded:true})}
 if(ev!=="order_created")return json({ok:true,ignored:ev});
 if(a.status&&a.status!=="paid")return json({ok:true,ignored:a.status});
 const code=String(cu.code||"").toUpperCase(),pk=String(cu.plan||""),cents=Number(a.total_usd!=null?a.total_usd:(a.currency==="USD"?a.total:0))||0;
 const old=await env.DB.prepare("SELECT status FROM payments WHERE tx=?").bind(tx).first();if(old&&old.status==="ok")return json({ok:true,dup:true});
 const put=(status,why)=>env.DB.prepare("INSERT OR REPLACE INTO payments(tx,code,amount,plan,at,status,why,content) VALUES(?,?,?,?,?,?,?,?)").bind(tx,/^[A-Z0-9]{6}$/.test(code)?code:null,Math.round(cents*2.5e2),PLANS[pk]?pk:null,Date.now(),status,why||null,("LS card USD "+(cents/100)).slice(0,300)).run();
 if(!/^[A-Z0-9]{6}$/.test(code)||!PLANS[pk]){await put("unmatched","no_code_or_plan");return json({ok:true})}
 if(cents<(LS_MIN[pk]||1e9)){await put("unmatched","low_amount");return json({ok:true})}
 if(pk==="life"&&(await lifeLeft(env.DB,env))<=0){await put("unmatched","sold_out");return json({ok:true})}
 await put("new","card");
 const plan=PLANS[pk];
 await credit(env.DB,code,plan.days,pk,plan.price,"card USD "+(cents/100));
 await env.DB.prepare("UPDATE payments SET status='ok',amount=? WHERE tx=?").bind(plan.price,tx).run();
 try{await affCommission(env,tx,code,plan.price)}catch(e){}
 const em=a.user_email&&EMAIL.test(String(a.user_email))?String(a.user_email).toLowerCase():"";if(em)try{await attach(env.DB,code,em)}catch(e){}
 return json({ok:true})}
let chalReady=false;
async function chalInit(DB){if(chalReady)return;await DB.batch([DB.prepare("CREATE TABLE IF NOT EXISTS fchal(uid INTEGER,d INTEGER,PRIMARY KEY(uid,d))"),DB.prepare("CREATE TABLE IF NOT EXISTS fchalc(uid INTEGER PRIMARY KEY,at INTEGER,days INTEGER)"),DB.prepare("CREATE TABLE IF NOT EXISTS fteam(id INTEGER PRIMARY KEY AUTOINCREMENT,at INTEGER,name TEXT,org TEXT,size INTEGER,email TEXT,tg TEXT,note TEXT,st TEXT DEFAULT 'new')")]);chalReady=true}
const chDay=()=>Math.floor((Date.now()+7*36e5)/864e5);
const CHAL_NEED=30,CHAL_WIN=45,CHAL_BONUS=7;
async function chalCount(DB,uid){const r=await DB.prepare("SELECT COUNT(*) n FROM fchal WHERE uid=? AND d>?").bind(uid,chDay()-CHAL_WIN).first();return(r&&r.n)||0}
async function chalApi(req,env,url){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);await chalInit(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 const p=url.pathname.replace("/api/chal/","");
 if(p==="ping"&&req.method==="POST"){await env.DB.prepare("INSERT OR IGNORE INTO fchal(uid,d) VALUES(?,?)").bind(u.id,chDay()).run();return json({ok:true,n:await chalCount(env.DB,u.id)})}
 if(p==="state"&&req.method==="GET"){const c=await env.DB.prepare("SELECT at FROM fchalc WHERE uid=?").bind(u.id).first();return json({ok:true,n:await chalCount(env.DB,u.id),need:CHAL_NEED,bonus:CHAL_BONUS,claimed:!!c})}
 if(p==="claim"&&req.method==="POST"){
  const b=await readJSON(req)||{};
  if((await chalCount(env.DB,u.id))<CHAL_NEED)return json({ok:false,error:"not_yet"});
  const c=await env.DB.prepare("SELECT at FROM fchalc WHERE uid=?").bind(u.id).first();if(c)return json({ok:false,error:"claimed"});
  let code=null;const m=await env.DB.prepare("SELECT code FROM members WHERE email=? OR code IN (SELECT code FROM emails WHERE email=?) ORDER BY exp DESC LIMIT 1").bind(u.email,u.email).first();
  if(m)code=m.code;else{code=String(b.code||"").toUpperCase();if(!/^[A-Z0-9]{6}$/.test(code))return json({ok:false,error:"need_code"},400);await attach(env.DB,code,u.email)}
  const ins=await env.DB.prepare("INSERT OR IGNORE INTO fchalc(uid,at,days) VALUES(?,?,?)").bind(u.id,Date.now(),CHAL_BONUS).run();
  if(!ins.meta||!ins.meta.changes)return json({ok:false,error:"claimed"});
  const r=await credit(env.DB,code,CHAL_BONUS,"challenge",0,"thu thach 30 ngay");
  return json({ok:true,exp:r.exp,days:CHAL_BONUS,me:await memberOf(env.DB,u.email)})}
 return json({ok:false,error:"not_found"},404)}
async function teamApi(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);await chalInit(env.DB);
 const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const clip=(v,n)=>String(v==null?"":v).replace(/[\u0000-\u001f]/g," ").trim().slice(0,n);
 const name=clip(b.name,80),org=clip(b.org,120),email=clip(b.email,200).toLowerCase(),tg=clip(b.tg,60),note=clip(b.note,600),size=Math.max(1,Math.min(100000,Math.floor(Number(b.size)||0)));
 if(!name||!EMAIL.test(email)||!size)return json({ok:false,error:"bad"},400);
 const n=await env.DB.prepare("SELECT COUNT(*) n FROM fteam WHERE email=? AND at>?").bind(email,Date.now()-864e5).first();if(n&&n.n>=2)return json({ok:true,dup:true});
 const tot=await env.DB.prepare("SELECT COUNT(*) n FROM fteam WHERE at>?").bind(Date.now()-36e5).first();if(tot&&tot.n>=30)return json({ok:false,error:"busy"},429);
 await env.DB.prepare("INSERT INTO fteam(at,name,org,size,email,tg,note) VALUES(?,?,?,?,?,?,?)").bind(Date.now(),name,org,size,email,tg,note).run();
 return json({ok:true})}

/* ===== USDT BEP20 trên BSC: người trả gửi mã giao dịch (TXID), máy chủ đọc biên nhận trên chuỗi ===== */
const USDT_WALLET="0xfc80fc0d5070121b68bafb401071c03d8dab932f",USDT_TOKEN="0x55d398326f99059ff775485246999027b3197955",TRANSFER_T="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef";
const USDT_PRICE={"7":1.5,"30":3,"365":19,"life":59},USDT_MINCONF=3,USDT_MAXAGE=7*86400;
async function rpc(env,method,params){
 const list=[env.USDT_RPC,"https://bsc-dataseed.binance.org","https://bsc-rpc.publicnode.com","https://bsc-dataseed1.defibit.io"].filter(Boolean);
 let last;for(const u of list){try{const r=await fetch(u,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({jsonrpc:"2.0",id:1,method,params})});if(!r.ok)continue;const j=await r.json();if(j&&!j.error)return j.result;last=j&&j.error}catch(e){last=e}}
 throw new Error("rpc_fail:"+(last&&last.message||""))}
async function usdtPay(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 let b;try{b=await req.json()}catch(e){return json({ok:false,error:"bad_json"},400)}
 const code=String(b.code||"").toUpperCase(),tx=String(b.tx||"").trim().toLowerCase(),pk=String(b.plan||"");
 if(!/^[A-Z0-9]{6}$/.test(code)||!/^0x[0-9a-f]{64}$/.test(tx)||!PLANS[pk])return json({ok:false,error:"bad"},400);
 const old=await env.DB.prepare("SELECT code,status FROM payments WHERE tx=?").bind(tx).first();
 if(old&&old.status==="ok"){if(old.code===code){const m=await env.DB.prepare("SELECT hv,exp FROM members WHERE code=?").bind(code).first();return json({ok:true,paid:true,exp:m&&m.exp,hv:m?hvName(m.hv):""})}return json({ok:false,error:"used"})}
 let rc,head;
 try{rc=await rpc(env,"eth_getTransactionReceipt",[tx]);head=await rpc(env,"eth_blockNumber",[])}catch(e){return json({ok:false,error:"rpc"},502)}
 if(!rc)return json({ok:true,paid:false,pending:true});
 if(rc.status!=="0x1")return json({ok:false,error:"failed"});
 const conf=parseInt(head,16)-parseInt(rc.blockNumber,16)+1;
 let got=0n;
 for(const l of rc.logs||[]){if(String(l.address).toLowerCase()===USDT_TOKEN&&l.topics&&l.topics[0]===TRANSFER_T&&l.topics.length>=3&&("0x"+String(l.topics[2]).slice(-40)).toLowerCase()===USDT_WALLET){try{got+=BigInt(l.data)}catch(e){}}}
 if(got===0n)return json({ok:false,error:"not_usdt_bsc"});
 const need=BigInt(Math.round((Number(env["PRICE_USDT_"+pk])||USDT_PRICE[pk])*1e6))*10n**12n;
 const fmt=n=>(Number(n/10n**12n)/1e6).toString();
 if(got<need)return json({ok:false,error:"low",got:fmt(got),need:fmt(need)});
 if(conf<USDT_MINCONF)return json({ok:true,paid:false,pending:true,conf});
 let blk;try{blk=await rpc(env,"eth_getBlockByNumber",[rc.blockNumber,false])}catch(e){return json({ok:false,error:"rpc"},502)}
 if(Date.now()/1000-parseInt(blk.timestamp,16)>USDT_MAXAGE)return json({ok:false,error:"old"});
 if(pk==="life"&&(await lifeLeft(env.DB,env))<=0)return json({ok:false,error:"soldout"});
 const plan=PLANS[pk],amount=plan.price;
 const ins=await env.DB.prepare("INSERT OR IGNORE INTO payments(tx,code,amount,plan,at,status,why,content) VALUES(?,?,?,?,?,?,?,?)").bind(tx,code,amount,pk,Date.now(),"new","usdt",("USDT BSC "+fmt(got)).slice(0,300)).run();
 if(!ins.meta||!ins.meta.changes){const o2=await env.DB.prepare("SELECT code,status FROM payments WHERE tx=?").bind(tx).first();if(!o2||o2.status==="ok"||o2.code!==code)return json({ok:false,error:"used"})}
 const c=await credit(env.DB,code,plan.days,pk,amount,"usdt "+fmt(got));
 await env.DB.prepare("UPDATE payments SET status='ok',code=? WHERE tx=?").bind(code,tx).run();
 try{await affCommission(env,tx,code,amount)}catch(e){}
 return json({ok:true,paid:true,exp:c.exp,hv:hvName(c.hv)})}
async function status(url,env){
 const code=(url.searchParams.get("code")||"").toUpperCase();
 if(!/^[A-Z0-9]{6}$/.test(code))return json({ok:false,error:"bad_code"},400);
 if(!env.DB)return json({ok:false,error:"no_db"},503);
 await init(env.DB);
 const r=await env.DB.prepare("SELECT hv,exp,plan FROM members WHERE code=?").bind(code).first();
 if(r&&r.exp&&r.exp>=today())return json({ok:true,paid:true,exp:r.exp,plan:r.plan,hv:hvName(r.hv)});
 if(env.KV){const k=await env.KV.get("m:"+code,"json");if(k&&k.exp>=today())return json({ok:true,paid:true,exp:k.exp,plan:k.plan})}
 try{if(await grReconcile(env,code)){const r2=await env.DB.prepare("SELECT hv,exp,plan FROM members WHERE code=?").bind(code).first();if(r2&&r2.exp&&r2.exp>=today())return json({ok:true,paid:true,exp:r2.exp,plan:r2.plan,hv:hvName(r2.hv)})}}catch(e){}
 return json({ok:true,paid:false})}
async function link(req,env){
 if(!env.DB)return json({ok:false},503);
 await init(env.DB);
 let b;try{b=await req.json()}catch(e){return json({ok:false},400)}
 const code=String(b.code||"").toUpperCase(),email=String(b.email||"").trim().toLowerCase();
 if(!/^[A-Z0-9]{6}$/.test(code)||!EMAIL.test(email))return json({ok:false,error:"bad"},400);
 await env.DB.batch([
  env.DB.prepare("INSERT OR IGNORE INTO emails(code,email,at) VALUES(?,?,?)").bind(code,email,Date.now()),
  env.DB.prepare("UPDATE members SET email=? WHERE code=? AND email IS NULL").bind(email,code)]);
 return json({ok:true})}

/* ===== tài khoản email + mật khẩu, phiên đăng nhập, đồng bộ tiến độ ===== */
const TE=new TextEncoder();
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,"0")).join("");
const rnd=n=>{const a=new Uint8Array(n);crypto.getRandomValues(a);return hex(a)};
async function pbk(pw,saltHex){const key=await crypto.subtle.importKey("raw",TE.encode(pw),"PBKDF2",false,["deriveBits"]);const salt=Uint8Array.from(saltHex.match(/../g).map(h=>parseInt(h,16)));return hex(await crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt,iterations:100000},key,256))}
const SESS_MS=180*864e5;
async function readJSON(req){try{return await req.json()}catch(e){return null}}
async function attach(DB,code,email){
 if(!/^[A-Z0-9]{6}$/.test(code||"")||!EMAIL.test(email))return;
 await DB.batch([
  DB.prepare("INSERT OR IGNORE INTO emails(code,email,at) VALUES(?,?,?)").bind(code,email,Date.now()),
  DB.prepare("UPDATE members SET email=? WHERE code=? AND email IS NULL").bind(email,code)])}
async function memberOf(DB,email){
 const r=await DB.prepare("SELECT hv,exp,plan FROM members WHERE (email=? OR code IN (SELECT code FROM emails WHERE email=?)) AND exp IS NOT NULL ORDER BY exp DESC LIMIT 1").bind(email,email).first();
 if(r&&r.exp>=today())return{paid:true,exp:r.exp,plan:r.plan,hv:hvName(r.hv)};
 return{paid:false}}
async function newSession(DB,uid){const tok=rnd(32);await DB.prepare("INSERT INTO sessions(tok,uid,at) VALUES(?,?,?)").bind(tok,uid,Date.now()).run();return tok}
async function authUser(req,env){
 const t=String(req.headers.get("Authorization")||"").replace(/^\s*bearer\s+/i,"").trim();
 if(!/^[0-9a-f]{64}$/.test(t))return null;
 const r=await env.DB.prepare("SELECT u.id,u.email,s.at FROM sessions s JOIN users u ON u.id=s.uid WHERE s.tok=?").bind(t).first();
 if(!r||Date.now()-r.at>SESS_MS)return null;
 return{id:r.id,email:r.email,tok:t}}
async function signup(req,env){
 await init(env.DB);const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const email=String(b.email||"").trim().toLowerCase(),pw=String(b.password||"");
 if(!EMAIL.test(email))return json({ok:false,error:"bad_email"},400);
 if(pw.length<8||pw.length>100)return json({ok:false,error:"bad_password"},400);
 const ex=await env.DB.prepare("SELECT id FROM users WHERE email=?").bind(email).first();
 if(ex)return json({ok:false,error:"exists"},409);
 const salt=rnd(16),hash=await pbk(pw,salt),now=Date.now();
 const r=await env.DB.prepare("INSERT INTO users(email,salt,hash,created,last) VALUES(?,?,?,?,?)").bind(email,salt,hash,now,now).run();
 const uid=r.meta.last_row_id;
 await attach(env.DB,String(b.code||"").toUpperCase(),email);
 const tok=await newSession(env.DB,uid);
 return json({ok:true,tok,email,me:await memberOf(env.DB,email)})}
async function login(req,env){
 await init(env.DB);const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const email=String(b.email||"").trim().toLowerCase(),pw=String(b.password||"");
 const u=await env.DB.prepare("SELECT * FROM users WHERE email=?").bind(email).first();
 if(!u){await pbk(pw.slice(0,100),"00".repeat(16));return json({ok:false,error:"wrong"},401)}
 if(u.lock&&u.lock>Date.now())return json({ok:false,error:"locked",wait:Math.ceil((u.lock-Date.now())/60000)},429);
 const h=await pbk(pw.slice(0,100),u.salt);
 if(!same(h,u.hash)){const f=(u.fails||0)+1;await env.DB.prepare("UPDATE users SET fails=?,lock=? WHERE id=?").bind(f>=5?0:f,f>=5?Date.now()+15*60000:0,u.id).run();return json({ok:false,error:"wrong"},401)}
 await env.DB.prepare("UPDATE users SET fails=0,lock=0,last=? WHERE id=?").bind(Date.now(),u.id).run();
 await attach(env.DB,String(b.code||"").toUpperCase(),email);
 const tok=await newSession(env.DB,u.id);
 return json({ok:true,tok,email,me:await memberOf(env.DB,email)})}
async function me(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 return json({ok:true,email:u.email,me:await memberOf(env.DB,u.email)})}
async function logout(req,env){
 if(!env.DB)return json({ok:true});await init(env.DB);const u=await authUser(req,env);
 if(u)await env.DB.prepare("DELETE FROM sessions WHERE tok=?").bind(u.tok).run();return json({ok:true})}
async function syncApi(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 if(req.method==="GET"){const r=await env.DB.prepare("SELECT data,at FROM sync WHERE uid=?").bind(u.id).first();return json({ok:true,data:r?JSON.parse(r.data):null,at:r?r.at:0})}
 const txt=await req.text();if(txt.length>1800000)return json({ok:false,error:"too_big"},413);
 let b;try{b=JSON.parse(txt)}catch(e){return json({ok:false,error:"bad_json"},400)}
 if(!b||typeof b.data!=="object"||b.data===null)return json({ok:false,error:"bad"},400);
 await env.DB.prepare("INSERT OR REPLACE INTO sync(uid,data,at) VALUES(?,?,?)").bind(u.id,JSON.stringify(b.data),Date.now()).run();
 try{if(await env.DB.prepare("SELECT 1 x FROM tglink WHERE uid=?").bind(u.id).first())await tgWebSave(env.DB,u.id,b.data)}catch(e){}
 return json({ok:true})}
async function resetReq(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 if(!env.BREVO_KEY||!env.MAIL_FROM)return json({ok:false,error:"no_mail"});
 const b=await readJSON(req),email=String((b&&b.email)||"").trim().toLowerCase();
 if(!EMAIL.test(email))return json({ok:false,error:"bad_email"},400);
 const u=await env.DB.prepare("SELECT id FROM users WHERE email=?").bind(email).first();
 if(u){
  const old=await env.DB.prepare("SELECT exp FROM resets WHERE email=?").bind(email).first();
  if(old&&old.exp-9*60000>Date.now())return json({ok:true});
  const code=String(100000+Math.floor(Math.random()*900000));
  await env.DB.prepare("INSERT OR REPLACE INTO resets(email,code,exp,tries) VALUES(?,?,?,0)").bind(email,code,Date.now()+10*60000).run();
  await fetch("https://api.brevo.com/v3/smtp/email",{method:"POST",headers:{"api-key":env.BREVO_KEY,"content-type":"application/json"},body:JSON.stringify({sender:{email:env.MAIL_FROM,name:"Fast & Furious English"},to:[{email}],subject:"Mã đặt lại mật khẩu: "+code,htmlContent:"<p>Mã đặt lại mật khẩu của bạn là <b style='font-size:20px'>"+code+"</b>. Mã có hiệu lực 10 phút. Nếu bạn không yêu cầu, hãy bỏ qua email này.</p>"})}).catch(()=>{})}
 return json({ok:true})}
async function resetDo(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const email=String(b.email||"").trim().toLowerCase(),code=String(b.code||"").trim(),pw=String(b.password||"");
 if(pw.length<8||pw.length>100)return json({ok:false,error:"bad_password"},400);
 const r=await env.DB.prepare("SELECT * FROM resets WHERE email=?").bind(email).first();
 if(!r||r.exp<Date.now()||r.tries>=5)return json({ok:false,error:"bad_code"},400);
 if(!same(code,r.code)){await env.DB.prepare("UPDATE resets SET tries=tries+1 WHERE email=?").bind(email).run();return json({ok:false,error:"bad_code"},400)}
 const salt=rnd(16),hash=await pbk(pw,salt);
 await env.DB.batch([env.DB.prepare("UPDATE users SET salt=?,hash=?,fails=0,lock=0 WHERE email=?").bind(salt,hash,email),env.DB.prepare("DELETE FROM resets WHERE email=?").bind(email),env.DB.prepare("DELETE FROM sessions WHERE uid=(SELECT id FROM users WHERE email=?)").bind(email)]);
 return json({ok:true})}
/* ===== đo phễu: sự kiện ẩn danh theo phiên ===== */
async function ev(req,env){
 if(!env.DB)return json({ok:false},503);await init(env.DB);
 let b;try{b=JSON.parse(await req.text())}catch(e){return json({ok:false},400)}
 const sid=String(b.sid||""),name=String(b.name||"");
 if(!/^[a-z0-9]{8,24}$/.test(sid)||!/^[a-z_0-9]{2,30}$/.test(name))return json({ok:false},400);
 const cl=(v,n)=>String(v==null?"":v).replace(/[^\w\-.:\/ ]/g,"").slice(0,n)||null;
 await env.DB.prepare("INSERT INTO events(at,day,sid,name,p,nat,src) VALUES(?,?,?,?,?,?,?)").bind(Date.now(),today(),sid,name,cl(b.p,40),cl(b.nat,5),cl(b.src,40)).run();
 return json({ok:true})}


/* ===== v28: đo tăng trưởng ===== */
let presReady=false;
async function presInit(DB){if(presReady)return;await DB.batch([
 DB.prepare("CREATE TABLE IF NOT EXISTS pvis(vid TEXT PRIMARY KEY,first INTEGER,last INTEGER,fday TEXT,dev TEXT,city TEXT,cc TEXT,src TEXT,uid INTEGER)"),
 DB.prepare("CREATE TABLE IF NOT EXISTS pday(vid TEXT,day TEXT,PRIMARY KEY(vid,day))"),
 DB.prepare("CREATE INDEX IF NOT EXISTS pvis_last ON pvis(last)"),
 DB.prepare("CREATE INDEX IF NOT EXISTS pvis_fday ON pvis(fday)"),
 DB.prepare("CREATE INDEX IF NOT EXISTS pday_day ON pday(day)")]);presReady=true}
async function pres(req,env){
 if(!env.DB)return json({ok:false},503);await presInit(env.DB);
 let b;try{b=JSON.parse(await req.text())}catch(e){return json({ok:false},400)}
 const vid=String(b.vid||"");if(!/^[a-z0-9]{10,32}$/.test(vid))return json({ok:false},400);
 const dev=["desktop","mobile","tablet"].includes(b.dev)?b.dev:"desktop";
 const cf=req.cf||{},city=String(cf.city||"").slice(0,40)||null,cc=String(cf.country||"").slice(0,2)||null;
 const src=String(b.src||"").toLowerCase().replace(/[^a-z0-9_.\-]/g,"").slice(0,40)||null;
 const now=Date.now(),d=today();let uid=null;
 const t=String(b.tok||"");
 if(/^[0-9a-f]{64}$/.test(t)){const r=await env.DB.prepare("SELECT uid,at FROM sessions WHERE tok=?").bind(t).first();if(r&&now-r.at<=SESS_MS)uid=r.uid}
 const st=[env.DB.prepare("INSERT INTO pvis(vid,first,last,fday,dev,city,cc,src,uid) VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(vid) DO UPDATE SET last=excluded.last,dev=excluded.dev,city=COALESCE(excluded.city,pvis.city),cc=COALESCE(excluded.cc,pvis.cc),src=COALESCE(pvis.src,excluded.src),uid=COALESCE(excluded.uid,pvis.uid)").bind(vid,now,now,d,dev,city,cc,src,uid),
  env.DB.prepare("INSERT OR IGNORE INTO pday(vid,day) VALUES(?,?)").bind(vid,d)];
 if(uid)st.push(env.DB.prepare("UPDATE users SET last=? WHERE id=?").bind(now,uid));
 await env.DB.batch(st);return json({ok:true})}
async function growth(DB,url){
 await presInit(DB);
 const days=Math.min(90,Math.max(1,Number(url.searchParams.get("days"))||7)),to=today(),from=addDays(to,-(days-1)),fromMs=Date.parse(from+"T00:00:00+07:00"),now=Date.now(),on=now-150000;
 const q=(s,...b)=>DB.prepare(s).bind(...b);
 const r=(await DB.batch([
  q("SELECT COUNT(*) n FROM users"),
  q("SELECT COUNT(*) n FROM users WHERE created>=?",fromMs),
  q("SELECT COUNT(*) n FROM users WHERE last>=?",fromMs),
  q("SELECT COUNT(*) n FROM emails"),
  q("SELECT COUNT(*) n FROM emails WHERE at>=?",fromMs),
  q("SELECT COUNT(*) n FROM pvis"),
  q("SELECT COUNT(DISTINCT vid) n FROM pday WHERE day>=?",from),
  q("SELECT COUNT(*) n FROM pvis WHERE fday>=?",from),
  q("SELECT COUNT(*) n FROM (SELECT vid FROM pday WHERE day>=? GROUP BY vid HAVING COUNT(*)>=2)",from),
  q("SELECT day k,COUNT(*) n FROM pday WHERE day>=? GROUP BY day",from),
  q("SELECT fday k,COUNT(*) n FROM pvis WHERE fday>=? GROUP BY fday",from),
  q("SELECT day k,COUNT(DISTINCT sid) n FROM events WHERE day>=? AND name='visit' GROUP BY day",from),
  q("SELECT strftime('%Y-%m-%d',created/1000+25200,'unixepoch') k,COUNT(*) n FROM users WHERE created>=? GROUP BY 1",fromMs),
  q("SELECT strftime('%Y-%m-%d',at/1000+25200,'unixepoch') k,COUNT(*) n FROM emails WHERE at>=? GROUP BY 1",fromMs),
  q("SELECT dev k,COUNT(*) n FROM pvis WHERE last>=? GROUP BY dev ORDER BY n DESC",on),
  q("SELECT COALESCE(city,'?')||', '||COALESCE(cc,'?') k,COUNT(*) n FROM pvis WHERE last>=? GROUP BY 1 ORDER BY n DESC LIMIT 8",on),
  q("SELECT COALESCE(src,'(trực tiếp)') k,COUNT(*) n FROM pvis WHERE fday>=? GROUP BY 1 ORDER BY n DESC LIMIT 12",from),
  q("SELECT COALESCE(cc,'?') k,COUNT(*) n FROM pvis WHERE fday>=? GROUP BY 1 ORDER BY n DESC LIMIT 12",from),
  q("SELECT COUNT(*) n FROM pvis WHERE last>=?",on),
  q("SELECT MIN(fday) d FROM pvis")])).map(x=>x.results||[]);
 const one=i=>(r[i][0]&&(r[i][0].n||0))||0,map=i=>{const m={};r[i].forEach(x=>m[x.k]=x.n);return m};
 const act=map(9),nv=map(10),ses=map(11),su=map(12),em=map(13),series=[];
 for(let d=from;d<=to;d=addDays(d,1))series.push({day:d,visitors:Math.max(act[d]||0,ses[d]||0),newVisitors:nv[d]||0,signups:(su[d]||0)+(em[d]||0)});
 return json({ok:true,days,from,to,since:(r[19][0]&&r[19][0].d)||null,
  accounts:one(0),accountsNew:one(1),accountsActive:one(2),leads:one(3),leadsNew:one(4),
  visitorsKnown:one(5),visitors:one(6),visitorsNew:one(7),returning:one(8),
  series,onlineN:one(18),online:{dev:r[14],city:r[15]},src:r[16],cc:r[17]})}

/* ===== v4: thư viện hội viên (khóa phía máy chủ) ===== */
async function isMemberReq(req,env,url){
 if(!env.DB)return false;await init(env.DB);
 const u=await authUser(req,env);
 if(u){const m=await memberOf(env.DB,u.email);if(m.paid)return true}
 const code=(url.searchParams.get("code")||"").toUpperCase();
 if(/^[A-Z0-9]{6}$/.test(code)){
  const r=await env.DB.prepare("SELECT exp FROM members WHERE code=?").bind(code).first();
  if(r&&r.exp&&r.exp>=today())return true;
  if(env.KV){const k=await env.KV.get("m:"+code,"json");if(k&&k.exp>=today())return true}}
 return false}
async function libApi(req,env,url){
 const id=String(url.searchParams.get("id")||"");
 if(!/^[a-z0-9_]{2,40}$/.test(id)||!Object.prototype.hasOwnProperty.call(LIB,id))return json({ok:false,error:"not_found"},404);
 if(!(await isMemberReq(req,env,url)))return json({ok:false,error:"members_only"},403);
 return new Response(JSON.stringify(LIB[id]),{headers:Object.assign({},H,{"Cache-Control":"private, no-store"})})}
/* ===== v4: cảm nhận học viên, chỉ hiện sau khi Joy duyệt ===== */
async function sha(s){const b=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(s));return[...new Uint8Array(b)].slice(0,12).map(x=>x.toString(16).padStart(2,"0")).join("")}
async function fbPost(req,env){
 if(!env.DB)return json({ok:false},503);await init(env.DB);
 let b;try{b=await req.json()}catch(e){return json({ok:false},400)}
 const t=String(b.t||"").replace(/\s+/g," ").trim().slice(0,400),n=String(b.n||"").replace(/[<>]/g,"").trim().slice(0,40);
 if(t.length<10||b.ok!==true)return json({ok:false,error:"bad"},400);
 const ipk=await sha((req.headers.get("CF-Connecting-IP")||"x")+today()),lim=await env.DB.prepare("SELECT COUNT(*) n FROM fb WHERE ipk=?").bind(ipk).first();
 if(lim&&lim.n>=3)return json({ok:false,error:"limit"},429);
 await env.DB.prepare("INSERT INTO fb(name,text,at,status,ipk) VALUES(?,?,?,'pending',?)").bind(n||null,t,Date.now(),ipk).run();
 return json({ok:true})}
async function fbList(env){
 if(!env.DB)return json({ok:true,items:[]});await init(env.DB);
 const rs=await env.DB.prepare("SELECT name,text FROM fb WHERE status='ok' ORDER BY at DESC LIMIT 20").all();
 return new Response(JSON.stringify({ok:true,items:(rs.results||[]).map(r=>({n:r.name||"",t:r.text}))}),{headers:Object.assign({},H,{"Cache-Control":"public, max-age=300"})})}

/* ===== v7: affiliate 30% trọn đời ===== */
const AFF_RATE=0.30,AFF_MIN=100000,AFF_AL="ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
const affRate=env=>{const r=Number(env.AFF_RATE);return r>0&&r<=0.9?r:AFF_RATE};
const affRates=env=>{const r2=Number(env.AFF_RATE2),r3=Number(env.AFF_RATE3);return[affRate(env),env.AFF_RATE2!==undefined&&env.AFF_RATE2!==""&&r2>=0&&r2<=0.5?r2:0.05,env.AFF_RATE3!==undefined&&env.AFF_RATE3!==""&&r3>=0&&r3<=0.5?r3:0.02]};
let affTierCol=false;
async function affCol(DB){if(affTierCol)return;try{await DB.prepare("ALTER TABLE commissions ADD COLUMN tier INTEGER DEFAULT 1").run()}catch(e){}affTierCol=true}
const affMin=env=>{const r=Number(env.AFF_MIN);return(env.AFF_MIN!==undefined&&env.AFF_MIN!==""&&r>=0)?r:AFF_MIN};
const maskCode=c=>String(c||"").slice(0,2)+"****";
async function affRow(DB,uid){
 let a=await DB.prepare("SELECT * FROM aff WHERE uid=?").bind(uid).first();
 for(let t=0;!a&&t<10;t++){let ref="";for(const x of crypto.getRandomValues(new Uint8Array(6)))ref+=AFF_AL[x%32];
  await DB.prepare("INSERT OR IGNORE INTO aff(uid,ref,mode,at) VALUES(?,?,'cash',?)").bind(uid,ref,Date.now()).run();
  a=await DB.prepare("SELECT * FROM aff WHERE uid=?").bind(uid).first()}
 return a}
async function affSums(DB,ref){
 const s=await DB.prepare("SELECT status,COALESCE(SUM(comm),0) s FROM commissions WHERE ref=? GROUP BY status").bind(ref).all(),m={};
 (s.results||[]).forEach(r=>m[r.status]=r.s);
 const rd=await DB.prepare("SELECT COALESCE(SUM(amount),0) s FROM redeems WHERE ref=?").bind(ref).first(),used=rd?rd.s:0;
 return{pending:m.pending||0,paid:m.paid||0,credit:Math.max(0,(m.credit||0)-used),used:used,total:(m.pending||0)+(m.paid||0)+(m.credit||0)}}
/* ghi hoa hồng cho người giới thiệu của mã thanh toán (gồm mọi mã cùng email). Lỗi ở đây không được làm hỏng việc cấp gói. */
async function affCommission(env,tx,code,base){
 const DB=env.DB;await affCol(DB);
 const r=await DB.prepare("SELECT ref FROM refs WHERE code=? OR code IN (SELECT code FROM emails WHERE email=(SELECT email FROM emails WHERE code=? LIMIT 1)) ORDER BY at LIMIT 1").bind(code,code).first();
 if(!r)return;
 const rates=affRates(env),seen=new Set(),payer=new Set();
 const pe=await DB.prepare("SELECT email FROM emails WHERE code=? UNION SELECT email FROM members WHERE code=?").bind(code,code).all();(pe.results||[]).forEach(x=>x.email&&payer.add(x.email));
 let ref=r.ref;
 for(let tier=1;tier<=3&&ref;tier++){
  if(seen.has(ref))break;seen.add(ref);
  const a=await DB.prepare("SELECT a.mode,u.email FROM aff a JOIN users u ON u.id=a.uid WHERE a.ref=?").bind(ref).first();
  if(!a)break;
  if(payer.has(a.email))break;
  const rate=rates[tier-1];
  if(rate>0)await DB.prepare("INSERT OR IGNORE INTO commissions(tx,ref,code,amount,comm,rate,at,status,tier) VALUES(?,?,?,?,?,?,?,?,?)").bind(tier===1?tx:tx+"#"+tier,ref,code,base,Math.floor(base*rate),rate,Date.now(),a.mode==="credit"?"credit":"pending",tier).run();
  payer.add(a.email);
  const cs=await DB.prepare("SELECT code FROM members WHERE email=? UNION SELECT code FROM emails WHERE email=?").bind(a.email,a.email).all();
  const codes=(cs.results||[]).map(x=>x.code).filter(Boolean);
  if(!codes.length)break;
  const nx=await DB.prepare("SELECT ref FROM refs WHERE code IN ("+codes.map(()=>"?").join(",")+") ORDER BY at LIMIT 1").bind(...codes).first();
  ref=nx?nx.ref:null}}
async function affClaim(req,env){
 if(!env.DB)return json({ok:false},503);await init(env.DB);
 const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const code=String(b.code||"").toUpperCase(),ref=String(b.ref||"").toUpperCase();
 if(!/^[A-Z0-9]{6}$/.test(code)||!/^[A-Z0-9]{6}$/.test(ref))return json({ok:false,error:"bad"},400);
 const a=await env.DB.prepare("SELECT a.uid,u.email FROM aff a JOIN users u ON u.id=a.uid WHERE a.ref=?").bind(ref).first();
 if(!a)return json({ok:false,error:"no_ref"});
 const have=await env.DB.prepare("SELECT ref FROM refs WHERE code=?").bind(code).first();
 if(have)return json({ok:true,locked:true});
 const paid=await env.DB.prepare("SELECT 1 x FROM payments WHERE code=? AND status='ok' LIMIT 1").bind(code).first();
 if(paid)return json({ok:false,error:"existing"});
 const own=await env.DB.prepare("SELECT 1 x FROM emails WHERE code=? AND email=?").bind(code,a.email).first()||await env.DB.prepare("SELECT 1 x FROM members WHERE code=? AND email=?").bind(code,a.email).first();
 if(own)return json({ok:false,error:"self"});
 await env.DB.prepare("INSERT OR IGNORE INTO refs(code,ref,at) VALUES(?,?,?)").bind(code,ref,Date.now()).run();
 return json({ok:true})}
async function affMe(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 await affCol(env.DB);const a=await affRow(env.DB,u.id),DB=env.DB,sums=await affSums(DB,a.ref);
 const bt=(await DB.prepare("SELECT COALESCE(tier,1) t,COUNT(DISTINCT code) n,COALESCE(SUM(comm),0) s FROM commissions WHERE ref=? AND status!='void' GROUP BY COALESCE(tier,1)").bind(a.ref).all()).results||[];
 const clicks=await DB.prepare("SELECT COUNT(DISTINCT sid) n FROM events WHERE name='aff_in' AND p=?").bind(a.ref).first();
 const reg=await DB.prepare("SELECT COUNT(*) n FROM refs WHERE ref=?").bind(a.ref).first();
 const pay=await DB.prepare("SELECT COUNT(DISTINCT code) n FROM commissions WHERE ref=? AND status!='void' AND COALESCE(tier,1)=1").bind(a.ref).first();
 const li=await DB.prepare("SELECT id,code,amount,comm,at,status,COALESCE(tier,1) tier FROM commissions WHERE ref=? ORDER BY at DESC LIMIT 30").bind(a.ref).all();
 const po=await DB.prepare("SELECT amount,at FROM payouts WHERE ref=? ORDER BY at DESC LIMIT 12").bind(a.ref).all();
 const rd=await DB.prepare("SELECT plan,amount,days,at FROM redeems WHERE ref=? ORDER BY at DESC LIMIT 12").bind(a.ref).all();
 return json({ok:true,ref:a.ref,mode:a.mode||"cash",bank:a.bank||"",acct:a.acct||"",holder:a.holder||"",rate:affRate(env),rates:affRates(env),tiers:bt.map(x=>({t:x.t,n:x.n,s:x.s})),min:affMin(env),day:10,
  clicks:clicks?clicks.n:0,referred:reg?reg.n:0,payers:pay?pay.n:0,sums:sums,
  items:(li.results||[]).map(r=>({who:maskCode(r.code),amount:r.amount,comm:r.comm,at:r.at,status:r.status,tier:r.tier||1})),
  payouts:po.results||[],redeems:rd.results||[],plans:{"7":PLANS["7"].price,"30":PLANS["30"].price,"365":PLANS["365"].price}})}
async function affSet(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const a=await affRow(env.DB,u.id);
 if(b.mode!==undefined){if(!["cash","credit"].includes(b.mode))return json({ok:false,error:"bad_mode"},400);await env.DB.prepare("UPDATE aff SET mode=? WHERE uid=?").bind(b.mode,u.id).run()}
 if(b.bank!==undefined||b.acct!==undefined||b.holder!==undefined){
  const bank=String(b.bank||"").replace(/[<>]/g,"").trim().slice(0,40),acct=String(b.acct||"").replace(/\s+/g,""),holder=String(b.holder||"").replace(/[<>]/g,"").trim().slice(0,60);
  if(acct&&!/^\d{6,20}$/.test(acct))return json({ok:false,error:"bad_acct"},400);
  await env.DB.prepare("UPDATE aff SET bank=?,acct=?,holder=? WHERE uid=?").bind(bank||null,acct||null,holder||null,u.id).run()}
 if(b.toCredit===true)await env.DB.prepare("UPDATE commissions SET status='credit' WHERE ref=? AND status='pending'").bind(a.ref).run();
 return json({ok:true})}
async function affRedeem(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 const pk=String(b.plan||"");if(!PLANS[pk])return json({ok:false,error:"bad_plan"},400);
 const plan=PLANS[pk],price=Number(env["PRICE_"+pk])||plan.price,a=await affRow(env.DB,u.id),sums=await affSums(env.DB,a.ref);
 if(sums.credit<price)return json({ok:false,error:"low_credit",credit:sums.credit,need:price});
 let code=null;const m=await env.DB.prepare("SELECT code FROM members WHERE email=? OR code IN (SELECT code FROM emails WHERE email=?) ORDER BY exp DESC LIMIT 1").bind(u.email,u.email).first();
 if(m)code=m.code;else{code=String(b.code||"").toUpperCase();if(!/^[A-Z0-9]{6}$/.test(code))return json({ok:false,error:"need_code"},400);await attach(env.DB,code,u.email)}
 await env.DB.prepare("INSERT INTO redeems(ref,plan,amount,days,at) VALUES(?,?,?,?,?)").bind(a.ref,pk,price,RD0[pk],Date.now()).run();
 const r=await credit(env.DB,code,RD0[pk],pk,0,"aff credit");
 return json({ok:true,exp:r.exp,sums:await affSums(env.DB,a.ref),me:await memberOf(env.DB,u.email)})}
/* quản trị */
const adminOK=(req,env)=>{const w=String(env.ADMIN_KEY||"").trim();return w.length>=12&&same((req.headers.get("X-Admin-Key")||"").trim(),w)};
const row=r=>({hv:hvName(r.hv),code:r.code,email:r.email||"",plan:r.plan||"",exp:r.exp||"",total:r.total||0,first_at:r.first_at,last_at:r.last_at,note:r.note||"",active:!!(r.exp&&r.exp>=today())});
async function admin(req,env,url){
 if(!env.DB)return json({ok:false,error:"no_db"},503);
 await init(env.DB);
 if(!adminOK(req,env))return json({ok:false,error:"unauthorized"},401);
 const path=url.pathname.replace(/^\/api\/admin\/?/,""),DB=env.DB;
 if(path==="freports"||path==="fban"){await bootDB(DB);const fa=await frAdmin(DB,path,req);if(fa)return fa}
 if(path==="growth")return await growth(DB,url);
 if(path==="stats"){
  const t=today(),in7=addDays(t,7),mo=Date.now()-30*864e5;
  const a=await DB.prepare("SELECT COUNT(*) n FROM members").first(),b=await DB.prepare("SELECT COUNT(*) n FROM members WHERE exp>=?").bind(t).first();
  const c=await DB.prepare("SELECT COUNT(*) n FROM members WHERE exp>=? AND exp<=?").bind(t,in7).first();
  const d=await DB.prepare("SELECT COALESCE(SUM(amount),0) s,COUNT(*) n FROM payments WHERE status='ok' AND at>=?").bind(mo).first();
  const e=await DB.prepare("SELECT COUNT(*) n FROM payments WHERE status='unmatched'").first();
  return json({ok:true,total:a.n,active:b.n,expiring7:c.n,revenue30:d.s,payments30:d.n,unmatched:e.n})}
 if(path==="fb"){
  const st=url.searchParams.get("status")||"pending";
  const rs=await DB.prepare("SELECT id,name,text,at,status FROM fb WHERE status=? ORDER BY at DESC LIMIT 100").bind(st).all();
  return json({ok:true,items:rs.results||[]})}
 if(path==="fbset"&&req.method==="POST"){
  let b;try{b=await req.json()}catch(e){return json({ok:false},400)}
  const id=Number(b.id),s=String(b.status||"");
  if(!id||!["ok","hidden","pending"].includes(s))return json({ok:false,error:"bad"},400);
  await DB.prepare("UPDATE fb SET status=? WHERE id=?").bind(s,id).run();return json({ok:true})}
 if(path==="members"){
  const q=(url.searchParams.get("q")||"").trim(),lim=Math.min(500,Number(url.searchParams.get("limit"))||100);
  let rs;
  if(q){const l="%"+q.replace(/[%_]/g,"")+"%",n=/^hv0*(\d+)$/i.exec(q);
   rs=await DB.prepare("SELECT * FROM members WHERE code LIKE ? OR email LIKE ? OR note LIKE ? OR hv=? ORDER BY hv DESC LIMIT ?").bind(l,l,l,n?Number(n[1]):-1,lim).all()}
  else rs=await DB.prepare("SELECT * FROM members ORDER BY hv DESC LIMIT ?").bind(lim).all();
  return json({ok:true,members:(rs.results||[]).map(row)})}
 if(path==="funnel"){
  const days=Math.min(365,Math.max(1,Number(url.searchParams.get("days"))||30)),from=addDays(today(),-(days-1));
  const names=await DB.prepare("SELECT name,COUNT(DISTINCT sid) n,COUNT(*) c FROM events WHERE day>=? GROUP BY name").bind(from).all();
  const perDay=await DB.prepare("SELECT day,COUNT(DISTINCT sid) n FROM events WHERE day>=? AND name='visit' GROUP BY day ORDER BY day").bind(from).all();
  const src=await DB.prepare("SELECT COALESCE(src,'(trực tiếp)') k,COUNT(DISTINCT sid) n FROM events WHERE day>=? AND name='visit' GROUP BY 1 ORDER BY n DESC LIMIT 12").bind(from).all();
  const nat=await DB.prepare("SELECT COALESCE(nat,'vi') k,COUNT(DISTINCT sid) n FROM events WHERE day>=? AND name='visit' GROUP BY 1 ORDER BY n DESC").bind(from).all();
  const crs=await DB.prepare("SELECT p k,COUNT(DISTINCT sid) n FROM events WHERE day>=? AND name='course' GROUP BY p ORDER BY n DESC").bind(from).all();
  const u=await DB.prepare("SELECT COUNT(*) n FROM users").first();
  const pd=await DB.prepare("SELECT COUNT(*) n FROM payments WHERE status='ok' AND at>=?").bind(Date.now()-days*864e5).first();
  return json({ok:true,days,names:names.results||[],perDay:perDay.results||[],src:src.results||[],nat:nat.results||[],course:crs.results||[],users:u.n,paid:pd.n})}
 if(path==="aff"){
  const rs=await DB.prepare("SELECT a.ref,a.mode,a.bank,a.acct,a.holder,u.email,(SELECT COALESCE(SUM(comm),0) FROM commissions c WHERE c.ref=a.ref AND c.status='pending') pending,(SELECT COALESCE(SUM(comm),0) FROM commissions c WHERE c.ref=a.ref AND c.status='paid') paid,(SELECT COALESCE(SUM(comm),0) FROM commissions c WHERE c.ref=a.ref AND c.status='credit') credit,(SELECT COALESCE(SUM(amount),0) FROM redeems r WHERE r.ref=a.ref) used,(SELECT COUNT(*) FROM refs f WHERE f.ref=a.ref) referred FROM aff a JOIN users u ON u.id=a.uid ORDER BY pending DESC,paid DESC LIMIT 300").all();
  return json({ok:true,min:affMin(env),day:10,items:rs.results||[]})}
 if(path==="affcomm"){
  const ref=String(url.searchParams.get("ref")||"").toUpperCase();
  const rs=await DB.prepare("SELECT id,tx,code,amount,comm,rate,COALESCE(tier,1) tier,at,status,paid_at FROM commissions WHERE ref=? ORDER BY at DESC LIMIT 200").bind(ref).all();
  return json({ok:true,items:rs.results||[]})}
 if(path==="affpay"&&req.method==="POST"){
  const b=await readJSON(req),ref=String((b&&b.ref)||"").toUpperCase();
  const t=await DB.prepare("SELECT COALESCE(SUM(comm),0) s,COALESCE(MAX(id),0) m FROM commissions WHERE ref=? AND status='pending'").bind(ref).first();
  if(!t||!t.s)return json({ok:false,error:"nothing"});
  await DB.batch([DB.prepare("UPDATE commissions SET status='paid',paid_at=? WHERE ref=? AND status='pending' AND id<=?").bind(Date.now(),ref,t.m),DB.prepare("INSERT INTO payouts(ref,amount,at,note) VALUES(?,?,?,?)").bind(ref,t.s,Date.now(),b.note?String(b.note).slice(0,200):null)]);
  return json({ok:true,amount:t.s})}
 if(path==="affvoid"&&req.method==="POST"){
  const b=await readJSON(req),id=Number(b&&b.id);
  if(!id)return json({ok:false,error:"bad"},400);
  const r=await DB.prepare("UPDATE commissions SET status='void' WHERE id=? AND status IN ('pending','credit')").bind(id).run();
  return json({ok:true,changed:(r.meta&&r.meta.changes)||0})}
 if(path==="setpw"&&req.method==="POST"){
  const b=await readJSON(req),email=String((b&&b.email)||"").trim().toLowerCase(),pw=String((b&&b.password)||"");
  if(!EMAIL.test(email)||pw.length<8||pw.length>100)return json({ok:false,error:"bad_input"},400);
  const salt=rnd(16),hash=await pbk(pw,salt);
  const r=await DB.prepare("UPDATE users SET salt=?,hash=?,fails=0,lock=0 WHERE email=?").bind(salt,hash,email).run();
  return json({ok:true,changed:(r.meta&&r.meta.changes)||0})}
 if(path==="team"){await chalInit(DB);const rs=await DB.prepare("SELECT * FROM fteam ORDER BY at DESC LIMIT 100").all();return json({ok:true,items:rs.results||[]})}
 if(path==="payments"){
  const st=url.searchParams.get("status")||"unmatched";
  const rs=await DB.prepare("SELECT * FROM payments WHERE status=? ORDER BY at DESC LIMIT 200").bind(st).all();
  return json({ok:true,payments:rs.results||[]})}
 if(path==="export"){
  const rs=await DB.prepare("SELECT * FROM members ORDER BY hv").all();
  const q=v=>'"'+String(v==null?"":v).replace(/"/g,'""')+'"';
  const lines=["hv,code,email,plan,exp,total,note"].concat((rs.results||[]).map(r=>[hvName(r.hv),r.code,r.email,r.plan,r.exp,r.total,r.note].map(q).join(",")));
  return new Response("﻿"+lines.join("\n"),{headers:{"Content-Type":"text/csv; charset=utf-8","Content-Disposition":"attachment; filename=hoc-vien.csv","Access-Control-Allow-Origin":"*"}})}
 if(path==="grant"&&req.method==="POST"){
  let b;try{b=await req.json()}catch(e){return json({ok:false,error:"bad_json"},400)}
  const code=String(b.code||"").toUpperCase(),days=Math.floor(Number(b.days)||0);
  if(!/^[A-Z0-9]{6}$/.test(code)||days<1||days>36600)return json({ok:false,error:"bad_input"},400);
  const r=await credit(DB,code,days,String(b.plan||"manual"),Number(b.amount)||0,b.note?String(b.note).slice(0,200):null);
  if(b.email&&EMAIL.test(String(b.email)))await DB.prepare("UPDATE members SET email=? WHERE code=?").bind(String(b.email).trim().toLowerCase(),code).run();
  if(b.tx)await DB.prepare("UPDATE payments SET status='ok',why='manual' WHERE tx=?").bind(String(b.tx)).run();
  return json({ok:true,hv:hvName(r.hv),exp:r.exp})}
 if(path==="setexp"&&req.method==="POST"){
  let b;try{b=await req.json()}catch(e){return json({ok:false,error:"bad_json"},400)}
  const m=/^hv0*(\d+)$/i.exec(String(b.hv||""));
  if(!m||!/^\d{4}-\d{2}-\d{2}$/.test(String(b.exp||"")))return json({ok:false,error:"bad_input"},400);
  const r=await DB.prepare("UPDATE members SET exp=?,note=COALESCE(?,note) WHERE hv=?").bind(b.exp,b.note?String(b.note).slice(0,200):null,Number(m[1])).run();
  return json({ok:true,changed:(r.meta&&r.meta.changes)||0})}
 return json({ok:false,error:"not_found"},404)}
const PAGE=`<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Quản trị học viên</title>
<style>body{font:15px system-ui,sans-serif;margin:0;background:#fff5f9;color:#2a1620}main{max-width:1100px;margin:0 auto;padding:16px}h1{font-size:20px;color:#b3125f}h2{font-size:16px;margin:22px 0 8px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.c{background:#fff;border:1px solid #f3c3d8;border-radius:12px;padding:12px}.c b{display:block;font-size:22px;color:#b3125f}
input,select,button{font:inherit;padding:9px 11px;border:1px solid #e3b3c8;border-radius:10px;background:#fff}button{background:#d6246e;color:#fff;border:0;cursor:pointer}button.g{background:#fff;color:#b3125f;border:1px solid #e3b3c8}
.row{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #f3c3d8;border-radius:12px;overflow:hidden;font-size:14px}th,td{padding:8px 10px;border-bottom:1px solid #f7dce8;text-align:left;vertical-align:top}th{background:#fdeaf2}
[hidden]{display:none!important}.ok{color:#127a3d;font-weight:600}.no{color:#a33}.wrap{overflow-x:auto}#msg{min-height:20px;color:#127a3d;margin:6px 0}</style></head><body><main>
<h1>Quản trị học viên Fast &amp; Furious English</h1>
<div id="login" class="row"><input id="k" type="password" placeholder="Khóa quản trị" style="flex:1;min-width:220px"><button id="go">Vào</button></div>
<div id="app" hidden>
<div class="cards" id="st"></div><div id="msg"></div>
<h2>Tăng trưởng người dùng</h2><div class="row"><select id="gw"><option value="7" selected>7 ngày qua</option><option value="30">30 ngày qua</option><option value="90">90 ngày qua</option></select><button class="g" id="gwr">Làm mới</button></div><div class="cards" id="gwc"></div><div class="c" style="margin-top:10px"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px"><span>Biểu đồ theo ngày</span><span style="font-size:13px"><span style="color:#127a3d">● Đăng ký mới (tài khoản + email)</span> &nbsp; <span style="color:#2563eb">● Khách vào web</span> &nbsp; <span style="color:#d6246e">● Khách mới</span></span></div><div id="gwch"></div><p id="gwn" style="font-size:12px;color:#6a4a58;margin:6px 0 0"></p></div><div class="c" style="margin-top:10px"><b id="gwo" style="font-size:16px;color:#127a3d">● Đang online: 0 người</b><div id="gwod" class="row" style="font-size:13px"></div></div><div class="wrap"><table id="gwt"></table></div>
<h2>Phễu 30 ngày</h2><div class="row"><select id="fd"><option value="7">7 ngày</option><option value="30" selected>30 ngày</option><option value="90">90 ngày</option></select></div><div class="cards" id="fcards"></div><div class="wrap"><table id="fn"></table></div><div class="wrap"><table id="fx"></table></div>
<h2>Đặt lại mật khẩu cho học viên</h2><div class="row"><input id="pe" placeholder="Email tài khoản"><input id="pp" placeholder="Mật khẩu mới (tối thiểu 8 ký tự)"><button id="pg">Đặt lại</button></div>
<h2>Affiliate 30% trọn đời</h2><p id="afn" style="margin:4px 0;color:#6a4a58"></p><div class="wrap"><table id="aft"></table></div><div class="wrap"><table id="afd"></table></div>
<h2>Yêu cầu gói đội nhóm</h2><div class="wrap"><table id="tmt"></table></div>
<h2>Cảm nhận học viên (chờ duyệt)</h2><div class="wrap"><table id="fbt"></table></div>
<h2>Học viên</h2><div class="row"><input id="q" placeholder="Tìm theo HV0001, mã, email, ghi chú" style="flex:1;min-width:220px"><button id="s">Tìm</button><button class="g" id="ex">Tải CSV</button></div>
<div class="wrap"><table id="tb"></table></div>
<h2>Cấp hoặc gia hạn thủ công</h2>
<div class="row"><input id="gc" placeholder="Mã thanh toán 6 ký tự" maxlength="6"><input id="gd" type="number" placeholder="Số ngày" style="width:110px"><input id="ge" placeholder="Email (tùy chọn)"><input id="gn" placeholder="Ghi chú"><button id="gg">Cấp</button></div>
<h2>Giao dịch chưa khớp</h2><div class="wrap"><table id="up"></table></div>
</div>
<script>
const $=s=>document.querySelector(s);let K=sessionStorage.getItem("ak")||"";
const api=async(p,o)=>{const r=await fetch("/api/admin/"+p,Object.assign({headers:{"X-Admin-Key":K,"Content-Type":"application/json"}},o||{}));if(r.status===401){sessionStorage.removeItem("ak");$("#login").hidden=false;$("#app").hidden=true;throw new Error("Sai khóa")}return r};
const say=t=>{$("#msg").textContent=t};const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const dt=t=>t?new Date(t).toLocaleString("vi-VN"):"";
async function stats(){const j=await (await api("stats")).json();$("#st").innerHTML=[["Tổng học viên",j.total],["Đang còn hạn",j.active],["Sắp hết hạn 7 ngày",j.expiring7],["Doanh thu 30 ngày",(j.revenue30||0).toLocaleString("vi-VN")+"đ"],["Giao dịch 30 ngày",j.payments30],["Giao dịch chưa khớp",j.unmatched]].map(a=>'<div class="c">'+a[0]+'<b>'+a[1]+'</b></div>').join("")}
async function members(){const j=await (await api("members?limit=200&q="+encodeURIComponent($("#q").value))).json();
 $("#tb").innerHTML='<tr><th>Mã HV</th><th>Mã thanh toán</th><th>Email</th><th>Gói</th><th>Hạn</th><th>Tổng đã trả</th><th>Ghi chú</th><th></th></tr>'+(j.members||[]).map(m=>'<tr><td><b>'+m.hv+'</b></td><td>'+m.code+'</td><td>'+esc(m.email)+'</td><td>'+esc(m.plan)+'</td><td class="'+(m.active?"ok":"no")+'">'+m.exp+'</td><td>'+(m.total||0).toLocaleString("vi-VN")+'</td><td>'+esc(m.note)+'</td><td><button class="g" data-e="'+m.hv+'" data-x="'+m.exp+'">Sửa hạn</button></td></tr>').join("")}
async function unm(){const j=await (await api("payments?status=unmatched")).json();
 $("#up").innerHTML='<tr><th>Thời gian</th><th>Số tiền</th><th>Nội dung</th><th>Lý do</th><th>Mã đoán</th><th></th></tr>'+(j.payments||[]).map(p=>'<tr><td>'+dt(p.at)+'</td><td>'+(p.amount||0).toLocaleString("vi-VN")+'</td><td>'+esc(p.content)+'</td><td>'+esc(p.why)+'</td><td>'+esc(p.code)+'</td><td><button class="g" data-u="'+esc(p.tx)+'" data-c="'+esc(p.code)+'">Cấp quyền</button></td></tr>').join("")}
const FN=[["visit","Vào web"],["engaged","Học ít nhất 1 phút"],["trial_end","Hết giờ học thử"],["signup","Đăng ký email"],["acct_signup","Tạo tài khoản"],["pay_view","Mở trang thanh toán"],["pay_qr","Xem mã QR"],["paid","Đã trả tiền"],["course","Chọn ngôn ngữ để học"],["nat_set","Đổi ngôn ngữ giao diện"],["aff_in","Vào qua link giới thiệu"],["share","Bấm chia sẻ"]];
async function funnel(){const j=await (await api("funnel?days="+$("#fd").value)).json();if(!j.ok)return;const m={};(j.names||[]).forEach(r=>m[r.name]=r.n);const v=m.visit||0;
 $("#fcards").innerHTML=[["Lượt vào (người)",v],["Tài khoản",j.users],["Giao dịch thành công",j.paid],["Tỉ lệ vào → trả tiền",v?((j.paid/v*100).toFixed(2)+"%"):"0%"]].map(a=>'<div class="c">'+a[0]+'<b>'+a[1]+'</b></div>').join("");
 $("#fn").innerHTML='<tr><th>Bước</th><th>Số người</th><th>% so với vào web</th></tr>'+FN.map(f=>'<tr><td>'+f[1]+'</td><td>'+(m[f[0]]||0)+'</td><td>'+(v?Math.round((m[f[0]]||0)/v*100):0)+'%</td></tr>').join("");
 const t=(h,a)=>'<tr><th colspan="2">'+h+'</th></tr>'+a.map(r=>'<tr><td>'+esc(r.k||r.day)+'</td><td>'+r.n+'</td></tr>').join("");
 $("#fx").innerHTML=t("Nguồn vào (utm hoặc ref)",j.src||[])+t("Ngôn ngữ giao diện",j.nat||[])+t("Khóa học được chọn",j.course||[])+t("Lượt vào theo ngày",(j.perDay||[]).slice(-14))}
async function fbl(){const j=await (await api("fb?status=pending")).json();$("#fbt").innerHTML="<tr><th>Ngày</th><th>Tên</th><th>Nội dung</th><th></th></tr>"+((j.items||[]).map(f=>"<tr><td>"+dt(f.at)+"</td><td>"+esc(f.name)+"</td><td>"+esc(f.text)+"</td><td><button data-f='ok' data-id='"+f.id+"'>Duyệt</button> <button class='g' data-f='hidden' data-id='"+f.id+"'>Ẩn</button></td></tr>").join("")||"<tr><td colspan=4>Chưa có cảm nhận mới.</td></tr>")}
const vd=n=>(n||0).toLocaleString("vi-VN")+"đ";
async function aff(){const j=await (await api("aff")).json();if(!j.ok)return;
 $("#afn").textContent="Chi trả tiền mặt ngày "+j.day+" hàng tháng cho số dư chờ từ "+vd(j.min)+". Người chọn tín dụng thì không cần chuyển tiền.";
 $("#aft").innerHTML='<tr><th>Email</th><th>Mã</th><th>Chế độ</th><th>Ngân hàng</th><th>Chờ chi trả</th><th>Đã chi</th><th>Tín dụng</th><th>Đã đổi học</th><th>Bạn đăng ký</th><th></th></tr>'+((j.items||[]).map(r=>'<tr><td>'+esc(r.email)+'</td><td>'+r.ref+'</td><td>'+(r.mode==="credit"?"Tín dụng":"Tiền mặt")+'</td><td>'+esc((r.bank||"")+" "+(r.acct||"")+" "+(r.holder||""))+'</td><td><b>'+vd(r.pending)+'</b>'+(r.pending>0&&r.pending<j.min?' <small>(chưa đủ mức)</small>':'')+'</td><td>'+vd(r.paid)+'</td><td>'+vd(r.credit)+'</td><td>'+vd(r.used)+'</td><td>'+r.referred+'</td><td><button class="g" data-af="'+r.ref+'">Chi tiết</button> '+(r.pending>0?'<button data-ap="'+r.ref+'" data-am="'+r.pending+'">Đã chuyển khoản</button>':'')+'</td></tr>').join("")||'<tr><td colspan="10">Chưa có người giới thiệu.</td></tr>')}
async function afd(ref){const j=await (await api("affcomm?ref="+ref)).json();
 $("#afd").innerHTML='<tr><th colspan="7">Chi tiết hoa hồng của '+esc(ref)+'</th></tr><tr><th>Thời gian</th><th>Mã thanh toán</th><th>Số tiền gói</th><th>Hoa hồng</th><th>Tỉ lệ</th><th>Trạng thái</th><th></th></tr>'+((j.items||[]).map(r=>'<tr><td>'+dt(r.at)+'</td><td>'+esc(r.code)+'</td><td>'+vd(r.amount)+'</td><td>'+vd(r.comm)+'</td><td>'+Math.round((r.rate||0)*100)+'%</td><td>'+r.status+'</td><td>'+((r.status==="pending"||r.status==="credit")?'<button class="g" data-av="'+r.id+'">Hủy</button>':'')+'</td></tr>').join(""))}
async function tml(){const j=await (await api("team")).json();$("#tmt").innerHTML="<tr><th>Ngày</th><th>Tên</th><th>Đơn vị</th><th>Số người</th><th>Email</th><th>Telegram</th><th>Ghi chú</th></tr>"+((j.items||[]).map(r=>"<tr><td>"+dt(r.at)+"</td><td>"+esc(r.name)+"</td><td>"+esc(r.org)+"</td><td>"+r.size+"</td><td>"+esc(r.email)+"</td><td>"+esc(r.tg)+"</td><td>"+esc(r.note)+"</td></tr>").join("")||"<tr><td colspan=7>Chưa có yêu cầu.</td></tr>")}
async function gw(){const j=await (await api("growth?days="+$("#gw").value)).json();if(!j.ok)return;const pc=(a,b)=>b?Math.round(a/b*100)+"%":"0%";
 $("#gwc").innerHTML=[["Tài khoản",j.accounts,"+"+j.accountsNew+" trong kỳ"],["Email đăng ký (lead)",j.leads,"+"+j.leadsNew+" trong kỳ"],["Tỷ lệ hoạt động",pc(j.accountsActive,j.accounts),j.accountsActive+" tài khoản mở web trong kỳ"],["Khách vào web",j.visitors,j.visitorsNew+" khách mới"],["Khách quay lại",pc(j.returning,j.visitors),j.returning+" người vào từ 2 ngày trở lên"]].map(a=>'<div class="c">'+a[0]+'<b>'+a[1]+'</b><small style="color:#127a3d">'+a[2]+'</small></div>').join("");
 const S=j.series||[],W=900,H=220,P=30,mx=Math.max(4,Math.ceil(Math.max(0,...S.map(x=>Math.max(x.visitors,x.signups,x.newVisitors)))/4)*4),X=i=>P+(S.length<2?0:i*(W-2*P)/(S.length-1)),Y=v=>H-P-v/mx*(H-2*P);
 const ln=(k,c)=>'<polyline fill="none" stroke="'+c+'" stroke-width="2.5" points="'+S.map((x,i)=>X(i).toFixed(1)+","+Y(x[k]).toFixed(1)).join(" ")+'"/>'+S.map((x,i)=>'<circle cx="'+X(i).toFixed(1)+'" cy="'+Y(x[k]).toFixed(1)+'" r="3" fill="'+c+'"><title>'+x.day+": "+x[k]+'</title></circle>').join("");
 const gr=[0,.25,.5,.75,1].map(f=>'<line x1="'+P+'" x2="'+(W-P)+'" y1="'+Y(mx*f)+'" y2="'+Y(mx*f)+'" stroke="#f3dbe6"/><text x="2" y="'+(Y(mx*f)+4)+'" font-size="11" fill="#8a6a78">'+Math.round(mx*f)+'</text>').join("");
 const st=Math.max(1,Math.ceil(S.length/8)),lb=S.map((x,i)=>i%st?"":'<text x="'+X(i)+'" y="'+(H-8)+'" font-size="11" text-anchor="middle" fill="#8a6a78">'+x.day.slice(8)+"/"+x.day.slice(5,7)+'</text>').join("");
 $("#gwch").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto">'+gr+ln("visitors","#2563eb")+ln("newVisitors","#d6246e")+ln("signups","#127a3d")+lb+'</svg>';
 $("#gwn").textContent="Khách = trình duyệt đã mở web (không lưu IP). Đo theo trình duyệt từ "+(j.since?j.since.slice(8)+"/"+j.since.slice(5,7)+"/"+j.since.slice(0,4):"hôm nay")+"; những ngày trước đó dùng số phiên của bảng sự kiện. Tỷ lệ hoạt động = tài khoản có mở web trong kỳ / tổng tài khoản.";
 gwOn(j);const t=(h,a)=>'<tr><th colspan="2">'+h+'</th></tr>'+(a.length?a.map(r=>'<tr><td>'+esc(r.k)+'</td><td>'+r.n+'</td></tr>').join(""):'<tr><td colspan="2">Chưa có dữ liệu</td></tr>');
 $("#gwt").innerHTML=t("Khách mới theo nguồn (UTM hoặc trang dẫn tới)",j.src||[])+t("Khách mới theo quốc gia",j.cc||[])}
function gwOn(j){$("#gwo").textContent="● Đang online ngay bây giờ: "+j.onlineN+" người";const D={desktop:"Máy tính",mobile:"Điện thoại",tablet:"Máy tính bảng"};$("#gwod").innerHTML=(j.online.dev||[]).map(r=>'<span class="c" style="padding:4px 10px">'+(D[r.k]||r.k)+": "+r.n+'</span>').join("")+(j.online.city||[]).map(r=>'<span class="c" style="padding:4px 10px">📍 '+esc(r.k)+": "+r.n+'</span>').join("")}
setInterval(()=>{if(!$("#app").hidden)gw().catch(()=>{})},60000);
async function all(){await Promise.all([stats(),gw(),members(),unm(),funnel(),fbl(),aff(),tml()])}
async function enter(){K=$("#k").value.trim()||K;sessionStorage.setItem("ak",K);try{await stats();$("#login").hidden=true;$("#app").hidden=false;await Promise.all([gw(),members(),unm(),funnel(),fbl(),aff(),tml()])}catch(e){alert("Sai khóa quản trị")}}
$("#fd").onchange=funnel;$("#gw").onchange=gw;$("#gwr").onclick=gw;$("#pg").onclick=async()=>{const j=await (await api("setpw",{method:"POST",body:JSON.stringify({email:$("#pe").value.trim(),password:$("#pp").value})})).json();say(j.ok?(j.changed?"Đã đặt lại mật khẩu.":"Không tìm thấy email này."):"Dữ liệu chưa hợp lệ (mật khẩu tối thiểu 8 ký tự).")};$("#go").onclick=enter;$("#k").onkeydown=e=>{if(e.key==="Enter")enter()};$("#s").onclick=members;$("#q").onkeydown=e=>{if(e.key==="Enter")members()};
$("#ex").onclick=async()=>{const r=await api("export");const b=await r.blob();const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="hoc-vien.csv";a.click()};
$("#gg").onclick=async()=>{const b={code:$("#gc").value.trim(),days:$("#gd").value,email:$("#ge").value.trim(),note:$("#gn").value.trim(),plan:"manual"};const j=await (await api("grant",{method:"POST",body:JSON.stringify(b)})).json();say(j.ok?"Đã cấp: "+j.hv+" đến "+j.exp:"Lỗi: "+(j.error||""));if(j.ok)all()};
document.addEventListener("click",async e=>{const t=e.target;
 if(t.dataset.af){afd(t.dataset.af);return}
 if(t.dataset.ap){if(!confirm("Xác nhận đã chuyển khoản "+vd(Number(t.dataset.am))+" cho mã "+t.dataset.ap+"?"))return;const j=await (await api("affpay",{method:"POST",body:JSON.stringify({ref:t.dataset.ap})})).json();say(j.ok?"Đã ghi nhận chi trả "+vd(j.amount):"Không có số dư chờ");aff();return}
 if(t.dataset.av){if(!confirm("Hủy khoản hoa hồng này?"))return;const j=await (await api("affvoid",{method:"POST",body:JSON.stringify({id:t.dataset.av})})).json();say(j.ok?"Đã hủy":"Lỗi");aff();return}
 if(t.dataset.f){const j=await (await api("fbset",{method:"POST",body:JSON.stringify({id:t.dataset.id,status:t.dataset.f})})).json();say(j.ok?"Đã cập nhật":"Lỗi");if(j.ok)fbl()}
 if(t.dataset.e){const x=prompt("Hạn mới của "+t.dataset.e+" (năm-tháng-ngày)",t.dataset.x||"");if(!x)return;const j=await (await api("setexp",{method:"POST",body:JSON.stringify({hv:t.dataset.e,exp:x})})).json();say(j.ok?"Đã sửa hạn":"Lỗi: "+(j.error||""));if(j.ok)all()}
 if(t.dataset.u){const c=prompt("Mã thanh toán 6 ký tự",t.dataset.c||"");if(!c)return;const d=prompt("Số ngày cấp","30");if(!d)return;const j=await (await api("grant",{method:"POST",body:JSON.stringify({code:c,days:d,tx:t.dataset.u,plan:"manual"})})).json();say(j.ok?"Đã cấp: "+j.hv+" đến "+j.exp:"Lỗi: "+(j.error||""));if(j.ok)all()}});
if(K){$("#k").value=K;enter()}
</script></main></body></html>`;
/* ===== v9: bạn bè (Friends) =====
   Không lưu và không lộ email. Bạn bè chỉ thấy: tên hiển thị, avatar, quốc gia (tùy chọn), chuỗi ngày, XP tuần.
   Chỉ gửi tin nhắn mẫu có sẵn (không có chat tự do). Có chặn, báo cáo, và xóa toàn bộ dữ liệu bạn bè. */
const FR_AL="ABCDEFGHJKLMNPQRSTUVWXYZ23456789",FR_MAX=100,FR_REQ_DAY=30,FR_MSG_DAY=40,FR_GOAL=4,FR_MIS_XP=60,FR_INV_XP=50,FR_INV_MAX=10,FR_AV=12,FR_PRESET=12,FR_XPCAP=1500;
/* ===== v13: giải đấu tuần (6 hạng) và bảng xếp hạng thế giới tự nguyện =====
   Không có người dùng giả. Lên hạng khi XP tuần đạt ngưỡng và học đủ ngày; xuống hạng khi XP tuần dưới ngưỡng giữ hạng.
   Chấm điểm "lười": mỗi lần mở Bạn bè, tối đa 3 tuần đã qua được chấm. Bảng thế giới chỉ gồm người tự bật. */
const FR_TIERS=6,FR_PROMO=[120,160,200,260,340,0],FR_KEEP=[0,30,60,90,130,180],FR_PDAYS=3,FR_WORLD_N=30;
let frCols=false;
async function addCols(DB,table,defs){
 let have=new Set();try{have=new Set(((await DB.prepare("PRAGMA table_info("+table+")").all()).results||[]).map(r=>r.name))}catch(e){}
 for(const c of defs){if(!have.has(c.split(" ")[0])){try{await DB.prepare("ALTER TABLE "+table+" ADD COLUMN "+c).run()}catch(e){}}}}
async function frCol(DB){
 if(frCols)return;
 await addCols(DB,"fprof",["tier INTEGER DEFAULT 0","tierwk INTEGER DEFAULT 0","lres INTEGER DEFAULT 0","lxp INTEGER DEFAULT 0","lwk INTEGER DEFAULT 0","world INTEGER DEFAULT 0","look TEXT","mmode INTEGER DEFAULT 0","mlat REAL","mlon REAL","mat INTEGER DEFAULT 0","pw INTEGER DEFAULT 0","story TEXT","sat INTEGER DEFAULT 0","sbg INTEGER DEFAULT 0"]);
 try{await DB.prepare("CREATE INDEX IF NOT EXISTS fprof_w ON fprof(world,tier)").run()}catch(e){}
 try{await DB.prepare("CREATE INDEX IF NOT EXISTS fprof_sat ON fprof(sat)").run()}catch(e){}
 frCols=true}
async function frLeague(DB,me,ws){
 me.tier=me.tier||0;
 if(!me.tierwk){me.tierwk=ws;await DB.prepare("UPDATE fprof SET tier=0,tierwk=? WHERE uid=?").bind(ws,me.uid).run();return}
 if(me.tierwk>=ws)return;
 let w=Math.max(me.tierwk,ws-21),res=0,lxp=0,lwk=me.lwk||0;
 const r=(await DB.prepare("SELECT day,xp FROM fxp WHERE uid=? AND day>=? AND day<?").bind(me.uid,w,ws).all()).results||[];
 for(;w<ws;w+=7){
  let xp=0,days=0;r.forEach(x=>{if(x.day>=w&&x.day<w+7){xp+=x.xp;if(x.xp>0)days++}});
  const t=me.tier;
  if(t<FR_TIERS-1&&xp>=FR_PROMO[t]&&days>=FR_PDAYS){me.tier=t+1;res=1}
  else if(t>0&&xp<FR_KEEP[t]){me.tier=t-1;res=-1}
  else res=0;
  lxp=xp;lwk=w}
 me.tierwk=ws;me.lres=res;me.lxp=lxp;me.lwk=lwk;
 await DB.prepare("UPDATE fprof SET tier=?,tierwk=?,lres=?,lxp=?,lwk=? WHERE uid=?").bind(me.tier,ws,res,lxp,lwk,me.uid).run()}
const dayN=()=>Math.floor(Date.now()/864e5);
const weekStart=d=>d-((d+3)%7);
const SCHEMA_V="26";let booted=false;
async function bootDB(DB){
 if(booted)return;
 try{const r=await DB.prepare("SELECT v FROM ffmeta WHERE k='schema'").first();if(r&&r.v===SCHEMA_V){booted=true;ready=true;frReady=true;frCols=true;trReady=true;return}}catch(e){}
 await init(DB);await frInit(DB);await trInit(DB);
 try{await DB.batch([DB.prepare("CREATE TABLE IF NOT EXISTS ffmeta(k TEXT PRIMARY KEY,v TEXT)"),DB.prepare("INSERT OR REPLACE INTO ffmeta(k,v) VALUES('schema',?)").bind(SCHEMA_V)])}catch(e){}
 booted=true}
let frReady=false;
async function frInit(DB){
 if(frReady)return;
 await DB.batch([
  DB.prepare("CREATE TABLE IF NOT EXISTS fprof(uid INTEGER PRIMARY KEY,handle TEXT NOT NULL,hl TEXT UNIQUE,av INTEGER DEFAULT 0,cc TEXT,code TEXT UNIQUE NOT NULL,streak INTEGER DEFAULT 0,last INTEGER,at INTEGER,banned INTEGER DEFAULT 0)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fxp(uid INTEGER,day INTEGER,xp INTEGER,PRIMARY KEY(uid,day))"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fship(a INTEGER,b INTEGER,rq INTEGER,st TEXT,at INTEGER,via TEXT,ba INTEGER DEFAULT 0,bb INTEGER DEFAULT 0,PRIMARY KEY(a,b))"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fship_b ON fship(b)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fmsg(id INTEGER PRIMARY KEY AUTOINCREMENT,frm INTEGER,tto INTEGER,p INTEGER,at INTEGER,seen INTEGER DEFAULT 0)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fmsg_to ON fmsg(tto,seen)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fblock(uid INTEGER,blk INTEGER,at INTEGER,PRIMARY KEY(uid,blk))"),
  DB.prepare("CREATE TABLE IF NOT EXISTS freport(id INTEGER PRIMARY KEY AUTOINCREMENT,frm INTEGER,tgt INTEGER,r INTEGER,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fmis(a INTEGER,b INTEGER,wk INTEGER,ca INTEGER DEFAULT 0,cb INTEGER DEFAULT 0,PRIMARY KEY(a,b,wk))"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fchat(id INTEGER PRIMARY KEY AUTOINCREMENT,room TEXT NOT NULL,uid INTEGER NOT NULL,t TEXT NOT NULL,at INTEGER,hid INTEGER DEFAULT 0,rp INTEGER DEFAULT 0)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fchat_room ON fchat(room,id)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fchat_uid ON fchat(uid,at)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fchatrep(mid INTEGER,uid INTEGER,at INTEGER,PRIMARY KEY(mid,uid))"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fstlike(uid INTEGER,own INTEGER,sat INTEGER,PRIMARY KEY(uid,own))"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fstlike_own ON fstlike(own,sat)")
 ]);
 await frCol(DB);frReady=true}
function frCode(){const a=new Uint8Array(8);crypto.getRandomValues(a);return[...a].map(x=>FR_AL[x%32]).join("")}
function frHandle(h){
 h=String(h||"").normalize("NFKC").replace(/\s+/g," ").trim();
 if(h.length<2||h.length>20||!/^[\p{L}\p{N}_. ]+$/u.test(h)||/https?|www|\.com/i.test(h))return"";
 return h}
async function frJoin(DB,uid,handle,av){
 let h=frHandle(handle);
 for(let i=0;i<8;i++){
  const hh=h||("Learner"+(1000+Math.floor(Math.random()*9000)));
  const ex=await DB.prepare("SELECT uid FROM fprof WHERE hl=?").bind(hh.toLowerCase()).first();
  if(ex){if(h)return"taken";continue}
  try{await DB.prepare("INSERT INTO fprof(uid,handle,hl,av,code,at) VALUES(?,?,?,?,?,?)").bind(uid,hh,hh.toLowerCase(),av,frCode(),Date.now()).run();return"ok"}catch(e){}}
 return"error"}
const frPair=(x,y)=>x<y?[x,y]:[y,x];
async function frBlocked(DB,x,y){return!!(await DB.prepare("SELECT 1 FROM fblock WHERE (uid=? AND blk=?) OR (uid=? AND blk=?)").bind(x,y,y,x).first())}
async function frWeek(DB,uids,ws){
 if(!uids.length)return{};
 const q=uids.map(()=>"?").join(","),r=await DB.prepare("SELECT uid,day,xp FROM fxp WHERE uid IN ("+q+") AND day>=? AND day<?").bind(...uids,ws,ws+7).all();
 const o={};uids.forEach(u=>o[u]={xp:0,days:0,d:[0,0,0,0,0,0,0]});
 (r.results||[]).forEach(x=>{const w=o[x.uid];w.xp+=x.xp;if(x.xp>0)w.days++;w.d[x.day-ws]=x.xp});return o}
const frLook=v=>{const a=String(v||"").split(".");if(a.length!==12)return"";const n=a.map(x=>/^\d{1,2}$/.test(x)?parseInt(x,10):-1);return n.every(x=>x>=0&&x<=60)?n.join("."):""};
const frPub=(p,w)=>({code:p.code,handle:p.handle,av:p.av,look:p.look||"",cc:p.cc||"",streak:p.streak||0,tier:p.tier||0,xp:w?w.xp:0,days:w?w.days:0});
async function frState(DB,uid,me){
 const t=dayN(),ws=weekStart(t);
 await frLeague(DB,me,ws);
 const rows=(await DB.prepare("SELECT * FROM fship WHERE a=? OR b=?").bind(uid,uid).all()).results||[];
 const bl=(await DB.prepare("SELECT blk FROM fblock WHERE uid=?").bind(uid).all()).results||[];
 const blm=(await DB.prepare("SELECT uid FROM fblock WHERE blk=?").bind(uid).all()).results||[];
 const hid=new Set(bl.map(x=>x.blk).concat(blm.map(x=>x.uid)));
 const others=rows.map(r=>r.a===uid?r.b:r.a).filter(x=>!hid.has(x));
 const profs={};
 if(others.length){const q=others.map(()=>"?").join(",");((await DB.prepare("SELECT * FROM fprof WHERE uid IN ("+q+") AND banned=0").bind(...others).all()).results||[]).forEach(p=>profs[p.uid]=p)}
 const wk=await frWeek(DB,[uid].concat(Object.keys(profs).map(Number)),ws);
 const friends=[],incoming=[],outgoing=[],bonus=[],mis=[];
 const ms=(await DB.prepare("SELECT * FROM fmis WHERE wk=? AND (a=? OR b=?)").bind(ws,uid,uid).all()).results||[];
 rows.forEach(r=>{
  const o=r.a===uid?r.b:r.a,p=profs[o];if(!p)return;
  if(r.st==="p"){(r.rq===uid?outgoing:incoming).push(frPub(p,null));return}
  const f=frPub(p,wk[o]),my=wk[uid]||{days:0};
  const mm=ms.find(x=>x.a===r.a&&x.b===r.b),claimed=mm?(r.a===uid?mm.ca:mm.cb):0;
  f.mis={mine:my.days,theirs:f.days,goal:FR_GOAL,done:my.days>=FR_GOAL&&f.days>=FR_GOAL,claimed:!!claimed};
  f.d=(wk[o]||{d:[]}).d;
  friends.push(f);
  const mine=r.a===uid?r.ba:r.bb;if(r.via==="i"&&!mine)bonus.push(p.code)});
 const board=friends.map(f=>({code:f.code,handle:f.handle,look:f.look,av:f.av,cc:f.cc,tier:f.tier,streak:f.streak,xp:f.xp,days:f.days})).concat([Object.assign(frPub(me,wk[uid]),{me:true})]).sort((x,y)=>y.xp-x.xp||y.streak-x.streak);
 const inbox=((await DB.prepare("SELECT m.id,m.p,m.at,m.seen,f.handle,f.code,f.av FROM fmsg m JOIN fprof f ON f.uid=m.frm WHERE m.tto=? ORDER BY m.id DESC LIMIT 30").bind(uid).all()).results||[]).filter(m=>true);
 const blocked=[];
 if(bl.length){const q=bl.map(()=>"?").join(",");((await DB.prepare("SELECT code,handle,av FROM fprof WHERE uid IN ("+q+")").bind(...bl.map(x=>x.blk)).all()).results||[]).forEach(b=>blocked.push(b))}
 const done=(await DB.prepare("SELECT COUNT(*) n FROM fship WHERE via='i' AND ((a=? AND ba=1) OR (b=? AND bb=1))").bind(uid,uid).first()).n||0;
 const bn=Math.max(0,Math.min(bonus.length,FR_INV_MAX-done));
 return{ok:true,joined:true,me:{code:me.code,handle:me.handle,av:me.av,look:me.look||"",mmode:me.mmode||0,cc:me.cc||"",tier:me.tier||0,world:me.world?1:0,streak:me.streak||0,xp:(wk[uid]||{xp:0}).xp,days:(wk[uid]||{days:0}).days,d:(wk[uid]||{d:[]}).d},
  friends,incoming,outgoing,board,inbox,blocked,unread:inbox.filter(m=>!m.seen).length,bonus:{n:bn,xp:bn*FR_INV_XP},week:ws,weekEnd:ws+7,today:t,
  league:{tier:me.tier||0,tiers:FR_TIERS,promo:FR_PROMO,keep:FR_KEEP,pdays:FR_PDAYS,last:me.lwk?{res:me.lres||0,xp:me.lxp||0,wk:me.lwk}:null},
  rules:{goal:FR_GOAL,misXp:FR_MIS_XP,invXp:FR_INV_XP,max:FR_MAX,presets:FR_PRESET,avatars:FR_AV}}}

/* ---- chat chung ---- */
const CH_ROOM=/^(global|l_[a-z]{2}|c_[A-Z]{2}|d_[A-Z2-9]{8}_[A-Z2-9]{8})$/;
async function chAuth(DB,room,me,uid){
 if(room.charAt(0)!=="d")return true;
 const a=room.slice(2,10),b=room.slice(11,19);if(a>=b)return false;
 if(me.code!==a&&me.code!==b)return false;
 const o=await DB.prepare("SELECT uid,banned FROM fprof WHERE code=?").bind(me.code===a?b:a).first();
 if(!o||o.banned)return false;
 return!(await frBlocked(DB,uid,o.uid))}
const CH_MAX=200,CH_GAP=2500,CH_PERMIN=14,CH_KEEP=300,CH_REP_HIDE=3,CH_MUTE_N=3;
const CH_BAD=["fuck","fucking","fucker","shit","bitch","asshole","dick","pussy","cunt","nigger","nigga","faggot","whore","slut","rape","rapist","kys","retard","dmm","vcl","vkl","du ma","puta","puto","mierda","pendejo","cabron","hure","scheisse","fotze","putain","merde","connard","salope","cazzo","merda","porra","blyat"];
const CH_BADV=["lồn","cặc","buồi","địt","đụ","đĩ","đéo"];
const CH_FOLD=t=>t.normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/đ/g,"d").replace(/Đ/g,"d").toLowerCase().replace(/[@]/g,"a").replace(/\$/g,"s").replace(/0/g,"o").replace(/1/g,"i").replace(/3/g,"e").replace(/4/g,"a").replace(/5/g,"s");
function chCheck(t){
 const raw=t;
 if(/https?:|www\.|[a-z0-9-]+\.(com|net|org|io|me|vn|co|xyz|ly|app|info|biz|top|site|link)\b|t\.me|wa\.me/i.test(raw))return"contact";
 if(/[^\s@]+@[^\s@]+/.test(raw))return"contact";
 if(/@\w{3,}/.test(raw))return"contact";
 if(/(\d[\s.\-()]*){7,}/.test(raw))return"contact";
 if(/\b(add|dm|contact|text|call|message|inbox|ib|chat)\b.{0,20}\b(telegram|whatsapp|zalo|wechat|viber|kakao|line|snap|snapchat|insta|instagram|signal|discord)\b/i.test(raw))return"contact";
 {const vt=(raw.toLowerCase().normalize("NFC").match(/[\p{L}]+/gu)||[]);if(vt.some(w=>CH_BADV.indexOf(w)>=0))return"bad"}
 const f=CH_FOLD(raw),toks=f.split(/[^a-z]+/).filter(Boolean),set=new Set(toks);
 for(const w of CH_BAD){if(w.indexOf(" ")>0){if((" "+toks.join(" ")+" ").indexOf(" "+w+" ")>=0)return"bad"}else if(set.has(w))return"bad"}
 if(/(.)\1{9,}/.test(raw))return"spam";
 const up=raw.replace(/[^A-Z]/g,"").length,al=raw.replace(/[^A-Za-z]/g,"").length;if(al>=14&&up/al>.8)return"spam";
 return""}
async function chHidden(DB,uid){const r=(await DB.prepare("SELECT blk u FROM fblock WHERE uid=? UNION SELECT uid u FROM fblock WHERE blk=?").bind(uid,uid).all()).results||[];return new Set(r.map(x=>x.u))}
const chOut=(r,uid)=>({id:r.id,code:r.code,handle:r.handle,look:r.look||"",av:r.av||0,cc:r.cc||"",pw:r.pw||0,t:r.t,at:r.at,me:r.uid===uid});
const SV_MAX=700000;let svReady=false;
async function svInit(DB){if(svReady)return;await DB.prepare("CREATE TABLE IF NOT EXISTS fsvid(uid INTEGER PRIMARY KEY,sat INTEGER,mime TEXT,d TEXT)").run();svReady=true}
function svMime(u){if(u.length>12&&u[0]===0x1A&&u[1]===0x45&&u[2]===0xDF&&u[3]===0xA3)return"video/webm";if(u.length>12&&u[4]===0x66&&u[5]===0x74&&u[6]===0x79&&u[7]===0x70)return"video/mp4";return""}
function svB64(u){let t="";for(let i=0;i<u.length;i+=0x8000)t+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(t)}
function svFromB64(b){const t=atob(b),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);return u}
/* ---- bảng tin: sửa câu, hỏi cách nói, chia sẻ ---- */
const FD_K=["fix","ask","share"],FD_KEEP=45*864e5,FD_REP_HIDE=3;
let fdReady=false;
async function fdInit(DB){
 if(fdReady)return;
 await DB.batch([
  DB.prepare("CREATE TABLE IF NOT EXISTS fpost(id INTEGER PRIMARY KEY AUTOINCREMENT,uid INTEGER NOT NULL,k TEXT,t TEXT,note TEXT,at INTEGER,lk INTEGER DEFAULT 0,an INTEGER DEFAULT 0,best INTEGER DEFAULT 0,hid INTEGER DEFAULT 0)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fpost_at ON fpost(at)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fans(id INTEGER PRIMARY KEY AUTOINCREMENT,pid INTEGER NOT NULL,uid INTEGER NOT NULL,t TEXT,why TEXT,at INTEGER,ok INTEGER DEFAULT 0,hid INTEGER DEFAULT 0)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fans_pid ON fans(pid)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fplike(pid INTEGER,uid INTEGER,PRIMARY KEY(pid,uid))"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fprep(k TEXT,tid INTEGER,uid INTEGER,at INTEGER,PRIMARY KEY(k,tid,uid))")]);
 fdReady=true}
const fdTxt=(s,n)=>String(s==null?"":s).normalize("NFKC").replace(/[\u0000-\u001f\u007f​-‏‪-‮⁦-⁩]/g," ").replace(/\s+/g," ").trim().slice(0,n);
const fdU=r=>({code:r.code,handle:r.handle,av:r.av||0,look:r.look||"",cc:r.cc||"",pts:r.pts||0});
const fdPost=(r,liked,best)=>({id:r.id,k:r.k,t:r.t,note:r.note||"",at:r.at,lk:r.lk||0,an:r.an||0,hasBest:r.best?1:0,liked:liked?1:0,mine:r.mine?1:0,u:fdU(r),best:best||null});
async function fdPts(DB,uids){
 const o={};if(!uids.length)return o;
 const q=uids.map(()=>"?").join(",");
 ((await DB.prepare("SELECT uid,COUNT(*) n FROM fans WHERE ok=1 AND uid IN ("+q+") GROUP BY uid").bind(...uids).all()).results||[]).forEach(r=>o[r.uid]=r.n);return o}
async function fdGet(DB,me,uid,path,url){
 const now=Date.now(),hide=await chHidden(DB,uid);
 if(path==="feed"){
  const k=url.searchParams.get("k")||"",cc=(url.searchParams.get("cc")||"").toUpperCase().slice(0,2),before=parseInt(url.searchParams.get("before")||"0",10)||0,mine=url.searchParams.get("mine")==="1";
  let sql="SELECT p.*,f.handle,f.code,f.av,f.look,f.cc FROM fpost p JOIN fprof f ON f.uid=p.uid WHERE p.hid=0 AND f.banned=0 AND p.at>?";const a=[now-FD_KEEP];
  if(FD_K.includes(k)){sql+=" AND p.k=?";a.push(k)}
  if(k==="open"){sql+=" AND p.k IN ('fix','ask') AND p.best=0"}
  if(/^[A-Z]{2}$/.test(cc)){sql+=" AND f.cc=?";a.push(cc)}
  if(mine){sql+=" AND p.uid=?";a.push(uid)}
  if(before>0){sql+=" AND p.id<?";a.push(before)}
  sql+=" ORDER BY p.id DESC LIMIT 25";
  const rows=((await DB.prepare(sql).bind(...a).all()).results||[]).filter(r=>r.uid===uid||!hide.has(r.uid));
  const ids=rows.map(r=>r.id),likes=new Set(),bests={};
  if(ids.length){const q=ids.map(()=>"?").join(",");
   ((await DB.prepare("SELECT pid FROM fplike WHERE uid=? AND pid IN ("+q+")").bind(uid,...ids).all()).results||[]).forEach(x=>likes.add(x.pid));
   ((await DB.prepare("SELECT a.pid,a.t,a.why,f.handle FROM fans a JOIN fprof f ON f.uid=a.uid WHERE a.ok=1 AND a.hid=0 AND a.pid IN ("+q+")").bind(...ids).all()).results||[]).forEach(x=>bests[x.pid]={t:x.t,why:x.why||"",handle:x.handle})}
  const pts=await fdPts(DB,[...new Set(rows.map(r=>r.uid))]);
  rows.forEach(r=>{r.pts=pts[r.uid]||0;r.mine=r.uid===uid});
  const myPts=(await fdPts(DB,[uid]))[uid]||0;
  return json({ok:true,posts:rows.map(r=>fdPost(r,likes.has(r.id),bests[r.id])),more:rows.length>=25,pts:myPts})}
 if(path==="feedthread"){
  const id=parseInt(url.searchParams.get("id")||"0",10);
  const p=await DB.prepare("SELECT p.*,f.handle,f.code,f.av,f.look,f.cc FROM fpost p JOIN fprof f ON f.uid=p.uid WHERE p.id=? AND p.hid=0 AND f.banned=0").bind(id).first();
  if(!p||(p.uid!==uid&&hide.has(p.uid)))return json({ok:false,error:"gone"},404);
  const rows=((await DB.prepare("SELECT a.*,f.handle,f.code,f.av,f.look,f.cc FROM fans a JOIN fprof f ON f.uid=a.uid WHERE a.pid=? AND a.hid=0 AND f.banned=0 ORDER BY a.ok DESC,a.id ASC LIMIT 60").bind(id).all()).results||[]).filter(r=>r.uid===uid||!hide.has(r.uid));
  const pts=await fdPts(DB,[...new Set(rows.map(r=>r.uid).concat([p.uid]))]);
  p.pts=pts[p.uid]||0;p.mine=p.uid===uid;
  const lk=await DB.prepare("SELECT 1 x FROM fplike WHERE pid=? AND uid=?").bind(id,uid).first();
  return json({ok:true,post:fdPost(p,!!lk,null),answers:rows.map(r=>({id:r.id,t:r.t,why:r.why||"",at:r.at,ok:r.ok?1:0,mine:r.uid===uid?1:0,u:fdU(Object.assign({},r,{pts:pts[r.uid]||0}))}))})}
 if(path==="feedtop"){
  const since=now-30*864e5;
  const us=((await DB.prepare("SELECT a.uid,COUNT(*) n,f.handle,f.code,f.av,f.look,f.cc FROM fans a JOIN fprof f ON f.uid=a.uid WHERE a.ok=1 AND a.at>? AND f.banned=0 GROUP BY a.uid ORDER BY n DESC LIMIT 15").bind(since).all()).results||[]).filter(r=>r.uid===uid||!hide.has(r.uid));
  const cs=((await DB.prepare("SELECT f.cc cc,COUNT(*) n FROM fans a JOIN fprof f ON f.uid=a.uid WHERE a.ok=1 AND a.at>? AND f.banned=0 AND f.cc IS NOT NULL AND f.cc<>'' GROUP BY f.cc ORDER BY n DESC LIMIT 10").bind(since).all()).results||[]);
  const mine=(await DB.prepare("SELECT COUNT(*) n FROM fans WHERE ok=1 AND uid=?").bind(uid).first()).n||0;
  return json({ok:true,users:us.map(r=>Object.assign(fdU(r),{n:r.n})),countries:cs.map(r=>({cc:r.cc,n:r.n})),mine})}
 return json({ok:false,error:"not_found"},404)}
async function fdPostApi(DB,me,uid,path,b){
 const now=Date.now();
 if(me.banned)return json({ok:false,error:"banned"},403);
 if(path==="feedpost"){
  const k=String(b.k||"");if(!FD_K.includes(k))return json({ok:false,error:"bad_kind"},400);
  const t=fdTxt(b.t,240),note=fdTxt(b.note,140);
  if(t.length<4)return json({ok:false,error:"empty"},400);
  for(const f of [t,note]){if(!f)continue;const bad=chCheck(f);if(bad)return json({ok:false,error:bad},400)}
  const mu=(await DB.prepare("SELECT COUNT(*) n FROM fpost WHERE uid=? AND hid=1 AND at>?").bind(uid,now-864e5).first()).n||0;
  if(mu>=2)return json({ok:false,error:"muted"},403);
  const last=await DB.prepare("SELECT t,at FROM fpost WHERE uid=? ORDER BY id DESC LIMIT 1").bind(uid).first();
  if(last&&now-last.at<45e3)return json({ok:false,error:"slow"},429);
  if(last&&last.t===t&&now-last.at<36e5)return json({ok:false,error:"dup"},400);
  const dn=(await DB.prepare("SELECT COUNT(*) n FROM fpost WHERE uid=? AND at>?").bind(uid,now-864e5).first()).n||0;
  if(dn>=8)return json({ok:false,error:"daily"},429);
  const r=await DB.prepare("INSERT INTO fpost(uid,k,t,note,at) VALUES(?,?,?,?,?)").bind(uid,k,t,note,now).run();
  try{await DB.prepare("DELETE FROM fans WHERE pid IN (SELECT id FROM fpost WHERE at<?)").bind(now-FD_KEEP).run();await DB.prepare("DELETE FROM fpost WHERE at<?").bind(now-FD_KEEP).run()}catch(e){}
  return json({ok:true,id:r.meta&&r.meta.last_row_id})}
 if(path==="feedans"){
  const pid=parseInt(b.pid,10),t=fdTxt(b.t,240),why=fdTxt(b.why,140);
  if(!pid)return json({ok:false,error:"gone"},404);
  const p=await DB.prepare("SELECT * FROM fpost WHERE id=? AND hid=0").bind(pid).first();
  if(!p)return json({ok:false,error:"gone"},404);
  if(p.uid===uid&&p.k!=="share")return json({ok:false,error:"own"},400);
  if(p.uid!==uid&&await frBlocked(DB,uid,p.uid))return json({ok:false,error:"forbidden"},403);
  if(t.length<2)return json({ok:false,error:"empty"},400);
  for(const f of [t,why]){if(!f)continue;const bad=chCheck(f);if(bad)return json({ok:false,error:bad},400)}
  const mu=(await DB.prepare("SELECT COUNT(*) n FROM fans WHERE uid=? AND hid=1 AND at>?").bind(uid,now-864e5).first()).n||0;
  if(mu>=3)return json({ok:false,error:"muted"},403);
  const last=await DB.prepare("SELECT at FROM fans WHERE uid=? ORDER BY id DESC LIMIT 1").bind(uid).first();
  if(last&&now-last.at<8e3)return json({ok:false,error:"slow"},429);
  const dup=await DB.prepare("SELECT COUNT(*) n FROM fans WHERE pid=? AND uid=?").bind(pid,uid).first();
  if(p.k!=="share"&&dup.n>=1)return json({ok:false,error:"dup"},409);
  if(dup.n>=5)return json({ok:false,error:"dup"},409);
  const dn=(await DB.prepare("SELECT COUNT(*) n FROM fans WHERE uid=? AND at>?").bind(uid,now-864e5).first()).n||0;
  if(dn>=40)return json({ok:false,error:"daily"},429);
  const r=await DB.prepare("INSERT INTO fans(pid,uid,t,why,at) VALUES(?,?,?,?,?)").bind(pid,uid,t,why,now).run();
  await DB.prepare("UPDATE fpost SET an=an+1 WHERE id=?").bind(pid).run();
  return json({ok:true,id:r.meta&&r.meta.last_row_id})}
 if(path==="feedbest"){
  const aid=parseInt(b.aid,10);
  const a=await DB.prepare("SELECT * FROM fans WHERE id=? AND hid=0").bind(aid).first();
  if(!a)return json({ok:false,error:"gone"},404);
  const p=await DB.prepare("SELECT * FROM fpost WHERE id=? AND hid=0").bind(a.pid).first();
  if(!p||p.uid!==uid||p.k==="share")return json({ok:false,error:"forbidden"},403);
  if(a.uid===uid)return json({ok:false,error:"own"},400);
  if(p.best)return json({ok:false,error:"done"},409);
  await DB.prepare("UPDATE fans SET ok=1 WHERE id=?").bind(aid).run();
  await DB.prepare("UPDATE fpost SET best=? WHERE id=?").bind(aid,p.id).run();
  return json({ok:true})}
 if(path==="feedlike"){
  const pid=parseInt(b.pid,10);
  const p=await DB.prepare("SELECT uid FROM fpost WHERE id=? AND hid=0").bind(pid).first();
  if(!p)return json({ok:false,error:"gone"},404);
  const ex=await DB.prepare("SELECT 1 x FROM fplike WHERE pid=? AND uid=?").bind(pid,uid).first();
  if(ex){await DB.prepare("DELETE FROM fplike WHERE pid=? AND uid=?").bind(pid,uid).run();await DB.prepare("UPDATE fpost SET lk=MAX(0,lk-1) WHERE id=?").bind(pid).run();return json({ok:true,liked:0})}
  await DB.prepare("INSERT INTO fplike(pid,uid) VALUES(?,?)").bind(pid,uid).run();await DB.prepare("UPDATE fpost SET lk=lk+1 WHERE id=?").bind(pid).run();return json({ok:true,liked:1})}
 if(path==="feedrep"){
  const kind=b.k==="a"?"a":"p",id=parseInt(b.id,10);
  const row=kind==="a"?await DB.prepare("SELECT uid FROM fans WHERE id=? AND hid=0").bind(id).first():await DB.prepare("SELECT uid FROM fpost WHERE id=? AND hid=0").bind(id).first();
  if(!row)return json({ok:false,error:"gone"},404);
  if(row.uid===uid)return json({ok:false,error:"own"},400);
  const n=(await DB.prepare("SELECT COUNT(*) n FROM fprep WHERE uid=? AND at>?").bind(uid,now-864e5).first()).n;if(n>=15)return json({ok:false,error:"rate"},429);
  try{await DB.prepare("INSERT INTO fprep(k,tid,uid,at) VALUES(?,?,?,?)").bind(kind,id,uid,now).run()}catch(e){}
  const c=(await DB.prepare("SELECT COUNT(*) n FROM fprep WHERE k=? AND tid=?").bind(kind,id).first()).n||0;
  if(c>=FD_REP_HIDE){if(kind==="a"){await DB.prepare("UPDATE fans SET hid=1 WHERE id=?").bind(id).run()}else{await DB.prepare("UPDATE fpost SET hid=1 WHERE id=?").bind(id).run()}}
  return json({ok:true,hidden:c>=FD_REP_HIDE})}
 if(path==="feeddel"){
  const kind=b.k==="a"?"a":"p",id=parseInt(b.id,10);
  if(kind==="a"){const a=await DB.prepare("SELECT pid FROM fans WHERE id=? AND uid=? AND hid=0 AND ok=0").bind(id,uid).first();if(!a)return json({ok:false,error:"gone"},404);await DB.prepare("UPDATE fans SET hid=1 WHERE id=?").bind(id).run();await DB.prepare("UPDATE fpost SET an=MAX(0,an-1) WHERE id=?").bind(a.pid).run();return json({ok:true})}
  const r=await DB.prepare("UPDATE fpost SET hid=1 WHERE id=? AND uid=?").bind(id,uid).run();return json({ok:!!(r.meta&&r.meta.changes!==0)})}
 return json({ok:false,error:"not_found"},404)}
async function frApi(req,env,url){
 if(!env.DB)return json({ok:false,error:"no_db"},503);await bootDB(env.DB);
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 const DB=env.DB,uid=u.id,path=url.pathname.replace(/^\/api\/fr\/?/,"");
 const me=await DB.prepare("SELECT * FROM fprof WHERE uid=?").bind(uid).first();
 if(/^feed(thread|top)?$/.test(path)&&req.method==="GET"){if(!me)return json({ok:true,joined:false});await fdInit(DB);return await fdGet(DB,me,uid,path,url)}
 if(path==="state"&&req.method==="GET")return json(me?await frState(DB,uid,me):{ok:true,joined:false});
 if(path==="world"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  const ws=weekStart(dayN());await frLeague(DB,me,ws);
  const tier=me.tier||0,base=" FROM fprof p JOIN fxp x ON x.uid=p.uid AND x.day>=? AND x.day<? WHERE p.world=1 AND p.banned=0 AND p.tier=?";
  if(!me.world){const n=(await DB.prepare("SELECT COUNT(DISTINCT p.uid) n"+base).bind(ws,ws+7,tier).first()).n||0;return json({ok:true,joined:true,world:false,tier,n})}
  const hidr=(await DB.prepare("SELECT blk u FROM fblock WHERE uid=? UNION SELECT uid u FROM fblock WHERE blk=?").bind(uid,uid).all()).results||[],hid=new Set(hidr.map(x=>x.u));
  const q=(await DB.prepare("SELECT p.uid,p.code,p.handle,p.av,p.look,p.cc,p.streak,SUM(x.xp) xp"+base+" GROUP BY p.uid HAVING xp>0 ORDER BY xp DESC, p.streak DESC LIMIT ?").bind(ws,ws+7,tier,FR_WORLD_N+hid.size).all()).results||[];
  const mine=(await DB.prepare("SELECT COALESCE(SUM(xp),0) xp FROM fxp WHERE uid=? AND day>=? AND day<?").bind(uid,ws,ws+7).first()).xp||0;
  const ahead=(await DB.prepare("SELECT COUNT(*) n FROM (SELECT p.uid,SUM(x.xp) xp"+base+" AND p.uid<>? GROUP BY p.uid HAVING xp>?)").bind(ws,ws+7,tier,uid,mine).first()).n||0;
  const tot=(await DB.prepare("SELECT COUNT(*) n FROM (SELECT p.uid"+base+" AND p.uid<>? GROUP BY p.uid HAVING SUM(x.xp)>0)").bind(ws,ws+7,tier,uid).first()).n||0;
  const fr=(await DB.prepare("SELECT * FROM fship WHERE a=? OR b=?").bind(uid,uid).all()).results||[],rel={};
  fr.forEach(r=>{rel[r.a===uid?r.b:r.a]=r.st==="o"?"f":"p"});
  let rows=q.filter(r=>!hid.has(r.uid)).slice(0,FR_WORLD_N).map((r,i)=>({rank:i+1,code:r.code,handle:r.handle,av:r.av,look:r.look||"",cc:r.cc||"",streak:r.streak||0,xp:r.xp,me:r.uid===uid,rel:r.uid===uid?"":(rel[r.uid]||"")}));
  const you={rank:ahead+1,code:me.code,handle:me.handle,av:me.av,look:me.look||"",cc:me.cc||"",streak:me.streak||0,xp:mine,me:true,rel:""};
  if(!rows.some(r=>r.me)&&mine>0)rows.push(you);
  const cs=(await DB.prepare("SELECT p.cc cc,COUNT(DISTINCT p.uid) n,SUM(x.xp) xp FROM fprof p JOIN fxp x ON x.uid=p.uid AND x.day>=? AND x.day<? WHERE p.world=1 AND p.banned=0 AND p.cc<>'' AND p.cc IS NOT NULL GROUP BY p.cc ORDER BY xp DESC LIMIT 8").bind(ws,ws+7).all()).results||[];
  return json({ok:true,joined:true,world:true,tier,rows,you,total:tot+(mine>0?1:0),countries:cs.map(c=>({cc:c.cc,n:c.n,xp:c.xp})),weekEnd:ws+7,today:dayN()})}

 if(path==="map"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  const hidr=(await DB.prepare("SELECT blk u FROM fblock WHERE uid=? UNION SELECT uid u FROM fblock WHERE blk=?").bind(uid,uid).all()).results||[],hid=new Set(hidr.map(x=>x.u));
  const rows=(await DB.prepare("SELECT uid,code,handle,av,look,cc,streak,tier,mlat,mlon,pw,story,sat FROM fprof WHERE mmode>0 AND banned=0 AND mlat IS NOT NULL AND mat>? AND uid<>? ORDER BY mat DESC LIMIT 400").bind(Date.now()-45*864e5,uid).all()).results||[];
  const fr=(await DB.prepare("SELECT * FROM fship WHERE a=? OR b=?").bind(uid,uid).all()).results||[],rel={};
  fr.forEach(r=>{rel[r.a===uid?r.b:r.a]=r.st==="o"?"f":"p"});
  const people=rows.filter(r=>!hid.has(r.uid)).map(r=>({code:r.code,handle:r.handle,av:r.av,look:r.look||"",cc:r.cc||"",streak:r.streak||0,tier:r.tier||0,lat:r.mlat,lon:r.mlon,pw:r.pw||0,story:(r.story&&r.sat>Date.now()-864e5)?r.story:"",rel:rel[r.uid]||""}));
  return json({ok:true,joined:true,me:{mode:me.mmode||0,lat:me.mlat,lon:me.mlon,look:me.look||"",code:me.code,handle:me.handle,pw:me.pw||0,story:(me.story&&me.sat>Date.now()-864e5)?me.story:""},people,n:people.length})}
 if(path==="chat"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  const room=url.searchParams.get("room")||"global";if(!CH_ROOM.test(room))return json({ok:false,error:"bad_room"},400);
  if(!(await chAuth(DB,room,me,uid)))return json({ok:false,error:"forbidden"},403);
  const after=Math.max(0,parseInt(url.searchParams.get("after")||"0",10)||0),hid=await chHidden(DB,uid);
  const q=after?"SELECT c.id,c.uid,c.t,c.at,p.code,p.handle,p.look,p.av,p.cc,p.pw FROM fchat c JOIN fprof p ON p.uid=c.uid WHERE c.room=? AND c.id>? AND c.hid=0 AND p.banned=0 ORDER BY c.id ASC LIMIT 60":"SELECT * FROM (SELECT c.id,c.uid,c.t,c.at,p.code,p.handle,p.look,p.av,p.cc,p.pw FROM fchat c JOIN fprof p ON p.uid=c.uid WHERE c.room=? AND c.id>? AND c.hid=0 AND p.banned=0 ORDER BY c.id DESC LIMIT 60) ORDER BY id ASC";
  const rows=((await DB.prepare(q).bind(room,after).all()).results||[]).filter(r=>r.uid===uid||!hid.has(r.uid));
  const act=(await DB.prepare("SELECT COUNT(DISTINCT uid) n FROM fchat WHERE room=? AND at>? AND hid=0").bind(room,Date.now()-15*6e4).first()).n||0;
  return json({ok:true,joined:true,room,msgs:rows.map(r=>chOut(r,uid)),active:act,now:Date.now()})}
 if(path==="partner"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  const hid=await chHidden(DB,uid);
  let rows=(await DB.prepare("SELECT DISTINCT p.uid,p.code,p.handle,p.look,p.av,p.cc FROM fchat c JOIN fprof p ON p.uid=c.uid WHERE c.at>? AND c.hid=0 AND p.banned=0 AND p.uid<>? ORDER BY RANDOM() LIMIT 40").bind(Date.now()-30*6e4,uid).all()).results||[];
  rows=rows.filter(r=>!hid.has(r.uid));
  if(!rows.length)return json({ok:true,none:true});
  const diff=rows.filter(r=>(r.cc||"")!==(me.cc||"")),pick=(diff.length?diff:rows)[Math.floor(Math.random()*(diff.length?diff.length:rows.length))];
  const a=[me.code,pick.code].sort();
  return json({ok:true,partner:{code:pick.code,handle:pick.handle,look:pick.look||"",av:pick.av||0,cc:pick.cc||""},room:"d_"+a[0]+"_"+a[1]})}
 if(path==="storyvid"&&req.method==="GET"){
  if(!me)return json({ok:false,error:"not_joined"},403);
  await svInit(DB);
  const c=String(url.searchParams.get("code")||"").toUpperCase().slice(0,12);
  const o=await DB.prepare("SELECT p.uid,p.sat,p.banned,v.mime,v.d,v.sat vs FROM fprof p JOIN fsvid v ON v.uid=p.uid WHERE p.code=?").bind(c).first();
  if(!o||o.banned||o.vs!==o.sat||o.sat<Date.now()-864e5)return json({ok:false,error:"gone"},404);
  if(o.uid!==uid){const blk=await DB.prepare("SELECT 1 x FROM fblock WHERE (uid=? AND blk=?) OR (uid=? AND blk=?)").bind(uid,o.uid,o.uid,uid).first();if(blk)return json({ok:false,error:"gone"},404)}
  return new Response(svFromB64(o.d),{status:200,headers:{"Content-Type":o.mime,"Cache-Control":"private, max-age=3600","Access-Control-Allow-Origin":"*"}})}
 if(path==="stories"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  await svInit(DB);
  const hidr=(await DB.prepare("SELECT blk u FROM fblock WHERE uid=? UNION SELECT uid u FROM fblock WHERE blk=?").bind(uid,uid).all()).results||[],hid=new Set(hidr.map(x=>x.u));
  const since=Date.now()-864e5;
  const rows=(await DB.prepare("SELECT uid,code,handle,av,look,cc,pw,story,sbg,sat FROM fprof WHERE sat>? AND story IS NOT NULL AND story<>'' AND banned=0 ORDER BY sat DESC LIMIT 80").bind(since).all()).results||[];
  const fr=(await DB.prepare("SELECT a,b FROM fship WHERE (a=? OR b=?) AND st='o'").bind(uid,uid).all()).results||[],fset=new Set(fr.map(r=>r.a===uid?r.b:r.a));
  const vset=new Set(((await DB.prepare("SELECT uid,sat FROM fsvid WHERE sat>?").bind(since).all()).results||[]).map(r=>r.uid+"|"+r.sat));
  const lk=(await DB.prepare("SELECT own,COUNT(*) n FROM fstlike WHERE sat>? GROUP BY own").bind(since).all()).results||[],ln={};lk.forEach(r=>ln[r.own]=r.n);
  const mine=new Set(((await DB.prepare("SELECT own FROM fstlike WHERE uid=? AND sat>?").bind(uid,since).all()).results||[]).map(r=>r.own));
  const list=rows.filter(r=>r.uid===uid||!hid.has(r.uid)).map(r=>({code:r.code,handle:r.handle,av:r.av||0,look:r.look||"",cc:r.cc||"",pw:r.pw||0,t:r.story,bg:r.sbg||0,at:r.sat,likes:ln[r.uid]||0,liked:mine.has(r.uid),me:r.uid===uid,fr:fset.has(r.uid),v:vset.has(r.uid+"|"+r.sat)?1:0}));
  list.sort((x,y)=>(y.me-x.me)||(y.fr-x.fr)||(y.at-x.at));
  return json({ok:true,joined:true,stories:list.slice(0,40),now:Date.now()})}
 if(path==="countries"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  const ws=weekStart(dayN());
  const r=(await DB.prepare("SELECT p.cc cc,COUNT(DISTINCT p.uid) n,SUM(x.xp) xp FROM fprof p JOIN fxp x ON x.uid=p.uid AND x.day>=? AND x.day<? WHERE p.banned=0 AND p.cc IS NOT NULL AND p.cc<>'' GROUP BY p.cc HAVING xp>0 ORDER BY xp DESC LIMIT 15").bind(ws,ws+7).all()).results||[];
  return json({ok:true,joined:true,mine:me.cc||"",weekEnd:ws+7,today:dayN(),countries:r.map(c=>({cc:c.cc,n:c.n,xp:c.xp}))})}
 if(path==="chatrooms"&&req.method==="GET"){
  if(!me)return json({ok:true,joined:false});
  const d=((await DB.prepare("SELECT room,COUNT(*) n,COUNT(DISTINCT uid) u FROM fchat WHERE at>? AND hid=0 GROUP BY room ORDER BY n DESC LIMIT 60").bind(Date.now()-864e5).all()).results||[]);
  const a=((await DB.prepare("SELECT room,COUNT(DISTINCT uid) u FROM fchat WHERE at>? AND hid=0 GROUP BY room").bind(Date.now()-15*6e4).all()).results||[]);
  const am={};a.forEach(x=>am[x.room]=x.u);
  const dr=((await DB.prepare("SELECT room,COUNT(*) n,MAX(at) at FROM fchat WHERE room LIKE ? AND at>? AND hid=0 GROUP BY room ORDER BY at DESC LIMIT 8").bind("d_%"+me.code+"%",Date.now()-864e5).all()).results||[]);
  const hid2=await chHidden(DB,uid),duos=[];
  for(const x of dr){const a=x.room.slice(2,10),b2=x.room.slice(11,19),oc=me.code===a?b2:a;if(me.code!==a&&me.code!==b2)continue;
   const o=await DB.prepare("SELECT uid,code,handle,look,av,cc FROM fprof WHERE code=? AND banned=0").bind(oc).first();if(!o||hid2.has(o.uid))continue;
   duos.push({room:x.room,n:x.n,at:x.at,with:{code:o.code,handle:o.handle,look:o.look||"",av:o.av||0,cc:o.cc||""}})}
  return json({ok:true,joined:true,rooms:d.map(x=>({room:x.room,n:x.n,u:x.u,act:am[x.room]||0})),duos})}
 if(req.method!=="POST")return json({ok:false,error:"not_found"},404);
 if(path==="storyvid"){
  if(!me)return json({ok:false,error:"not_joined"},403);if(me.banned)return json({ok:false,error:"banned"},403);
  await svInit(DB);const now=Date.now();
  if(me.sat&&now-me.sat<3e5&&me.story)return json({ok:false,error:"slow"},429);
  if(Number(req.headers.get("content-length")||0)>SV_MAX)return json({ok:false,error:"too_big"},413);
  const buf=await req.arrayBuffer();if(buf.byteLength>SV_MAX)return json({ok:false,error:"too_big"},413);
  const u8=new Uint8Array(buf),mime=buf.byteLength<2000?"":svMime(u8);if(!mime)return json({ok:false,error:"bad_video"},400);
  let cap="";try{cap=decodeURIComponent(req.headers.get("x-caption")||"")}catch(e){}
  cap=cap.normalize("NFKC").replace(/[\u0000-\u001f\u007f​-‏‪-‮⁦-⁩]/g," ").replace(/\s+/g," ").trim().slice(0,80);
  if(cap){const bad=chCheck(cap);if(bad)return json({ok:false,error:bad},400)}
  await DB.prepare("DELETE FROM fsvid WHERE sat<?").bind(now-864e5).run();
  await DB.prepare("INSERT OR REPLACE INTO fsvid(uid,sat,mime,d) VALUES(?,?,?,?)").bind(uid,now,mime,svB64(u8)).run();
  const t=cap||"🎥";
  await DB.prepare("UPDATE fprof SET story=?,sat=?,sbg=0 WHERE uid=?").bind(t,now,uid).run();
  return json({ok:true,story:t,sat:now,v:1})}
 const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
 if(path==="join"){
  if(me)return json({ok:true,already:true});
  let a=parseInt(b.av,10);if(!(a>=0&&a<FR_AV))a=Math.floor(Math.random()*FR_AV);
  if(b.handle&&!frHandle(b.handle))return json({ok:false,error:"bad_handle"},400);
  const r=await frJoin(DB,uid,b.handle,a);return r==="ok"?json({ok:true}):json({ok:false,error:r},r==="taken"?409:500)}
 if(!me)return json({ok:false,error:"not_joined"},403);
 if(/^feed(post|ans|best|like|rep|del)$/.test(path)){await fdInit(DB);return await fdPostApi(DB,me,uid,path,b)}
 if(path==="chatsend"){
  if(me.banned)return json({ok:false,error:"banned"},403);
  const room=String(b.room||"");if(!CH_ROOM.test(room))return json({ok:false,error:"bad_room"},400);
  if(!(await chAuth(DB,room,me,uid)))return json({ok:false,error:"forbidden"},403);
  let t=String(b.t||"").normalize("NFKC").replace(/[\u0000-\u001f\u007f​-‏‪-‮⁦-⁩]/g," ").replace(/\s+/g," ").trim();
  if(!t)return json({ok:false,error:"empty"},400);if(t.length>CH_MAX)t=t.slice(0,CH_MAX);
  const now=Date.now();
  const mu=(await DB.prepare("SELECT COUNT(*) n FROM fchat WHERE uid=? AND hid=1 AND at>?").bind(uid,now-864e5).first()).n||0;
  if(mu>=CH_MUTE_N)return json({ok:false,error:"muted"},403);
  const last=await DB.prepare("SELECT t,at FROM fchat WHERE uid=? ORDER BY id DESC LIMIT 1").bind(uid).first();
  if(last&&now-last.at<CH_GAP)return json({ok:false,error:"slow"},429);
  if(last&&last.t===t&&now-last.at<6e4)return json({ok:false,error:"dup"},400);
  const pm=(await DB.prepare("SELECT COUNT(*) n FROM fchat WHERE uid=? AND at>?").bind(uid,now-6e4).first()).n||0;
  if(pm>=CH_PERMIN)return json({ok:false,error:"slow"},429);
  const bad=chCheck(t);if(bad)return json({ok:false,error:bad},400);
  const r=await DB.prepare("INSERT INTO fchat(room,uid,t,at) VALUES(?,?,?,?)").bind(room,uid,t,now).run();
  const id=r.meta&&r.meta.last_row_id;
  try{await DB.prepare("DELETE FROM fchat WHERE room=? AND id<(SELECT id FROM fchat WHERE room=? ORDER BY id DESC LIMIT 1 OFFSET ?)").bind(room,room,CH_KEEP).run()}catch(e){}
  return json({ok:true,msg:{id,code:me.code,handle:me.handle,look:me.look||"",av:me.av||0,cc:me.cc||"",t,at:now,me:true}})}
 if(path==="story"){
  let t=String(b.t||"").normalize("NFKC").replace(/[\u0000-\u001f\u007f​-‏‪-‮⁦-⁩]/g," ").replace(/\s+/g," ").trim();
  if(!t){await DB.prepare("UPDATE fprof SET story=NULL,sat=0 WHERE uid=?").bind(uid).run();try{await DB.prepare("DELETE FROM fsvid WHERE uid=?").bind(uid).run()}catch(e){}return json({ok:true,story:""})}
  if(t.length>80)t=t.slice(0,80);
  const now=Date.now();if(me.sat&&now-me.sat<3e5&&me.story)return json({ok:false,error:"slow"},429);
  const bad=chCheck(t);if(bad)return json({ok:false,error:bad},400);
  let bg=parseInt(b.bg,10);if(!(bg>=0&&bg<=5))bg=0;
  await DB.prepare("UPDATE fprof SET story=?,sat=?,sbg=? WHERE uid=?").bind(t,now,bg,uid).run();return json({ok:true,story:t,sat:now,bg:bg})}
 if(path==="storyreport"){
  const c=String(b.code||"").toUpperCase().slice(0,12);
  const o=await DB.prepare("SELECT uid,sat FROM fprof WHERE code=?").bind(c).first();
  if(!o||o.uid===uid||!(o.sat>Date.now()-864e5))return json({ok:false,error:"gone"},404);
  const now=Date.now(),n=(await DB.prepare("SELECT COUNT(*) n FROM freport WHERE frm=? AND at>?").bind(uid,now-864e5).first()).n;if(n>=10)return json({ok:false,error:"rate"},429);
  const dup=await DB.prepare("SELECT 1 x FROM freport WHERE frm=? AND tgt=? AND r=8 AND at>=?").bind(uid,o.uid,o.sat).first();
  if(!dup)await DB.prepare("INSERT INTO freport(frm,tgt,r,at) VALUES(?,?,?,?)").bind(uid,o.uid,8,now).run();
  const k=(await DB.prepare("SELECT COUNT(DISTINCT frm) n FROM freport WHERE tgt=? AND r=8 AND at>=?").bind(o.uid,o.sat).first()).n||0;
  if(k>=2){await svInit(DB);await DB.prepare("DELETE FROM fsvid WHERE uid=?").bind(o.uid).run();await DB.prepare("UPDATE fprof SET story=NULL,sat=0 WHERE uid=?").bind(o.uid).run()}
  return json({ok:true,removed:k>=2})}
 if(path==="storylike"){
  const c=String(b.code||"").toUpperCase().slice(0,12);
  const o=await DB.prepare("SELECT uid,story,sat FROM fprof WHERE code=? AND banned=0").bind(c).first();
  if(!o||!o.story||!(o.sat>Date.now()-864e5))return json({ok:false,error:"gone"},404);
  if(o.uid===uid)return json({ok:false,error:"self"},400);
  const blk=await DB.prepare("SELECT 1 x FROM fblock WHERE (uid=? AND blk=?) OR (uid=? AND blk=?)").bind(uid,o.uid,o.uid,uid).first();if(blk)return json({ok:false,error:"gone"},404);
  const ex=await DB.prepare("SELECT sat FROM fstlike WHERE uid=? AND own=?").bind(uid,o.uid).first();
  if(ex&&ex.sat===o.sat)await DB.prepare("DELETE FROM fstlike WHERE uid=? AND own=?").bind(uid,o.uid).run();
  else await DB.prepare("INSERT OR REPLACE INTO fstlike(uid,own,sat) VALUES(?,?,?)").bind(uid,o.uid,o.sat).run();
  const n=(await DB.prepare("SELECT COUNT(*) n FROM fstlike WHERE own=? AND sat=?").bind(o.uid,o.sat).first()).n||0;
  return json({ok:true,liked:!(ex&&ex.sat===o.sat),likes:n})}
 if(path==="chatrep"){
  const id=parseInt(b.id,10);if(!(id>0))return json({ok:false,error:"bad"},400);
  const m=await DB.prepare("SELECT id,uid,hid FROM fchat WHERE id=?").bind(id).first();if(!m||m.uid===uid)return json({ok:false,error:"bad"},400);
  await DB.prepare("INSERT OR IGNORE INTO fchatrep(mid,uid,at) VALUES(?,?,?)").bind(id,uid,Date.now()).run();
  const n=(await DB.prepare("SELECT COUNT(*) n FROM fchatrep WHERE mid=?").bind(id).first()).n||0;
  await DB.prepare("UPDATE fchat SET rp=? WHERE id=?").bind(n,id).run();
  if(n>=CH_REP_HIDE)await DB.prepare("UPDATE fchat SET hid=1 WHERE id=?").bind(id).run();
  try{await DB.prepare("INSERT INTO freport(frm,tgt,r,at) VALUES(?,?,?,?)").bind(uid,m.uid,9,Date.now()).run()}catch(e){}
  return json({ok:true,hidden:n>=CH_REP_HIDE})}
 if(path==="chatdel"){
  const id=parseInt(b.id,10);if(!(id>0))return json({ok:false,error:"bad"},400);
  await DB.prepare("DELETE FROM fchat WHERE id=? AND uid=?").bind(id,uid).run();return json({ok:true})}
 if(path==="mapset"){
  const mode=parseInt(b.mode,10);if(!(mode>=0&&mode<=2))return json({ok:false,error:"bad"},400);
  const l=b.look!==undefined?frLook(b.look):(me.look||"");if(b.look!==undefined&&!l)return json({ok:false,error:"bad"},400);
  if(mode===0){await DB.prepare("UPDATE fprof SET mmode=0,mlat=NULL,mlon=NULL,look=? WHERE uid=?").bind(l||null,uid).run();return json({ok:true,mode:0})}
  const la=Number(b.lat),lo=Number(b.lon);if(!(la>=-85&&la<=85&&lo>=-180&&lo<=180))return json({ok:false,error:"bad"},400);
  const k=mode===1?10:100,rla=Math.round(la*k)/k,rlo=Math.round(lo*k)/k;
  await DB.prepare("UPDATE fprof SET mmode=?,mlat=?,mlon=?,mat=?,look=? WHERE uid=?").bind(mode,rla,rlo,Date.now(),l||null,uid).run();
  return json({ok:true,mode,lat:rla,lon:rlo})}
 const target=async()=>{const c=String(b.code||"").toUpperCase();if(!/^[A-Z2-9]{8}$/.test(c))return null;const p=await DB.prepare("SELECT * FROM fprof WHERE code=? AND banned=0").bind(c).first();return p&&p.uid!==uid?p:null};
 if(path==="profile"){
  const sets=[],vals=[];
  if(b.handle!==undefined){
   const h=frHandle(b.handle);if(!h)return json({ok:false,error:"bad_handle"},400);
   const ex=await DB.prepare("SELECT uid FROM fprof WHERE hl=? AND uid<>?").bind(h.toLowerCase(),uid).first();if(ex)return json({ok:false,error:"taken"},409);
   sets.push("handle=?","hl=?");vals.push(h,h.toLowerCase())}
  if(b.av!==undefined){const a=parseInt(b.av,10);if(!(a>=0&&a<FR_AV))return json({ok:false,error:"bad"},400);sets.push("av=?");vals.push(a)}
  if(b.cc!==undefined){const c=String(b.cc||"").toUpperCase();if(c&&!/^[A-Z]{2}$/.test(c))return json({ok:false,error:"bad"},400);sets.push("cc=?");vals.push(c)}
  if(b.world!==undefined){sets.push("world=?");vals.push(b.world?1:0)}
  if(b.look!==undefined){const l=frLook(b.look);if(!l)return json({ok:false,error:"bad"},400);sets.push("look=?");vals.push(l)}
  if(b.pw!==undefined){const w=parseInt(b.pw,10);if(!(w>=0&&w<=4))return json({ok:false,error:"bad"},400);sets.push("pw=?");vals.push(w)}
  if(sets.length)await DB.prepare("UPDATE fprof SET "+sets.join(",")+" WHERE uid=?").bind(...vals,uid).run();
  return json({ok:true})}
 if(path==="push"){
  const t=dayN(),d=b.d&&typeof b.d==="object"?b.d:{},st=[];
  for(const k of Object.keys(d).slice(0,14)){
   const day=parseInt(k,10),xp=Math.floor(Number(d[k]));
   if(!(day>=t-9&&day<=t+1)||!(xp>=0))continue;
   st.push(DB.prepare("INSERT INTO fxp(uid,day,xp) VALUES(?,?,?) ON CONFLICT(uid,day) DO UPDATE SET xp=MAX(xp,excluded.xp)").bind(uid,day,Math.min(xp,FR_XPCAP)))}
  st.push(DB.prepare("UPDATE fprof SET streak=?,last=? WHERE uid=?").bind(Math.max(0,Math.min(9999,parseInt(b.s,10)||0)),Date.now(),uid));
  st.push(DB.prepare("DELETE FROM fxp WHERE uid=? AND day<?").bind(uid,t-30));
  await DB.batch(st);return json({ok:true})}
 if(path==="add"){
  const p=await target();if(!p||await frBlocked(DB,uid,p.uid))return json({ok:false,error:"not_found"},404);
  const [x,y]=frPair(uid,p.uid),ex=await DB.prepare("SELECT * FROM fship WHERE a=? AND b=?").bind(x,y).first();
  if(ex&&ex.st==="o")return json({ok:false,error:"exists"},409);
  if(ex&&ex.rq===uid)return json({ok:false,error:"pending"},409);
  const n=(await DB.prepare("SELECT COUNT(*) n FROM fship WHERE (a=? OR b=?) AND st='o'").bind(uid,uid).first()).n;if(n>=FR_MAX)return json({ok:false,error:"limit"},429);
  if(ex){await DB.prepare("UPDATE fship SET st='o',at=? WHERE a=? AND b=?").bind(Date.now(),x,y).run();return json({ok:true,status:"friends"})}
  const rq=(await DB.prepare("SELECT COUNT(*) n FROM fship WHERE rq=? AND at>?").bind(uid,Date.now()-864e5).first()).n;if(rq>=FR_REQ_DAY)return json({ok:false,error:"rate"},429);
  await DB.prepare("INSERT INTO fship(a,b,rq,st,at,via) VALUES(?,?,?,?,?,?)").bind(x,y,uid,"p",Date.now(),b.via==="invite"?"i":"c").run();
  return json({ok:true,status:"sent"})}
 if(path==="respond"){
  const p=await target();if(!p)return json({ok:false,error:"not_found"},404);
  const [x,y]=frPair(uid,p.uid),ex=await DB.prepare("SELECT * FROM fship WHERE a=? AND b=? AND st='p' AND rq<>?").bind(x,y,uid).first();if(!ex)return json({ok:false,error:"not_found"},404);
  if(b.accept){
   const n=(await DB.prepare("SELECT COUNT(*) n FROM fship WHERE (a=? OR b=?) AND st='o'").bind(uid,uid).first()).n;if(n>=FR_MAX)return json({ok:false,error:"limit"},429);
   await DB.prepare("UPDATE fship SET st='o',at=? WHERE a=? AND b=?").bind(Date.now(),x,y).run()}
  else await DB.prepare("DELETE FROM fship WHERE a=? AND b=?").bind(x,y).run();
  return json({ok:true})}
 if(path==="remove"){
  const p=await target();if(!p)return json({ok:false,error:"not_found"},404);const [x,y]=frPair(uid,p.uid);
  await DB.prepare("DELETE FROM fship WHERE a=? AND b=?").bind(x,y).run();return json({ok:true})}
 if(path==="msg"){
  const p=await target(),k=parseInt(b.p,10);if(!p||!(k>=0&&k<FR_PRESET))return json({ok:false,error:"bad"},400);
  const [x,y]=frPair(uid,p.uid),ex=await DB.prepare("SELECT st FROM fship WHERE a=? AND b=?").bind(x,y).first();
  if(!ex||ex.st!=="o"||await frBlocked(DB,uid,p.uid))return json({ok:false,error:"not_friends"},403);
  const since=Date.now()-864e5,n=(await DB.prepare("SELECT COUNT(*) n FROM fmsg WHERE frm=? AND at>?").bind(uid,since).first()).n,m=(await DB.prepare("SELECT COUNT(*) n FROM fmsg WHERE frm=? AND tto=? AND at>?").bind(uid,p.uid,since).first()).n;
  if(n>=FR_MSG_DAY||m>=6)return json({ok:false,error:"rate"},429);
  await DB.prepare("INSERT INTO fmsg(frm,tto,p,at) VALUES(?,?,?,?)").bind(uid,p.uid,k,Date.now()).run();return json({ok:true})}
 if(path==="read"){await DB.prepare("UPDATE fmsg SET seen=1 WHERE tto=?").bind(uid).run();await DB.prepare("DELETE FROM fmsg WHERE tto=? AND at<?").bind(uid,Date.now()-30*864e5).run();return json({ok:true})}
 if(path==="block"){
  const p=await target();if(!p)return json({ok:false,error:"not_found"},404);const [x,y]=frPair(uid,p.uid);
  await DB.batch([DB.prepare("INSERT OR IGNORE INTO fblock(uid,blk,at) VALUES(?,?,?)").bind(uid,p.uid,Date.now()),DB.prepare("DELETE FROM fship WHERE a=? AND b=?").bind(x,y),DB.prepare("DELETE FROM fmsg WHERE (frm=? AND tto=?) OR (frm=? AND tto=?)").bind(uid,p.uid,p.uid,uid)]);
  return json({ok:true})}
 if(path==="unblock"){const c=String(b.code||"").toUpperCase(),p=await DB.prepare("SELECT uid FROM fprof WHERE code=?").bind(c).first();if(p)await DB.prepare("DELETE FROM fblock WHERE uid=? AND blk=?").bind(uid,p.uid).run();return json({ok:true})}
 if(path==="report"){
  const p=await target(),r=parseInt(b.r,10);if(!p||!(r>=0&&r<4))return json({ok:false,error:"bad"},400);
  const n=(await DB.prepare("SELECT COUNT(*) n FROM freport WHERE frm=? AND at>?").bind(uid,Date.now()-864e5).first()).n;if(n>=10)return json({ok:false,error:"rate"},429);
  await DB.prepare("INSERT INTO freport(frm,tgt,r,at) VALUES(?,?,?,?)").bind(uid,p.uid,r,Date.now()).run();
  const c=(await DB.prepare("SELECT COUNT(DISTINCT frm) n FROM freport WHERE tgt=?").bind(p.uid).first()).n;
  if(c>=3)await DB.prepare("UPDATE fprof SET banned=1 WHERE uid=?").bind(p.uid).run();
  return json({ok:true})}
 if(path==="mission"){
  const p=await target();if(!p)return json({ok:false,error:"not_found"},404);
  const [x,y]=frPair(uid,p.uid),ws=weekStart(dayN()),ex=await DB.prepare("SELECT st FROM fship WHERE a=? AND b=?").bind(x,y).first();
  if(!ex||ex.st!=="o")return json({ok:false,error:"not_friends"},403);
  const w=await frWeek(DB,[uid,p.uid],ws);if(w[uid].days<FR_GOAL||w[p.uid].days<FR_GOAL)return json({ok:false,error:"not_done"},409);
  const f=x===uid?"ca":"cb";
  await DB.prepare("INSERT OR IGNORE INTO fmis(a,b,wk) VALUES(?,?,?)").bind(x,y,ws).run();
  const r=await DB.prepare("UPDATE fmis SET "+f+"=1 WHERE a=? AND b=? AND wk=? AND "+f+"=0").bind(x,y,ws).run();
  if(!r.meta.changes)return json({ok:false,error:"claimed"},409);
  return json({ok:true,xp:FR_MIS_XP})}
 if(path==="bonus"){
  const rows=(await DB.prepare("SELECT * FROM fship WHERE (a=? OR b=?) AND st='o' AND via='i'").bind(uid,uid).all()).results||[];
  let done=rows.filter(r=>(r.a===uid?r.ba:r.bb)===1).length,xp=0;
  for(const r of rows){
   const f=r.a===uid?"ba":"bb";if((r.a===uid?r.ba:r.bb)||done>=FR_INV_MAX)continue;
   const q=await DB.prepare("UPDATE fship SET "+f+"=1 WHERE a=? AND b=? AND "+f+"=0").bind(r.a,r.b).run();
   if(q.meta.changes){xp+=FR_INV_XP;done++}}
  return json({ok:true,xp})}
 if(path==="leave"){
  await DB.batch([DB.prepare("DELETE FROM fship WHERE a=? OR b=?").bind(uid,uid),DB.prepare("DELETE FROM fmsg WHERE frm=? OR tto=?").bind(uid,uid),DB.prepare("DELETE FROM fblock WHERE uid=? OR blk=?").bind(uid,uid),DB.prepare("DELETE FROM fxp WHERE uid=?").bind(uid),DB.prepare("DELETE FROM fstlike WHERE uid=? OR own=?").bind(uid,uid),DB.prepare("DELETE FROM fchat WHERE uid=?").bind(uid),DB.prepare("DELETE FROM fchatrep WHERE uid=?").bind(uid),DB.prepare("DELETE FROM fmis WHERE a=? OR b=?").bind(uid,uid),DB.prepare("DELETE FROM fprof WHERE uid=?").bind(uid)]);
  return json({ok:true})}
 return json({ok:false,error:"not_found"},404)}
async function frAdmin(DB,path,req){
 if(path==="freports"){
  const r=(await DB.prepare("SELECT r.id,r.r,r.at,f.handle frm,t.handle tgt,t.code,t.banned,(SELECT COUNT(DISTINCT frm) FROM freport WHERE tgt=r.tgt) n FROM freport r LEFT JOIN fprof f ON f.uid=r.frm LEFT JOIN fprof t ON t.uid=r.tgt ORDER BY r.id DESC LIMIT 60").all()).results||[];
  return json({ok:true,items:r})}
 if(path==="fban"&&req.method==="POST"){
  const b=await readJSON(req)||{};const c=String(b.code||"").toUpperCase();
  await DB.prepare("UPDATE fprof SET banned=? WHERE code=?").bind(b.banned?1:0,c).run();return json({ok:true})}
 return null}

/* ===== v11: cầu nối bot Telegram (@studyenglish4ver_bot) với tài khoản web =====
   Web (có đăng nhập): POST /api/tg/code, GET /api/tg/me, POST /api/tg/claim, /unlink, /remind
   Bot (header X-Bot-Key = secret BOT_KEY): POST /api/tg/confirm, /push, /reminded, /remind; GET /api/tg/web, /due, /board, /stats
   Bảng tự tạo: tglink, tgcode, tgbot, tgweb. Không lưu email trong các bảng này. */
const d0=()=>Math.floor(Date.now()/864e5);
/* mã thành viên cố định cho mỗi tài khoản Telegram: bot và web chung một quầy thanh toán (nội dung chuyển khoản English30day + mã) */
async function tgVipCode(tg){
 const h=new Uint8Array(await crypto.subtle.digest("SHA-256",new TextEncoder().encode("FFTGV1:"+Math.floor(+tg||0))));
 let c="";for(let i=0;i<6;i++)c+=FR_AL[h[i]%32];return c}
function tgPlans(env){const o={};for(const k of Object.keys(PLANS)){if(k==="life")continue;o[k]={days:PLANS[k].days,price:Number(env["PRICE_"+k])||PLANS[k].price,usdt:Number(env["PRICE_USDT_"+k])||USDT_PRICE[k]}}return o}
async function tgVipOf(env,tg){
 const DB=env.DB,code=await tgVipCode(tg);let best=null;
 const a=await DB.prepare("SELECT exp,plan FROM members WHERE code=? AND exp IS NOT NULL").bind(code).first();
 if(a&&a.exp>=today())best={exp:a.exp,plan:a.plan,via:"bot"};
 const l=await DB.prepare("SELECT uid FROM tglink WHERE tg=?").bind(tg).first();
 if(l){const u=await DB.prepare("SELECT email FROM users WHERE id=?").bind(l.uid).first();
  if(u&&u.email){const m=await memberOf(DB,u.email);if(m.paid&&(!best||m.exp>best.exp))best={exp:m.exp,plan:m.plan,via:"web"}}}
 return{code:code,linked:!!l,paid:!!best,exp:best?best.exp:null,plan:best?best.plan:null,via:best?best.via:null}}
let tgReady=false;
async function tgInit(DB){
 if(tgReady)return;
 await DB.batch([
  DB.prepare("CREATE TABLE IF NOT EXISTS tglink(tg INTEGER PRIMARY KEY,uid INTEGER UNIQUE,name TEXT,at INTEGER,remind INTEGER DEFAULT 1,last_remind TEXT)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS tgcode(code TEXT PRIMARY KEY,uid INTEGER,exp INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS tgbot(tg INTEGER PRIMARY KEY,words INTEGER DEFAULT 0,mastered INTEGER DEFAULT 0,sentences INTEGER DEFAULT 0,attempts INTEGER DEFAULT 0,streak INTEGER DEFAULT 0,day INTEGER DEFAULT 0,vip INTEGER DEFAULT 0,lang TEXT,level TEXT,last_active TEXT,credited INTEGER DEFAULT 0,at INTEGER)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS tgweb(uid INTEGER PRIMARY KEY,xp INTEGER DEFAULT 0,today_xp INTEGER DEFAULT 0,week_xp INTEGER DEFAULT 0,streak INTEGER DEFAULT 0,last_day INTEGER DEFAULT 0,cname TEXT,at INTEGER)")]);
 tgReady=true}
const tgNum=(v,max)=>Math.max(0,Math.min(max||1e9,Math.floor(+v||0)));
const tgName=v=>String(v==null?"":v).replace(/[<>&"'\\\r\n\t]/g,"").trim().slice(0,24);
const tgBotXp=r=>r?(tgNum(r.words,1e6)*2+tgNum(r.sentences,1e6)*3+Math.floor(tgNum(r.attempts,1e6)/2)):0;
const tgLv=xp=>Math.floor(xp/120)+1;
/* tóm tắt tiến độ web từ dữ liệu đồng bộ (cùng cách tính với trang web) */
function tgSummary(data){
 const o=x=>(x&&typeof x==="object"&&!Array.isArray(x))?x:{};
 const xp=tgNum(data&&data.xp,1e9),xpd=o(data&&data.xpd),pd=o(data&&data.pdays),dn=o(data&&data.done),t=d0();
 let week=0;for(let i=0;i<7;i++)week+=tgNum(xpd[t-i],1e6);
 const ok=x=>{const a=dn[x];return(Array.isArray(a)&&a.filter(Boolean).length>=3)||!!pd[x]};
 let s=0,c=t;if(!ok(c))c--;while(ok(c)&&s<2000){s++;c--}
 let last=0;for(let i=0;i<400;i++){const x=t-i;if(ok(x)||tgNum(xpd[x],1e6)>0){last=x;break}}
 const me=o(data&&data.me);
 return{xp:xp,today_xp:tgNum(xpd[t],1e6),week_xp:week,streak:s,last_day:last,cname:tgName(me.name)}}
async function tgWebSave(DB,uid,data){
 const s=tgSummary(data);
 await DB.prepare("INSERT INTO tgweb(uid,xp,today_xp,week_xp,streak,last_day,cname,at) VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(uid) DO UPDATE SET xp=excluded.xp,today_xp=excluded.today_xp,week_xp=excluded.week_xp,streak=excluded.streak,last_day=excluded.last_day,cname=excluded.cname,at=excluded.at").bind(uid,s.xp,s.today_xp,s.week_xp,s.streak,s.last_day,s.cname,Date.now()).run();
 return s}
async function tgWebOf(DB,uid){
 let w=await DB.prepare("SELECT * FROM tgweb WHERE uid=?").bind(uid).first();
 if(!w){const r=await DB.prepare("SELECT data FROM sync WHERE uid=?").bind(uid).first();let d=null;try{d=r?JSON.parse(r.data):null}catch(e){}
  w=await tgWebSave(DB,uid,d||{})}
 /* ngày mới: số liệu hôm nay và tuần đã cũ nếu lần đồng bộ cuối là hôm qua */
 return{xp:w.xp,lv:tgLv(w.xp),today_xp:w.today_xp,week_xp:w.week_xp,streak:w.streak,last_day:w.last_day,name:w.cname||""}}
async function tgApi(req,env,url){
 if(!env.DB)return json({ok:false,error:"no_db"},503);
 const DB=env.DB;await init(DB);await tgInit(DB);
 const p=url.pathname.replace(/^\/api\/tg\/?/,""),m=req.method;
 const isBot=!!(env.BOT_KEY&&same(String(req.headers.get("X-Bot-Key")||""),String(env.BOT_KEY)));
 /* ---------- phía bot ---------- */
 if(isBot){
  if(p==="confirm"&&m==="POST"){
   const b=await readJSON(req)||{},code=String(b.code||"").toUpperCase().replace(/[^A-Z0-9]/g,""),tg=Math.floor(+b.tg||0);
   if(!/^[A-Z2-9]{8}$/.test(code)||tg<=0)return json({ok:false,error:"bad_code"},400);
   const r=await DB.prepare("SELECT uid,exp FROM tgcode WHERE code=?").bind(code).first();
   if(!r||r.exp<Date.now())return json({ok:false,error:"bad_code"},400);
   await DB.batch([DB.prepare("DELETE FROM tglink WHERE uid=? OR tg=?").bind(r.uid,tg),DB.prepare("INSERT INTO tglink(tg,uid,name,at,remind) VALUES(?,?,?,?,1)").bind(tg,r.uid,tgName(b.name),Date.now()),DB.prepare("DELETE FROM tgcode WHERE uid=?").bind(r.uid)]);
   try{const ue=await DB.prepare("SELECT email FROM users WHERE id=?").bind(r.uid).first();if(ue&&ue.email)await attach(DB,await tgVipCode(tg),ue.email)}catch(e){}
   return json({ok:true,linked:true,web:await tgWebOf(DB,r.uid)})}
  if(p==="push"&&m==="POST"){
   const b=await readJSON(req)||{},tg=Math.floor(+b.tg||0);if(tg<=0)return json({ok:false,error:"bad"},400);
   const la=/^\d{4}-\d{2}-\d{2}$/.test(String(b.last_active||""))?b.last_active:null;
   await DB.prepare("INSERT INTO tgbot(tg,words,mastered,sentences,attempts,streak,day,vip,lang,level,last_active,at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(tg) DO UPDATE SET words=excluded.words,mastered=excluded.mastered,sentences=excluded.sentences,attempts=excluded.attempts,streak=excluded.streak,day=excluded.day,vip=excluded.vip,lang=excluded.lang,level=excluded.level,last_active=excluded.last_active,at=excluded.at").bind(tg,tgNum(b.words,1e6),tgNum(b.mastered,1e6),tgNum(b.sentences,1e6),tgNum(b.attempts,1e7),tgNum(b.streak,5000),tgNum(b.day,5000),b.vip?1:0,String(b.lang||"").replace(/[^a-z\-]/g,"").slice(0,8)||null,String(b.level||"").replace(/[^A-Za-z0-9]/g,"").slice(0,8)||null,la,Date.now()).run();
   const l=await DB.prepare("SELECT uid FROM tglink WHERE tg=?").bind(tg).first();
   return json({ok:true,linked:!!l,web:l?await tgWebOf(DB,l.uid):null})}
  if(p==="vip"&&m==="GET"){
   const tg=Math.floor(+url.searchParams.get("tg")||0);if(tg<=0)return json({ok:false,error:"bad"},400);
   const v=await tgVipOf(env,tg);return json(Object.assign({ok:true,plans:tgPlans(env),wallet:USDT_WALLET},v))}
  if(p==="usdt"&&m==="POST"){
   const b=await readJSON(req)||{},tg=Math.floor(+b.tg||0);if(tg<=0)return json({ok:false,error:"bad"},400);
   const code=await tgVipCode(tg);
   return await usdtPay(new Request(req.url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({code:code,tx:String(b.tx||""),plan:String(b.plan||"")})}),env)}
  if(p==="web"&&m==="GET"){
   const tg=Math.floor(+url.searchParams.get("tg")||0);const l=tg>0?await DB.prepare("SELECT uid,remind FROM tglink WHERE tg=?").bind(tg).first():null;
   return json({ok:true,linked:!!l,remind:l?l.remind:0,web:l?await tgWebOf(DB,l.uid):null})}
  if(p==="due"&&m==="GET"){
   const td=today(),t=d0(),since=Date.now()-3*36e5;
   const rs=((await DB.prepare("SELECT l.tg,l.name,w.streak,w.xp,w.cname,w.today_xp,w.last_day,b.last_active FROM tglink l LEFT JOIN tgweb w ON w.uid=l.uid LEFT JOIN tgbot b ON b.tg=l.tg WHERE l.remind=1 AND l.at<? AND (l.last_remind IS NULL OR l.last_remind<>?) LIMIT 400").bind(since,td).all()).results)||[];
   const out=rs.filter(r=>!(r.last_day===t||r.last_active===td)).map(r=>({tg:r.tg,name:r.cname||r.name||"",streak:r.streak||0,xp:r.xp||0})).slice(0,300);
   return json({ok:true,items:out})}
  if(p==="reminded"&&m==="POST"){
   const b=await readJSON(req)||{},tgs=(Array.isArray(b.tgs)?b.tgs:[]).map(x=>Math.floor(+x)).filter(x=>x>0).slice(0,400);
   if(tgs.length)await DB.batch(tgs.map(x=>DB.prepare("UPDATE tglink SET last_remind=? WHERE tg=?").bind(today(),x)));
   return json({ok:true,n:tgs.length})}
  if(p==="remind"&&m==="POST"){
   const b=await readJSON(req)||{},tg=Math.floor(+b.tg||0);if(tg<=0)return json({ok:false,error:"bad"},400);
   await DB.prepare("UPDATE tglink SET remind=? WHERE tg=?").bind(b.on?1:0,tg).run();return json({ok:true})}
  if(p==="board"&&m==="GET"){
   const rs=((await DB.prepare("SELECT l.name,w.cname,w.week_xp,w.streak FROM tglink l JOIN tgweb w ON w.uid=l.uid WHERE w.week_xp>0 AND w.last_day>=? ORDER BY w.week_xp DESC LIMIT 10").bind(d0()-6).all()).results)||[];
   return json({ok:true,items:rs.map(r=>({name:r.cname||r.name||"Bạn học",xp:r.week_xp,streak:r.streak}))})}
  if(p==="stats"&&m==="GET"){
   const g=async q=>{const r=await DB.prepare(q.s).bind(...(q.b||[])).first();return r?r.n:0},t=d0(),wk=Date.now()-7*864e5;
   return json({ok:true,users:await g({s:"SELECT COUNT(*) n FROM users"}),new7:await g({s:"SELECT COUNT(*) n FROM users WHERE created>?",b:[wk]}),linked:await g({s:"SELECT COUNT(*) n FROM tglink"}),linked_active_today:await g({s:"SELECT COUNT(*) n FROM tglink l JOIN tgweb w ON w.uid=l.uid WHERE w.last_day=?",b:[t]}),visitors_today:await g({s:"SELECT COUNT(DISTINCT sid) n FROM events WHERE day=?",b:[today()]}),visitors7:await g({s:"SELECT COUNT(DISTINCT sid) n FROM events WHERE day>=?",b:[addDays(today(),-6)]}),bot_users:await g({s:"SELECT COUNT(*) n FROM tgbot"}),members:await g({s:"SELECT COUNT(*) n FROM members WHERE exp>=?",b:[today()]})})}
 }
 /* ---------- phía web (đăng nhập) ---------- */
 const u=await authUser(req,env);
 if(!u)return json({ok:false,error:isBot?"not_found":"auth"},isBot?404:401);
 if(p==="code"&&m==="POST"){
  const a=new Uint8Array(8);crypto.getRandomValues(a);const code=[...a].map(x=>FR_AL[x%32]).join("");
  await DB.batch([DB.prepare("DELETE FROM tgcode WHERE uid=? OR exp<?").bind(u.id,Date.now()),DB.prepare("INSERT INTO tgcode(code,uid,exp) VALUES(?,?,?)").bind(code,u.id,Date.now()+15*60000)]);
  return json({ok:true,code:code,min:15})}
 if(p==="me"&&m==="GET"){
  const l=await DB.prepare("SELECT tg,name,at,remind FROM tglink WHERE uid=?").bind(u.id).first();
  if(!l)return json({ok:true,linked:false});
  const b=await DB.prepare("SELECT * FROM tgbot WHERE tg=?").bind(l.tg).first();
  const pend=Math.max(0,tgBotXp(b)-tgNum(b&&b.credited,1e9));
  return json({ok:true,linked:true,name:l.name||"",at:l.at,remind:l.remind,bot:b?{words:b.words,mastered:b.mastered,sentences:b.sentences,streak:b.streak,day:b.day,vip:b.vip,lang:b.lang,level:b.level,last_active:b.last_active}:null,pending:pend})}
 if(p==="claim"&&m==="POST"){
  const l=await DB.prepare("SELECT tg FROM tglink WHERE uid=?").bind(u.id).first();if(!l)return json({ok:true,xp:0});
  const b=await DB.prepare("SELECT * FROM tgbot WHERE tg=?").bind(l.tg).first();if(!b)return json({ok:true,xp:0});
  const add=Math.min(800,Math.max(0,tgBotXp(b)-tgNum(b.credited,1e9)));
  if(add>0)await DB.prepare("UPDATE tgbot SET credited=credited+? WHERE tg=?").bind(add,l.tg).run();
  return json({ok:true,xp:add})}
 if(p==="unlink"&&m==="POST"){await DB.prepare("DELETE FROM tglink WHERE uid=?").bind(u.id).run();return json({ok:true})}
 if(p==="remind"&&m==="POST"){const b=await readJSON(req)||{};await DB.prepare("UPDATE tglink SET remind=? WHERE uid=?").bind(b.on?1:0,u.id).run();return json({ok:true})}
 return json({ok:false,error:"not_found"},404)}

/* ===== v18: CHỢ GIÁO VIÊN (thu tiền trước; buổi đầu giáo viên nhận tiền khi học viên xác nhận tốt, các buổi sau nhận ngay khi học viên thanh toán; phí 8% + phí cổng nếu có; học thử 30 phút chỉ cho thành viên trả phí; mã và hạng giáo viên theo quốc gia; ví USDT) ===== */
const TR_FEE_DEF=0.08,TR_RATE_DEF=25500,TR_TRIAL=30,TR_LATE_MS=48*36e5,TR_REQ_MS=72*36e5,TR_OPEN_MAX=12,TR_MULTI_MAX=10;
const TR_HOSTS=/^(?:[a-z0-9-]+\.)*(?:zoom\.us|zoom\.com|meet\.google\.com|teams\.microsoft\.com|teams\.live\.com|whereby\.com|meet\.jit\.si|join\.skype\.com|webex\.com)$/i;
const trFee=env=>{const f=Number(env.TR_FEE);return f>=0&&f<=0.5&&env.TR_FEE!==undefined&&env.TR_FEE!==""?f:TR_FEE_DEF};
const trGw=env=>{const g=Number(env.TR_GW);return env.TR_GW!==undefined&&env.TR_GW!==""&&g>=0&&g<=0.1?g:0};
const trRate=env=>{const r=Number(env.USD_VND);return r>10000&&r<100000?r:TR_RATE_DEF};
const trAmount=(env,usd,mins)=>Math.max(10000,Math.round(usd*trRate(env)*mins/60/1000)*1000);
let trReady=false;
async function trInit(DB){
 if(trReady)return;
 await DB.batch([
  DB.prepare("CREATE TABLE IF NOT EXISTS ftea(uid INTEGER PRIMARY KEY,code TEXT UNIQUE NOT NULL,name TEXT NOT NULL,cc TEXT,langs TEXT,acc TEXT,bio TEXT,video TEXT,price INTEGER,avail TEXT,pay TEXT,link TEXT,st TEXT DEFAULT 'pending',at INTEGER,ap INTEGER DEFAULT 0,rs INTEGER DEFAULT 0,rn INTEGER DEFAULT 0,ln INTEGER DEFAULT 0)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS fbook(id INTEGER PRIMARY KEY AUTOINCREMENT,tid INTEGER NOT NULL,sid INTEGER NOT NULL,kind TEXT,mins INTEGER,whn INTEGER,note TEXT,st TEXT,link TEXT,code TEXT UNIQUE,amount INTEGER DEFAULT 0,fee INTEGER DEFAULT 0,gw INTEGER DEFAULT 0,net INTEGER DEFAULT 0,at INTEGER,upd INTEGER,paid_at INTEGER,done_at INTEGER,conf_at INTEGER,out_at INTEGER,tx TEXT,rt INTEGER DEFAULT 0,rc TEXT)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fbook_t ON fbook(tid,st)"),
  DB.prepare("CREATE INDEX IF NOT EXISTS fbook_s ON fbook(sid,st)"),
  DB.prepare("CREATE TABLE IF NOT EXISTS tpayout(id INTEGER PRIMARY KEY AUTOINCREMENT,tid INTEGER,amount INTEGER,n INTEGER,at INTEGER,note TEXT)")
 ]);
 
 
 
 
 await addCols(DB,"fbook",["pre INTEGER DEFAULT 0","grp TEXT"]);await addCols(DB,"ftea",["wk TEXT","tz INTEGER DEFAULT 0"]);
 try{await DB.prepare("CREATE INDEX IF NOT EXISTS fbook_g ON fbook(grp)").run()}catch(e){}
 trReady=true}
const TR_DUE="(st='confirmed' OR (pre=1 AND st IN ('paid','done'))) AND COALESCE(out_at,0)=0";
const TR_CONF="CASE WHEN COALESCE(out_at,0)>0 THEN 'paidout' ELSE 'confirmed' END";
function trUsdt(p){p=String(p||"");const m=/^USDT (TRC20|BEP20|ERC20) (\S+)$/.exec(p);return m?{net:m[1],addr:m[2]}:null}
function trAddrOk(net,a){return net==="TRC20"?/^T[1-9A-HJ-NP-Za-km-z]{33}$/.test(a):/^0x[0-9a-fA-F]{40}$/.test(a)}
const trCodeGen=n=>{const a=new Uint8Array(n);crypto.getRandomValues(a);return[...a].map(x=>FR_AL[x%32]).join("")};
function trYt(v){v=String(v||"").trim();let m=/(?:v=|youtu\.be\/|embed\/|shorts\/)([\w-]{11})/.exec(v);if(!m&&/^[\w-]{11}$/.test(v))m=[0,v];return m?m[1]:""}
function trLink(v){
 v=String(v||"").trim();if(!v)return"";if(v.length>200)return null;
 let u;try{u=new URL(v)}catch(e){return null}
 if(u.protocol!=="https:"||!TR_HOSTS.test(u.hostname))return null;return u.toString()}
const trTxt=(t,max)=>String(t||"").normalize("NFKC").replace(/[\u0000-\u001f\u007f​-‏‪-‮⁦-⁩]/g," ").replace(/\s+/g," ").trim().slice(0,max);
const trPub=t=>({code:t.code,name:t.name,cc:t.cc||"",langs:t.langs||"en",acc:t.acc||"us",bio:t.bio||"",video:t.video||"",price:t.price,avail:t.avail||"",rating:t.rn?Math.round(t.rs/t.rn*10)/10:0,rn:t.rn||0,ln:t.ln||0,rk:t.rk||0,rkn:t.rkn||0,sch:(()=>{try{const a=JSON.parse(t.wk||"[]");return Array.isArray(a)?a.length:0}catch(e){return 0}})()});
const TR_BUSY="('requested','accepted','paid','done','confirmed','paidout','disputed')";
function trWk(v){let a=[];try{a=typeof v==="string"?JSON.parse(v||"[]"):v}catch(e){a=[]}if(!Array.isArray(a))return[];return[...new Set(a.map(String).filter(k=>/^[1-7]:([0-9]|1[0-9]|2[0-3])$/.test(k)))].slice(0,120)}
function trSlots(t,now,busy){
 const wk=trWk(t.wk);if(!wk.length)return null;
 const tz=(t.tz|0),out=[],bl=new Date(now+tz*60000),d0=Date.UTC(bl.getUTCFullYear(),bl.getUTCMonth(),bl.getUTCDate());
 for(let i=0;i<15;i++){const day=d0+i*864e5,wd=((new Date(day).getUTCDay()+6)%7)+1;
  for(const k of wk){const p=k.split(":"),d=+p[0],h=+p[1];if(d!==wd)continue;const whn=day+h*36e5-tz*60000;if(whn>now+36e5&&whn<now+14*864e5&&!busy.has(whn))out.push(whn)}}
 return out.sort((a,b)=>a-b)}
async function trBusy(DB,tid,now){return new Set(((await DB.prepare("SELECT whn FROM fbook WHERE tid=? AND st IN "+TR_BUSY+" AND whn>?").bind(tid,now).all()).results||[]).map(x=>x.whn))}
const trScore=t=>((t.rs||0)+12)/((t.rn||0)+3);
function trRank(rows){const by={};rows.forEach(t=>{const c=t.cc||"";(by[c]=by[c]||[]).push(t)});Object.keys(by).forEach(c=>{by[c].sort((a,b)=>trScore(b)-trScore(a)||(b.ln||0)-(a.ln||0)||(a.ap||0)-(b.ap||0)).forEach((t,i)=>{t.rk=i+1;t.rkn=by[c].length})})}
async function trTick(DB){
 const now=Date.now();
 await DB.prepare("UPDATE fbook SET st='expired',upd=? WHERE st='requested' AND at<?").bind(now,now-TR_REQ_MS).run();
 await DB.prepare("UPDATE fbook SET st="+TR_CONF+",conf_at=?,upd=? WHERE st='done' AND kind='paid' AND done_at<?").bind(now,now,now-TR_LATE_MS).run();
 await trPromote(DB)}
async function trPromote(DB){await DB.prepare("UPDATE fbook SET pre=1 WHERE kind='paid' AND st IN ('paid','done') AND pre=0 AND EXISTS(SELECT 1 FROM fbook x WHERE x.sid=fbook.sid AND x.tid=fbook.tid AND x.kind='paid' AND x.st IN ('confirmed','paidout') AND x.id<>fbook.id)").run()}
async function trBookOut(DB,rows,uid){
 const ids=new Set();rows.forEach(r=>{ids.add(r.tid);ids.add(r.sid)});
 const tt={},ss={};
 if(rows.length){
  const tq=[...new Set(rows.map(r=>r.tid))],sq=[...new Set(rows.map(r=>r.sid))];
  ((await DB.prepare("SELECT uid,code,name,cc FROM ftea WHERE uid IN ("+tq.map(()=>"?").join(",")+")").bind(...tq).all()).results||[]).forEach(t=>tt[t.uid]=t);
  ((await DB.prepare("SELECT uid,code,handle,cc FROM fprof WHERE uid IN ("+sq.map(()=>"?").join(",")+")").bind(...sq).all()).results||[]).forEach(s=>ss[s.uid]=s)}
 const prior=new Set(((await DB.prepare("SELECT DISTINCT sid,tid FROM fbook WHERE kind='paid' AND st IN ('confirmed','paidout') AND (sid=? OR tid=?)").bind(uid,uid).all()).results||[]).map(x=>x.sid+"|"+x.tid));
 return rows.map(r=>{
  const mine=r.tid===uid?"t":"s",t=tt[r.tid]||{},s=ss[r.sid]||{},show=(r.kind==="trial"?["accepted","done"]:["paid","done","confirmed","paidout","disputed"]).indexOf(r.st)>=0;
  return{id:r.id,role:mine,kind:r.kind,mins:r.mins,whn:r.whn,note:r.note||"",st:r.st,link:show?(r.link||""):"",code:r.st==="accepted"&&r.kind==="paid"?(r.code||r.grp||""):"",grp:r.grp||"",amount:r.amount||0,fee:r.fee||0,gw:r.gw||0,net:r.net||0,at:r.at,done_at:r.done_at||0,rt:r.rt||0,rc:r.rc||"",rep:r.kind==="paid"&&["requested","accepted","paid"].indexOf(r.st)>=0&&(r.pre?true:prior.has(r.sid+"|"+r.tid)),pre:r.pre?1:0,po:r.out_at?1:0,
   teacher:{code:t.code||"",name:t.name||""},student:{code:s.code||"",handle:s.handle||"",cc:s.cc||""}}})}
async function trMe(DB,uid,env,u){
 await trTick(DB);
 const t=await DB.prepare("SELECT * FROM ftea WHERE uid=?").bind(uid).first();
 const rows=(await DB.prepare("SELECT * FROM fbook WHERE tid=? OR sid=? ORDER BY id DESC LIMIT 80").bind(uid,uid).all()).results||[];
 const mm=u&&u.email?await memberOf(DB,u.email):{paid:false};
 const out={ok:true,member:!!mm.paid,teacher:t?Object.assign(trPub(t),{st:t.st,pay:t.pay||"",link:t.link||"",price:t.price,wk:trWk(t.wk),tz:t.tz|0}):null,books:await trBookOut(DB,rows,uid)};
 if(t){const due=(await DB.prepare("SELECT COALESCE(SUM(net),0) n,COUNT(*) c FROM fbook WHERE tid=? AND kind='paid' AND "+TR_DUE+"").bind(uid).first())||{n:0,c:0};
  const hold=(await DB.prepare("SELECT COALESCE(SUM(net),0) n,COUNT(*) c FROM fbook WHERE tid=? AND kind='paid' AND st IN ('paid','done') AND pre=0").bind(uid).first())||{n:0,c:0};
  const paid=(await DB.prepare("SELECT COALESCE(SUM(net),0) n FROM fbook WHERE tid=? AND (st='paidout' OR COALESCE(out_at,0)>0)").bind(uid).first())||{n:0};
  out.wallet={due:due.n,dueN:due.c,hold:hold.n,holdN:hold.c,paid:paid.n}}
 return out}
function trCfg(env){return{fee:trFee(env),gw:trGw(env),rate:trRate(env),trial:TR_TRIAL,hosts:"Zoom, Google Meet, Teams, Whereby, Jitsi, Skype, Webex"}}
async function trApi(req,env,url){
 if(!env.DB)return json({ok:false,error:"no_db"},503);
 await bootDB(env.DB);
 const DB=env.DB,path=url.pathname.replace(/^\/api\/tr\/?/,""),m=req.method;
 /* công khai: danh bạ giáo viên */
 if(path==="list"&&m==="GET"){
  const lg=(url.searchParams.get("lang")||"").toLowerCase().replace(/[^a-z]/g,"").slice(0,2),q=trTxt(url.searchParams.get("q"),30).toLowerCase(),cf=(url.searchParams.get("cc")||"").toUpperCase().replace(/[^A-Z]/g,"").slice(0,2);
  const rows=(await DB.prepare("SELECT * FROM ftea WHERE st='approved' ORDER BY (rn>0) DESC, CASE WHEN rn>0 THEN CAST(rs AS REAL)/rn ELSE 0 END DESC, ln DESC, ap DESC LIMIT 300").all()).results||[];
  trRank(rows);const cnt={};rows.forEach(t=>{if(t.cc)cnt[t.cc]=(cnt[t.cc]||0)+1});const ccs=Object.keys(cnt).map(c=>({cc:c,n:cnt[c]})).sort((a,b)=>b.n-a.n);
  const list=rows.filter(t=>(!lg||(t.langs||"en").split(",").indexOf(lg)>=0)&&(!cf||t.cc===cf)&&(!q||(t.name+" "+(t.bio||"")+" "+t.code).toLowerCase().indexOf(q)>=0)).map(trPub);
  return new Response(JSON.stringify({ok:true,cfg:trCfg(env),teachers:list,ccs:ccs}),{status:200,headers:Object.assign({},H,{"Cache-Control":"public, max-age=30"})})}
 if(path==="slots"&&m==="GET"){
  const code=String(url.searchParams.get("teacher")||"").toUpperCase().replace(/[^A-Z0-9]/g,"").slice(0,8);
  const t=await DB.prepare("SELECT uid,wk,tz FROM ftea WHERE code=? AND st='approved'").bind(code).first();if(!t)return json({ok:false,error:"not_found"},404);
  const now=Date.now(),sl=trSlots(t,now,await trBusy(DB,t.uid,now));
  return json({ok:true,has:sl!==null,slots:sl||[]})}
 if(path==="cfg"&&m==="GET")return json({ok:true,cfg:trCfg(env)});
 /* quản trị (khóa quản trị) */
 if(path.indexOf("admin/")===0){
  if(!adminOK(req,env))return json({ok:false,error:"unauthorized"},401);
  const a=path.slice(6);
  if(a==="summary"&&m==="GET"){
   await trTick(DB);
   const pend=(await DB.prepare("SELECT t.code,t.name,t.cc,t.langs,t.acc,t.bio,t.video,t.price,t.avail,t.pay,t.link,t.at,u.email FROM ftea t JOIN users u ON u.id=t.uid WHERE t.st='pending' ORDER BY t.at").all()).results||[];
   const active=(await DB.prepare("SELECT t.code,t.name,t.st,t.price,t.rn,t.rs,t.ln,u.email FROM ftea t JOIN users u ON u.id=t.uid WHERE t.st IN ('approved','suspended') ORDER BY t.ap DESC LIMIT 100").all()).results||[];
   const due=(await DB.prepare("SELECT t.uid,t.code,t.name,t.pay,SUM(b.net) net,SUM(b.fee) fee,SUM(b.gw) gw,SUM(b.amount) gross,COUNT(*) n FROM fbook b JOIN ftea t ON t.uid=b.tid WHERE b.kind='paid' AND (b.st='confirmed' OR (b.pre=1 AND b.st IN ('paid','done'))) AND COALESCE(b.out_at,0)=0 GROUP BY t.uid ORDER BY net DESC").all()).results||[];
   const disp=(await DB.prepare("SELECT b.id,b.kind,b.mins,b.amount,b.st,b.whn,b.upd,t.name tname,t.code tcode,COALESCE(b.out_at,0) po,p.handle shandle,p.code scode FROM fbook b JOIN ftea t ON t.uid=b.tid LEFT JOIN fprof p ON p.uid=b.sid WHERE b.st IN ('disputed','refund_due') ORDER BY b.upd").all()).results||[];
   const tot=(await DB.prepare("SELECT COALESCE(SUM(CASE WHEN st IN ('confirmed','paidout') OR pre=1 THEN fee ELSE 0 END),0) fee,COALESCE(SUM(CASE WHEN st IN ('paid','done') AND pre=0 THEN amount ELSE 0 END),0) hold,COALESCE(SUM(CASE WHEN "+TR_DUE+" THEN net ELSE 0 END),0) due,COALESCE(SUM(CASE WHEN st='paidout' OR COALESCE(out_at,0)>0 THEN net ELSE 0 END),0) out FROM fbook WHERE kind='paid' AND st NOT IN ('refunded','refund_due','cancelled')").first())||{};
   const un=(await DB.prepare("SELECT tx,amount,at,content FROM payments WHERE status='unmatched' AND why LIKE 'lesson%' ORDER BY at DESC LIMIT 20").all()).results||[];
   return json({ok:true,pending:pend,active:active,due:due.map(d=>({code:d.code,name:d.name,pay:d.pay||"",usdt:trUsdt(d.pay),usd:Math.round(d.net/trRate(env)*100)/100,net:d.net,fee:d.fee,gw:d.gw||0,gross:d.gross,n:d.n})),disputes:disp,totals:tot,unmatched:un,cfg:trCfg(env)})}
  if(a==="teacher"&&m==="POST"){
   const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
   const code=String(b.code||"").toUpperCase(),st=String(b.st||"");
   if(["approved","rejected","suspended"].indexOf(st)<0||!/^[A-Z0-9]{8}$/.test(code))return json({ok:false,error:"bad"},400);
   const r=await DB.prepare("UPDATE ftea SET st=?,ap=? WHERE code=?").bind(st,Date.now(),code).run();
   return json({ok:true,changed:r.meta&&r.meta.changes||0})}
  if(a==="payout"&&m==="POST"){
   const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
   const code=String(b.code||"").toUpperCase();
   const t=await DB.prepare("SELECT uid FROM ftea WHERE code=?").bind(code).first();if(!t)return json({ok:false,error:"not_found"},404);
   const s=await DB.prepare("SELECT COALESCE(SUM(net),0) net,COUNT(*) n FROM fbook WHERE tid=? AND kind='paid' AND "+TR_DUE).bind(t.uid).first();
   if(!s||!s.n)return json({ok:false,error:"nothing"});
   const now=Date.now();
   await DB.prepare("INSERT INTO tpayout(tid,amount,n,at,note) VALUES(?,?,?,?,?)").bind(t.uid,s.net,s.n,now,trTxt(b.note,120)).run();
   await DB.prepare("UPDATE fbook SET st=CASE WHEN st='confirmed' THEN 'paidout' ELSE st END,out_at=?,upd=? WHERE tid=? AND kind='paid' AND "+TR_DUE).bind(now,now,t.uid).run();
   return json({ok:true,amount:s.net,n:s.n})}
  if(a==="resolve"&&m==="POST"){
   const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
   const id=parseInt(b.id,10),act=String(b.act||"");
   const r=await DB.prepare("SELECT * FROM fbook WHERE id=?").bind(id).first();if(!r)return json({ok:false,error:"not_found"},404);
   const now=Date.now();
   if(act==="release"&&r.st==="disputed"){await DB.prepare("UPDATE fbook SET st="+TR_CONF+",conf_at=?,upd=? WHERE id=?").bind(now,now,id).run();await trPromote(DB);return json({ok:true})}
   if(act==="refund"&&(r.st==="disputed"||r.st==="refund_due")){await DB.prepare("UPDATE fbook SET st='refunded',upd=? WHERE id=?").bind(now,id).run();return json({ok:true})}
   return json({ok:false,error:"bad_state"},400)}
  return json({ok:false,error:"not_found"},404)}
 /* cần đăng nhập */
 const u=await authUser(req,env);if(!u)return json({ok:false,error:"auth"},401);
 const uid=u.id;
 if(path==="me"&&m==="GET")return json(await trMe(DB,uid,env,u));
 if(path==="apply"&&m==="POST"){
  const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
  const fp=await DB.prepare("SELECT banned FROM fprof WHERE uid=?").bind(uid).first();
  if(!fp)return json({ok:false,error:"not_joined"},403);if(fp.banned)return json({ok:false,error:"banned"},403);
  const name=trTxt(b.name,30),bio=trTxt(b.bio,400),avail=trTxt(b.avail,120);let pay=trTxt(b.pay,160);
  const pm=String(b.pm||""),pn=String(b.pn||"");
  if(pm==="usdt"){const addr=String(b.pay||"").trim();if(["TRC20","BEP20","ERC20"].indexOf(pn)<0||!trAddrOk(pn,addr))return json({ok:false,error:"bad_usdt"},400);pay="USDT "+pn+" "+addr}
  const cc=/^[A-Z]{2}$/.test(String(b.cc||""))?String(b.cc):"";
  const langs=[...new Set(String(b.langs||"en").toLowerCase().split(",").map(x=>x.replace(/[^a-z]/g,"").slice(0,2)).filter(Boolean))].slice(0,4).join(",")||"en";
  const acc=["us","uk","au","other"].indexOf(b.acc)>=0?b.acc:"us";
  const price=parseInt(b.price,10);
  const wk=JSON.stringify(trWk(b.wk));let tz=parseInt(b.tz,10);if(!(tz>=-720&&tz<=840)||tz%15)tz=0;
  if(name.length<2||bio.length<30||!(price>=3&&price<=300)||pay.length<6)return json({ok:false,error:"bad_fields"},400);
  const v=trTxt(b.video,120),vid=v?trYt(v):"";if(v&&!vid)return json({ok:false,error:"bad_video"},400);
  const lk=trLink(b.link);if(lk===null)return json({ok:false,error:"bad_link"},400);
  for(const f of [name,bio,avail]){const bad=chCheck(f);if(bad)return json({ok:false,error:bad==="bad"?"bad_text":"contact"},400)}
  const ex=await DB.prepare("SELECT code,st FROM ftea WHERE uid=?").bind(uid).first(),now=Date.now();
  if(ex){await DB.prepare("UPDATE ftea SET name=?,cc=?,langs=?,acc=?,bio=?,video=?,price=?,avail=?,pay=?,link=?,wk=?,tz=? WHERE uid=?").bind(name,cc,langs,acc,bio,vid,price,avail,pay,lk,wk,tz,uid).run();return json({ok:true,st:ex.st,code:ex.code})}
  let code="";for(let i=0;i<5;i++){code=trCodeGen(8);const t=await DB.prepare("SELECT 1 x FROM ftea WHERE code=?").bind(code).first();if(!t)break}
  await DB.prepare("INSERT INTO ftea(uid,code,name,cc,langs,acc,bio,video,price,avail,pay,link,st,at,wk,tz) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,'pending',?,?,?)").bind(uid,code,name,cc,langs,acc,bio,vid,price,avail,pay,lk,now,wk,tz).run();
  return json({ok:true,st:"pending",code:code})}
 if(path==="book"&&m==="POST"){
  const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
  const me=await DB.prepare("SELECT banned FROM fprof WHERE uid=?").bind(uid).first();
  if(!me)return json({ok:false,error:"not_joined"},403);if(me.banned)return json({ok:false,error:"banned"},403);
  const t=await DB.prepare("SELECT * FROM ftea WHERE code=? AND st='approved'").bind(String(b.teacher||"").toUpperCase()).first();
  if(!t)return json({ok:false,error:"not_found"},404);if(t.uid===uid)return json({ok:false,error:"self"},400);
  if(await frBlocked(DB,uid,t.uid))return json({ok:false,error:"not_found"},404);
  const kind=b.kind==="trial"?"trial":"paid",mins=kind==="trial"?TR_TRIAL:([30,60].indexOf(parseInt(b.mins,10))>=0?parseInt(b.mins,10):60);
  const now=Date.now();
  let whs=kind==="paid"&&Array.isArray(b.slots)&&b.slots.length?b.slots.map(Number):[Number(b.whn)];
  whs=[...new Set(whs.map(x=>Math.round(x)))];
  if(!whs.length||whs.length>TR_MULTI_MAX)return json({ok:false,error:"too_many_slots"},400);
  for(const w of whs)if(!(w>now+36e5&&w<now+60*864e5))return json({ok:false,error:"bad_time"},400);
  const note=trTxt(b.note,200);if(note){const bad=chCheck(note);if(bad)return json({ok:false,error:bad==="bad"?"bad_text":"contact"},400)}
  const open=(await DB.prepare("SELECT COUNT(*) n FROM fbook WHERE sid=? AND st IN ('requested','accepted')").bind(uid).first()).n||0;
  if(open+whs.length>TR_OPEN_MAX)return json({ok:false,error:"too_many"},429);
  if(kind==="trial"){const mm=await memberOf(DB,u.email);if(!mm.paid)return json({ok:false,error:"trial_members"},403);const tr=await DB.prepare("SELECT 1 x FROM fbook WHERE sid=? AND tid=? AND kind='trial' AND st IN ('requested','accepted','done')").bind(uid,t.uid).first();if(tr)return json({ok:false,error:"trial_used"},409)}
  const busy=await trBusy(DB,t.uid,now),free=trSlots(t,now,busy);
  for(const w of whs){if(free){if(free.indexOf(w)<0)return json({ok:false,error:"slot_taken"},409)}else if(busy.has(w))return json({ok:false,error:"slot_taken"},409)}
  const amount=kind==="paid"?trAmount(env,t.price,mins):0;
  let grp=null;
  if(whs.length>1){for(let i=0;i<8;i++){const g=trCodeGen(6),x=await DB.prepare("SELECT 1 x FROM fbook WHERE code=? OR grp=?").bind(g,g).first();if(!x){grp=g;break}}if(!grp)return json({ok:false,error:"server_error"},500)}
  const ids=[];
  for(const w of whs.sort((x,y)=>x-y)){const r=await DB.prepare("INSERT INTO fbook(tid,sid,kind,mins,whn,note,st,amount,at,upd,grp) VALUES(?,?,?,?,?,?,'requested',?,?,?,?)").bind(t.uid,uid,kind,mins,w,note,amount,now,now,grp).run();ids.push(r.meta.last_row_id)}
  return json({ok:true,id:ids[0],ids:ids,grp:grp||""})}
 if(path==="act"&&m==="POST"){
  const b=await readJSON(req);if(!b)return json({ok:false,error:"bad_json"},400);
  const id=parseInt(b.id,10),a=String(b.a||"");
  await trTick(DB);
  const r=await DB.prepare("SELECT * FROM fbook WHERE id=?").bind(id).first();
  if(!r||(r.tid!==uid&&r.sid!==uid))return json({ok:false,error:"not_found"},404);
  const isT=r.tid===uid,now=Date.now(),upd=(sql,...args)=>DB.prepare(sql).bind(...args).run();
  if(a==="accept"&&isT&&r.st==="requested"){
   const t=await DB.prepare("SELECT link,st FROM ftea WHERE uid=?").bind(uid).first();if(!t||t.st!=="approved")return json({ok:false,error:"forbidden"},403);
   const lk=b.link?trLink(b.link):(t.link||"");if(lk===null)return json({ok:false,error:"bad_link"},400);if(!lk)return json({ok:false,error:"need_link"},400);
   const rows=r.grp?((await DB.prepare("SELECT * FROM fbook WHERE grp=? AND tid=? AND st='requested' ORDER BY whn").bind(r.grp,uid).all()).results||[]):[r];
   const ok=[];let bad=0;
   for(const x of rows){
    const cf=await DB.prepare("SELECT 1 x FROM fbook WHERE tid=? AND whn=? AND id<>? AND st IN ('accepted','paid','done','confirmed','paidout','disputed')").bind(uid,x.whn,x.id).first();
    if(cf){await upd("UPDATE fbook SET st='declined',upd=? WHERE id=?",now,x.id);bad++;continue}
    ok.push(x)}
   if(!ok.length)return json({ok:false,error:"slot_taken"},409);
   if(r.kind==="trial"){await upd("UPDATE fbook SET st='accepted',link=?,upd=? WHERE id=?",lk,now,id);return json({ok:true})}
   if(r.grp){for(const x of ok)await upd("UPDATE fbook SET st='accepted',link=?,upd=? WHERE id=?",lk,now,x.id);return json({ok:true,code:r.grp,n:ok.length,skipped:bad})}
   let code="";for(let i=0;i<5;i++){code=trCodeGen(6);const x=await DB.prepare("SELECT 1 x FROM fbook WHERE code=? OR grp=?").bind(code,code).first();if(!x)break}
   await upd("UPDATE fbook SET st='accepted',link=?,code=?,upd=? WHERE id=?",lk,code,now,id);return json({ok:true,code:code})}
  if(a==="decline"&&isT&&r.st==="requested"){if(r.grp)await upd("UPDATE fbook SET st='declined',upd=? WHERE grp=? AND tid=? AND st='requested'",now,r.grp,uid);else await upd("UPDATE fbook SET st='declined',upd=? WHERE id=?",now,id);return json({ok:true})}
  if(a==="cancel"){
   if(r.st==="requested"||r.st==="accepted"){await upd("UPDATE fbook SET st='cancelled',upd=? WHERE id=?",now,id);return json({ok:true})}
   if(r.st==="paid"){
    if(!isT&&r.whn-now<24*36e5)return json({ok:false,error:"too_late"},400);
    if(!isT&&r.out_at)return json({ok:false,error:"paid_out"},400);
    await upd("UPDATE fbook SET st='refund_due',upd=? WHERE id=?",now,id);return json({ok:true,refund:true})}
   return json({ok:false,error:"bad_state"},400)}
  if(a==="done"&&isT&&((r.kind==="trial"&&r.st==="accepted")||(r.kind==="paid"&&r.st==="paid"))){
   if(now<r.whn)return json({ok:false,error:"too_early"},400);
   await upd("UPDATE fbook SET st='done',done_at=?,upd=? WHERE id=?",now,now,id);
   await upd("UPDATE ftea SET ln=ln+1 WHERE uid=?",uid);return json({ok:true})}
  if(a==="confirm"&&!isT&&r.kind==="paid"&&r.st==="done"){await upd("UPDATE fbook SET st="+TR_CONF+",conf_at=?,upd=? WHERE id=?",now,now,id);await trPromote(DB);return json({ok:true})}
  if(a==="dispute"&&!isT&&r.kind==="paid"&&r.st==="done"){await upd("UPDATE fbook SET st='disputed',upd=? WHERE id=?",now,id);return json({ok:true})}
  if(a==="rate"&&!isT&&["done","confirmed","paidout"].indexOf(r.st)>=0&&!r.rt){
   const rt=parseInt(b.rt,10);if(!(rt>=1&&rt<=5))return json({ok:false,error:"bad"},400);
   const rc=trTxt(b.rc,140);if(rc){const bad=chCheck(rc);if(bad)return json({ok:false,error:bad==="bad"?"bad_text":"contact"},400)}
   await upd("UPDATE fbook SET rt=?,rc=?,upd=? WHERE id=?",rt,rc,now,id);
   await upd("UPDATE ftea SET rs=rs+?,rn=rn+1 WHERE uid=?",rt,r.tid);return json({ok:true})}
  return json({ok:false,error:"bad_state"},400)}
 return json({ok:false,error:"not_found"},404)}
/* thanh toán buổi học qua SePay: nội dung chuyển khoản có FFLS + mã 6 ký tự */
async function trSepay(env,tx,txt,amount,put){
 const m=/FFLS\s*([A-Z0-9]{6})/i.exec(txt);if(!m)return false;
 await trInit(env.DB);
 const DB=env.DB,code=m[1].toUpperCase(),b=await DB.prepare("SELECT * FROM fbook WHERE code=?").bind(code).first();
 const now=Date.now();
 const payRow=async(x,pre)=>{const fee=Math.round(x.amount*trFee(env)),gw=Math.round(x.amount*trGw(env));
  await DB.prepare("UPDATE fbook SET st='paid',paid_at=?,fee=?,gw=?,net=?,tx=?,pre=?,upd=? WHERE id=? AND st='accepted'").bind(now,fee,gw,x.amount-fee-gw,tx,pre,now,x.id).run()};
 const hasPrior=async x=>!!(await DB.prepare("SELECT 1 x FROM fbook WHERE sid=? AND tid=? AND kind='paid' AND st IN ('confirmed','paidout') AND id<>?").bind(x.sid,x.tid,x.id).first());
 if(!b){
  const g=(await DB.prepare("SELECT * FROM fbook WHERE grp=? ORDER BY whn").bind(code).all()).results||[];
  if(!g.length){await put("unmatched","lesson_nocode:"+code,code,"lesson");return true}
  const acc=g.filter(x=>x.st==="accepted");
  if(!acc.length){await put("unmatched","lesson_state:"+g[0].st,code,"lesson");return true}
  const tot=acc.reduce((a,x)=>a+x.amount,0);
  if(amount<tot){await put("unmatched","lesson_low:"+tot,code,"lesson");return true}
  await put("ok","lesson",code,"lesson");
  const pre=(await hasPrior(acc[0]))?1:0;
  for(const x of acc)await payRow(x,pre);
  return true}
 if(b.st!=="accepted"){await put("unmatched","lesson_state:"+b.st,code,"lesson");return true}
 if(amount<b.amount){await put("unmatched","lesson_low:"+b.amount,code,"lesson");return true}
 await put("ok","lesson",code,"lesson");
 await payRow(b,(await hasPrior(b))?1:0);
 return true}



/* v24: giọng AI hết hạn mức miễn phí -> xếp câu vào hàng chờ ttsq:, GitHub (edge-tts miễn phí, cùng kiểu giọng) tạo mp3 rồi đẩy lên KV tts:, lần sau phục vụ miễn phí */
async function ttsQ(env,key,v,t){try{const q="ttsq:"+key.slice(4);if(await env.KV.get(q)!==null)return;await env.KV.put(q,"1",{metadata:{v,t},expirationTtl:1209600})}catch(e){}}
async function ttsQApi(req,env,url){
 const w=String(env.TTSQ_KEY||"").trim();if(w.length<16||(req.headers.get("X-Q-Key")||"")!==w)return new Response("no",{status:403});
 if(req.method==="GET"){const l=await env.KV.list({prefix:"ttsq:",limit:300});return Response.json(l.keys.map(k=>({k:k.name.slice(5),v:k.metadata&&k.metadata.v,t:k.metadata&&k.metadata.t})))}
 if(req.method==="POST"){const k=(url.searchParams.get("k")||"").replace(/[^a-f0-9]/g,"");if(k.length!==40)return new Response("bad",{status:400});const buf=await req.arrayBuffer();if(buf.byteLength<800)return new Response("small",{status:400});await env.KV.put("tts:"+k,buf,{expirationTtl:60*60*24*180});await env.KV.delete("ttsq:"+k);return new Response("ok")}
 return new Response("bad",{status:405})}
const TTS_V={helena:1,hera:1,orion:1,apollo:1};
async function ttsApi(req,env,url,ctx){
 const H={"Access-Control-Allow-Origin":"*"};
 const v=(url.searchParams.get("v")||"helena").toLowerCase();let t=(url.searchParams.get("t")||"").replace(/\s+/g," ").trim();
 if(!TTS_V[v]||t.length<1||t.length>320||!/[A-Za-z]/.test(t))return new Response("bad",{status:400,headers:H});
 const dig=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(v+"|"+t));
 const key="tts:"+[...new Uint8Array(dig)].map(b=>b.toString(16).padStart(2,"0")).join("").slice(0,40);
 const AH={...H,"Content-Type":"audio/mpeg","Cache-Control":"public, max-age=31536000, immutable"};
 const ck=new Request("https://tts.cache.local/"+key),ec=caches.default;
 const ch=await ec.match(ck);if(ch)return new Response(ch.body,{headers:AH});
 const hit=await env.KV.get(key,{type:"arrayBuffer"});
 if(hit){try{ctx&&ctx.waitUntil(ec.put(ck,new Response(hit,{headers:{"Content-Type":"audio/mpeg","Cache-Control":"public, max-age=31536000"}})))}catch(e){}return new Response(hit,{headers:AH})}
 if(!env.AI)return new Response("no ai",{status:503,headers:H});
 const day=new Date().toISOString().slice(0,10),ip=req.headers.get("CF-Connecting-IP")||"x";
 const gk="ttsd:"+day,ik="ttsi:"+ip+":"+day;
 const gmax=+(env.TTS_DAY_MAX||250000),imax=+(env.TTS_IP_MAX||6000);
 const g=+(await env.KV.get(gk)||0),i=+(await env.KV.get(ik)||0);
 const bot=!!env.BOT_KEY&&req.headers.get("X-Bot-Key")===env.BOT_KEY;
 if(!bot&&(g+t.length>gmax||i+t.length>imax)){await ttsQ(env,key,v,t);return new Response("limit",{status:429,headers:H})}
 if(!bot&&await env.KV.get("ttsoff:"+day)){await ttsQ(env,key,v,t);return new Response("ai off today",{status:503,headers:H})}
 let buf;
 try{
  const r=await env.AI.run("@cf/deepgram/aura-2-en",{text:t,speaker:v,encoding:"mp3"},{returnRawResponse:true});
  buf=await r.arrayBuffer();
 }catch(e){try{await env.KV.put("ttsoff:"+day,"1",{expirationTtl:86400})}catch(x){}await ttsQ(env,key,v,t);return new Response("tts fail",{status:502,headers:H})}
 if(!buf||buf.byteLength<800)return new Response("tts empty",{status:502,headers:H});
 try{
  await env.KV.put(key,buf,{expirationTtl:60*60*24*180});
  await env.KV.put(gk,String(g+t.length),{expirationTtl:172800});
  await env.KV.put(ik,String(i+t.length),{expirationTtl:172800});
 }catch(e){}
 return new Response(buf,{headers:AH});
}

/* v27: thanh toán thẻ quốc tế qua SePay Cổng thanh toán. POST /api/sp/init (tạo đơn và chữ ký), POST /api/sp/ipn (SePay báo ORDER_PAID), POST /api/sp/check (trang gọi lại sau khi trả, tự đối chiếu với SePay). Secret: SEPAY_PG_MID, SEPAY_PG_SK, SEPAY_PG_ENV (sandbox hoặc production), tùy chọn SEPAY_PG_IPN (X-Secret-Key). Chỉ mở gói sau khi hỏi lại SePay thấy đơn CAPTURED và đủ tiền. */
const SP_PLAN={"7":"Weekly","30":"Monthly","365":"Yearly","life":"Lifetime"};
const SP_SITE="https://english.fastfuriousmarkets.com/";
const spHost=env=>String(env.SEPAY_PG_ENV||"sandbox").trim()==="production"?{co:"https://pay.sepay.vn/v1/checkout/init",api:"https://pgapi.sepay.vn"}:{co:"https://pay-sandbox.sepay.vn/v1/checkout/init",api:"https://pgapi-sandbox.sepay.vn"};
const spKeys=env=>({mid:String(env.SEPAY_PG_MID||"").trim(),sk:String(env.SEPAY_PG_SK||"").trim()});
async function spSign(f,sk){
 const order=["order_amount","merchant","currency","operation","order_description","order_invoice_number","customer_id","payment_method","success_url","error_url","cancel_url"],parts=[];
 for(const k of order){const v=f[k];if(v===undefined||v===null||v===""||v===0||v==="0")continue;parts.push(k+"="+v)}
 const key=await crypto.subtle.importKey("raw",TE.encode(sk),{name:"HMAC",hash:"SHA-256"},false,["sign"]);
 const mac=new Uint8Array(await crypto.subtle.sign("HMAC",key,TE.encode(parts.join(","))));let bin="";for(const x of mac)bin+=String.fromCharCode(x);return btoa(bin)}
async function spInit(req,env){
 const{mid,sk}=spKeys(env);if(!mid||!sk)return json({ok:false,error:"off"},503);
 if(!env.DB)return json({ok:false,error:"no_db"},503);await init(env.DB);
 let b;try{b=await req.json()}catch(e){return json({ok:false,error:"bad_json"},400)}
 const code=String(b.code||"").toUpperCase(),pk=String(b.plan||"");
 if(!/^[A-Z0-9]{6}$/.test(code)||!PLANS[pk])return json({ok:false,error:"bad_input"},400);
 if(pk==="life"&&(await lifeLeft(env.DB,env))<=0)return json({ok:false,error:"sold_out"},409);
 const rc=await env.DB.prepare("SELECT COUNT(*) n FROM payments WHERE status='sp_pending' AND code=? AND at>?").bind(code,Date.now()-36e5).first();
 if(rc&&rc.n>=8)return json({ok:false,error:"rate"},429);
 const amount=PLANS[pk].price,inv="FF"+code+pk.toUpperCase()+Date.now().toString(36).toUpperCase()+rnd(2).toUpperCase();
 const f={order_amount:String(amount),merchant:mid,currency:"VND",operation:"PURCHASE",order_description:"Fast and Furious English "+SP_PLAN[pk],order_invoice_number:inv,payment_method:"CARD",success_url:SP_SITE+"?card=ok&inv="+inv,error_url:SP_SITE+"?card=err&inv="+inv,cancel_url:SP_SITE+"?card=cancel&inv="+inv};
 const sig=await spSign(f,sk);
 await env.DB.prepare("INSERT INTO payments(tx,code,amount,plan,at,status,why,content) VALUES(?,?,?,?,?,'sp_pending',NULL,?)").bind("sp_"+inv,code,amount,pk,Date.now(),"SePay card "+inv).run();
 const fields=[["order_amount",f.order_amount],["merchant",f.merchant],["currency",f.currency],["operation",f.operation],["order_description",f.order_description],["order_invoice_number",f.order_invoice_number],["payment_method","CARD"],["success_url",f.success_url],["error_url",f.error_url],["cancel_url",f.cancel_url],["lang",b.lang==="en"?"en":"vi"],["signature",sig]];
 return json({ok:true,action:spHost(env).co,inv,fields})}
async function spSettle(env,inv){
 const{mid,sk}=spKeys(env);if(!mid||!sk)return{ok:false,error:"off"};
 await init(env.DB);const tx="sp_"+inv;
 const row=await env.DB.prepare("SELECT code,amount,plan,status FROM payments WHERE tx=?").bind(tx).first();
 if(!row)return{ok:true,paid:false,state:"unknown"};
 if(row.status==="ok")return{ok:true,paid:true,state:"ok"};
 if(row.status!=="sp_pending")return{ok:true,paid:false,state:row.status};
 let d;try{const r=await fetch(spHost(env).api+"/v1/order/detail/"+encodeURIComponent(inv),{headers:{Authorization:"Basic "+btoa(mid+":"+sk)}});
  if(r.status===404)return{ok:true,paid:false,state:"waiting"};
  if(!r.ok)return{ok:false,error:"verify_"+r.status};d=((await r.json())||{}).data||{}}catch(e){return{ok:false,error:"verify_fail"}}
 if(String(d.order_invoice_number||"")!==inv)return{ok:true,paid:false,state:"mismatch"};
 if(String(d.order_status||"")!=="CAPTURED")return{ok:true,paid:false,state:String(d.order_status||"waiting").toLowerCase()};
 const paid=Math.round(Number(d.order_amount)||0);
 if(String(d.order_currency||"VND")!=="VND"||paid<row.amount){await env.DB.prepare("UPDATE payments SET status='unmatched',why=? WHERE tx=? AND status='sp_pending'").bind("low_amount "+paid,tx).run();return{ok:true,paid:false,state:"low_amount"}}
 const claim=await env.DB.prepare("UPDATE payments SET status='sp_proc' WHERE tx=? AND status='sp_pending'").bind(tx).run();
 if(!(claim&&claim.meta&&claim.meta.changes===1))return{ok:true,paid:false,state:"busy"};
 try{
  const pk=row.plan,plan=PLANS[pk];
  if(pk==="life"&&(await lifeLeft(env.DB,env))<=0){await env.DB.prepare("UPDATE payments SET status='unmatched',why='sold_out' WHERE tx=?").bind(tx).run();return{ok:true,paid:false,state:"sold_out"}}
  await credit(env.DB,row.code,plan.days,pk,plan.price,"card VND "+paid);
  await env.DB.prepare("UPDATE payments SET status='ok',amount=?,why='card' WHERE tx=?").bind(plan.price,tx).run();
  try{await affCommission(env,tx,row.code,plan.price)}catch(e){}
  return{ok:true,paid:true,state:"ok"}
 }catch(e){await env.DB.prepare("UPDATE payments SET status='sp_pending' WHERE tx=? AND status='sp_proc'").bind(tx).run();return{ok:false,error:"credit_fail"}}}
async function spIpn(req,env){
 const{mid,sk}=spKeys(env);if(!mid||!sk)return json({ok:false,error:"off"},503);
 if(!env.DB)return json({ok:false,error:"no_db"},503);
 const ik=String(env.SEPAY_PG_IPN||"").trim();
 if(ik&&!same(String(req.headers.get("X-Secret-Key")||"").trim(),ik))return json({ok:false,error:"auth"},401);
 let b;try{b=await req.json()}catch(e){return json({ok:false,error:"bad_json"},400)}
 if(String(b.notification_type||"")!=="ORDER_PAID")return json({ok:true,ignored:1});
 const inv=String((b.order&&b.order.order_invoice_number)||"");
 if(!/^FF[A-Z0-9]{8,48}$/.test(inv))return json({ok:true,ignored:"inv"});
 const r=await spSettle(env,inv);return json(r,r.ok?200:502)}
async function spCheck(req,env){
 if(!env.DB)return json({ok:false,error:"no_db"},503);
 let b;try{b=await req.json()}catch(e){return json({ok:false,error:"bad_json"},400)}
 const inv=String(b.inv||"");if(!/^FF[A-Z0-9]{8,48}$/.test(inv))return json({ok:false,error:"bad_input"},400);
 const r=await spSettle(env,inv);return json(r,r.ok?200:502)}

/* v30: thẻ quốc tế qua Gumroad (người bán là Gumroad, tự thu thuế). POST /api/gr/ping?k=GUMROAD_PING_KEY là Ping bán hàng của Gumroad (form). Không tin thẳng Ping: gọi lại API Gumroad GET /v2/sales/:id bằng GUMROAD_TOKEN để kiểm tra đơn có thật, đúng sản phẩm, đủ tiền, chưa hoàn. Mã thanh toán lấy từ url_params[code] (website gắn ?code= vào link) hoặc ô custom field Payment code, nếu thiếu thì khớp theo email đã gắn với thành viên. */
const GR_PRODUCTS={"oQObAyx3T-c3TNpEODdrDA==":{pk:"7",c:329},"oK2UA5VeOJRlEYPX4AbCxA==":{pk:"30",c:669},"9QxAC36woPxK1pluERe7Vg==":{pk:"365",c:3429},"HasZOAn24gcZa5oHIPqOMw==":{pk:"life",c:6869}};
async function grByEmail(DB,em){
 const m=await DB.prepare("SELECT code FROM members WHERE email=? OR code IN (SELECT code FROM emails WHERE email=?) ORDER BY exp DESC LIMIT 1").bind(em,em).first();
 if(m)return m.code;
 const r=await DB.prepare("SELECT DISTINCT code FROM emails WHERE email=?").bind(em).all();const cs=(r.results||[]).map(x=>x.code);
 return cs.length===1?cs[0]:""}
async function grReconcile(env,code){
 const emr=await env.DB.prepare("SELECT email FROM emails WHERE code=?").bind(code).all();
 const ems=(emr.results||[]).map(x=>String(x.email||"").toLowerCase()).filter(Boolean);
 if(!ems.length)return false;
 const ps=await env.DB.prepare("SELECT tx,plan,content FROM payments WHERE tx LIKE 'gr_%' AND status='unmatched' AND why LIKE 'no_code%' AND at>? ORDER BY at ASC LIMIT 20").bind(Date.now()-3*864e5).all();
 let did=false;
 for(const p of (ps.results||[])){
  const em=String(p.content||"").trim().split(/\s+/).pop().toLowerCase();
  if(!ems.includes(em)||(await grByEmail(env.DB,em))!==code)continue;
  const plan=PLANS[p.plan];if(!plan)continue;
  if(p.plan==="life"&&(await lifeLeft(env.DB,env))<=0)continue;
  const up=await env.DB.prepare("UPDATE payments SET status='gr_proc',code=? WHERE tx=? AND status='unmatched'").bind(code,p.tx).run();
  if(!(up.meta&&up.meta.changes))continue;
  try{await credit(env.DB,code,plan.days,p.plan,plan.price,"gumroad USD");
   await env.DB.prepare("UPDATE payments SET status='ok',amount=?,why='gumroad' WHERE tx=?").bind(plan.price,p.tx).run();
   try{await affCommission(env,p.tx,code,plan.price)}catch(e){}did=true}
  catch(e){await env.DB.prepare("UPDATE payments SET status='unmatched',why='credit_fail' WHERE tx=?").bind(p.tx).run()}}
 return did}
async function grHook(req,env,url){
 const key=String(env.GUMROAD_PING_KEY||"").trim(),tok=String(env.GUMROAD_TOKEN||"").trim();
 if(!key||!tok||!env.DB)return json({ok:false,error:"off"},503);
 if(!same(String(url.searchParams.get("k")||""),key))return json({ok:false,error:"auth"},401);
 let f;try{f=new URLSearchParams(await req.text())}catch(e){return json({ok:false,error:"bad_body"},400)}
 const sale=String(f.get("sale_id")||""),pid=String(f.get("product_id")||""),pr=GR_PRODUCTS[pid];
 if(!sale||sale.length>80||!pr)return json({ok:true,ignored:"product"});
 await init(env.DB);const tx="gr_"+sale;
 const old=await env.DB.prepare("SELECT status FROM payments WHERE tx=?").bind(tx).first();
 if(old&&old.status!=="unmatched")return json({ok:true,dup:1});
 let s;try{const r=await fetch("https://api.gumroad.com/v2/sales/"+encodeURIComponent(sale)+"?access_token="+encodeURIComponent(tok));
  if(!r.ok)return json({ok:false,error:"verify_"+r.status},502);s=((await r.json())||{}).sale;if(!s)return json({ok:false,error:"verify_empty"},502)}catch(e){return json({ok:false,error:"verify_fail"},502)}
 const cents=Math.round(Number(s.price!=null?s.price:f.get("price"))||0),cur=String(s.currency||f.get("currency")||"usd").toLowerCase();
 const emRaw=String(s.email||f.get("email")||"").toLowerCase(),em=EMAIL.test(emRaw)?emRaw:"";
 let code=String(f.get("url_params[code]")||f.get("custom_fields[Payment code]")||f.get("Payment code")||(s.url_params&&s.url_params.code)||"").trim().toUpperCase();
 const put=(status,why,c)=>env.DB.prepare("INSERT OR REPLACE INTO payments(tx,code,amount,plan,at,status,why,content) VALUES(?,?,?,?,?,?,?,?)").bind(tx,c||null,Math.round(cents*2.5e2),pr.pk,Date.now(),status,why||null,("Gumroad "+cur.toUpperCase()+" "+(cents/100)+" "+em).slice(0,300)).run();
 if((s.product_id&&String(s.product_id)!==pid)||s.refunded===true||s.chargedback===true||s.disputed===true){await put("unmatched","bad_sale");return json({ok:true})}
 if(cur!=="usd"||cents<pr.c){await put("unmatched","low_amount:"+cents);return json({ok:true})}
 if(!/^[A-Z0-9]{6}$/.test(code)){code="";if(em)code=await grByEmail(env.DB,em)}
 if(!/^[A-Z0-9]{6}$/.test(code)){await put("unmatched","no_code|"+[...f.keys()].filter(k=>/^(url_params|custom_fields)/.test(k)).join(",").slice(0,120)+"|sale_up:"+(s.url_params?Object.keys(s.url_params).join(","):"").slice(0,60));return json({ok:true})}
 if(pr.pk==="life"&&(await lifeLeft(env.DB,env))<=0){await put("unmatched","sold_out",code);return json({ok:true})}
 await put("gr_proc",null,code);
 try{const plan=PLANS[pr.pk];
  await credit(env.DB,code,plan.days,pr.pk,plan.price,"gumroad USD "+(cents/100));
  await env.DB.prepare("UPDATE payments SET status='ok',amount=?,why='gumroad' WHERE tx=?").bind(plan.price,tx).run();
  try{await affCommission(env,tx,code,plan.price)}catch(e){}
  if(em)try{await attach(env.DB,code,em)}catch(e){}
  return json({ok:true})
 }catch(e){await env.DB.prepare("UPDATE payments SET status='unmatched',why='credit_fail' WHERE tx=?").bind(tx).run();return json({ok:false,error:"credit_fail"},500)}}
export default{async fetch(req,env,ctx){const url=new URL(req.url);
 if(req.method==="OPTIONS")return new Response(null,{status:204,headers:{"Access-Control-Allow-Origin":"*","Access-Control-Allow-Methods":"GET,POST,OPTIONS","Access-Control-Allow-Headers":"Content-Type,Authorization,X-Admin-Key,X-Caption"}});
 try{
  if(url.pathname==="/api/lib"&&req.method==="GET")return await libApi(req,env,url);
  if(url.pathname==="/api/fb"&&req.method==="POST")return await fbPost(req,env);
  if(url.pathname==="/api/fb"&&req.method==="GET")return await fbList(env);
  if(url.pathname==="/api/sepay"&&req.method==="POST")return await sepay(req,env);
  if(url.pathname==="/api/usdt"&&req.method==="POST")return await usdtPay(req,env);
  if(url.pathname==="/api/ls"&&req.method==="POST")return await lsHook(req,env);
  if(url.pathname==="/api/sp/init"&&req.method==="POST")return await spInit(req,env);
  if(url.pathname==="/api/sp/ipn"&&req.method==="POST")return await spIpn(req,env);
  if(url.pathname==="/api/sp/check"&&req.method==="POST")return await spCheck(req,env);
  if(url.pathname==="/api/gr/ping"&&req.method==="POST")return await grHook(req,env,url);
  if(url.pathname==="/api/tts"&&req.method==="GET")return await ttsApi(req,env,url,ctx);
  if(url.pathname==="/api/ttsq")return await ttsQApi(req,env,url);
  if(url.pathname==="/api/geo"&&req.method==="GET")return await geoApi(req);
  if(url.pathname==="/api/founding"&&req.method==="GET")return await foundingApi(req,env);
  if(url.pathname==="/api/team"&&req.method==="POST")return await teamApi(req,env);
  if(url.pathname.startsWith("/api/chal/"))return await chalApi(req,env,url);
  if(url.pathname==="/api/status"&&req.method==="GET")return await status(url,env);
  if(url.pathname==="/api/link"&&req.method==="POST")return await link(req,env);
  if(url.pathname==="/api/signup"&&req.method==="POST")return await signup(req,env);
  if(url.pathname==="/api/login"&&req.method==="POST")return await login(req,env);
  if(url.pathname==="/api/logout"&&req.method==="POST")return await logout(req,env);
  if(url.pathname==="/api/me"&&req.method==="GET")return await me(req,env);
  if(url.pathname==="/api/sync"&&(req.method==="GET"||req.method==="POST"))return await syncApi(req,env);
  if(url.pathname==="/api/reset"&&req.method==="POST")return await resetReq(req,env);
  if(url.pathname==="/api/reset/confirm"&&req.method==="POST")return await resetDo(req,env);
  if(url.pathname==="/api/ev"&&req.method==="POST")return await ev(req,env);
  if(url.pathname==="/api/pres"&&req.method==="POST")return await pres(req,env);
  if(url.pathname.startsWith("/api/tg/"))return await tgApi(req,env,url);
  if(url.pathname.startsWith("/api/fr/"))return await frApi(req,env,url);
  if(url.pathname.startsWith("/api/tr/"))return await trApi(req,env,url);
  if(url.pathname==="/api/aff/me"&&req.method==="GET")return await affMe(req,env);
  if(url.pathname==="/api/aff/claim"&&req.method==="POST")return await affClaim(req,env);
  if(url.pathname==="/api/aff/set"&&req.method==="POST")return await affSet(req,env);
  if(url.pathname==="/api/aff/redeem"&&req.method==="POST")return await affRedeem(req,env);
  if(url.pathname==="/api/admin"||url.pathname==="/api/admin/")return new Response(PAGE,{headers:{"Content-Type":"text/html; charset=utf-8","Cache-Control":"no-store","X-Robots-Tag":"noindex"}});
  if(url.pathname.startsWith("/api/admin/"))return await admin(req,env,url);
 }catch(e){return json({success:false,ok:false,error:"server_error"},500)}
 if(env.ASSETS)return env.ASSETS.fetch(req);
 return json({ok:false,error:"not_found"},404)}};