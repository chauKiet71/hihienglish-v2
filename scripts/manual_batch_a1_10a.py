import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-09-15": '''
Ngày mai chúng ta đi du lịch.|We're going on a trip tomorrow.|Hiện tại tiếp diễn “are going” có thể nói kế hoạch đã định cho ngày mai.
Bạn đã xếp quần áo chưa?|Have you packed your clothes yet?|“Have you packed” hỏi việc đã hoàn thành chưa; “yet” đi với câu hỏi.
Chưa, tôi cần mua một chiếc áo khoác.|Not yet. I need to buy a jacket.|“Not yet” nghĩa là chưa; “need to buy” là cần mua.
Hãy đến cửa hàng quần áo.|Let's go to the clothing store.|“Let's” dùng để rủ nhau; “clothing store” là cửa hàng quần áo.
Xin chào, tôi có thể giúp gì cho bạn?|Hello, how can I help you?|“How can I help you?” là lời chào thường dùng của nhân viên bán hàng.
Tôi đang tìm một chiếc áo khoác nhẹ.|I'm looking for a light jacket.|“Looking for” nghĩa là đang tìm; “light” tả áo không quá dày.
Bạn thích màu nào?|What color do you like?|“What color” hỏi màu yêu thích; “do” tạo câu hỏi hiện tại đơn.
Tôi thích màu xanh dương.|I like blue.|Tên màu đứng một mình sau “like” khi nói sở thích.
Mời bạn thử chiếc áo này.|Please try this jacket on.|“Try ... on” nghĩa là mặc thử; “please” làm lời mời lịch sự.
Chiếc áo này vừa với tôi.|This jacket fits me.|“Fits” đi với chủ ngữ số ít “this jacket”.
Nó giá bao nhiêu?|How much is it?|“How much” hỏi giá; “it” thay cho chiếc áo khoác.
Nó giá hai mươi lăm đô la.|It's twenty-five dollars.|“It's” thay cho áo; số tiền theo sau “is”.
Được, tôi sẽ lấy nó.|Okay, I'll take it.|“I'll take it” dùng khi quyết định mua.
Về nhà, tôi gấp chiếc áo khoác.|At home, I fold the jacket.|“At home” chỉ nơi; “fold” nghĩa là gấp quần áo.
Tôi đặt nó vào vali.|I put it in my suitcase.|“It” thay cho áo khoác; “in” chỉ bên trong vali.
Bạn đã mang theo áo phông chưa?|Have you packed a T-shirt?|“Have you packed” hỏi việc xếp đồ đã xong chưa.
Rồi, tôi đã mang hai chiếc áo phông.|Yes, I've packed two T-shirts.|“I've packed” nói việc đã làm; “two” đi với danh từ số nhiều.
Đừng quên tất và giày.|Don't forget socks and shoes.|“Don't forget” là lời nhắc; “and” nối hai món đồ.
Tôi đã đặt tất cạnh đôi giày.|I've put the socks next to the shoes.|“Next to” chỉ vị trí bên cạnh; “I've put” nói việc đã làm.
Bây giờ vali đã sẵn sàng.|Now the suitcase is ready.|“Now” chỉ lúc này; “is ready” nghĩa là đã sẵn sàng.
''',
    "a1-10-01": '''
Đây là cơm.|This is rice.|“Rice” là danh từ không đếm được, thường không dùng “a”.
Tôi ăn cơm vào bữa trưa.|I eat rice for lunch.|“For lunch” nói món ăn trong bữa trưa.
Đây là bánh mì.|This is bread.|“Bread” là danh từ không đếm được khi nói chung.
Tôi muốn một lát bánh mì.|I'd like a slice of bread.|“A slice of” đếm một lát của món không đếm được.
Mẹ tôi nấu súp.|My mother makes soup.|“Makes soup” diễn tả việc nấu món súp.
Món súp này nóng.|This soup is hot.|“This” chỉ món súp cụ thể; “hot” tả nhiệt độ.
Tôi thích ăn trứng.|I like eggs.|“Eggs” số nhiều khi nói chung về loại thức ăn.
Tôi ăn một quả trứng vào buổi sáng.|I eat an egg in the morning.|“An” đứng trước “egg” vì từ này bắt đầu bằng nguyên âm.
Đây là thịt gà.|This is chicken.|“Chicken” chỉ thịt gà khi nói về món ăn.
Thịt gà có vị ngon.|The chicken tastes good.|“Tastes good” diễn tả vị của món ăn cụ thể.
Chúng tôi ăn cá vào thứ Sáu.|We eat fish on Fridays.|“On Fridays” nói thói quen vào các ngày thứ Sáu.
Đây là rau.|These are vegetables.|“Vegetables” số nhiều nên dùng “these are”.
Tôi thích cà rốt.|I like carrots.|“Carrots” số nhiều khi nói chung về cà rốt.
Em tôi không thích hành tây.|My younger sibling doesn't like onions.|“Doesn't” đi với chủ ngữ số ít; động từ chính giữ dạng “like”.
Tôi ăn một quả táo sau bữa trưa.|I eat an apple after lunch.|“An” đứng trước “apple”; “after lunch” chỉ thời gian.
Những quả chuối này chín rồi.|These bananas are ripe.|“These bananas” số nhiều đi với “are”; “ripe” là chín.
Tôi muốn một bát mì.|I'd like a bowl of noodles.|“A bowl of” chỉ một bát; “noodles” là mì sợi.
Món mì này có rau.|These noodles have vegetables.|“Noodles” số nhiều nên dùng “these” và “have”.
Đây là một chiếc bánh ngọt.|This is a cake.|“A cake” chỉ một chiếc bánh đếm được.
Chúng tôi ăn bánh ngọt vào sinh nhật.|We eat cake on birthdays.|“Cake” không có mạo từ khi nói chung về món bánh.
''',
    "a1-10-02": '''
Tôi muốn uống nước.|I'd like some water.|“Some water” chỉ một ít nước; “water” không đếm được.
Nước này lạnh.|This water is cold.|“This” chỉ nước đang nói đến; “cold” tả nhiệt độ.
Bạn có muốn một cốc nước không?|Would you like a glass of water?|“A glass of” là một cốc; “would you like” là lời mời lịch sự.
Tôi uống sữa vào buổi sáng.|I drink milk in the morning.|“Milk” không đếm được; “in the morning” chỉ buổi sáng.
Đây là một hộp sữa.|This is a carton of milk.|“A carton of” chỉ một hộp đựng đồ uống.
Em gái tôi thích nước cam.|My sister likes orange juice.|“Likes” thêm “s” với chủ ngữ số ít; “orange juice” là nước cam.
Tôi muốn một ly nước táo.|I'd like a glass of apple juice.|“A glass of” đếm một ly; “apple juice” không đếm được.
Bạn có uống trà không?|Do you drink tea?|“Do you” hỏi thói quen; “tea” là trà nói chung.
Có, tôi uống trà mỗi tối.|Yes, I drink tea every evening.|“Every evening” chỉ thói quen lặp lại.
Trà này hơi nóng.|This tea is a little hot.|“A little” giảm mức độ cho tính từ “hot”.
Bố tôi uống cà phê đen.|My father drinks black coffee.|“Drinks” thêm “s” với chủ ngữ số ít; “black coffee” là cà phê đen.
Tôi không uống cà phê.|I don't drink coffee.|“Don't” phủ định với “I”; “coffee” nói chung không cần mạo từ.
Cho tôi một tách cà phê, xin vui lòng.|A cup of coffee, please.|“A cup of” chỉ một tách; “please” làm lời gọi món lịch sự.
Bạn có nước chanh không?|Do you have lemonade?|“Do you have” hỏi có sẵn đồ uống; “lemonade” là nước chanh.
Có, nước chanh ở trong tủ lạnh.|Yes, the lemonade is in the fridge.|“The lemonade” chỉ nước chanh cụ thể; “in the fridge” nêu vị trí.
Tôi thích sinh tố xoài.|I like mango smoothies.|Danh từ số nhiều “smoothies” dùng khi nói chung về loại đồ uống.
Sinh tố này ngọt.|This smoothie is sweet.|“This smoothie” chỉ ly cụ thể; “sweet” là ngọt.
Chúng tôi uống nước sau khi chạy.|We drink water after running.|“After running” chỉ thời điểm sau hoạt động chạy.
Bạn muốn đồ uống nóng hay lạnh?|Would you like a hot or cold drink?|“Or” đưa ra hai lựa chọn; “a drink” là một đồ uống.
Tôi muốn một đồ uống lạnh.|I'd like a cold drink.|“Cold” đứng trước “drink” để nói đồ uống lạnh.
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
