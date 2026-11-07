import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-09-03": '''
Món súp này gồm những nguyên liệu gì?|What ingredients are in this soup?|“What ingredients” hỏi các thành phần; “in” là trong món.
Món súp có bí đỏ, hành và sữa.|It contains pumpkin, onion, and milk.|“Contains” nghĩa là có chứa; liệt kê nguyên liệu.
Món này có thịt gà không?|Does it have chicken in it?|“Does ... have” hỏi một thành phần; “in it” là trong món.
Không, súp này không có thịt.|No, this soup doesn't contain meat.|“Doesn't contain” là không chứa; “meat” là thịt.
Nước dùng được nấu từ rau hay thịt?|Is the broth made from vegetables or meat?|“Made from” hỏi nguyên liệu nấu nước dùng.
Nước dùng được nấu từ rau.|The broth is made from vegetables.|“Is made from” nghĩa là được làm từ.
Món mì có trứng không?|Do the noodles contain eggs?|“Contain” là có chứa; “eggs” là trứng.
Có, bột mì dùng để làm món này có trứng.|Yes, the dough used for these noodles has eggs.|“Used for” chỉ bột được dùng cho món mì; “has” là có.
Nước sốt này làm từ gì?|What is this sauce made of?|“Made of” hỏi thành phần của nước sốt.
Nó có cà chua và một ít tỏi.|It has tomatoes and a little garlic.|“A little” dùng với lượng tỏi không đếm được.
Món cá có dùng bơ không?|Is butter used in the fish dish?|“Is ... used” hỏi một nguyên liệu có được dùng không.
Có, đầu bếp dùng bơ để nướng cá.|Yes, the chef uses butter to cook the fish.|“Uses ... to” là dùng nguyên liệu để làm gì.
Món rau này có vị cay từ đâu?|What makes this vegetable dish spicy?|“What makes ... spicy” hỏi thành phần tạo vị cay.
Đầu bếp cho thêm ớt đỏ.|The chef adds red chili.|“Adds” nghĩa là thêm vào; “red chili” là ớt đỏ.
Bạn có thể bỏ ớt ra được không?|Could you leave out the chili?|“Leave out” nghĩa là bỏ một thành phần khỏi món.
Được, chúng tôi có thể làm món không cay.|Yes, we can make it without chili.|“Without” nghĩa là không có; “can” nói khả năng đáp ứng.
Món tráng miệng có những loại trái cây nào?|Which fruits are in the dessert?|“Which fruits” hỏi các loại trái cây cụ thể.
Hôm nay món đó có xoài và chuối.|Today it has mango and banana.|“Has” nêu nguyên liệu; “today” chỉ phiên bản hôm nay.
Tôi sẽ hỏi lại nếu cần biết nguyên liệu khác.|I'll ask again if I need to know about another ingredient.|“If” nêu điều kiện; “ingredient” là nguyên liệu.
Cảm ơn vì đã giải thích rõ thành phần món.|Thanks for explaining the ingredients clearly.|Sau “thanks for” dùng động từ thêm “-ing”.
''',
    "a2-09-04": '''
Chúng tôi có bốn người muốn gọi món.|There are four of us ready to order.|“Four of us” là bốn người trong nhóm; “order” là gọi món.
Bạn có thể cho chúng tôi thêm một phút không?|Could you give us one more minute?|“Could you” nhờ lịch sự; “one more minute” là thêm một phút.
Chúng tôi sẽ chọn món cùng nhau.|We'll choose our dishes together.|“Together” là cùng nhau; “dishes” là các món.
Trước tiên, cả nhóm muốn hai phần súp.|First, we'd like two bowls of soup.|“We'd like” dùng để gọi món; “two bowls” là hai bát.
Một bát súp rau và một bát súp gà.|One bowl of vegetable soup and one of chicken soup.|“One of” ở vế sau thay cho một bát súp.
Cho chúng tôi ba phần cơm gà.|We'll have three chicken rice dishes, please.|“We'll have” là cách gọi món; “please” làm lịch sự.
Người còn lại muốn mì xào nấm.|The other person would like stir-fried noodles with mushrooms.|“The other person” là người còn lại; “would like” là muốn.
Một phần cơm gà không cho hành.|One chicken rice dish without onions, please.|“Without” nghĩa là không có; nêu yêu cầu riêng.
Bạn có thể ghi chú yêu cầu đó không?|Could you note that request, please?|“Could you” nhờ lịch sự; “note” là ghi lại.
Về đồ uống, chúng tôi muốn hai cốc trà.|For drinks, we'd like two cups of tea.|“For drinks” chuyển sang phần đồ uống.
Thêm một ly nước cam và một chai nước lọc.|And one orange juice and one bottle of water.|“And” nối với đơn trước; “bottle of” là một chai.
Trà nóng hay trà đá?|Hot tea or iced tea?|“Or” hỏi lựa chọn giữa hai loại trà.
Xin cho cả hai cốc trà nóng.|Both cups of tea hot, please.|“Both” là cả hai; “hot” mô tả loại trà.
Chúng tôi muốn gọi thêm một đĩa rau chia nhau.|We'd also like a plate of vegetables to share.|“To share” nêu mục đích gọi chung; “also” là thêm.
Món đó có đủ cho bốn người không?|Is that enough for four people?|“Enough for” là đủ cho một số người.
Một đĩa nhỏ có thể không đủ cho bốn người.|A small plate may not be enough for four people.|“May not be enough” nghĩa là có thể không đủ.
Vậy cho chúng tôi đĩa lớn.|Then we'll take the large plate.|“Then” nêu quyết định; “large plate” là đĩa lớn.
Bạn có thể đọc lại đơn gọi món không?|Could you repeat our order?|“Repeat our order” là đọc lại đơn; “could you” nhờ lịch sự.
Đơn gồm bốn món chính, hai bát súp, một đĩa rau và bốn đồ uống.|The order has four main dishes, two soups, one plate of vegetables, and four drinks.|“Has” nêu đầy đủ các phần đã gọi; số món chính khớp bốn người.
Đúng rồi, cảm ơn bạn.|That's right, thank you.|“That's right” xác nhận đơn đã đúng.
''',
    "a2-09-05": '''
Tôi không ăn thịt, bạn có món chay không?|I don't eat meat. Do you have a vegetarian dish?|“Vegetarian dish” là món chay; câu đầu nêu nhu cầu.
Chúng tôi có cơm rau và mì xào nấm.|We have vegetable rice and mushroom noodles.|“Have” nêu hai lựa chọn; “mushroom noodles” là mì nấm.
Món cơm rau có nước mắm không?|Does the vegetable rice contain fish sauce?|“Contain” hỏi có thành phần; “fish sauce” là nước mắm.
Để tôi hỏi bếp trước khi trả lời.|Let me ask the kitchen before I answer.|“Before I answer” chỉ cần xác minh trước khi trả lời.
Tôi cần món hoàn toàn không có cá.|I need a dish with no fish at all.|“No fish at all” nhấn mạnh không có cá.
Bếp có thể làm món đó không dùng nước mắm.|The kitchen can make it without fish sauce.|“Without” nghĩa là không dùng; “can” chỉ khả năng.
Cảm ơn, xin ghi rõ yêu cầu đó.|Thank you. Please note that request clearly.|“Please note” là xin ghi lại; “clearly” là rõ ràng.
Tôi cũng không ăn được đậu phộng.|I also can't eat peanuts.|“Also” thêm một yêu cầu; “peanuts” là đậu phộng.
Món mì có đậu phộng không?|Do the noodles contain peanuts?|“Contain” hỏi thành phần có trong món.
Tôi sẽ kiểm tra nguyên liệu và cách chế biến.|I'll check the ingredients and how it's prepared.|“How it's prepared” là cách chế biến; “check” là kiểm tra.
Xin đừng thêm món đó vào đơn của tôi trước khi kiểm tra.|Please don't add that dish to my order until you've checked.|“Until” nêu mốc cần đợi; “add ... to my order” là thêm vào đơn.
Tôi muốn chọn món khác nếu không chắc chắn.|I'd like to choose another dish if you're not sure.|“If” nêu điều kiện; “another dish” là món khác.
Tôi cần ăn ít muối hôm nay.|I need a low-salt meal today.|“Low-salt” nghĩa là ít muối; “meal” là bữa ăn.
Bạn có thể nấu rau mà không thêm muối không?|Could you cook the vegetables without added salt?|“Without added salt” nghĩa là không thêm muối.
Tôi sẽ hỏi đầu bếp xem có làm được không.|I'll ask the chef if that's possible.|“If that's possible” là liệu có thể làm không.
Tôi muốn nước sốt để riêng.|I'd like the sauce on the side.|“On the side” trong nhà hàng nghĩa là để riêng.
Như vậy tôi có thể dùng một ít nếu muốn.|That way, I can use a little if I want to.|“That way” là bằng cách đó; “a little” là một ít.
Tôi không uống sữa, xin cho nước lọc.|I don't drink milk, so water, please.|“So” nêu lựa chọn thay thế; “please” làm yêu cầu lịch sự.
Bạn có thể nhắc lại các yêu cầu của tôi không?|Could you repeat my requests?|“Could you” là cách hỏi lịch sự; “requests” là các yêu cầu.
Cảm ơn bạn đã kiểm tra trước khi xác nhận món.|Thanks for checking before confirming the order.|Sau “thanks for” dùng động từ thêm “-ing”.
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
