import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-10-03": '''
Tôi thích ăn cơm.|I like eating rice.|“Like eating” diễn tả sở thích; “rice” không đếm được.
Tôi rất thích món súp này.|I really like this soup.|“Really” nhấn mạnh mức độ thích; “this” chỉ món súp cụ thể.
Món ăn yêu thích của tôi là mì.|My favorite food is noodles.|“Favorite food” là món ăn yêu thích; “noodles” là mì sợi.
Tôi thích mì với rau.|I like noodles with vegetables.|“With” chỉ thành phần ăn cùng mì.
Tôi thích ăn trứng vào buổi sáng.|I like eating eggs in the morning.|“In the morning” chỉ thời gian; “eggs” nói chung về trứng.
Tôi không thích hành tây.|I don't like onions.|“Don't like” diễn tả không thích; “onions” số nhiều khi nói chung.
Tôi thích cà rốt vì chúng ngọt.|I like carrots because they're sweet.|“Because” nêu lý do; “they're” thay cho cà rốt.
Tôi thích cá hơn thịt gà.|I prefer fish to chicken.|“Prefer A to B” nghĩa là thích A hơn B.
Món cá này rất ngon.|This fish is delicious.|“Delicious” là ngon; “this” chỉ món cá cụ thể.
Tôi thích ăn bánh mì nóng.|I like eating warm bread.|“Warm” là còn ấm; “bread” không đếm được.
Tôi thích một ít bơ trên bánh mì.|I like a little butter on my bread.|“A little” dùng với “butter” không đếm được.
Tôi thích táo đỏ.|I like red apples.|“Red” đứng trước “apples”; số nhiều nói chung về táo đỏ.
Tôi thích chuối chín.|I like ripe bananas.|“Ripe” nghĩa là chín và đứng trước danh từ.
Tôi thích ăn trái cây sau bữa trưa.|I like eating fruit after lunch.|“After lunch” chỉ thời điểm; “fruit” nói chung về trái cây.
Tôi thích nước cam lạnh.|I like cold orange juice.|“Cold” tả nhiệt độ; “orange juice” không đếm được.
Tôi không thích cà phê đắng.|I don't like bitter coffee.|“Bitter” là đắng; “don't like” diễn tả sở thích phủ định.
Tôi thích uống trà với sữa.|I like drinking tea with milk.|“Like drinking” nói sở thích uống; “with” chỉ thành phần thêm vào.
Tôi thích bánh ngọt, nhưng không ăn nhiều.|I like cake, but I don't eat much of it.|“But” nối hai ý đối lập; “much of it” chỉ lượng bánh.
Tôi thích món ăn mẹ nấu.|I like the food my mother makes.|“My mother makes” bổ nghĩa cho “the food”.
Tôi thích thử món ăn mới.|I like trying new foods.|“Like trying” diễn tả sở thích; “new foods” là các món ăn mới.
''',
    "a1-10-04": '''
Bạn thích ăn gì?|What do you like to eat?|“What” hỏi món ăn; “do you like to eat” hỏi sở thích.
Tôi thích ăn mì.|I like to eat noodles.|“Like to eat” nêu sở thích; “noodles” là mì sợi.
Bạn thích uống gì?|What do you like to drink?|“What” hỏi đồ uống; “like to drink” là thích uống.
Tôi thích uống nước cam.|I like to drink orange juice.|“Orange juice” không đếm được nên không dùng “a”.
Bạn có thích ăn cá không?|Do you like fish?|“Do you like” hỏi sở thích; “fish” nói chung về món cá.
Có, tôi thích cá.|Yes, I like fish.|“Yes” trả lời khẳng định; “like” là thích.
Bạn có thích súp này không?|Do you like this soup?|“This soup” chỉ món súp cụ thể trước mặt.
Không, nó quá mặn.|No, it's too salty.|“Too salty” nghĩa là mặn quá mức; “it” thay cho súp.
Em gái bạn thích món gì?|What food does your sister like?|“Does” đi với chủ ngữ số ít; động từ chính giữ dạng “like”.
Em ấy thích thịt gà.|She likes chicken.|“Likes” thêm “s” với chủ ngữ “she”.
Bố bạn có thích trà không?|Does your father like tea?|“Does” tạo câu hỏi với “your father”; “tea” nói chung.
Không, bố tôi thích cà phê.|No, he prefers coffee.|“Prefers” nghĩa là thích hơn và thêm “s” với “he”.
Hai bạn thích trái cây nào?|Which fruit do you two like?|“Which fruit” hỏi chọn loại trái cây; “you two” là hai bạn.
Chúng tôi thích táo và chuối.|We like apples and bananas.|“And” nối hai loại quả; số nhiều chỉ món ăn nói chung.
Mẹ bạn thích ăn bánh mì với gì?|What does your mother like with bread?|“With bread” hỏi món ăn kèm; “does” đi với “mother”.
Mẹ tôi thích ăn bánh mì với trứng.|She likes bread with eggs.|“With” nêu món ăn kèm; “likes” đi với “she”.
Bạn thích cơm hay mì hơn?|Do you prefer rice or noodles?|“Prefer” hỏi thích món nào hơn; “or” đưa ra hai lựa chọn.
Tôi thích cơm hơn.|I prefer rice.|“Prefer” thể hiện lựa chọn món yêu thích hơn.
Bạn của bạn có thích món cay không?|Does your friend like spicy food?|“Spicy food” là món cay; “does” đi với “your friend”.
Có, bạn ấy rất thích món cay.|Yes, my friend really likes spicy food.|“Really” nhấn mạnh; “likes” thêm “s” với chủ ngữ số ít.
''',
    "a1-10-05": '''
Tôi ăn sáng lúc bảy giờ.|I have breakfast at seven.|“Have breakfast” là ăn sáng; “at” đứng trước giờ cụ thể.
Bữa sáng của tôi rất đơn giản.|My breakfast is very simple.|“Very” tăng mức độ cho “simple”.
Tôi thường ăn một quả trứng.|I usually eat an egg.|“Usually” chỉ thói quen; “an” đứng trước “egg”.
Tôi cũng ăn một lát bánh mì.|I also eat a slice of bread.|“A slice of” chỉ một lát; “also” bổ sung món ăn.
Tôi phết bơ lên bánh mì.|I put butter on my bread.|“Put ... on” chỉ đặt hoặc phết bơ lên bánh mì.
Tôi uống một cốc sữa.|I drink a glass of milk.|“A glass of” chỉ một cốc sữa.
Em tôi ăn ngũ cốc vào bữa sáng.|My younger sibling eats cereal for breakfast.|“Eats” đi với chủ ngữ số ít; “for breakfast” chỉ bữa ăn.
Em ấy đổ sữa vào ngũ cốc.|My younger sibling pours milk on the cereal.|“Pours” nghĩa là rót; “on the cereal” chỉ lên ngũ cốc.
Mẹ tôi ăn một quả chuối.|My mother eats a banana.|“A banana” là một quả chuối; “eats” đi với chủ ngữ số ít.
Bố tôi uống trà nóng.|My father drinks hot tea.|“Drinks” đi với “my father”; “hot” đứng trước “tea”.
Hôm nay tôi ăn mì vào bữa sáng.|I have noodles for breakfast today.|“Have ... for breakfast” nói món ăn trong bữa sáng.
Mì có rau và trứng.|The noodles have vegetables and eggs.|“Noodles” số nhiều nên động từ là “have”.
Tôi có thời gian ăn sáng ở nhà.|I have time to eat breakfast at home.|“Time to eat” là thời gian để ăn; “at home” chỉ địa điểm.
Hôm qua tôi không ăn sáng.|I didn't have breakfast yesterday.|“Didn't” là phủ định quá khứ; động từ sau nó giữ dạng “have”.
Sáng nay tôi rất đói.|I'm very hungry this morning.|“Hungry” nghĩa là đói; “this morning” chỉ sáng nay.
Tôi muốn một chiếc bánh mì kẹp.|I'd like a sandwich.|“I'd like” dùng để nói mong muốn lịch sự; “a sandwich” là một chiếc bánh mì kẹp.
Chị tôi làm bánh mì kẹp cho tôi.|My older sister makes me a sandwich.|“Makes me” là làm cho tôi; “a sandwich” là món được làm.
Chúng tôi ăn sáng cùng nhau.|We have breakfast together.|“Together” nghĩa là cùng nhau; “have breakfast” là ăn sáng.
Sau bữa sáng, tôi đi học.|After breakfast, I go to school.|“After breakfast” chỉ thứ tự thời gian; “go to school” là đi học.
Một bữa sáng ngon giúp tôi bắt đầu ngày mới.|A good breakfast helps me start the day.|“Helps me start” là giúp tôi bắt đầu; “breakfast” số ít đi với “helps”.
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
