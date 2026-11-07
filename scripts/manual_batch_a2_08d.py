import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-08-09": '''
Xin chào, tôi muốn báo một vấn đề trong phòng.|Hello, I'd like to report a problem with my room.|“I'd like to report” là muốn thông báo lịch sự; “with my room” chỉ phòng có vấn đề.
Phòng của bạn số mấy?|What is your room number?|“Room number” là số phòng; “what” hỏi thông tin.
Tôi ở phòng ba trăm linh hai.|I'm in room three oh two.|Số phòng 302 thường được đọc “three oh two”.
Máy điều hòa không làm mát.|The air conditioner isn't cooling the room.|“Isn't cooling” diễn tả thiết bị không làm mát.
Tôi đã thử giảm nhiệt độ rồi.|I tried lowering the temperature.|Sau “tried” dùng “lowering” khi nói đã thử một cách xử lý.
Nhưng phòng vẫn rất nóng.|But the room is still very warm.|“Still” nghĩa là vẫn; “but” nêu kết quả trái mong đợi.
Tôi xin lỗi vì sự bất tiện này.|I'm sorry for the inconvenience.|“Inconvenience” nghĩa là sự bất tiện.
Chúng tôi sẽ nhờ nhân viên lên kiểm tra.|We'll send someone up to check it.|“Send someone up” là cử người lên; “to check” nêu mục đích.
Họ có thể lên trong khoảng mười phút không?|Can they come up in about ten minutes?|“In about ten minutes” là khoảng mười phút nữa.
Có, tôi sẽ báo cho nhân viên ngay.|Yes, I'll let the staff know right away.|“Right away” nghĩa là ngay; “let ... know” là báo.
Tôi cũng muốn xin thêm một chiếc khăn tắm.|I'd also like an extra bath towel.|“Also” là cũng; “extra” là thêm.
Tôi sẽ nhờ nhân viên mang khăn lên cùng lúc.|I'll ask them to bring a towel at the same time.|“At the same time” là cùng lúc; “ask ... to” là nhờ.
Đèn cạnh giường cũng không sáng.|The lamp beside the bed doesn't work either.|“Either” dùng trong câu phủ định để nói thêm vấn đề.
Bạn có thể kiểm tra đèn giúp tôi không?|Could you check the lamp too?|“Could you” nhờ lịch sự; “too” là thêm nữa.
Tất nhiên, chúng tôi sẽ kiểm tra cả hai thiết bị.|Of course. We'll check both items.|“Both” chỉ hai thứ: điều hòa và đèn.
Nếu không sửa được, tôi có thể đổi phòng không?|If they can't be fixed, could I change rooms?|“If” nêu điều kiện; “could I” hỏi lịch sự.
Chúng tôi sẽ tìm phòng khác nếu cần.|We'll find another room if necessary.|“If necessary” nghĩa là nếu cần.
Cảm ơn bạn đã xử lý nhanh.|Thank you for dealing with this quickly.|Sau “thank you for” dùng động từ thêm “-ing”.
Tôi sẽ chờ nhân viên trong phòng.|I'll wait for the staff in my room.|“Wait for” là chờ; “in my room” chỉ nơi chờ.
Xin gọi cho tôi nếu có thông tin mới.|Please call me if there is an update.|“If” nêu điều kiện; “update” là thông tin mới.
''',
    "a2-08-10": '''
Xin chào, tôi muốn làm thủ tục trả phòng.|Hello, I'd like to check out.|“Check out” nghĩa là làm thủ tục trả phòng.
Bạn ở phòng số mấy?|What room were you in?|“Were” hỏi phòng đã ở trong kỳ lưu trú.
Tôi ở phòng hai trăm mười bốn.|I was in room two fourteen.|Số phòng 214 có thể đọc “two fourteen”.
Tôi có thể đưa thẻ phòng cho bạn.|I can give you my room key card.|“Room key card” là thẻ khóa phòng; “give you” là đưa cho bạn.
Cảm ơn, tôi sẽ kiểm tra hóa đơn.|Thank you. I'll check your bill.|“Bill” là hóa đơn; “I'll check” là sẽ kiểm tra.
Bạn đã ở hai đêm, đúng không?|You stayed for two nights, right?|“Right?” xin xác nhận; “for two nights” chỉ thời gian.
Đúng, tôi nhận phòng vào thứ Hai.|Yes, I checked in on Monday.|“Checked in” là đã nhận phòng; “on” đi với ngày.
Tổng tiền phòng là một triệu đồng.|The total room charge is one million dong.|“Total room charge” là tổng tiền phòng.
Bữa sáng đã nằm trong giá này.|Breakfast is included in this price.|“Is included” nghĩa là đã bao gồm.
Tôi đã uống một chai nước trong minibar.|I had a bottle of water from the minibar.|“Had” ở đây nghĩa là đã uống; “from the minibar” chỉ nơi lấy.
Chai nước đó giá hai mươi nghìn đồng.|That bottle costs twenty thousand dong.|“Costs” là giá của một món; “that bottle” chỉ chai nước.
Vậy tổng cộng là một triệu hai mươi nghìn đồng.|So the total is one million and twenty thousand dong.|“So” nêu phép cộng; tiền phòng cộng tiền nước.
Tôi có thể xem hóa đơn chi tiết không?|Could I see an itemized bill?|“Itemized bill” là hóa đơn ghi từng khoản.
Đây là hóa đơn với hai khoản phí.|Here is the bill with both charges.|“Both charges” là hai khoản tiền vừa nêu.
Tôi muốn thanh toán bằng thẻ.|I'd like to pay by card.|“I'd like to” là yêu cầu lịch sự; “pay by card” là trả bằng thẻ.
Xin chạm thẻ vào máy ở quầy.|Please tap your card on the machine at the desk.|“Tap your card” là chạm thẻ; “at the desk” chỉ nơi.
Giao dịch đã hoàn tất.|The payment went through.|“Went through” nghĩa là thanh toán đã thành công.
Bạn có muốn nhận biên lai qua email không?|Would you like the receipt by email?|“Would you like” hỏi ý muốn lịch sự; “receipt” là biên lai.
Có, xin gửi đến địa chỉ email của tôi.|Yes, please send it to my email address.|“Send it to” là gửi đến; “it” thay cho biên lai.
Cảm ơn, tôi đã trả phòng xong.|Thank you, I've checked out now.|“Checked out” là đã trả phòng; “now” là lúc này.
''',
    "a2-08-11": '''
Xin chào, tôi đang tìm phòng cho cuối tuần này.|Hello, I'm looking for a room this weekend.|“Looking for” là đang tìm; “this weekend” là cuối tuần này.
Bạn đi cùng bao nhiêu người?|How many people are traveling with you?|“How many” hỏi số lượng; “traveling with you” là đi cùng.
Tôi đi cùng một người bạn.|I'm traveling with one friend.|“With one friend” nêu người đi cùng.
Hai bạn muốn chung một giường hay mỗi người một giường?|Would you like one bed or two separate beds?|“Would you like” hỏi lựa chọn lịch sự; “separate” là riêng.
Chúng tôi muốn hai giường đơn.|We'd like two single beds.|“We'd like” là chúng tôi muốn; “single beds” là giường đơn.
Vậy tôi sẽ tìm phòng hai giường đơn.|Then I'll look for a twin room.|“Twin room” là phòng hai giường đơn; “then” nối kết luận.
Phòng đó còn trống vào tối thứ Bảy không?|Is a twin room available on Saturday night?|“Available” nghĩa là còn phòng; “on” đi với tối thứ Bảy.
Có, chúng tôi còn một phòng ở tầng bốn.|Yes, we have one left on the fourth floor.|“One left” là còn một phòng; “on” đi với tầng.
Phòng đó có giá bao nhiêu một đêm?|How much is it per night?|“Per night” là mỗi đêm; “how much” hỏi giá.
Giá là năm trăm nghìn đồng một đêm.|It's five hundred thousand dong per night.|“Per night” xác định đơn vị giá.
Giá đó bao gồm bữa sáng không?|Does that include breakfast?|“Does ... include” hỏi giá có gồm bữa sáng.
Không, bữa sáng tính riêng.|No, breakfast costs extra.|“Costs extra” nghĩa là tính thêm tiền.
Vậy bữa sáng giá bao nhiêu mỗi người?|How much is breakfast per person, then?|“Per person” là mỗi người; “then” hỏi tiếp.
Bữa sáng giá năm mươi nghìn đồng một người.|Breakfast is fifty thousand dong per person.|“Per person” xác định mức giá cho từng khách.
Hai người ăn sáng sẽ tốn thêm một trăm nghìn đồng.|Breakfast for two will cost an extra hundred thousand dong.|“An extra” là thêm; hai suất nhân giá mỗi suất.
Tôi có thể chọn không ăn sáng ở khách sạn chứ?|Can I choose not to have breakfast at the hotel?|“Choose not to” là chọn không làm; “at the hotel” chỉ nơi.
Tất nhiên, bữa sáng là tùy chọn.|Of course. Breakfast is optional.|“Optional” nghĩa là không bắt buộc.
Phòng có phòng tắm riêng không?|Does the room have a private bathroom?|“Private bathroom” là phòng tắm riêng.
Có, phòng tắm nằm ngay trong phòng.|Yes, the bathroom is inside the room.|“Inside” nghĩa là bên trong; xác nhận phòng tắm riêng.
Tôi sẽ chọn phòng hai giường đơn đó.|I'll take that twin room.|“I'll take” dùng để chốt lựa chọn; “that” chỉ phòng vừa nói.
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
