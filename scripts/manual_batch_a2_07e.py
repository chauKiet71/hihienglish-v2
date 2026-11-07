import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-07-12": '''
Hà cần mua vé tàu cho mình và mẹ.|Ha needs to buy train tickets for herself and her mother.|“Needs to buy” là cần mua; “for” chỉ người dùng vé.
Hai mẹ con đến quầy vé ở nhà ga.|They go to the ticket counter at the station.|“Ticket counter” là quầy vé; “at” chỉ nơi.
Hà hỏi giá vé đến thị trấn bên cạnh.|Ha asks the fare to the next town.|“Fare” là giá vé đi lại; “to” chỉ điểm đến.
Nhân viên nói vé người lớn là ba mươi nghìn đồng.|The clerk says an adult ticket is thirty thousand dong.|“Adult ticket” là vé người lớn; “is” nêu giá.
Hà hỏi liệu học sinh có được giảm giá không.|Ha asks if there is a student discount.|“Asks if” dẫn câu hỏi có hoặc không.
Nhân viên bảo vé học sinh là hai mươi nghìn đồng.|The clerk says a student ticket is twenty thousand dong.|“Student ticket” là vé học sinh; giá thấp hơn vé người lớn.
Hà đưa thẻ học sinh cho nhân viên.|Ha shows the clerk her student card.|“Shows someone something” là đưa cho xem.
Mẹ Hà cần vé người lớn.|Ha's mother needs an adult ticket.|“Ha's” chỉ sở hữu; “needs” đi với chủ ngữ số ít.
Hai vé tổng cộng là năm mươi nghìn đồng.|The two tickets cost fifty thousand dong in total.|“In total” là tổng cộng; 30 nghìn cộng 20 nghìn.
Hà hỏi có thể trả bằng thẻ không.|Ha asks if she can pay by card.|“Pay by card” là thanh toán bằng thẻ.
Nhân viên chỉ chiếc máy bên cạnh quầy.|The clerk points to the machine beside the counter.|“Points to” là chỉ về phía; “beside” là cạnh.
Hà chạm thẻ lên máy để thanh toán.|Ha taps her card on the machine to pay.|“To pay” nêu mục đích; “taps” là chạm thẻ.
Máy in ra một tờ biên lai.|The machine prints a receipt.|“Receipt” là biên lai; “prints” là in ra.
Nhân viên đưa cho Hà hai tấm vé.|The clerk gives Ha two tickets.|“Gives someone something” là đưa vật cho ai.
Hà kiểm tra ngày và giờ trên vé.|Ha checks the date and time on the tickets.|“Checks” là kiểm tra; “on” chỉ nơi in thông tin.
Một vé ghi tên mẹ, vé kia ghi tên Hà.|One ticket has her mother's name, and the other has Ha's.|“The other” thay cho tấm vé còn lại.
Hà hỏi tàu rời từ sân ga nào.|Ha asks which platform the train leaves from.|Câu hỏi gián tiếp dùng trật tự “the train leaves”.
Nhân viên nói tàu ở sân ga số ba.|The clerk says the train leaves from platform three.|“Leaves from” chỉ sân ga khởi hành.
Hà cảm ơn và cất vé vào túi.|Ha thanks the clerk and puts the tickets in her bag.|“Puts ... in” là cất vào; “thanks” là cảm ơn.
Hai mẹ con đi đến sân ga trước giờ khởi hành.|They go to the platform before departure.|“Before departure” nghĩa là trước khi tàu đi.
''',
    "a2-07-13": '''
Chuyến xe đến bến cảng khởi hành lúc mấy giờ?|What time does the bus to the harbor leave?|“What time” hỏi giờ; “to the harbor” chỉ hướng tuyến.
Chuyến sớm nhất đi lúc tám giờ bốn mươi lăm.|The earliest bus leaves at eight forty-five.|“Earliest” là sớm nhất; “leaves” là khởi hành.
Tôi không kịp chuyến đó.|I can't catch that one.|“Catch” nghĩa là kịp lên chuyến xe; “that one” thay cho chuyến đó.
Chuyến tiếp theo đi lúc chín giờ mười lăm.|The next one leaves at nine fifteen.|“The next one” là chuyến kế; “at” chỉ giờ.
Chuyến đó phù hợp với tôi.|That bus works for me.|“Works for me” là phù hợp với lịch của tôi.
Chúng ta cần xuống trạm nào?|Which stop do we need to get off at?|“Get off at” là xuống ở trạm nào.
Hãy xuống ở trạm Bến cảng phía Đông.|Get off at East Harbor stop.|“Get off at” là xuống tại; tên trạm làm điểm đích.
Trạm đó là trạm cuối à?|Is that the last stop?|“Last stop” nghĩa là trạm cuối của tuyến.
Không, còn hai trạm sau đó.|No, there are two more stops after it.|“Two more stops” là thêm hai trạm; “after it” là sau đó.
Xe mất bao lâu để đến bến cảng?|How long does the bus take to reach the harbor?|“How long” hỏi thời lượng; “reach” là đến.
Khoảng ba mươi lăm phút nếu đường không đông.|About thirty-five minutes if traffic is light.|“If” nêu điều kiện; “traffic is light” là đường ít xe.
Vậy chúng ta sẽ đến khoảng chín giờ năm mươi.|Then we'll arrive at about nine fifty.|“At about” nghĩa là khoảng giờ đó; 9:15 cộng 35 phút.
Tôi sẽ mở bản đồ để theo dõi trạm.|I'll open the map to follow the stops.|“To follow” nêu mục đích mở bản đồ.
Trạm trước bến cảng tên là gì?|What is the stop before the harbor called?|“What ... called” hỏi tên; “before” chỉ trạm trước.
Nó tên là Chợ Cá.|It's called Fish Market.|“Is called” nghĩa là được gọi là.
Khi thấy Chợ Cá, tôi sẽ chuẩn bị xuống.|When I see Fish Market, I'll get ready to get off.|“When” chỉ mốc; “get ready to” là chuẩn bị.
Tôi có cần báo tài xế dừng không?|Do I need to tell the driver to stop?|“Tell ... to stop” là báo ai dừng; “need to” hỏi sự cần thiết.
Có, hãy bấm nút báo dừng trên xe.|Yes, press the stop button on the bus.|“Press” là bấm; “stop button” là nút báo dừng.
Từ trạm đi bộ đến bến tàu gần không?|Is the ferry terminal close to the stop?|“Close to” nghĩa là gần; “ferry terminal” là bến tàu.
Có, lối vào ở ngay bên kia đường.|Yes, the entrance is just across the street.|“Just across the street” là ngay bên kia đường.
''',
    "a2-07-14": '''
Sáng nay tôi đến bến xe lúc tám giờ năm phút.|I got to the bus station at five past eight this morning.|“Five past eight” là tám giờ năm; “got to” là đã đến.
Chuyến xe tôi định đi rời bến lúc tám giờ.|The bus I planned to take left at eight.|“Left” là đã rời bến; “planned to take” là định đi.
Vì thế tôi đã lỡ chuyến đó.|So I missed that bus.|“So” nêu kết quả; “missed” là đã lỡ.
Tôi hỏi nhân viên chuyến tiếp theo chạy lúc nào.|I asked the staff when the next bus left.|“Asked ... when” thuật lại câu hỏi về giờ.
Nhân viên nói lịch chạy là tám giờ ba mươi.|The staff said it was scheduled for eight thirty.|“Scheduled for” nghĩa là được xếp lịch lúc.
Tôi nhìn bảng điện tử để tìm số chuyến.|I checked the display for the service number.|“Checked ... for” là xem để tìm; “service number” là số chuyến.
Tên chuyến của tôi hiện cùng dòng chữ “Chậm mười lăm phút”.|My service appeared with the words “Delayed by fifteen minutes.”|“Delayed by” cho biết mức trễ; “appeared” là hiện lên.
Tôi hỏi liệu đó có phải chuyến tám giờ ba mươi không.|I asked if it was the eight thirty bus.|“Asked if” dẫn câu hỏi có hoặc không.
Nhân viên xác nhận đúng là chuyến đó.|The staff confirmed that it was.|“Confirmed” là xác nhận; “that it was” thay cho chuyến đã hỏi.
Giờ khởi hành mới là tám giờ bốn mươi lăm.|The new departure time was eight forty-five.|“Departure time” là giờ khởi hành; cộng thêm mười lăm phút.
Tôi còn đủ thời gian mua một chai nước.|I had enough time to buy a bottle of water.|“Enough time to” nghĩa là đủ thời gian để làm gì.
Tôi nhắn cho bạn rằng mình sẽ đến muộn.|I texted my friend that I would arrive late.|“Would arrive” thuật lại việc sắp xảy ra nhìn từ lúc nhắn.
Bạn bảo sẽ chờ tôi ở quán gần trạm.|My friend said she'd wait at the café near the stop.|“She'd wait” là sẽ đợi trong lời thuật lại.
Sau đó bảng điện tử đổi từ “Chậm” sang “Đang lên xe”.|Then the display changed from “Delayed” to “Boarding.”|“Changed from ... to” diễn tả trạng thái đổi trên bảng.
Tôi hiểu rằng đã đến lúc ra cửa lên xe.|I knew it was time to go to the boarding gate.|“It was time to” nghĩa là đã đến lúc làm gì.
Tôi kiểm tra lại số tuyến trước khi xếp hàng.|I checked the route number again before joining the queue.|“Before joining” chỉ thứ tự; “queue” là hàng chờ.
Xe đến bến muộn nhưng tài xế vẫn thông báo rõ số tuyến.|The bus arrived late, but the driver clearly announced the route number.|“But” nối hai ý; “announced the route number” là đọc số tuyến.
Tôi lên xe và ngồi cạnh cửa sổ.|I got on and sat by the window.|“Got on” là lên xe; “sat” là đã ngồi.
Tôi thấy yên tâm vì đã hiểu thông báo.|I felt relieved because I understood the notice.|“Because” nêu lý do; “relieved” là yên tâm.
Lần sau tôi sẽ đến bến sớm hơn.|Next time, I'll get to the station earlier.|“Earlier” là sớm hơn; “next time” là lần sau.
''',
}

lessons = {lesson["id"]: lesson for lesson in load_catalog()}
for lesson_id, raw in RAW.items():
    rows = []
    for line in raw.strip().splitlines():
        fields = line.split("|")
        if len(fields) != 3:
            raise ValueError(f"Wrong field count in {lesson_id}: {line}")
        rows.append(dict(zip(("vi", "en", "explanation"), fields)))
    data = validate({"sentences": rows}, lessons[lesson_id])
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / lessons[lesson_id]["level"].lower() / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
