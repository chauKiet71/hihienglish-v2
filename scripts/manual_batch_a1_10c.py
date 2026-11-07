import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-10-06": '''
Tôi ăn trưa lúc mười hai giờ.|I have lunch at twelve.|“Have lunch” là ăn trưa; “at” đứng trước giờ cụ thể.
Hôm nay tôi ăn cơm và thịt gà.|Today I have rice and chicken.|“And” nối hai món ăn; “rice” và “chicken” nói chung không cần mạo từ.
Mẹ tôi nấu rau cho bữa trưa.|My mother cooks vegetables for lunch.|“For lunch” cho biết món rau được nấu cho bữa trưa.
Tôi uống nước sau bữa trưa.|I drink water after lunch.|“After lunch” chỉ thời điểm sau bữa ăn.
Bạn ăn trưa ở đâu?|Where do you have lunch?|“Where” hỏi địa điểm; “do” tạo câu hỏi với “you”.
Tôi ăn trưa ở trường.|I have lunch at school.|“At school” chỉ địa điểm ăn trưa.
Chúng tôi ăn tối lúc sáu giờ.|We have dinner at six.|“Have dinner” là ăn tối; “at six” chỉ giờ.
Bữa tối hôm nay có cá.|We're having fish for dinner tonight.|“For dinner” nói món ăn trong bữa tối; “tonight” là tối nay.
Bố tôi làm món súp nóng.|My father makes hot soup.|“Makes soup” là nấu súp; “hot” đứng trước danh từ.
Tôi ăn súp với bánh mì.|I eat soup with bread.|“With” cho biết hai món ăn cùng nhau.
Em tôi muốn thêm cơm.|My younger sibling wants more rice.|“Wants” thêm “s” với chủ ngữ số ít; “more” là thêm.
Chúng tôi ăn tối cùng gia đình.|We have dinner with our family.|“With our family” cho biết ăn cùng ai.
Bạn thích ăn gì vào bữa tối?|What do you like to eat for dinner?|“What” hỏi món ăn; “for dinner” chỉ bữa tối.
Tôi thích ăn mì vào bữa tối.|I like noodles for dinner.|“For dinner” nêu bữa ăn; “noodles” là mì sợi.
Tối qua tôi ăn cơm với trứng.|Last night, I had rice with eggs.|“Had” là quá khứ của “have”; “last night” chỉ tối qua.
Hôm qua bạn ăn trưa món gì?|What did you have for lunch yesterday?|Sau “did” dùng động từ nguyên mẫu “have”.
Tôi ăn một chiếc bánh mì kẹp.|I had a sandwich.|“Had” nói món đã ăn trong quá khứ.
Sau bữa tối, tôi ăn một quả táo.|After dinner, I eat an apple.|“After dinner” chỉ thứ tự; “an” đứng trước “apple”.
Tôi dọn bàn sau bữa tối.|I clear the table after dinner.|“Clear the table” nghĩa là dọn bát đĩa khỏi bàn.
Bữa tối của chúng tôi kết thúc lúc bảy giờ.|Our dinner ends at seven.|“Ends” thêm “s” vì “dinner” số ít; “at seven” chỉ giờ.
''',
    "a1-10-07": '''
Cho tôi xem thực đơn được không?|Can I see the menu, please?|“Can I” dùng để yêu cầu lịch sự; “menu” là thực đơn.
Tất nhiên, đây là thực đơn.|Of course. Here's the menu.|“Here's” dùng khi đưa vật cho người khác.
Tôi muốn gọi một bát súp.|I'd like to order a bowl of soup.|“I'd like to order” là cách gọi món lịch sự.
Bạn muốn súp gà hay súp rau?|Would you like chicken or vegetable soup?|“Or” đưa ra hai lựa chọn; “would you like” lịch sự.
Tôi chọn súp rau.|I'll have the vegetable soup.|“I'll have” thường dùng khi quyết định gọi món.
Bạn muốn món chính gì?|What would you like for your main course?|“Main course” là món chính; “what” hỏi lựa chọn.
Tôi muốn cơm với cá.|I'd like rice with fish.|“With” nối cơm với món ăn kèm là cá.
Tôi có thể gọi thêm rau không?|Can I order some vegetables too?|“Some” dùng với lượng rau không xác định; “too” là thêm nữa.
Được, bạn muốn uống gì?|Sure. What would you like to drink?|“Would you like to drink” hỏi chọn đồ uống lịch sự.
Cho tôi một cốc nước, xin vui lòng.|A glass of water, please.|“A glass of” đếm một cốc; “please” làm câu lịch sự.
Tôi muốn nước không có đá.|I'd like water without ice.|“Without” nghĩa là không có; “ice” là đá uống.
Bạn còn muốn gọi gì nữa không?|Would you like anything else?|“Anything else” là món gì thêm nữa trong câu hỏi.
Vâng, cho tôi một đĩa trái cây.|Yes, I'd like a plate of fruit.|“A plate of” chỉ một đĩa; “fruit” nói chung về trái cây.
Tôi không muốn món tráng miệng.|I don't want dessert.|“Don't want” diễn tả không muốn; “dessert” là món tráng miệng.
Đơn gọi món của bạn gồm một bát súp và cơm với cá.|Your order is a bowl of soup and rice with fish.|“Your order” là phần món đã gọi; “and” nối các món.
Đúng rồi, cảm ơn bạn.|That's right, thank you.|“That's right” xác nhận thông tin vừa được nhắc.
Món ăn của bạn sẽ có ngay.|Your food will be ready soon.|“Will be ready soon” báo thức ăn sẽ sớm sẵn sàng.
Món súp này ngon quá.|This soup is delicious.|“This” chỉ bát súp đang ăn; “delicious” là ngon.
Cho tôi xin hóa đơn được không?|Could I have the bill, please?|“Could I have” là lời yêu cầu lịch sự; “bill” là hóa đơn.
Cảm ơn, tôi sẽ trả bằng tiền mặt.|Thank you. I'll pay in cash.|“Pay in cash” là thanh toán bằng tiền mặt.
''',
    "a1-10-08": '''
Chiếc bánh mì kẹp này giá bao nhiêu?|How much is this sandwich?|“How much” hỏi giá; “this sandwich” chỉ món cụ thể.
Nó giá năm đô la.|It's five dollars.|“It's” thay cho chiếc bánh; giá tiền theo sau “is”.
Một bát súp giá bao nhiêu?|How much is a bowl of soup?|“A bowl of” đếm một bát súp; “how much” hỏi giá.
Một bát súp giá bốn đô la.|A bowl of soup is four dollars.|“Is” nối món ăn với giá bán.
Món cơm gà có đắt không?|Is the chicken and rice expensive?|“Expensive” nghĩa là đắt; đảo “is” để hỏi.
Không, món đó giá bảy đô la.|No, it's seven dollars.|“It's” thay cho món cơm gà đã nhắc.
Nước cam giá bao nhiêu một ly?|How much is a glass of orange juice?|“A glass of” xác định lượng đồ uống được hỏi giá.
Một ly giá ba đô la.|One glass is three dollars.|“One glass” chỉ một ly; “is” đi với số ít.
Tôi chỉ có mười đô la.|I only have ten dollars.|“Only” nhấn mạnh giới hạn số tiền đang có.
Tôi có đủ tiền mua súp và bánh mì kẹp không?|Do I have enough for soup and a sandwich?|“Have enough” nghĩa là có đủ tiền; “for” chỉ món định mua.
Có, tổng cộng là chín đô la.|Yes, the total is nine dollars.|“The total” là tổng tiền của các món.
Tôi còn một đô la.|I have one dollar left.|“Left” ở cuối câu chỉ số tiền còn lại.
Giá của món salad là bao nhiêu?|What's the price of the salad?|“The price of” chỉ giá của món salad.
Món salad giá sáu đô la.|The salad costs six dollars.|“Costs” đi với chủ ngữ số ít và có nghĩa là có giá.
Món cá rẻ hơn món thịt gà không?|Is the fish cheaper than the chicken?|“Cheaper than” nghĩa là rẻ hơn khi so hai món.
Không, món cá đắt hơn một đô la.|No, the fish is one dollar more.|“One dollar more” chỉ chênh lệch giá cao hơn một đô la.
Hôm nay bánh ngọt có giảm giá không?|Is the cake on sale today?|“On sale” hỏi món bánh có đang giảm giá không.
Có, một miếng bánh chỉ giá hai đô la.|Yes, a slice is only two dollars.|“A slice” là một miếng bánh; “only” nhấn mạnh giá thấp.
Hai miếng bánh giá bao nhiêu?|How much are two slices of cake?|“Two slices” số nhiều nên dùng “are”.
Hai miếng bánh giá bốn đô la.|Two slices are four dollars.|“Two slices” là chủ ngữ số nhiều, đi với “are”.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / "a1" / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
