import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-10-12": '''
Hãy đọc đoạn văn về Mai.|Read the passage about Mai.|“Passage” là đoạn văn; “about” nêu nhân vật.
Mai thích ăn cá.|Mai likes fish.|“Likes” đi với chủ ngữ số ít “Mai”.
Mai có thích thịt gà không?|Does Mai like chicken?|Sau trợ động từ “does”, động từ chính giữ dạng “like”.
Không, Mai không thích thịt gà.|No, Mai doesn't like chicken.|“Doesn't like” phủ định sở thích của chủ ngữ số ít.
Hãy chọn món Mai thích.|Choose the food Mai likes.|“Mai likes” bổ nghĩa cho “the food”; “choose” là chọn.
Món Mai thích là cá.|The food Mai likes is fish.|“The food Mai likes” chỉ món ăn được chọn từ đoạn văn.
Đọc tấm thẻ của Nam.|Read Nam's card.|Dấu sở hữu trong “Nam's” cho biết tấm thẻ thuộc Nam.
Tấm thẻ ghi: “Tôi thích mì.”|The card says, “I like noodles.”|“Says” dẫn nội dung viết trên thẻ.
Nam thích ăn gì?|What does Nam like to eat?|“What” hỏi món; “does” đi với chủ ngữ số ít.
Nam thích ăn mì.|Nam likes to eat noodles.|“Likes to eat” nói sở thích ăn món gì.
Hãy đọc câu về Linh.|Read the sentence about Linh.|“About Linh” cho biết câu nói về ai.
Linh thích nước cam hơn sữa.|Linh prefers orange juice to milk.|“Prefer A to B” nghĩa là thích A hơn B.
Linh thích đồ uống nào hơn?|Which drink does Linh prefer?|“Which drink” hỏi chọn một đồ uống; “prefer” đứng sau “does”.
Linh thích nước cam hơn.|Linh prefers orange juice.|“Prefers” đi với chủ ngữ số ít; ngữ cảnh đã nêu đồ uống được so sánh.
Đọc dòng cuối của đoạn văn.|Read the last line of the passage.|“Last line” là dòng cuối; “of the passage” chỉ thuộc đoạn văn.
Dòng đó ghi: “Tôi không thích hành tây.”|It says, “I don't like onions.”|“It says” dẫn lời văn bản; “don't like” là không thích.
Người viết có thích hành tây không?|Does the writer like onions?|“Does” dùng để hỏi về sở thích của “the writer” số ít.
Không, người viết không thích hành tây.|No, the writer doesn't like onions.|“Doesn't like” là dạng phủ định hiện tại đơn.
Hãy tìm tên món ăn yêu thích trong bài.|Find the favorite food in the text.|“Find” là tìm; “in the text” chỉ nơi chứa thông tin.
Món ăn yêu thích được ghi là bánh kếp.|The favorite food listed is pancakes.|“Listed” nghĩa là được ghi trong danh sách hoặc văn bản.
''',
    "a1-10-13": '''
Bạn ăn sáng lúc mấy giờ?|What time do you have breakfast?|“What time” hỏi giờ; “have breakfast” là ăn sáng.
Tôi ăn sáng lúc bảy giờ.|I have breakfast at seven.|“At” đứng trước giờ cụ thể.
Bạn ăn món gì vào bữa sáng?|What do you eat for breakfast?|“For breakfast” chỉ bữa ăn được hỏi.
Tôi ăn bánh mì và một quả trứng.|I eat bread and an egg.|“And” nối hai món; “an” đứng trước “egg”.
Bạn uống gì với bữa sáng?|What do you drink with breakfast?|“With breakfast” nghĩa là cùng bữa sáng.
Tôi uống một cốc sữa.|I drink a glass of milk.|“A glass of” chỉ một cốc sữa.
Bạn ăn trưa ở đâu?|Where do you have lunch?|“Where” hỏi địa điểm ăn trưa.
Tôi ăn trưa ở nhà.|I have lunch at home.|“At home” chỉ địa điểm; “have lunch” là ăn trưa.
Bữa trưa của bạn có gì?|What do you have for lunch?|“What do you have” hỏi món thường ăn; “for lunch” chỉ bữa trưa.
Tôi ăn cơm với rau và cá.|I have rice with vegetables and fish.|“With” giới thiệu món ăn kèm cơm.
Bạn có uống nước vào bữa trưa không?|Do you drink water with lunch?|“Do you” hỏi thói quen; “with lunch” là cùng bữa trưa.
Có, tôi uống nước.|Yes, I drink water.|“Yes” trả lời khẳng định; “water” không đếm được.
Gia đình bạn ăn tối lúc mấy giờ?|What time does your family have dinner?|“Does” đi với “your family” số ít; động từ chính là “have”.
Chúng tôi ăn tối lúc sáu rưỡi.|We have dinner at six thirty.|“At six thirty” là lúc sáu giờ ba mươi.
Bữa tối nay có món gì?|What's for dinner tonight?|“What's for dinner?” hỏi món trong bữa tối; “tonight” là tối nay.
Chúng tôi có súp gà.|We're having chicken soup.|“Are having” nói món ăn dự định cho bữa tối nay.
Bạn có ăn trái cây sau bữa tối không?|Do you eat fruit after dinner?|“After dinner” chỉ thời điểm sau bữa tối.
Có, tôi thường ăn một quả táo.|Yes, I usually eat an apple.|“Usually” chỉ thói quen; “an” đứng trước “apple”.
Bữa nào bạn thích nhất?|Which meal do you like best?|“Which meal” hỏi chọn một bữa; “best” chỉ thích nhất.
Tôi thích bữa tối nhất vì cả nhà ăn cùng nhau.|I like dinner best because we eat together.|“Because” đưa ra lý do thích bữa tối nhất.
''',
    "a1-10-14": '''
Hãy viết tên món bạn muốn gọi.|Write the name of the dish you want to order.|“Want to order” là muốn gọi món; “dish” là món ăn.
Tôi muốn gọi súp gà.|I'd like to order chicken soup.|“I'd like to order” là cách gọi món lịch sự.
Hãy thêm một đồ uống vào đơn gọi món.|Add a drink to the order.|“Add ... to” là thêm vào; “order” là đơn gọi món.
Tôi muốn một cốc nước.|I'd like a glass of water.|“A glass of” chỉ một cốc nước.
Tôi cũng muốn một đĩa rau.|I'd also like a plate of vegetables.|“Also” bổ sung món nữa; “a plate of” chỉ một đĩa.
Hãy viết câu hỏi về giá món súp.|Write a question about the price of the soup.|“The price of” chỉ giá của món súp.
Món súp giá bao nhiêu?|How much is the soup?|“How much” hỏi giá; “the soup” là món cụ thể.
Món súp giá năm đô la.|The soup is five dollars.|“Is” nối món ăn với giá tiền.
Hãy hỏi giá cốc nước cam.|Ask the price of a glass of orange juice.|“A glass of” xác định lượng đồ uống muốn hỏi giá.
Một cốc nước cam giá bao nhiêu?|How much is a glass of orange juice?|“How much is” dùng để hỏi giá một món số ít.
Nước cam giá ba đô la.|The orange juice is three dollars.|“The orange juice” chỉ cốc nước cam vừa nhắc.
Hãy viết tổng giá của hai món.|Write the total price of the two items.|“Total price” là tổng giá; “two items” là hai món.
Súp và nước cam tổng cộng tám đô la.|The soup and orange juice are eight dollars altogether.|Hai món làm chủ ngữ số nhiều; “altogether” nghĩa là tổng cộng.
Hãy viết lời gọi một món tráng miệng.|Write a request for a dessert.|“A request for” là lời yêu cầu; “dessert” là món tráng miệng.
Cho tôi một miếng bánh ngọt, xin vui lòng.|A slice of cake, please.|“A slice of” là một miếng; “please” làm lời gọi món lịch sự.
Một miếng bánh giá hai đô la.|A slice of cake is two dollars.|Chủ ngữ số ít “a slice” đi với “is”.
Tôi có thể xem thực đơn không?|May I see the menu?|“May I” là cách xin phép lịch sự; “menu” là thực đơn.
Tôi muốn đổi món gọi của mình.|I'd like to change my order.|“Change my order” nghĩa là thay đổi món đã gọi.
Tôi sẽ gọi cá thay cho gà.|I'll have fish instead of chicken.|“Instead of” nghĩa là thay cho món khác.
Đây là đơn gọi món cuối cùng của tôi.|This is my final order.|“Final order” là đơn gọi món sau khi đã chọn xong.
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
