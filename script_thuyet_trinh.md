# Kịch bản thuyết trình (15 phút) — Nhóm 7 · Đề tài 2: Thiết bị lưu trữ cho hệ thu hoạch năng lượng

**Học phần:** EE6448 — Thu hoạch năng lượng và biến đổi (SEEE, ĐHBK Hà Nội)  
**Nhóm thực hiện:** Nhóm 7 — Nguyễn Anh Đức (`20252375M`) & Trần Ái Quốc (`20261008M`)  
**Thời lượng mục tiêu:** 14–15 phút trình bày (~7,5 phút/người) + 5 phút hỏi đáp  
**Gợi ý phân công trình bày (đáp ứng CĐR M3.1):**
- **Thành viên 1 (Nguyễn Anh Đức — Slide 1 đến Slide 11, ~00:00–08:30):** Mở đầu, Vai trò lưu trữ & Ragone, 4 công nghệ lưu trữ cốt lõi, Mô hình tự xả 3 nhánh Zubieta–Bonert & mô phỏng 72 giờ.
- **Thành viên 2 (Trần Ái Quốc — Slide 12 đến Slide 21, ~08:30–15:00):** Mô hình tuổi thọ chu kỳ & lão hóa lịch, Bài toán tải cụ thể IAQ LoRaWAN, Mô phỏng ENO 7 ngày & quá độ ESR, Ma trận quyết định & Kết luận.
*(Hai thành viên có thể đổi vai tùy thế mạnh phần lý thuyết điện hóa vs phần mô phỏng mạch.)*

**Nguyên tắc nói:** Không đọc nguyên văn chữ trên slide. Mỗi slide chỉ giải thích bản chất vật lý, kể lý do vì sao số liệu lại ra như vậy, và chỉ tay trực tiếp vào đường cong hoặc con số mấu chốt.

---

## Phần mở đầu (00:00 – 01:15)

### Slide 1 — Trang bìa (00:00 – 00:35)
Em chào cô Thùy và các anh chị trong lớp. Em là Nguyễn Anh Đức, đại diện cho Nhóm 7 gồm em và anh Trần Ái Quốc. Hôm nay nhóm em xin trình bày Đề tài 2 thuộc Chương 2: Thiết bị lưu trữ cho hệ thu hoạch năng lượng.

Ở Chương 1, cô đã nhấn mạnh một ý rất thực tế: bộ thu hoạch năng lượng thay thế được nguồn năng lượng, nhưng không thay thế được nguồn công suất. Khi làm đề tài này, nhóm em tập trung trả lời một câu hỏi kỹ thuật cụ thể: giữa bốn công nghệ là pin màng mỏng, Li-ion, siêu tụ và pin nhiên liệu, nếu đặt vào một nút cảm biến IoT chạy thực tế trong tòa nhà ở Việt Nam, cần hoạt động 10 năm không thay pin, thì phương án nào sống sót được và phương án nào sẽ chết giữa chừng?

### Slide 2 — Nội dung trình bày (00:35 – 01:15)
Bài báo cáo gồm 5 phần ngắn gọn. Em sẽ đi từ vai trò đệm và biểu đồ Ragone, sang cấu tạo và điểm yếu của từng công nghệ. Sau đó là hai phần mô hình định lượng quan trọng nhất: mô hình tự xả và mô hình tuổi thọ chu kỳ kết hợp lão hóa lịch. Cuối cùng em đưa toàn bộ các mô hình đó vào một bài toán tải LoRaWAN cụ thể, chạy mô phỏng 7 ngày liên tiếp và mô phỏng quá độ xung phát để chốt phương án lưu trữ tối ưu.

---

## Phần 1: Vai trò lưu trữ & Định vị Ragone (01:15 – 02:45)

### Slide 3 — Vai trò của thiết bị lưu trữ (01:15 – 02:00)
*[Chỉ vào sơ đồ khối ở nửa trên slide]*

Nhìn vào chuỗi khối quen thuộc của một hệ tự chủ năng lượng, bộ phận lưu trữ nằm kẹp giữa mạch quản lý nguồn PMIC và tải IoT. Nó gánh cùng lúc ba việc.

Thứ nhất là đệm công suất đỉnh. Các bộ thu môi trường như quang điện trong nhà hay nhiệt điện chỉ thu được vài chục đến vài trăm microwatt, trong khi lúc nút cảm biến bật bộ phát RF thì cần từ 10 đến 100 miliwatt. Chênh lệch tới 5 bậc độ lớn như vậy khiến bộ thu không thể kéo trực tiếp tải được.

Thứ hai là bắc cầu qua giai đoạn nguồn mất hẳn, ví dụ ban đêm hoặc hai ngày cuối tuần văn phòng tắt đèn.

Thứ ba, điều kiện trung hòa năng lượng ENO trên thực tế phải cộng thêm hai khoản tổn hao mà lúc tính nhẩm hay bị quên: năng lượng rò của chính thiết bị lưu trữ và dòng tĩnh của PMIC. Nếu dòng rò của tụ hay pin lớn hơn dòng thu trung bình, hệ thống sẽ không bao giờ nạp đầy nổi.

### Slide 4 — Biểu đồ Ragone định lượng (02:00 – 02:45)
*[Chỉ vào biểu đồ Ragone bên trái, theo đường chéo từ trên trái xuống dưới phải]*

Trên slide 20 Chương 1, cô đã giới thiệu biểu đồ Ragone định tính theo sách của Priya và Inman. Ở đây em dựng lại dạng định lượng theo thang log, kèm các đường hằng số thời gian xả từ 1 giây đến 100 giờ để dễ so sánh.

Góc trên bên trái là siêu tụ EDLC, công suất riêng đạt hàng nghìn đến hơn mười nghìn watt trên kilôgam, xả xung trong vài giây rất khỏe, nhưng năng lượng riêng chỉ 1 đến 10 Wh/kg. Đi xuống giữa là vùng cân bằng của pin Li-ion, biến thể LTO nằm cao hơn về công suất, còn pin màng mỏng LiPON nằm gọn ở vùng công suất và năng lượng trung bình. Dưới cùng bên phải là pin nhiên liệu vi mô và dải bộ thu hoạch năng lượng có năng lượng tiến ra vô cùng nhưng công suất riêng thấp.

Nhìn vào khoảng trống phía góc trên bên phải sẽ thấy ngay một thực tế: không có một linh kiện đơn lẻ nào vừa chứa nhiều năng lượng như pin vừa xả dòng khỏe như siêu tụ. Đó là lý do các thiết kế IoT hiện nay đi mạnh theo hướng ghép lai HESS hoặc dùng pin LTO vi mô.

---

## Phần 2: Bốn công nghệ lưu trữ cốt lõi (02:45 – 06:30)

### Slide 5 — Pin màng mỏng thể rắn LiPON (02:45 – 03:45)
*[Chỉ vào mặt cắt ngang bên trái]*

Công nghệ đầu tiên là pin màng mỏng thể rắn, được trình bày rất kỹ trong Chương 13 và 14 của Nancy Dudney thuộc Phòng thí nghiệm Quốc gia Oak Ridge. Toàn bộ các lớp hoạt tính gồm cathode LiCoO2, lớp điện phân rắn LiPON và anode Lithium kim loại được chế tạo bằng phún xạ RF, tổng chiều dày chỉ dưới 15 micromet.

Điểm ăn tiền nhất của công nghệ này nằm ở lớp điện phân rắn LiPON. Nó dẫn ion Lithium đủ tốt nhưng gần như cách điện hoàn toàn với electron, độ dẫn điện tử nhỏ hơn 10 mũ trừ 14 S/cm. Nhờ vậy dòng tự xả của pin màng mỏng rơi xuống mức vài nanoampe, tương đương 1 đến 3 phần trăm mỗi năm. Không có chất điện phân lỏng nên cũng không lo rò rỉ hay cháy nổ, rất hợp cho cảm biến y sinh cấy ghép hoặc thẻ thông minh dán mỏng.

Tuy nhiên, khi tra datasheet các mẫu thương mại như STMicroelectronics EFL700A39 hay Cymbet CBC050, em thấy ngay hai giới hạn rất gắt: dung lượng tuyệt đối khá nhỏ, chỉ từ 50 đến 700 microampe-giờ, và đặc biệt là nội trở rất cao, khoảng 100 ohm. Với EFL700A39, dòng xả xung tối đa nhà sản xuất cho phép chỉ là 10 miliampe. Lát nữa vào phần mô phỏng sẽ thấy chính con số 100 ohm này làm pin bị sập nguồn ngay khi phát LoRa.

### Slide 6 — Pin Li-ion vi mô & Biến thể LTO (03:45 – 04:40)
*[Chỉ vào bảng so sánh NMC, LFP và LTO]*

Sang nhóm thứ hai là pin Li-ion sạc lại. Nếu nhắc tới Li-ion cỡ nhỏ cho cảm biến, nhiều người nghĩ ngay tới pin cúc áo LIR2032 hóa học NMC hoặc LCO vì năng lượng riêng cao và rất rẻ. Nhưng với ứng dụng thu hoạch năng lượng không bảo trì 10 năm, Li-ion truyền thống vướng một điểm yếu cố hữu ở điện cực âm than chì. Do anode than chì làm việc ở điện thế rất thấp, khoảng 0,1 V so với Li/Li+, chất điện phân lỏng bị phân hủy dần và tạo ra lớp màng SEI. Lớp này dày lên theo thời gian, ngốn dần ion Lithium hoạt tính ngay cả khi pin nằm yên. Cộng thêm việc không được sạc dưới 0 độ C vì sợ mọc nhánh kim loại gây chập, tuổi thọ thực tế của LIR2032 ở môi trường nóng thường chỉ được 3 đến 5 năm.

Ngược lại, một biến thể rất đáng chú ý vài năm gần đây cho hệ thu hoạch năng lượng là pin LTO dùng anode Lithium Titanate, tiêu biểu là dòng SLB của Nichicon. Anode LTO hoạt động ở điện thế 1,55 V nên hầu như không hình thành lớp SEI, cấu trúc tinh thể biến dạng dưới 0,2% khi nạp xả. Nhờ đó mẫu SLB08115L140 kích thước chỉ 8 nhân 11,5 milimet cho phép nạp xả dòng tới 20C, chịu nhiệt từ âm 30 đến dương 60 độ C và đạt trên 15.000 chu kỳ. Đánh đổi duy nhất là điện áp danh định thấp hơn, chỉ 2,4 V, và mật độ năng lượng bằng khoảng một nửa NMC.

### Slide 7 — Siêu tụ điện EDLC & Tụ lai LIC (04:40 – 05:30)
Công nghệ thứ ba là siêu tụ điện lớp kép EDLC. Khác với pin, siêu tụ không dựa vào phản ứng hóa học trong lòng vật liệu mà tích điện thuần túy bằng lực tĩnh điện ở lớp kép Helmholtz dày chưa đầy 1 nanomet trên bề mặt carbon hoạt tính siêu xốp. Vì không có biến đổi pha vật lý, siêu tụ đạt trên 500.000 chu kỳ, ESR chỉ vài chục đến vài trăm miliohm và chạy tốt ở âm 40 độ C.

Nhưng khi đưa vào hệ thu hoạch năng lượng công suất microwatt, siêu tụ lộ ra ba rào cản lớn. Thứ nhất là dòng rò khá cao, cỡ vài đến mười mấy microampe và tăng tỷ lệ thuận với điện dung. Thứ hai là điện áp tụt tuyến tính khi xả; theo công thức năng lượng 1/2 C nhân hiệu bình phương điện áp, muốn dùng được 75% năng lượng tích trữ thì điện áp phải chấp nhận tụt xuống một nửa, bắt buộc phải có mạch buck-boost đi kèm. Thứ ba là hiện tượng khởi động lạnh khá chậm khi tụ bị cạn về 0 V. Hiện nay có thêm dòng tụ lai LIC ghép một cực EDLC với một cực xen kẽ Lithium giúp nâng áp lên 3,8 V và tăng mật độ năng lượng gấp 3 đến 4 lần.

### Slide 8 — Pin nhiên liệu vi mô (05:30 – 06:15)
Với công nghệ thứ tư là pin nhiên liệu vi mô, có một điểm bản chất em muốn làm rõ ngay từ đầu. Khác với ba công nghệ trước, pin nhiên liệu là một bộ biến đổi hóa điện hệ mở và không thuận nghịch. Tức là ta không thể lấy điện từ tấm quang điện hay bộ thu rung để nạp ngược vào pin nhiên liệu được. Năng lượng của nó nằm ở bình chứa methanol lỏng hoặc khí hydro, nên mật độ năng lượng riêng có thể lên tới 300 đến 1.500 Wh/kg.

Trong lĩnh vực thu hoạch năng lượng công suất nhỏ, hướng phù hợp nhất lại là pin nhiên liệu sinh học và vi sinh, chẳng hạn dùng glucose trong máu cho thiết bị cấy ghép hoặc chất hữu cơ trong đất cho cảm biến nông nghiệp. Ở quy mô vi mô, pin nhiên liệu gặp ba bài toán khó là điện áp đơn cell thấp chỉ 0,3 đến 0,8 V, hiện tượng methanol thấm xuyên màng Nafion gây thất thoát tương tự tự xả, và giới hạn truyền khối nên khi phát sóng RF vẫn cần ghép thêm siêu tụ đệm.

### Slide 9 — Bảng tổng hợp 4 công nghệ (06:15 – 06:40)
*[Dừng ngắn 20 giây cho người nghe quét bảng]*

Slide 9 gom toàn bộ thông số đối chiếu của bốn công nghệ kèm linh kiện thương mại thực tế. Em tô đỏ các điểm yếu quyết định của từng loại: pin màng mỏng yếu ở nội trở cao 80 đến 150 ohm, siêu tụ yếu ở tự xả 10 đến 30% một ngày, Li-ion truyền thống yếu ở số chu kỳ và lão hóa lịch, còn pin nhiên liệu không nạp lại được từ bộ thu môi trường.

---

## Phần 3: Mô hình tự xả & phân bố lại điện tích (06:40 – 08:30)

### Slide 10 — Mạch 3 nhánh Zubieta–Bonert & Quy luật Ricketts–Ton-That (06:40 – 07:40)
*[Chỉ vào sơ đồ mạch TikZ bên trái]*

Nếu mô hình hóa siêu tụ chỉ bằng một tụ lý tưởng song song một điện trở rò, kết quả tính toán sẽ sai lệch rất lớn so với đo đạc thực tế. Để mô tả chính xác, em sử dụng mô hình mạch 3 nhánh kinh điển của Zubieta và Bonert công bố năm 2000 trên IEEE Transactions on Industry Applications.

Mạch gồm ba nhánh RC có hằng số thời gian cách xa nhau nhiều bậc: nhánh tức thời tính bằng mili-giây đến giây đáp ứng xung phát nhanh, trong đó điện dung phụ thuộc điện áp; nhánh trễ tính bằng phút; và nhánh dài hạn tính bằng giờ mô tả các lỗ xốp sâu trong carbon. Ngoài cùng bên phải là điện trở rò song song Rp.

Cấu trúc này giúp phân biệt rạch ròi hai hiện tượng hay bị gộp chung là tự xả. Ngay sau khi sạc nhanh rồi để hở mạch, điện áp tụt rất mạnh trong vài giờ đầu không phải vì mất năng lượng, mà do ion khuếch tán từ các lỗ nông sang nạp cho nhánh sâu C2 và C3, gọi là tái phân bố điện tích. Sau đó mới là rò thực qua Rp tiêu tán thành nhiệt. Về mặt động học điện hóa, Ricketts và Ton-That đã chứng minh ba quy luật tách biệt: khuếch tán làm áp giảm theo căn bậc hai của thời gian, phản ứng phụ Faradaic giảm theo hàm logarit, còn rò ohmic giảm theo hàm mũ.

### Slide 11 — Kết quả mô phỏng tự xả 72 giờ (07:40 – 08:30)
*[Chỉ lần lượt hình (a) bên trái và hình (b) bên phải]*

Em đã giải số hệ phương trình vi phân của mạch 3 nhánh Zubieta–Bonert trong 72 giờ cho một siêu tụ 1 F ở 2,7 V sau khi sạc nhanh 10 phút.

Ở đồ thị bên trái, đường màu xanh đậm tụt gắt ngay trong 6 giờ đầu do tái phân bố điện tích, sau đó mới thoải dần; đến mốc 72 giờ điện áp chỉ còn 69,3%, nghĩa là năng lượng lưu trữ chỉ còn khoảng 48% ban đầu. Trong khi đó đường màu tím của pin màng mỏng LiPON gần như đi ngang tuyệt đối ở mức 100%.

Đồ thị bên phải vẽ dòng rò tương đương theo thang log và đặt chung với đường kẻ đỏ nằm ngang là dòng tải trung bình 8,8 microampe của nút cảm biến IAQ ở phần sau. Nhìn rất rõ: siêu tụ 1 F theo giới hạn datasheet của Eaton HV có dòng rò khởi điểm gần 30 microampe rồi ổn định quanh 10 microampe sau 72 giờ, nằm lọt thỏm trong vùng tự xả lớn hơn cả tải. Ngược lại, dòng rò của pin màng mỏng LiPON chỉ khoảng 2,4 nanoampe, thấp hơn siêu tụ tới 3 đến 4 bậc độ lớn.

---

## Phần 4: Mô hình tuổi thọ chu kỳ & lão hóa lịch (08:30 – 10:15)

### Slide 12 — Phương trình tuổi thọ chu kỳ và lão hóa lịch (08:30 – 09:20)
*[Chuyển lời tự nhiên sang Thành viên 2 — Trần Ái Quốc]*

Cảm ơn anh Đức. Em là Trần Ái Quốc, xin tiếp tục trình bày Phần 4 về mô hình tuổi thọ và Phần 5 là bài toán thiết kế mô phỏng cho tải cụ thể.

Với yêu cầu 10 năm không bảo trì, tính đủ dung lượng mới chỉ là điều kiện cần. Điều kiện đủ là thiết bị không được hỏng do lão hóa.

Ở cột trái là mô hình cho pin điện hóa. Suy giảm dung lượng gồm hai thành phần cộng dồn: lão hóa chu kỳ tuân theo luật lũy thừa Wöhler theo độ sâu xả DoD, nghĩa là xả càng nông thì số chu kỳ tăng càng mạnh; và lão hóa lịch do lớp SEI phát triển theo căn bậc hai của thời gian và hàm mũ Arrhenius của nhiệt độ.

Ở cột phải là mô hình Arrhenius–Eyring chuẩn của Maxwell và Eaton cho siêu tụ, với mốc hết vòng đời là điện dung giảm 20% hoặc ESR tăng gấp đôi. Trong thiết kế mạch, mô hình này quy về một quy tắc rất dễ nhớ: cứ tăng thêm 10 độ C hoặc tăng thêm 0,1 V điện áp giữ thì tuổi thọ giảm đi một nửa. Tức là chỉ cần chủ động hạ áp vận hành siêu tụ từ 2,7 V xuống 2,3 V, ta đổi lấy tuổi thọ dài gấp 16 lần.

### Slide 13 — Mô phỏng tuổi thọ trong điều kiện Việt Nam (09:20 – 10:15)
*[Chỉ vào vùng tô vàng 25–35°C ở đồ thị bên phải]*

Khi đưa hai mô hình đó vào mô phỏng cho nhiệt độ tòa nhà tại Việt Nam khoảng 25 đến 35 độ C, em rút ra ba kết quả khá bất ngờ.

Thứ nhất, nhìn hình (a), mốc 10 năm với chu kỳ sạc xả ngày đêm đòi hỏi tối thiểu 3.650 chu kỳ. Pin Li-ion NMC nếu giữ DoD dưới 25% thì về lý thuyết thừa sức vượt 3.650 chu kỳ. Nhưng nhìn sang hình (b), ở 30 độ C và trạng thái sạc đầy 90%, lão hóa lịch do lớp SEI vẫn kéo tuổi thọ của NMC xuống chỉ còn 4,4 năm. Nói cách khác, pin NMC trong hệ thu hoạch năng lượng thường chết vì "già theo lịch" trước khi kịp hết chu kỳ xả.

Thứ hai, siêu tụ EDLC tuy chịu hơn nửa triệu chu kỳ nhưng nếu luôn giữ căng ở 2,7 V tại 30 độ C thì tuổi thọ lịch chỉ khoảng 1,9 năm. Phải hạ áp xuống 2,5 V mới lên được 7,7 năm, và hạ xuống 2,3 V mới vượt mốc 30 năm, đổi lại chấp nhận mất 27% năng lượng tích trữ.

Thứ ba, cả pin LTO và pin màng mỏng LiPON giữ DoD dưới 50% đều vượt xa mục tiêu 10 năm.

---

## Phần 5: Thiết kế chọn lưu trữ cho tải cụ thể & Mô phỏng (10:15 – 14:15)

### Slide 14 — Bài toán cụ thể: Nút cảm biến IAQ LoRaWAN (10:15 – 11:15)
Để kiểm chứng toàn bộ lý thuyết trên một bài toán có số liệu rõ ràng, em chọn thiết kế lưu trữ cho một nút cảm biến chất lượng không khí trong tòa nhà văn phòng, đo nhiệt ẩm SHT40 và phát gói tin LoRaWAN mỗi 5 phút, tương đương 288 gói mỗi ngày.

*[Chỉ vào bảng hồ sơ tải bên trái]*

Toàn bộ dòng tiêu thụ đều lấy từ datasheet thực tế ở mức 3 V: khi ngủ cả vi điều khiển, chip LoRa SX1262, cảm biến và dòng tĩnh 488 nA của PMIC TI BQ25570 chỉ tốn 2,5 microampe. Nhưng khi phát gói tin ở công suất +14 dBm, dòng vọt lên 28 miliampe trong 60 mili-giây. Tính tổng cả chu kỳ 300 giây, mỗi gói tiêu thụ 7,91 mili-jun, tương đương công suất tải trung bình 26,4 microwatt. Chia cho hiệu suất mạch buck 88%, phần lưu trữ phải cấp trung bình 30 microwatt.

Về nguồn thu, em dùng một tấm quang điện a-Si nhỏ kích thước 4 nhân 5 centimet ở độ rọi văn phòng 500 lux. Theo Bảng 2.9 sách Matiko và Beeby, mật độ công suất đạt khoảng 17 microwatt trên centimet vuông, nhân hiệu suất MPPT 80% thu được 272 microwatt hữu ích trong 10 giờ bật đèn mỗi ngày từ Thứ 2 đến Thứ 6. Tính cả tuần ta thu được 48,96 Jun trong khi tải chỉ tiêu thụ 18,13 Jun, biên ENO dư tới 2,7 lần.

Tuy nhiên thử thách thực tế nằm ở hai ngày cuối tuần: từ 18 giờ Thứ 6 đến 8 giờ Thứ 2 là 62 giờ tối liên tục. Nhân thêm hệ số dự phòng 30%, bộ lưu trữ cần giữ tối thiểu 8,70 Jun, đồng thời phải chịu được xung 28 miliampe mà sụt áp không vượt quá 150 milivon, và chạy bền 10 năm.

### Slide 15 — Kiến trúc PMIC & Sàng lọc sơ bộ 5 phương án (11:15 – 12:00)
*[Chỉ vào sơ đồ mạch khối phía trên và bảng sàng lọc phía dưới]*

Trên cơ sở ba ràng buộc đó, em thiết kế kiến trúc dùng PMIC TI BQ25570 có sẵn mạch bảo vệ quá áp, cạn áp và lọc buck tích hợp, sau đó sàng lọc nhanh 5 phương án ứng viên.

Pin nhiên liệu bị loại ngay từ vòng đầu vì không nạp lại được từ tấm quang điện. Pin coin LIR2032 thừa dung lượng 600 Jun nhưng không đạt tuổi thọ lịch 10 năm như vừa chứng minh. Pin màng mỏng EFL700A39 đơn lẻ vướng ngay giới hạn dòng xung 10 miliampe. Còn siêu tụ đơn 1 F thì có rủi ro tự xả qua 62 giờ cuối tuần. Em giữ lại các phương án này cùng với hệ lai và pin LTO để đưa vào chạy mô phỏng số kiểm chứng.

### Slide 16 — Mô phỏng 1: Kiểm chứng ENO 7 ngày (12:00 – 12:45)
*[Chỉ vào vùng tô hồng cuối tuần 62 giờ tối]*

Đây là kết quả mô phỏng 168 giờ liên tục bằng Python, bắt đầu từ 8 giờ sáng Thứ 2 đến 8 giờ sáng Thứ 2 tuần kế tiếp. Đồ thị trên là công suất thu của tấm quang điện 10 giờ mỗi ngày làm việc và tắt hẳn trong 62 giờ cuối tuần. Đồ thị dưới theo dõi phần trăm năng lượng khả dụng SoC.

Kết quả đáng chú ý nhất là đường gạch chấm màu đỏ của siêu tụ đơn 1 F có dòng rò 10 microampe. Trong tuần từ Thứ 2 đến Thứ 6 tụ nạp đầy lại rất dễ, nhưng sang cuối tuần, dòng rò cộng với tải kéo điện áp tụt qua ngưỡng 2 V vào lúc 153,4 giờ, tức chiều Chủ nhật, sớm hơn sáng Thứ 2 tới hơn 14 tiếng. Đây là minh chứng rất rõ: dù biên ENO tính trung bình cả tuần dư 2,7 lần, chỉ cần bỏ quên dòng rò siêu tụ là hệ thống vẫn sập nguồn cuối tuần.

Nếu nâng lên siêu tụ 1,8 F loại rò thấp 3 microampe như đường nét đứt xanh thì trụ được ở mức 46,5%, nhưng kích thước cồng kềnh. Trong khi đó, hệ lai gồm 2 pin màng mỏng EFL700A39 song song tụ đệm CAP-XX 100 milifara giữ được 61,2% năng lượng, độ sâu xả cuối tuần là 38,8%, nằm an toàn dưới ngưỡng 50% để đạt tuổi thọ trên 10 năm. Còn pin LTO Nichicon SLB08115L140 thì gần như đi ngang, độ sâu xả cuối tuần chỉ 5,8%.

### Slide 17 — Mô phỏng 2: Quá độ xung phát LoRa 28 mA & Hiệu ứng ESR (12:45 – 13:30)
*[Chỉ sang hình (a) rồi hình (b)]*

Sang bài kiểm tra thứ hai là đáp ứng quá độ trong 60 mili-giây khi chip SX1262 bật xung phát 28 miliampe.

Ở hình (a), đường màu đỏ là pin màng mỏng EFL700A39 chạy đơn lẻ. Vì nội trở tới 100 ohm, sụt áp tức thời I nhân R nhảy ngay lên 2,8 V, kéo điện áp đầu cực từ 3,9 V rơi thẳng xuống 1,1 V, thấp hơn nhiều so với ngưỡng cắt 2 V. Nút cảm biến sẽ reset ngay ở gói tin đầu tiên dù pin vẫn đầy điện. Siêu tụ dạng cúc áo Eaton KR có ESR 30 ohm cũng sụt tới 842 milivon, rất nguy hiểm vào cuối tuần.

Nhưng khi mắc song song thêm một tụ đệm siêu mỏng CAP-XX 100 milifara có ESR chỉ 0,1 ohm để tạo thành hệ lai, nhìn sang hình (b): gần như toàn bộ xung đỉnh 28 miliampe, cụ thể là 99,9%, được tụ đệm gánh trọn. Dòng rút trực tiếp từ pin màng mỏng bị nén xuống dưới 0,2 miliampe, giảm hơn 140 lần, và sụt áp toàn mạch chỉ còn 19,5 milivon. Sau khi xung phát kết thúc, pin mới từ từ nạp bù lại cho tụ bằng dòng rất êm 0,18 miliampe. Ở bên cạnh, pin LTO SLB08115 nhờ nội trở chỉ 0,5 ohm nên chịu trực tiếp xung 28 miliampe với sụt áp chỉ 14 milivon mà không cần tụ đệm lớn.

### Slide 18 — Ma trận quyết định & Khuyến nghị thiết kế (13:30 – 14:15)
Tổng hợp lại bằng ma trận chấm điểm 6 tiêu chí có trọng số, trong đó đạt ENO 62 giờ và tuổi thọ 10 năm chiếm trọng số cao nhất là 25% mỗi mục.

Em đề xuất hai lựa chọn rõ ràng tùy bài toán sản phẩm. Với nút cảm biến gắn trần hoặc gắn tường thông thường trong tòa nhà thông minh, **pin LTO vi mô Nichicon SLB08115L140** đạt điểm cao nhất 4,70/5,0: chỉ dùng một phần tử duy nhất nối thẳng vào BQ25570, độ sâu xả cuối tuần 5,8%, chịu xung 280 miliampe, tuổi thọ trên 15 năm và giá thành hợp lý. Còn nếu sản phẩm yêu cầu siêu mỏng dưới 1 milimet như cảm biến dán kính hoặc thiết bị đeo, **kiến trúc lai 2 pin màng mỏng EFL700A39 ghép tụ CAP-XX 100 milifara** đạt 4,25/5,0 là lời giải tối ưu nhất.

---

## Phần kết luận (14:15 – 15:00)

### Slide 19 — Khung lựa chọn tổng quát (14:15 – 14:40)
Mở rộng ra ngoài bài toán tòa nhà, slide 19 tóm lược bảng tra cứu nhanh cho bốn lớp ứng dụng của môn học: giám sát cầu nhiệt độ khắc nghiệt chọn siêu tụ hạ áp hoặc LIC; cấy ghép y sinh chọn pin màng mỏng LiPON; nút IoT tòa nhà và nông nghiệp dùng LTO hoặc hệ lai; còn môi trường kín không có ánh sáng hay rung mới cân nhắc pin nhiên liệu vi mô kèm tụ đệm. Quy trình thiết kế luôn bám 4 bước: tính ENO kể cả PMIC, chốt năng lượng tự chủ cho thời gian tối dài nhất, kiểm tra song song dòng rò và sụt áp ESR, rồi kiểm chứng lão hóa theo nhiệt độ thực tế.

### Slide 20 & Slide 21 — Kết luận & Tài liệu tham khảo (14:40 – 15:00)
Tóm lại, trong thiết kế hệ thu hoạch năng lượng, tự xả quyết định nút có sống qua những ngày không có nguồn hay không, ESR quyết định nút có gửi được gói tin hay không, còn lão hóa lịch quyết định hệ thống có thực sự đạt 10 năm không bảo trì hay không. Toàn bộ mã nguồn mô phỏng Python và file số liệu kiểm chứng nhóm em đã đóng gói nộp kèm báo cáo.

Nhóm 7 cảm ơn cô và các anh chị đã lắng nghe, rất mong nhận được góp ý và câu hỏi từ cô và lớp ạ.

---

## Bộ câu hỏi phản biện & Trả lời nhanh (Chuẩn bị cho phần Q&A)

### Câu 1: Tại sao không dùng luôn pin cúc áo không sạc CR2032 cho nút 26 µW này? Có cần thu hoạch năng lượng không?
**Trả lời gọn:** Đây đúng là bài kiểm tra ở Slide 12 Chương 1 của cô (theo Steingart, [A] Ch. 9.2). Một nút tiêu thụ trung bình 26,4 µW trong 10 năm cần tổng năng lượng khoảng $26{,}4\,\mu\text{W} \times 87.600\,\text{h} \approx 2{,}31\,\text{Wh}$ ($\approx 770\,\text{mAh}$ ở 3 V). Trong khi đó pin CR2032 chỉ có dung lượng khoảng 220–240 mAh ($\approx 0{,}66\,\text{Wh}$) và dòng xung tối đa khuyến nghị thấp (vài mA, ESR tăng nhanh tới vài chục ohm khi xả sâu). Như vậy CR2032 chỉ chạy được khoảng 2–2,5 năm là phải thay pin, đồng thời rất dễ sập áp khi phát xung LoRa 28 mA nếu không có tụ đệm. Với tòa nhà có hàng nghìn nút cảm biến, chi phí nhân công thay pin định kỳ sau 2–3 năm sẽ lớn hơn nhiều so với chi phí bổ sung tấm PV $20\,\text{cm}^2$ và pin LTO.

### Câu 2: Tại sao pin màng mỏng EFL700A39 có năng lượng 9,83 J (lớn hơn 6,69 J cần cho cuối tuần) mà vẫn bị lỗi ngay khi phát LoRa?
**Trả lời gọn:** Vì pin bị giới hạn bởi **công suất tức thời (ESR)** chứ không phải năng lượng. Nội trở đặc trưng của EFL700A39 là $100\,\Omega$ (do lớp điện phân rắn LiPON có độ dẫn ion thấp hơn điện phân lỏng khoảng 3 bậc độ lớn). Khi chip SX1262 rút xung 28 mA, chỉ riêng sụt áp nội bộ $\Delta V = I \cdot R_{\text{int}} = 28\,\text{mA} \times 100\,\Omega = 2{,}8\,\text{V}$ đã kéo điện áp đầu cực từ 3,9 V tụt xuống 1,1 V, thấp hơn ngưỡng cắt 2,0 V và vượt xa dòng xả xung cực đại 10 mA trong datasheet. Giải pháp bắt buộc là ghép song song tụ đệm ESR thấp (như CAP-XX $100\,\text{mF}$, $0{,}1\,\Omega$) để gánh dòng đỉnh.

### Câu 3: Vì sao dòng rò của siêu tụ lại cao ở giờ đầu (~30 µA) rồi giảm dần xuống 10 µA sau 72 giờ?
**Trả lời gọn:** Khi đo dòng rò bằng cách giữ điện áp không đổi ở $V_0$, dòng đo được trong những giờ đầu thực chất là tổng của hai thành phần: dòng rò thực qua $R_p$ và dòng tiếp tục nạp chậm vào các lỗ xốp sâu bên trong điện cực carbon (tương ứng nhánh $R_2 C_2$ và $R_3 C_3$ trong mô hình Zubieta–Bonert). Sau vài chục giờ, các lỗ sâu đã đạt cân bằng điện thế với $V_0$, dòng nạp sâu tắt dần về 0, nên dòng đo được giảm xuống và tiệm cận dòng rò Faradaic/ohmic thực tế.

### Câu 4: Pin nhiên liệu không nạp lại được từ bộ thu, vậy tại sao vẫn được xếp vào đề tài "Thiết bị lưu trữ cho hệ thu hoạch năng lượng"?
**Trả lời gọn:** Trong tài liệu gốc [A] (Ch. 9 của Steingart và biểu đồ Ragone Ch. 10), pin nhiên liệu được đặt chung trên cùng trục so sánh với pin sơ cấp, pin thứ cấp và siêu tụ để giải bài toán **nguồn năng lượng tự chủ mật độ cao cho WSN**. Nó không đóng vai trò lưu trữ đệm hai chiều cho PV hay rung, mà đóng vai trò nguồn chính có mật độ năng lượng rất cao (nơi không có ánh sáng/rung nhưng cần chạy lâu), hoặc ở dạng Biofuel Cell / Microbial Fuel Cell thì vừa làm bộ chuyển đổi vừa khai thác nhiên liệu sẵn có trong môi trường (glucose, bùn đất), và vẫn phải ghép với siêu tụ để cấp xung công suất đỉnh.

### Câu 5: Siêu tụ khi mới xuất xưởng hoặc bị cạn về 0 V thì mạch PMIC xử lý khởi động lạnh (cold-start) thế nào?
**Trả lời gọn:** Đây là một điểm yếu lớn của siêu tụ so với pin. Với TI BQ25570, khi tụ storage ở 0 V (dưới mức $V_{\text{BAT\_UV}} \approx 1{,}8\text{--}2{,}0\,\text{V}$), IC phải chạy ở chế độ cold-start kém hiệu suất (chỉ khoảng 5–10% thay vì 80% của MPPT) cho đến khi kéo được áp lên trên $1{,}8\,\text{V}$. Nếu dùng siêu tụ 1,8 F thì năng lượng cần để vượt qua vùng chết $0 \to 1{,}8\,\text{V}$ đã là $\frac{1}{2}\cdot 1{,}8\cdot 1{,}8^2 \approx 2{,}9\,\text{J}$; với hiệu suất cold-start 10% ở $340\,\mu\text{W}$ sẽ mất gần **24 giờ chiếu sáng** mới khởi động xong! Cách khắc phục thực tế là dùng cấu trúc 2 tầng lưu trữ (tụ gốm nhỏ $100\,\mu\text{F}$ khởi động PMIC trong vài giây trước, sau đó mới đóng khóa MOSFET nạp cho siêu tụ chính) hoặc dùng pin LTO đã được sạc sẵn ở mức nền $2{,}2\,\text{V}$.

### Câu 6: Trong mạch hệ lai (Pin màng mỏng + Siêu tụ song song), khi tụ rỗng mà nối thẳng vào pin đầy thì có gây dòng xung làm hỏng pin không?
**Trả lời gọn:** Với pin màng mỏng EFL700A39, bản thân nội trở $R_{\text{int}} = 100\,\Omega$ của pin đã tự đóng vai trò điện trở hạn dòng (dòng nạp tối đa khi tụ ở 0 V là $3{,}9 / 100 = 39\,\text{mA}$, vẫn hơi cao hơn mức 10 mA nếu tụ hoàn toàn trống). Do đó khi thiết kế thực tế, ta đặt thêm một điện trở hạn dòng nhỏ (khoảng $300\text{--}470\,\Omega$) hoặc dùng đường cấp nguồn kiểm soát dòng từ PMIC giữa pin và tụ đệm (hoặc chọn tụ đệm đặt ở phía đầu ra sau bộ buck của BQ25570) để đảm bảo dòng khởi tạo không bao giờ vượt 10 mA, trong khi trong vận hành bình thường tụ chỉ sụt $\sim 20\,\text{mV}$ nên dòng nạp bù từ pin chỉ $0{,}18\,\text{mA}$.

### Câu 7: Nếu đổi ứng dụng sang nút giám sát kết cấu cầu (SHM) ngoài trời có nhiệt độ từ 5°C đến 60°C và nguồn thu là rung động, phương án chọn có đổi không?
**Trả lời gọn:** Chắc chắn đổi. Ngoài trời ở Việt Nam mùa hè vỏ hộp gắn dầm cầu có thể lên tới 55–60°C, còn mùa đông vùng núi có thể xuống dưới 10°C. Nếu dùng pin Li-ion NMC thì lão hóa lịch ở 55°C sẽ hỏng trong chưa đầy 1–2 năm. Trong bài toán cầu SHM, rung động từ xe cộ xuất hiện ngắt quãng nhiều lần mỗi ngày tạo ra hàng chục nghìn chu kỳ nạp xả nhỏ. Khi đó lựa chọn tối ưu là **siêu tụ EDLC có hạ áp (de-rating)** (hoặc tụ lai LIC), hoặc **pin LTO chịu nhiệt mở rộng** ($-30\text{ đến }+80^\circ$C của dòng Nichicon SLB-H), tùy vào việc cầu có khoảng thời gian vắng xe kéo dài nhiều ngày hay không.

### Câu 8: Phần mô phỏng Python của em giả thiết những gì và có giới hạn nào cần cải thiện thêm?
**Trả lời gọn:** Mô phỏng Python của em giải rời rạc theo bước thời gian: (1) phương trình nút mạch 3 nhánh Zubieta–Bonert với bước $\Delta t = 2\,\text{s}$ trong 72 giờ; (2) cân bằng năng lượng 168 giờ với bước 6 phút có tính hiệu suất MPPT 80%, hiệu suất buck 88% và dòng rò phụ thuộc điện áp; và (3) mạch quá độ tải xung 28 mA / 60 ms với bước $\Delta t = 0{,}1\,\text{ms}$. Giới hạn hiện tại là chưa đưa mô hình thay đổi nhiệt độ ngày-đêm theo giờ (đang giả thiết nhiệt độ phòng ổn định $30^\circ$C) và chưa mô phỏng phi tuyến điện dung theo điện áp $C(V) = C_0 + k_v V$ trong vòng lặp 7 ngày. Bước phát triển tiếp theo có thể xuất mô hình tương đương sang LTspice kèm mô hình thực tế của IC BQ25570 để kiểm chứng thêm hiệu ứng cold-start và nhiễu đóng cắt.
