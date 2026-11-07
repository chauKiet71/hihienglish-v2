import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-20-09": '''
Hãy viết ba món ăn bạn thích.|Write three foods you like.|“Three foods” là ba loại món ăn; “you like” bổ nghĩa cho chúng.
Món đầu tiên là cơm.|The first food is rice.|“First” chỉ vị trí đầu tiên trong danh sách.
Món thứ hai là cá.|The second food is fish.|“Second” là thứ hai; “fish” là món cá.
Món thứ ba là súp.|The third food is soup.|“Third” là thứ ba; “soup” là súp.
Tôi thích cơm vì nó dễ ăn.|I like rice because it's easy to eat.|“Because” nêu lý do; “easy to eat” là dễ ăn.
Tôi thích cá vì nó ngon.|I like fish because it tastes good.|“Tastes good” diễn tả vị ngon; “because” nối lý do.
Tôi thích súp nóng vào ngày lạnh.|I like hot soup on cold days.|“On cold days” chỉ những ngày lạnh; “hot” đứng trước “soup”.
Hãy viết hai hoạt động bạn thích.|Write two activities you like.|“Two activities” là hai hoạt động; “you like” xác định loại hoạt động.
Tôi thích đọc sách.|I like reading.|Sau “like” dùng dạng “-ing” để nói sở thích.
Tôi cũng thích đi bộ.|I also like walking.|“Also” bổ sung sở thích thứ hai.
Hãy thêm màu yêu thích của bạn.|Add your favorite color.|“Favorite color” là màu yêu thích nhất; “add” là thêm.
Màu yêu thích của tôi là xanh dương.|My favorite color is blue.|“Is blue” nêu màu; “favorite” đứng trước danh từ.
Hãy viết mùa bạn thích nhất.|Write your favorite season.|“Favorite season” là mùa thích nhất.
Tôi thích mùa xuân nhất.|I like spring best.|“Best” nhấn mạnh thích nhất.
Hãy viết một món bạn không thích.|Write one food you don't like.|“Don't like” bổ nghĩa cho món ăn không thích.
Tôi không thích hành tây.|I don't like onions.|“Don't like” phủ định sở thích; “onions” nói chung.
Hãy xem lại danh sách của bạn.|Read your list again.|“Again” nghĩa là lần nữa; “your list” là danh sách của bạn.
Danh sách của tôi có sáu mục.|My list has six items.|“Has” đi với “my list” số ít; “items” là các mục.
Tôi sẽ kể danh sách đó cho bạn tôi.|I'll tell my friend what's on my list.|“What's on my list” là những gì có trong danh sách.
Bạn tôi cũng thích hai món trong danh sách.|My friend likes two things on the list too.|“Too” nghĩa là cũng; “two things” chỉ hai mục.
''',
    "a1-20-10": '''
Bạn thích làm gì sau giờ học?|What do you like doing after school?|“Like doing” hỏi hoạt động yêu thích; “after school” chỉ thời gian.
Tôi thích chơi bóng rổ.|I like playing basketball.|“Like playing” diễn tả sở thích chơi môn thể thao.
Còn bạn thích gì?|And what do you like?|“And” chuyển lượt hỏi; “what” hỏi sở thích.
Tôi thích đọc truyện tranh.|I like reading comics.|“Comics” là truyện tranh; “like reading” là thích đọc.
Bạn có thích âm nhạc không?|Do you like music?|“Do you like” hỏi sở thích; “music” là âm nhạc.
Có, tôi nghe nhạc mỗi tối.|Yes, I listen to music every evening.|“Listen to” là nghe; “every evening” chỉ thói quen.
Tôi thích hát hơn nghe nhạc.|I prefer singing to listening to music.|“Prefer A to B” nghĩa là thích A hơn B.
Bạn hát với ai?|Who do you sing with?|“Who ... with” hỏi người cùng hát; “with” cuối câu tự nhiên.
Tôi hát với chị gái.|I sing with my older sister.|“With my older sister” chỉ người cùng hát.
Chị ấy có thích hát không?|Does she like singing?|Sau “does” dùng “like” nguyên dạng; “singing” là hát.
Có, chị ấy rất thích.|Yes, she likes it a lot.|“A lot” tăng mức độ; “it” thay cho việc hát.
Bạn thích món ăn nào?|What food do you like?|“What food” hỏi món ăn yêu thích.
Tôi thích mì và rau.|I like noodles and vegetables.|“And” nối hai món ăn; số nhiều nói chung.
Tôi không thích rau sống.|I don't like raw vegetables.|“Raw” là chưa nấu; “don't like” phủ định sở thích.
Tôi cũng thích mì, nhưng thích ăn với trứng.|I like noodles too, but I prefer them with eggs.|“Too” là cũng; “prefer them with” là thích món ấy kèm trứng hơn.
Chúng ta đều thích mì.|We both like noodles.|“Both” nghĩa là cả hai; “like” đi với “we”.
Bạn muốn thử quán mì mới không?|Would you like to try the new noodle shop?|“Would you like to” là lời rủ lịch sự.
Có, chúng ta có thể đi vào thứ Bảy.|Yes, we can go on Saturday.|Sau “can” dùng “go” nguyên mẫu; “on Saturday” chỉ ngày.
Tôi sẽ hỏi bố mẹ trước.|I'll ask my parents first.|“I'll” nói dự định; “first” là trước tiên.
Tôi mong được đi cùng bạn.|I'm looking forward to going with you.|Sau “look forward to” dùng động từ dạng “-ing”.
''',
    "a1-20-11": '''
Tôi nghe thấy câu: “Tôi thích táo.”|I hear the sentence, “I like apples.”|“The sentence” dẫn cả câu nghe được; “apples” nói chung.
Người nói thích ăn táo.|The speaker likes eating apples.|“Likes eating” diễn tả sở thích của người nói.
Tôi nghe thấy câu: “Tôi không thích táo.”|I hear the sentence, “I don't like apples.”|“Don't like” phủ định sở thích.
Người nói không thích ăn táo.|The speaker doesn't like eating apples.|“Doesn't” đi với chủ ngữ số ít; “like” giữ nguyên dạng.
Tôi nghe thấy từ “rice”.|I hear the word “rice”.|“Rice” là cơm hoặc gạo; “the word” giới thiệu từ nghe được.
Bạn ấy thích cơm.|The person likes rice.|“Likes” đi với chủ ngữ số ít; “rice” không đếm được.
Tôi nghe thấy từ “fish”.|I hear the word “fish”.|“Fish” là cá, thường không đổi hình thức khi nói chung về món ăn.
Người nói không thích cá.|The speaker doesn't like fish.|“Doesn't like” là không thích; “fish” là món cá.
Tôi nghe thấy cụm từ “chicken soup”.|I hear the phrase “chicken soup”.|“Chicken soup” là súp gà; “phrase” là cụm từ.
Người nói thích súp gà.|The speaker likes chicken soup.|“Likes” đi với chủ ngữ số ít; “chicken soup” không cần mạo từ khi nói chung.
Tôi nghe thấy từ “onions”.|I hear the word “onions”.|“Onions” là hành tây số nhiều.
Người nói không thích hành tây.|The speaker doesn't like onions.|“Onions” số nhiều nói chung; “doesn't like” nêu sở thích phủ định.
Tôi nghe thấy câu: “Em tôi thích chuối.”|I hear the sentence, “My younger sibling likes bananas.”|“Likes” đi với chủ ngữ số ít; “bananas” nói chung.
Em của người nói thích chuối.|The speaker's younger sibling likes bananas.|“Speaker's” chỉ sở hữu; “likes” đi với chủ ngữ số ít.
Tôi nghe thấy câu: “Bố tôi không thích cà phê.”|I hear the sentence, “My father doesn't like coffee.”|“Doesn't like” phủ định sở thích; “coffee” không đếm được.
Bố của người nói không thích cà phê.|The speaker's father doesn't like coffee.|“Father” số ít đi với “doesn't”; “coffee” là cà phê.
Hãy chọn hình món người nói thích.|Choose the picture of the food the speaker likes.|“The speaker likes” bổ nghĩa cho món ăn cần chọn.
Hãy gạch món người nói không thích.|Cross out the food the speaker doesn't like.|“Cross out” là gạch bỏ; “doesn't like” là không thích.
Tôi nghe thấy một câu khẳng định và một câu phủ định.|I hear one positive sentence and one negative sentence.|“Positive” và “negative” phân biệt câu khẳng định và phủ định.
Hãy viết “thích” hoặc “không thích” cạnh tên món.|Write “likes” or “doesn't like” next to the food name.|“Next to” chỉ vị trí viết bên cạnh tên món.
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
