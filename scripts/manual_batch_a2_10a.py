import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-09-15": '''
Tối qua tôi ăn ở một quán mới cùng chị gái.|Last night, I ate at a new restaurant with my older sister.|“Last night” chỉ tối qua; “with” chỉ người ăn cùng.
Chúng tôi gọi một phần mì và một phần cá nướng ăn với cơm.|We ordered a noodle dish and grilled fish with rice.|“Ordered” là đã gọi; “with rice” nói món cá ăn kèm cơm.
Tôi thích món mì vì rau còn giòn.|I liked the noodles because the vegetables were still crisp.|“Because” nêu lý do; “still crisp” là vẫn giòn.
Chị tôi nói cá được nướng vừa chín.|My sister said the fish was cooked just right.|“Said” dẫn nhận xét; “just right” là vừa đúng mức.
Tuy nhiên, nước uống được mang ra hơi muộn.|However, our drinks arrived a little late.|“However” nêu điểm chưa tốt; “a little late” là hơi muộn.
Nhân viên xin lỗi và mang nước ra ngay.|The server apologized and brought the drinks right away.|“Right away” là ngay; “brought” là đã mang.
Sau bữa ăn, tôi xin hóa đơn.|After the meal, I asked for the bill.|“Asked for” là xin; “after the meal” chỉ thời điểm.
Hóa đơn có thêm một phần súp mà chúng tôi không gọi.|The bill included a soup we didn't order.|“Included” là có ghi; “didn't order” là không gọi món đó.
Tôi hỏi nhân viên về món súp đó.|I asked the server about that soup.|“Asked ... about” là hỏi về một mục trên hóa đơn.
Nhân viên kiểm tra đơn trên máy.|The server checked the order on the computer.|“Checked” là đã kiểm tra; “on the computer” chỉ nguồn.
Bạn ấy thấy món súp thuộc bàn khác.|She saw that the soup belonged to another table.|“Belonged to” nghĩa là thuộc về; “another table” là bàn khác.
Nhân viên xóa món đó khỏi hóa đơn.|The server removed it from our bill.|“Removed ... from” nghĩa là bỏ khỏi; “it” là món súp.
Tổng tiền mới thấp hơn hóa đơn đầu.|The new total was lower than the first bill.|“Lower than” so sánh số tiền sau sửa.
Tôi kiểm tra lại tên món và giá.|I checked the dish names and prices again.|“Again” nghĩa là lại; “prices” là giá từng món.
Sau đó chúng tôi thanh toán bằng tiền mặt.|Then we paid in cash.|“Then” chỉ bước tiếp; “paid in cash” là trả tiền mặt.
Nhân viên hỏi bữa ăn của chúng tôi thế nào.|The server asked how we liked the meal.|“Asked how” hỏi cảm nhận; “meal” là bữa ăn.
Tôi nói thức ăn ngon nhưng nước uống đến chậm.|I said the food was good, but the drinks came late.|“But” nối điểm tốt và điểm chưa tốt.
Chị tôi khen món cá và cách phục vụ thân thiện.|My sister praised the fish and the friendly service.|“Praised” là khen; “friendly service” là phục vụ thân thiện.
Nhân viên cảm ơn vì nhận xét của chúng tôi.|The server thanked us for our feedback.|“Thanked ... for” là cảm ơn vì; “feedback” là nhận xét.
Chúng tôi sẽ quay lại nếu có dịp.|We'll come back if we have the chance.|“If” nêu điều kiện; “come back” là quay lại.
''',
    "a2-10-01": '''
Tôi đang tìm một chiếc áo khoác nhẹ.|I'm looking for a light jacket.|“Looking for” nghĩa là đang tìm; “light jacket” là áo khoác nhẹ.
Khu bán áo khoác ở đâu?|Where is the jacket section?|“Where” hỏi vị trí; “section” là khu bán hàng.
Áo khoác nằm ở cuối cửa hàng.|The jackets are at the back of the shop.|“At the back of” nghĩa là ở cuối, phía sau cửa hàng.
Tôi muốn màu xanh đậm.|I'd like a dark blue one.|“One” thay cho chiếc áo khoác; “dark blue” là xanh đậm.
Chúng tôi có hai mẫu màu xanh đậm.|We have two styles in dark blue.|“Styles” là mẫu; “in dark blue” chỉ màu.
Mẫu này có mũ trùm đầu không?|Does this style have a hood?|“Hood” là mũ liền áo; “does ... have” hỏi đặc điểm.
Có, mũ có thể tháo ra.|Yes, the hood can be removed.|“Can be removed” nghĩa là có thể tháo ra.
Tôi cũng cần một chiếc ô nhỏ.|I also need a small umbrella.|“Also” là cũng; “umbrella” là ô.
Ô được bày ở quầy gần cửa.|Umbrellas are displayed near the entrance.|“Are displayed” là được bày; “near” chỉ vị trí.
Tôi muốn loại gấp được.|I'd like a folding one.|“Folding one” là loại gấp; “one” thay cho ô.
Loại này có nhiều màu.|This one comes in several colors.|“Comes in” dùng để nói sản phẩm có những màu nào.
Bạn có màu vàng không?|Do you have it in yellow?|“In yellow” hỏi phiên bản màu vàng của món đó.
Có, tôi sẽ lấy một chiếc cho bạn xem.|Yes, I'll get one for you to see.|“For you to see” nêu mục đích lấy sản phẩm.
Chiếc ô có vừa trong túi không?|Will the umbrella fit in my bag?|“Fit in” nghĩa là vừa trong; “will” hỏi khả năng.
Khi gấp lại, nó khá nhỏ.|When folded, it's quite small.|“When folded” là khi gấp; “quite” là khá.
Tôi muốn mua thêm một chai nước.|I'd also like to buy a bottle of water.|“I'd like to buy” là muốn mua; “also” thêm món.
Nước uống nằm ở quầy cạnh máy tính tiền.|Drinks are by the checkout counter.|“By” nghĩa là cạnh; “checkout counter” là quầy tính tiền.
Bạn có thể chỉ cho tôi quầy đó không?|Could you show me where it is?|“Could you” nhờ lịch sự; “where it is” là vị trí của quầy.
Đi thẳng rồi rẽ trái ở cuối dãy.|Go straight and turn left at the end of the aisle.|“Aisle” là lối giữa các dãy hàng; “turn left” là rẽ trái.
Cảm ơn, giờ tôi đã tìm được mọi thứ cần mua.|Thanks, I've found everything I need now.|“Everything I need” là mọi thứ cần; “now” là hiện giờ.
''',
    "a2-10-02": '''
Tôi muốn thử đôi giày thể thao này.|I'd like to try on these trainers.|“Try on” nghĩa là thử đồ; “trainers” là giày thể thao.
Bạn đi giày cỡ bao nhiêu?|What shoe size do you wear?|“What shoe size” hỏi cỡ giày; “wear” là mang.
Tôi thường đi cỡ ba mươi tám.|I usually wear size thirty-eight.|“Wear size” dùng để nói cỡ thường mang.
Đôi này có cỡ ba mươi tám không?|Do you have these in size thirty-eight?|“In size” hỏi một sản phẩm ở cỡ cụ thể.
Có, tôi sẽ lấy cho bạn một đôi.|Yes, I'll get you a pair.|“A pair” chỉ một đôi giày.
Đôi giày hơi chật ở mũi chân.|They're a little tight around my toes.|“Tight” là chật; “around my toes” là vùng ngón chân.
Bạn có cỡ lớn hơn một số không?|Do you have the next size up?|“The next size up” là cỡ lớn hơn một số.
Cỡ ba mươi chín còn hàng.|Size thirty-nine is still available.|“Still available” là vẫn còn hàng.
Đôi lớn hơn có vẻ thoải mái hơn.|The larger pair feels more comfortable.|“More comfortable” là thoải mái hơn.
Tôi sẽ đi thử vài bước trong cửa hàng.|I'll walk a few steps in the shop.|“A few steps” là vài bước; “I'll” nói việc sẽ làm.
Tôi cũng đang tìm một chiếc áo sơ mi.|I'm also looking for a shirt.|“Also” là cũng; “looking for” là đang tìm.
Áo sơ mi này có cỡ vừa không?|Do you have this shirt in medium?|“In medium” hỏi cỡ vừa của áo.
Cỡ vừa đã hết, nhưng còn cỡ nhỏ.|Medium is sold out, but small is available.|“Sold out” là hết hàng; “but” nêu lựa chọn khác.
Tôi nghĩ cỡ nhỏ sẽ quá chật.|I think small will be too tight.|“Too tight” nghĩa là quá chật.
Bạn có mẫu tương tự ở cỡ vừa không?|Do you have a similar style in medium?|“Similar style” là mẫu tương tự; “in medium” là cỡ vừa.
Có, chúng tôi có chiếc màu trắng cỡ vừa.|Yes, we have a white one in medium.|“One” thay cho chiếc áo; “in medium” là cỡ vừa.
Phòng thử đồ ở đâu?|Where are the fitting rooms?|“Fitting rooms” là phòng thử đồ; “where” hỏi vị trí.
Phòng thử đồ nằm sau quầy thu ngân.|They're behind the checkout counter.|“Behind” nghĩa là phía sau; “they” thay cho phòng thử.
Chiếc áo cỡ vừa này vừa với tôi.|This medium shirt fits me well.|“Fits me well” nghĩa là mặc vừa.
Tôi sẽ mua đôi giày và chiếc áo này.|I'll take the shoes and this shirt.|“I'll take” là cách chốt mua hàng.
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
