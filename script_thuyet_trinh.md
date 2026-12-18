# Kịch bản thuyết trình (15 phút) — Nhóm 7 · Đề tài 2: Thiết bị lưu trữ cho hệ thu hoạch năng lượng

**Học phần:** EE6448 — Thu hoạch năng lượng và biến đổi (SEEE, ĐHBK Hà Nội)  
**Nhóm thực hiện:** Nhóm 7 — Nguyễn Anh Đức (`20252375M`) & Trần Ái Quốc (`20261008M`)  
**Cấu trúc bộ slide:** 17 slide tổng cộng = 1 trang bìa + **15 slide nội dung** (Slide 2–16, tốc độ ~1 phút/slide) + 1 slide Tài liệu tham khảo & Cảm ơn.  
**Phân công trình bày (đáp ứng CĐR M3.1, ~7,5 phút/người):**
- **Nguyễn Anh Đức (Slide 1 – Slide 8, 00:00 – 07:30):** Mở đầu, Vai trò lưu trữ & Ragone, 4 công nghệ lưu trữ cốt lõi (gộp 2 cặp đối xứng) + bảng tổng hợp, Mô hình tự xả 3 nhánh Zubieta–Bonert & mô phỏng 72 giờ.
- **Trần Ái Quốc (Slide 9 – Slide 17, 07:30 – 15:00):** Mô hình tuổi thọ chu kỳ & lão hóa lịch, Mô phỏng điều kiện Việt Nam, Bài toán tải cụ thể IAQ LoRaWAN, Kiến trúc PMIC, Mô phỏng ENO 7 ngày & quá độ ESR, Ma trận quyết định, Khung lựa chọn tổng quát & Kết luận.

**Nguyên tắc nói:** Không đọc nguyên văn chữ trên slide. Mỗi slide giải thích bản chất vật lý, kể lý do vì sao số liệu lại ra như vậy, và chỉ tay trực tiếp vào đường cong hoặc con số mấu chốt.

---

## Phần của Thành viên 1: Nguyễn Anh Đức (Slide 1 – Slide 8 | 00:00 – 07:30)

### Slide 1 — Trang bìa (00:00 – 00:40)
Em chào cô Thùy và các anh chị trong lớp. Em là Nguyễn Anh Đức, đại diện cho Nhóm 7 gồm em và anh Trần Ái Quốc. Hôm nay nhóm em xin trình bày Đề tài 2 thuộc Chương 2: Thiết bị lưu trữ cho hệ thu hoạch năng lượng.

Ở Chương 1, cô đã nhấn mạnh một ý rất thực tế: bộ thu hoạch năng lượng thay thế được nguồn năng lượng, nhưng không thay thế được nguồn công suất. Khi làm đề tài này, nhóm em tập trung giải quyết một câu hỏi kỹ thuật cụ thể: giữa bốn công nghệ là pin màng mỏng, Li-ion, siêu tụ và pin nhiên liệu, nếu đặt vào một nút cảm biến IoT chạy thực tế trong tòa nhà ở Việt Nam với yêu cầu 10 năm không thay pin, phương án nào sống sót được và phương án nào sẽ hỏng giữa chừng?

### Slide 2 (Nội dung 1/15) — Vai trò của thiết bị lưu trữ (00:40 – 01:30)
*[Chỉ vào sơ đồ khối phía trên]*

Nhìn vào chuỗi khối của một hệ tự chủ năng lượng, bộ phận lưu trữ nằm kẹp giữa mạch quản lý nguồn PMIC và tải IoT. Nó gánh đồng thời ba nhiệm vụ.

Thứ nhất là đệm công suất đỉnh. Các bộ thu môi trường như quang điện trong nhà hay nhiệt điện chỉ thu được vài chục đến vài trăm microwatt, trong khi lúc nút cảm biến bật bộ phát RF thì cần từ 10 đến 100 miliwatt. Chênh lệch tới 5 bậc độ lớn khiến bộ thu không thể kéo trực tiếp tải được.

Thứ hai là bắc cầu qua giai đoạn nguồn mất hẳn, ví dụ ban đêm hoặc hai ngày cuối tuần văn phòng tắt đèn.

Thứ ba, điều kiện trung hòa năng lượng ENO trên thực tế phải cộng thêm hai khoản tổn hao hay bị bỏ sót khi tính nhẩm: năng lượng tự xả của chính thiết bị lưu trữ và dòng tĩnh của PMIC. Nếu dòng rò lớn hơn dòng thu trung bình, hệ thống sẽ không bao giờ nạp đầy nổi.

### Slide 3 (Nội dung 2/15) — Biểu đồ Ragone định lượng (01:30 – 02:25)
*[Chỉ vào biểu đồ Ragone bên trái, theo đường chéo từ trên trái xuống dưới phải]*

Trên slide 20 Chương 1, cô đã giới thiệu biểu đồ Ragone định tính theo sách của Priya và Inman. Ở đây nhóm em dựng lại dạng định lượng theo thang log, kèm các đường hằng số thời gian xả từ 1 giây đến 100 giờ.

Góc trên bên trái là siêu tụ EDLC, công suất riêng đạt hàng nghìn đến hơn mười nghìn watt trên kilôgam, xả xung vài giây rất khỏe, nhưng năng lượng riêng chỉ 1 đến 10 Wh/kg. Đi xuống giữa là vùng cân bằng của pin Li-ion, biến thể LTO nằm cao hơn về công suất, còn pin màng mỏng LiPON nằm gọn ở vùng công suất và năng lượng trung bình. Dưới cùng bên phải là pin nhiên liệu vi mô và dải bộ thu hoạch năng lượng có năng lượng tiến ra vô cùng nhưng công suất riêng thấp.

Nhìn vào khoảng trống góc trên bên phải sẽ thấy ngay: không có linh kiện đơn lẻ nào vừa chứa nhiều năng lượng như pin vừa xả dòng khỏe như siêu tụ. Đó là lý do các thiết kế IoT hiện nay đi mạnh theo hướng ghép lai HESS hoặc dùng pin LTO vi mô.

### Slide 4 (Nội dung 3/15) — Nhóm pin Lithium: Pin màng mỏng LiPON & Li-ion (NMC/LFP/LTO) (02:25 – 03:55)
*[Chỉ cột trái trước, sau đó chuyển sang bảng và nhận xét cột phải]*

Bốn công nghệ lưu trữ được nhóm em gom thành hai cặp để dễ đối chiếu. Cặp đầu tiên thuộc nhóm pin Lithium.

Bên trái là pin màng mỏng thể rắn LiPON, trình bày kỹ trong Chương 13 và 14 của Nancy Dudney. Toàn bộ các lớp cathode LiCoO2, điện phân rắn LiPON và anode Lithium kim loại được chế tạo bằng phún xạ RF, tổng chiều dày dưới 15 micromet. Điểm mạnh nhất của lớp LiPON là gần như cách điện hoàn toàn với electron, nên dòng tự xả chỉ rơi vào cỡ vài nanoampe, tương đương 1 đến 3 phần trăm mỗi năm. Không có chất điện phân lỏng nên an toàn tuyệt đối cho cấy ghép y sinh và thẻ dán mỏng. Tuy nhiên, khi tra datasheet mẫu ST EFL700A39 hay Cymbet CBC050, điểm yếu chí mạng lộ ra ngay: dung lượng nhỏ (50 đến 700 microampe-giờ) và nội trở rất cao, khoảng 100 ohm, khiến dòng xả xung cực đại của EFL700A39 bị giới hạn ở 10 miliampe.

Bên phải là pin Li-ion vi mô. Với pin cúc áo LIR2032 hóa học NMC truyền thống, điểm yếu cố hữu nằm ở anode than chì hoạt động ở khoảng 0,1 V, làm phân hủy điện phân và tạo lớp màng SEI dày dần theo thời gian, kéo tuổi thọ thực tế ở môi trường nóng xuống còn 3 đến 5 năm, đồng thời cấm sạc dưới 0 độ C. Ngược lại, biến thể LTO (như Nichicon SLB08115L140) dùng anode Lithium Titanate làm việc ở 1,55 V nên hầu như không tạo lớp SEI, biến dạng cấu trúc dưới 0,2%. Nhờ đó pin LTO chịu dòng xả tới 20C (280 miliampe), chạy từ âm 30 đến dương 60 độ C và đạt trên 15.000 chu kỳ.

### Slide 5 (Nội dung 4/15) — Siêu tụ (EDLC/LIC) & Pin nhiên liệu vi mô (03:55 – 05:10)
*[Chỉ cột trái rồi cột phải]*

Cặp thứ hai nằm ở hai thái cực đối lập trên biểu đồ Ragone: cực công suất và cực năng lượng.

Bên trái là siêu tụ điện lớp kép EDLC. Do tích điện thuần túy tĩnh điện trên bề mặt carbon xốp với khoảng cách lớp Helmholtz chưa đầy 1 nanomet, siêu tụ đạt trên 500.000 chu kỳ, ESR rất thấp từ 36 đến 200 miliohm và chịu lạnh âm 40 độ C. Tuy nhiên khi đưa vào hệ thu hoạch công suất microwatt, siêu tụ gặp ba rào cản: dòng rò cao (1 đến 15 microampe), điện áp tụt tuyến tính khi xả (lấy 75% năng lượng thì áp tụt còn một nửa, bắt buộc có mạch buck-boost), và khởi động lạnh chậm từ 0 V. Dòng tụ lai LIC ghép một cực xen kẽ Lithium đang khắc phục phần nào khi nâng áp lên 3,8 V và tăng năng lượng gấp 3 đến 4 lần.

Bên phải là pin nhiên liệu vi mô. Nhóm em muốn nhấn mạnh một điểm bản chất: khác với ba công nghệ trước, pin nhiên liệu là bộ biến đổi hóa điện hệ mở, không thuận nghịch, tức là không thể nạp ngược từ tấm quang điện hay bộ thu rung được. Năng lượng riêng của mẫu dùng methanol lỏng đạt 300 đến 1.500 Wh/kg, còn dạng phù hợp nhất với hướng thu hoạch năng lượng lại là pin nhiên liệu sinh học và vi sinh dùng glucose máu hoặc hữu cơ đất. Ở kích thước vi mô, điện áp đơn cell chỉ 0,3 đến 0,8 V, methanol thấm xuyên màng gây thất thoát tương tự tự xả, và khi phát RF vẫn phải ghép thêm siêu tụ đệm.

### Slide 6 (Nội dung 5/15) — Bảng tổng hợp 4 công nghệ (05:10 – 05:35)
*[Dừng ngắn 25 giây để người nghe quét bảng]*

Slide 6 tóm gọn thông số định lượng của bốn công nghệ kèm linh kiện thương mại thực tế. Những ô tô đỏ là điểm nghẽn quyết định của từng loại: pin màng mỏng nghẽn ở nội trở 80 đến 150 ohm, siêu tụ nghẽn ở tự xả 10 đến 30% mỗi ngày, Li-ion NMC nghẽn ở chu kỳ và lão hóa lịch, còn pin nhiên liệu không nạp lại được từ bộ thu.

### Slide 7 (Nội dung 6/15) — Mô hình tự xả & phân bố lại điện tích (05:35 – 06:35)
*[Chỉ sơ đồ mạch TikZ 3 nhánh bên trái]*

Nếu mô hình hóa siêu tụ chỉ bằng một tụ lý tưởng song song điện trở rò, kết quả tính toán sẽ sai lệch rất lớn. Ở đây nhóm em dùng mạch tương đương 3 nhánh của Zubieta và Bonert công bố năm 2000 trên IEEE Transactions on Industry Applications: nhánh tức thời tính bằng mili-giây đến giây có điện dung phụ thuộc điện áp, nhánh trễ tính bằng phút, nhánh dài hạn tính bằng giờ mô tả lỗ xốp sâu trong carbon, và nhánh rò song song Rp.

Mạch này tách rõ hai hiện tượng hay bị nhầm lẫn. Ngay sau khi sạc nhanh rồi để hở mạch, áp tụt rất gắt trong vài giờ đầu không phải do mất năng lượng, mà do ion khuếch tán từ lỗ nông sang nạp cho nhánh sâu C2 và C3, gọi là tái phân bố điện tích. Sau đó mới là rò thực qua Rp tiêu tán thành nhiệt. Về mặt động học điện hóa, Ricketts và Ton-That chỉ ra ba quy luật riêng: khuếch tán giảm theo căn bậc hai thời gian, phản ứng Faradaic giảm theo logarit, còn rò ohmic giảm theo hàm mũ.

### Slide 8 (Nội dung 7/15) — Mô phỏng tự xả 72 giờ & Tác động tới ENO (06:35 – 07:30)
*[Chỉ hình (a) bên trái rồi hình (b) bên phải]*

Nhóm em đã giải số mạch Zubieta–Bonert trong 72 giờ cho siêu tụ 1 F ở 2,7 V sau khi sạc nhanh 10 phút.

Ở hình (a), đường xanh đậm tụt mạnh trong 6 giờ đầu do tái phân bố điện tích; đến mốc 72 giờ điện áp chỉ còn 69,3%, nghĩa là năng lượng chỉ còn khoảng 48%. Trong khi đường màu tím của pin màng mỏng LiPON gần như đi ngang tuyệt đối ở 100%.

Ở hình (b), dòng rò vẽ trên thang log được đặt chung với đường đỏ nằm ngang là dòng tải trung bình 8,8 microampe của nút cảm biến ở phần sau. Dòng rò theo giới hạn datasheet của siêu tụ Eaton HV 1 F khởi đầu gần 30 microampe rồi ổn định quanh 10 microampe, nằm hẳn trên mức tải và trực tiếp phá vỡ ENO. Ngược lại, dòng rò của pin màng mỏng EFL700A39 chỉ khoảng 2,4 nanoampe, thấp hơn siêu tụ 3 đến 4 bậc độ lớn.

Sau đây em xin chuyển lời sang anh Trần Ái Quốc trình bày tiếp phần mô hình tuổi thọ và bài toán thiết kế mô phỏng cho tải cụ thể.

---

## Phần của Thành viên 2: Trần Ái Quốc (Slide 9 – Slide 17 | 07:30 – 15:00)

### Slide 9 (Nội dung 8/15) — Mô hình tuổi thọ chu kỳ & lão hóa lịch (07:30 – 08:25)
Cảm ơn anh Đức. Em là Trần Ái Quốc, xin tiếp tục Phần 4 về mô hình tuổi thọ và Phần 5 là bài toán thiết kế cụ thể.

Với yêu cầu 10 năm không bảo trì, tính đủ năng lượng mới là điều kiện cần; điều kiện đủ là phần tử lưu trữ không bị hỏng sớm do lão hóa.

Ở cột trái là mô hình cho pin điện hóa gồm hai thành phần cộng dồn: lão hóa chu kỳ theo luật lũy thừa Wöhler của độ sâu xả DoD (xả càng nông số chu kỳ tăng càng nhanh) và lão hóa lịch do lớp SEI tăng trưởng theo căn bậc hai của thời gian và hàm mũ Arrhenius của nhiệt độ.

Ở cột phải là mô hình Arrhenius–Eyring chuẩn của Maxwell và Eaton cho siêu tụ, lấy mốc hết vòng đời khi điện dung giảm 20% hoặc ESR tăng gấp đôi. Trong thiết kế mạch, mô hình này quy về quy tắc rất gọn: tăng thêm 10 độ C hoặc tăng thêm 0,1 V điện áp giữ sẽ giảm một nửa tuổi thọ. Ngược lại, chỉ cần hạ áp vận hành siêu tụ từ 2,7 V xuống 2,3 V, tuổi thọ tăng lên tới 16 lần.

### Slide 10 (Nội dung 9/15) — Mô phỏng tuổi thọ trong điều kiện Việt Nam (08:25 – 09:20)
*[Chỉ vào vùng tô vàng 25–35°C ở hình (b)]*

Khi mô phỏng hai mô hình này trong dải nhiệt độ tòa nhà tại Việt Nam từ 25 đến 35 độ C, có ba kết quả đáng lưu ý.

Thứ nhất, ở hình (a), mốc 10 năm với chu kỳ ngày đêm cần ít nhất 3.650 chu kỳ. Pin Li-ion NMC nếu giữ DoD dưới 25% thì vượt được số chu kỳ đó. Nhưng nhìn sang hình (b), ở 30 độ C và trạng thái sạc đầy 90%, lão hóa lịch SEI kéo tuổi thọ NMC xuống chỉ còn khoảng 4,4 năm. Pin NMC trong hệ thu hoạch năng lượng thường chết vì "già theo lịch" trước khi kịp hết chu kỳ xả.

Thứ hai, siêu tụ EDLC chạy căng ở định mức 2,7 V tại 30 độ C chỉ đạt 1,9 năm; phải hạ áp xuống 2,5 V mới lên 7,7 năm, và hạ xuống 2,3 V mới vượt mốc 30 năm, đổi lại chấp nhận mất 27% năng lượng tích trữ.

Thứ ba, cả pin LTO và pin màng mỏng LiPON giữ DoD dưới 50% đều vượt xa mốc 10 năm.

### Slide 11 (Nội dung 10/15) — Bài toán tải cụ thể: Nút cảm biến IAQ LoRaWAN (09:20 – 10:25)
Để kiểm chứng toàn bộ lý thuyết trên số liệu thực, nhóm em chọn bài toán thiết kế lưu trữ cho nút cảm biến chất lượng không khí trong văn phòng, đo nhiệt ẩm SHT40 và phát gói LoRaWAN mỗi 5 phút, tương đương 288 gói mỗi ngày.

*[Chỉ bảng hồ sơ tải bên trái]*

Toàn bộ thông số dòng lấy từ datasheet ở mức 3 V: khi ngủ cả vi điều khiển, chip LoRa SX1262, cảm biến và dòng tĩnh 488 nA của PMIC TI BQ25570 chỉ tốn 2,5 microampe. Nhưng khi phát gói ở công suất +14 dBm, dòng vọt lên 28 miliampe trong 60 mili-giây. Tính trên cả chu kỳ 300 giây, mỗi gói tiêu thụ 7,91 mili-jun, tương đương công suất tải trung bình 26,4 microwatt; chia cho hiệu suất buck 88% thì phần lưu trữ phải cấp trung bình 30 microwatt.

Về nguồn thu, nhóm em dùng tấm quang điện a-Si 4 nhân 5 centimet ở độ rọi 500 lux. Theo Bảng 2.9 sách Matiko và Beeby, công suất thu sau MPPT 80% đạt 272 microwatt trong 10 giờ bật đèn mỗi ngày từ Thứ 2 đến Thứ 6. Tính cả tuần ta thu 48,96 Jun trong khi tải chỉ tiêu 18,13 Jun, biên ENO dư tới 2,7 lần.

Thử thách thật sự nằm ở hai ngày cuối tuần: 62 giờ tối liên tục từ 18 giờ Thứ 6 đến 8 giờ Thứ 2. Kèm hệ số dự phòng 30%, lưu trữ phải giữ tối thiểu 8,70 Jun, chịu được xung 28 miliampe với sụt áp không quá 150 milivon, và bền 10 năm.

### Slide 12 (Nội dung 11/15) — Kiến trúc PMIC & Sàng lọc 5 phương án (10:25 – 11:10)
*[Chỉ sơ đồ khối BQ25570 phía trên và bảng sàng lọc phía dưới]*

Nhóm em bố trí mạch dùng PMIC TI BQ25570 có sẵn bảo vệ quá áp, cạn áp và bộ buck 3 V tích hợp, sau đó sàng lọc nhanh 5 ứng viên.

Pin nhiên liệu bị loại ngay vì không nạp ngược được từ PV. Pin coin LIR2032 dư năng lượng nhưng không đạt mốc tuổi thọ lịch 10 năm. Pin màng mỏng EFL700A39 đơn lẻ vướng ngay giới hạn dòng xung 10 miliampe. Siêu tụ đơn 1 F có rủi ro tự xả qua 62 giờ tối. Nhóm em đưa các phương án này cùng Hệ Lai và Pin LTO vào mô phỏng số để thấy rõ diễn biến thực tế.

### Slide 13 (Nội dung 12/15) — Mô phỏng 1: Kiểm chứng ENO 7 ngày (11:10 – 12:00)
*[Chỉ vào vùng tô hồng 62 giờ cuối tuần]*

Đây là kết quả mô phỏng 168 giờ bằng Python từ sáng Thứ 2 đến sáng Thứ 2 tuần sau.

Đường gạch chấm màu đỏ là siêu tụ đơn 1 F có dòng rò 10 microampe. Từ Thứ 2 đến Thứ 6 tụ nạp đầy lại rất dễ, nhưng sang cuối tuần, dòng rò cộng tải kéo điện áp tụt dưới ngưỡng 2 V vào lúc 153,4 giờ, tức chiều Chủ nhật, sớm hơn sáng Thứ 2 tới 14,6 tiếng. Dù biên ENO trung bình tuần dư 2,7 lần, chỉ cần bỏ quên dòng rò siêu tụ là hệ thống vẫn sập nguồn.

Nếu tăng lên siêu tụ 1,8 F loại rò thấp 3 microampe thì trụ được ở mức 46,5% nhưng kích thước cồng kềnh. Ngược lại, Hệ Lai gồm 2 pin màng mỏng EFL700A39 song song tụ CAP-XX 100 milifara giữ được 61,2% năng lượng, độ sâu xả cuối tuần là 38,8%, nằm an toàn dưới ngưỡng 50% để đạt tuổi thọ trên 10 năm. Còn pin LTO Nichicon SLB08115L140 chỉ xả sâu có 5,8% qua cả cuối tuần.

### Slide 14 (Nội dung 13/15) — Mô phỏng 2: Quá độ xung LoRa 28 mA & Hiệu ứng ESR (12:00 – 12:50)
*[Chỉ hình (a) rồi hình (b)]*

Bài kiểm tra thứ hai mô phỏng quá độ trong 60 mili-giây khi chip SX1262 bật xung phát 28 miliampe.

Ở hình (a), đường đỏ là pin màng mỏng EFL700A39 chạy đơn lẻ. Nội trở 100 ohm gây sụt áp tức thời 2,8 V, kéo điện áp từ 3,9 V rơi thẳng xuống 1,1 V, thấp hơn nhiều ngưỡng cắt 2 V khiến nút reset ngay ở gói tin đầu tiên. Siêu tụ coin Eaton KR nội trở 30 ohm cũng sụt 842 milivon, rất rủi ro vào cuối tuần.

Nhưng khi ghép song song tụ đệm siêu mỏng CAP-XX 100 milifara ESR 0,1 ohm để tạo thành Hệ Lai, nhìn sang hình (b): tụ đệm gánh trọn 99,9% dòng đỉnh (27,97 miliampe), nén dòng rút từ pin màng mỏng xuống dưới 0,20 miliampe (giảm hơn 140 lần), sụt áp toàn mạch chỉ còn 19,5 milivon. Sau xung phát, pin mới nạp bù êm cho tụ ở mức 0,18 miliampe. Bên cạnh đó, pin LTO SLB08115 nhờ ESR chỉ 0,5 ohm nên chịu trực tiếp xung 28 miliampe với sụt áp 14 milivon mà không cần tụ đệm lớn.

### Slide 15 (Nội dung 14/15) — Ma trận quyết định & Khuyến nghị thiết kế (12:50 – 13:45)
Chấm điểm tổng hợp theo 6 tiêu chí có trọng số, trong đó ENO 62 giờ và tuổi thọ 10 năm chiếm 25% mỗi mục, nhóm em chốt hai phương án tối ưu theo ngữ cảnh sản phẩm.

Với nút cảm biến gắn trần hoặc gắn tường thông thường trong tòa nhà, **pin LTO vi mô Nichicon SLB08115L140** đạt điểm cao nhất 4,70/5,0: chỉ dùng một phần tử nối thẳng vào BQ25570, độ sâu xả cuối tuần 5,8%, sụt áp xung 14 milivon, tuổi thọ trên 15 năm và giá thành hợp lý. Còn nếu sản phẩm bắt buộc siêu mỏng dưới 1 milimet như cảm biến dán kính hoặc thiết bị đeo, **Hệ Lai 2 pin màng mỏng EFL700A39 ghép tụ CAP-XX 100 milifara** đạt 4,25/5,0 là giải pháp tối ưu.

### Slide 16 (Nội dung 15/15) & Slide 17 — Khung tổng quát, Kết luận & Tài liệu tham khảo (13:45 – 15:00)
Mở rộng ra các lớp ứng dụng khác của học phần, Slide 16 tóm tắt bảng tra cứu nhanh: giám sát cầu nhiệt độ khắc nghiệt chọn siêu tụ hạ áp hoặc LIC; y sinh siêu mỏng chọn pin màng mỏng LiPON; tòa nhà và nông nghiệp LoRaWAN dùng pin LTO hoặc Hệ Lai; còn môi trường kín không có ánh sáng hay rung mới dùng pin nhiên liệu kèm tụ đệm.

Tóm lại, trong thiết kế lưu trữ cho hệ thu hoạch năng lượng: tự xả quyết định nút có sống qua những ngày không có nguồn hay không, ESR quyết định nút có phát được gói RF hay không, còn lão hóa lịch quyết định hệ thống có đạt nổi 10 năm không bảo trì hay không. Toàn bộ mã nguồn mô phỏng Python và file số liệu nhóm em đã đóng gói nộp kèm báo cáo.

Nhóm 7 xin cảm ơn cô và các anh chị đã lắng nghe, rất mong nhận được góp ý và câu hỏi từ cô và lớp ạ.

---

## Bộ câu hỏi phản biện & Trả lời nhanh (Chuẩn bị cho phần Q&A)

### Câu 1: Tại sao không dùng luôn pin cúc áo không sạc CR2032 cho nút 26 µW này? Có cần thu hoạch năng lượng không?
**Trả lời gọn:** Đây chính là bài kiểm tra ở Slide 12 Chương 1 (theo Steingart, [A] Ch. 9.2). Nút tiêu thụ trung bình 26,4 µW trong 10 năm cần tổng năng lượng khoảng $26{,}4\,\mu\text{W} \times 87.600\,\text{h} \approx 2{,}31\,\text{Wh}$ ($\approx 770\,\text{mAh}$ ở 3 V). Pin CR2032 chỉ có dung lượng 220–240 mAh ($\approx 0{,}66\,\text{Wh}$) và dòng xung khuyến nghị thấp, nên chỉ chạy được 2–2,5 năm và dễ sập áp khi phát LoRa 28 mA. Với tòa nhà có hàng nghìn nút, chi phí nhân công thay pin định kỳ vượt xa chi phí thêm tấm PV $20\,\text{cm}^2$ và pin LTO.

### Câu 2: Tại sao pin màng mỏng EFL700A39 có năng lượng 9,83 J (lớn hơn 6,69 J cần cho cuối tuần) mà vẫn lỗi ngay khi phát LoRa?
**Trả lời gọn:** Vì pin bị giới hạn bởi **công suất tức thời (ESR)** chứ không phải năng lượng. Nội trở EFL700A39 là $100\,\Omega$ (điện phân rắn LiPON dẫn ion kém hơn điện phân lỏng ~3 bậc độ lớn). Khi chip SX1262 rút 28 mA, sụt áp nội bộ $\Delta V = 28\,\text{mA} \times 100\,\Omega = 2{,}8\,\text{V}$ kéo áp đầu cực xuống 1,1 V (< ngưỡng cắt 2,0 V) và vượt xa $I_{\max} = 10\,\text{mA}$. Bắt buộc ghép song song tụ đệm ESR thấp (CAP-XX $100\,\text{mF}$, $0{,}1\,\Omega$) để gánh dòng đỉnh.

### Câu 3: Vì sao dòng rò siêu tụ lại cao ở giờ đầu (~30 µA) rồi giảm dần xuống 10 µA sau 72 giờ?
**Trả lời gọn:** Khi giữ điện áp cố định ở $V_0$, dòng đo được trong những giờ đầu là tổng của dòng rò thực qua $R_p$ và dòng tiếp tục nạp chậm vào các lỗ xốp sâu ($R_2C_2, R_3C_3$ trong mô hình Zubieta–Bonert). Sau vài chục giờ, các lỗ sâu cân bằng điện thế với $V_0$, dòng nạp sâu tắt dần về 0, nên dòng đo được tiệm cận dòng rò Faradaic/ohmic thực tế.

### Câu 4: Pin nhiên liệu không nạp lại được từ bộ thu, sao vẫn nằm trong đề tài lưu trữ?
**Trả lời gọn:** Trong [A] (Ch. 9 Steingart và Ragone Ch. 10), pin nhiên liệu được đặt chung trục so sánh với pin và siêu tụ cho bài toán nguồn tự chủ mật độ năng lượng cao ở WSN. Nó không làm lưu trữ đệm hai chiều cho PV/rung mà làm nguồn chính mật độ cao (hoặc dạng Biofuel/MFC khai thác glucose/hữu cơ môi trường) và vẫn cần ghép siêu tụ đệm cho xung RF.

### Câu 5: Siêu tụ rỗng về 0 V thì mạch PMIC xử lý khởi động lạnh (cold-start) thế nào?
**Trả lời gọn:** Với TI BQ25570, khi áp tụ dưới $V_{\text{BAT\_UV}} \approx 1{,}8\,\text{V}$, IC chạy cold-start hiệu suất chỉ 5–10%. Với siêu tụ 1,8 F, năng lượng vượt vùng chết $0 \to 1{,}8\,\text{V}$ là $2{,}9\,\text{J}$ — ở $340\,\mu\text{W}$ và hiệu suất 10% sẽ mất gần **24 giờ sáng** mới khởi động xong. Giải pháp thực tế là dùng lưu trữ 2 tầng (tụ gốm nhỏ $100\,\mu\text{F}$ khởi động PMIC trong vài giây trước rồi mới đóng khóa sạc siêu tụ chính) hoặc dùng pin LTO đã nạp sẵn ở nền $2{,}2\,\text{V}$.

### Câu 6: Trong mạch Hệ Lai, khi tụ rỗng nối song song pin màng mỏng đầy có gây dòng xung làm hỏng pin không?
**Trả lời gọn:** Nội trở $100\,\Omega$ của EFL700A39 tự hạn dòng nhưng lúc tụ ở 0 V vẫn có đỉnh $3{,}9/100 = 39\,\text{mA} > 10\,\text{mA}$. Thiết kế thực tế sẽ đặt tụ đệm ở phía đầu ra sau bộ buck có giới hạn dòng của BQ25570, hoặc nối thêm điện trở hạn dòng/khóa sạc mềm khi lắp ráp ban đầu; còn trong vận hành bình thường tụ chỉ sụt $\sim 20\,\text{mV}$ nên dòng nạp bù từ pin chỉ $0{,}18\,\text{mA}$.

### Câu 7: Nếu đổi sang nút giám sát kết cấu cầu (SHM) ngoài trời (5–60°C, nguồn rung) thì chọn gì?
**Trả lời gọn:** Ngoài trời vỏ hộp gắn dầm cầu mùa hè có thể lên 55–60°C, pin Li-ion NMC sẽ hỏng lịch trong 1–2 năm. Nguồn rung xe cộ tạo hàng chục nghìn chu kỳ ngắn mỗi ngày, nên tối ưu là **siêu tụ EDLC hạ áp (de-rating)**, **tụ lai LIC**, hoặc **pin LTO dải nhiệt mở rộng** ($-30\text{ đến }+80^\circ$C dòng Nichicon SLB-H).

### Câu 8: Mô phỏng Python có những giả thiết và giới hạn gì?
**Trả lời gọn:** Script giải số rời rạc cho mạch 3 nhánh Zubieta–Bonert ($\Delta t = 2\,\text{s}$, 72 h), cân bằng năng lượng tuần ($\Delta t = 6\,\text{phút}$, 168 h, MPPT 80%, buck 88%, rò phụ thuộc áp), và quá độ xung 28 mA / 60 ms ($\Delta t = 0{,}1\,\text{ms}$). Giới hạn hiện tại là giữ nhiệt độ cố định $30^\circ$C và chưa mô phỏng phi tuyến $C(V) = C_0 + k_v V$ trong vòng lặp tuần; hướng mở rộng là dựng mạch tương đương trong LTspice kèm model IC BQ25570 để kiểm chứng thêm cold-start và gợn đóng cắt.
