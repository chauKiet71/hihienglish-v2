import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-09-09": '''
Xin lỗi, chúng tôi có thể xin hóa đơn không?|Excuse me, could we have the bill, please?|“Could we have” là cách xin lịch sự; “bill” là hóa đơn.
Tất nhiên, tôi sẽ mang ra ngay.|Of course. I'll bring it right away.|“Right away” nghĩa là ngay; “it” thay cho hóa đơn.
Chúng tôi gọi hai phần mì và hai ly nước cam.|We ordered two noodle dishes and two orange juices.|“Ordered” là đã gọi; số lượng được nêu rõ.
Mỗi phần mì là sáu mươi nghìn đồng.|Each noodle dish costs sixty thousand dong.|“Each” dùng với động từ số ít “costs”.
Mỗi ly nước cam là hai mươi lăm nghìn đồng.|Each orange juice is twenty-five thousand dong.|“Each” là mỗi ly; “is” nêu giá.
Chúng tôi cũng gọi một món tráng miệng.|We also ordered one dessert.|“Also” nghĩa là cũng; “dessert” là món tráng miệng.
Món tráng miệng giá ba mươi nghìn đồng.|The dessert costs thirty thousand dong.|“Costs” nêu giá của món tráng miệng.
Tổng cộng là hai trăm nghìn đồng.|The total is two hundred thousand dong.|“Total” là tổng; 120 nghìn cộng 50 nghìn cộng 30 nghìn.
Bạn có thể cho tôi xem hóa đơn chi tiết không?|Could you show me an itemized bill?|“Itemized bill” ghi rõ từng món và giá.
Đây là hóa đơn với từng món.|Here is the bill with each item listed.|“Each item listed” nghĩa là liệt kê từng món.
Tôi thấy có ba ly nước cam trên hóa đơn.|I see three orange juices on the bill.|“On the bill” là được ghi trên hóa đơn.
Nhưng chúng tôi chỉ gọi hai ly.|But we only ordered two.|“Only” nhấn mạnh số đúng; “but” nêu sai khác.
Tôi xin lỗi, tôi sẽ sửa lại hóa đơn.|I'm sorry. I'll correct the bill.|“Correct the bill” là sửa hóa đơn cho đúng.
Hóa đơn mới ghi hai ly nước cam.|The new bill lists two orange juices.|“Lists” nghĩa là ghi trong danh sách món.
Bây giờ tổng tiền đã đúng.|Now the total is correct.|“Now” chỉ sau khi sửa; “correct” là đúng.
Chúng tôi muốn chia đều hóa đơn.|We'd like to split the bill equally.|“Split the bill equally” là chia tiền đều.
Mỗi người sẽ trả một trăm nghìn đồng.|Each of us will pay one hundred thousand dong.|“Each of us” là mỗi người; tổng hai người nhân 100 nghìn.
Chúng tôi có thể trả bằng thẻ không?|Can we pay by card?|“Pay by card” là thanh toán bằng thẻ.
Được, tôi sẽ mang máy thanh toán đến.|Yes, I'll bring the card machine over.|“Card machine” là máy thanh toán thẻ; “over” là đến bàn.
Cảm ơn bạn đã sửa hóa đơn giúp.|Thank you for fixing the bill.|Sau “thank you for” dùng động từ thêm “-ing”.
''',
    "a2-09-10": '''
Bữa ăn tối qua ở nhà hàng rất dễ chịu.|Last night's meal at the restaurant was enjoyable.|“Last night's” chỉ tối qua; “enjoyable” là dễ chịu, thú vị.
Nhân viên chào chúng tôi khi vào cửa.|The staff greeted us when we came in.|“Greeted” là đã chào; “when” chỉ lúc vào.
Chúng tôi được ngồi gần cửa sổ.|We sat near the window.|“Near the window” chỉ vị trí chỗ ngồi.
Thực đơn dễ hiểu và có nhiều lựa chọn.|The menu was easy to understand and had many choices.|“Easy to understand” là dễ hiểu; “many choices” là nhiều lựa chọn.
Tôi gọi súp rau trước món chính.|I ordered vegetable soup before the main course.|“Before” chỉ thứ tự món; “main course” là món chính.
Súp nóng và có vị nhẹ.|The soup was hot and mild.|“Mild” nói vị nhẹ, không quá đậm hoặc cay.
Tôi thích rau còn giòn trong súp.|I liked that the vegetables were still crisp.|“Still crisp” là vẫn còn giòn.
Bạn tôi chọn cơm cá nướng.|My friend chose grilled fish with rice.|“Chose” là quá khứ của “choose”; “with rice” là kèm cơm.
Cá được nướng vừa chín.|The fish was cooked just right.|“Just right” là vừa đúng mức.
Phần ăn hơi lớn đối với bạn ấy.|The portion was a little too large for her.|“Portion” là phần ăn; “too large” là hơi quá nhiều.
Tôi giúp bạn ăn một ít rau.|I helped her finish some of the vegetables.|“Helped her finish” là giúp ăn hết; “some of” là một phần.
Nước chanh của tôi không quá ngọt.|My lemonade wasn't too sweet.|“Wasn't too sweet” là không quá ngọt.
Chúng tôi đợi món khoảng mười lăm phút.|We waited about fifteen minutes for the food.|“Waited ... for” là chờ; “about” là khoảng.
Khoảng chờ đó hợp lý với chúng tôi.|That wait was fine for us.|“Fine for us” là chấp nhận được với chúng tôi.
Nhân viên hỏi liệu chúng tôi có cần gì thêm không.|The server asked if we needed anything else.|“Asked if” dẫn câu hỏi có hoặc không; “anything else” là gì thêm.
Chúng tôi xin thêm một bình nước.|We asked for another jug of water.|“Asked for” là xin; “another” là thêm một bình.
Giá bữa ăn phù hợp với chất lượng.|The price was fair for the quality of the meal.|“Fair for” là tương xứng với; “quality” là chất lượng.
Tôi sẽ quay lại để thử món mì.|I'll come back to try the noodles.|“To try” nêu mục đích quay lại; “I'll” nói dự định.
Bạn tôi sẽ chọn phần ăn nhỏ hơn lần tới.|My friend will choose a smaller portion next time.|“Smaller” so sánh kích cỡ phần ăn; “next time” là lần tới.
Tôi sẽ giới thiệu nhà hàng này cho gia đình.|I'll recommend this restaurant to my family.|“Recommend ... to” là giới thiệu, đề xuất cho ai.
''',
    "a2-09-11": '''
Bạn có thể cho chúng tôi xem thực đơn không?|Could we see the menu, please?|“Could we” là lời nhờ lịch sự; “menu” là thực đơn.
Đây là thực đơn món ăn và đồ uống.|Here are the food and drinks menus.|“Here are” dùng với hai thực đơn; “drinks” là đồ uống.
Món chính nằm ở trang nào?|Which page has the main courses?|“Which page” hỏi trang; “main courses” là món chính.
Các món chính ở trang hai.|The main courses are on page two.|“On page two” chỉ vị trí trong thực đơn.
Tôi thấy món cơm gà và mì rau.|I can see chicken rice and vegetable noodles.|“Can see” là nhìn thấy; liệt kê hai món.
Món nào nhẹ hơn?|Which dish is lighter?|“Which dish” hỏi chọn món; “lighter” là nhẹ bụng hơn.
Mì rau thường nhẹ hơn cơm gà.|The vegetable noodles are usually lighter than the chicken rice.|“Lighter than” so sánh cảm giác ăn.
Hôm nay có món đặc biệt nào?|Do you have a special today?|“Special” là món đặc biệt trong ngày.
Có, hôm nay chúng tôi có súp nấm.|Yes, today's special is mushroom soup.|“Today's special” là món đặc biệt hôm nay.
Món súp có ghi trong thực đơn không?|Is the soup on the menu?|“On the menu” nghĩa là được ghi trong thực đơn.
Không, đó là món chỉ làm hôm nay.|No, we're only making it today.|“Only” nhấn mạnh chỉ hôm nay.
Súp nấm có ăn kèm bánh mì không?|Does the mushroom soup come with bread?|“Come with” hỏi món có đi kèm gì.
Có, mỗi bát có hai lát bánh mì.|Yes, each bowl comes with two slices of bread.|“Two slices of” là hai lát; “comes with” là kèm.
Món đó giá bao nhiêu?|How much is it?|“How much” hỏi giá; “it” thay cho súp.
Một bát giá bốn mươi lăm nghìn đồng.|A bowl is forty-five thousand dong.|“A bowl” là một bát; “is” nối với giá.
Tôi có thể xin súp không cho hành không?|Could I have the soup without onions?|“Without” nghĩa là không có; “could I” hỏi lịch sự.
Được, đầu bếp có thể bỏ hành ra.|Yes, the chef can leave out the onions.|“Leave out” là bỏ nguyên liệu khỏi món.
Vậy tôi sẽ gọi một bát súp nấm.|Then I'll have a bowl of mushroom soup.|“I'll have” là cách gọi món tự nhiên.
Bạn tôi muốn gọi món mì rau trong thực đơn.|My friend would like the vegetable noodles from the menu.|“Would like” là muốn gọi; “from the menu” chỉ món có sẵn.
Tôi sẽ nhắc lại cả hai món trước khi gửi bếp.|I'll repeat both orders before sending them to the kitchen.|“Both orders” là hai món vừa gọi; “before” chỉ thứ tự.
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
