import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-20-06": '''
Tôi thích táo vì chúng ngọt.|I like apples because they're sweet.|“Because” nêu lý do; “they're” thay cho táo số nhiều.
Tôi thích súp vì nó ấm.|I like soup because it's warm.|“It's” thay cho súp; “because” nêu lý do.
Tôi thích môn Toán vì nó thú vị.|I like math because it's interesting.|“Interesting” là thú vị; “because” đưa lý do yêu thích.
Tôi thích bơi vì nó vui.|I like swimming because it's fun.|“Swimming” là hoạt động bơi; “fun” là vui.
Tôi thích đọc sách vì tôi học được điều mới.|I like reading because I learn new things.|“Because” nối sở thích với điều học được.
Tôi thích mùa xuân vì thời tiết ấm.|I like spring because the weather is warm.|“The weather is warm” là lý do thích mùa xuân.
Tôi thích ngày nắng vì có thể ra ngoài.|I like sunny days because I can go outside.|Sau “can” dùng “go” nguyên mẫu.
Tôi không thích ngày mưa vì không thể chơi bóng.|I don't like rainy days because I can't play ball.|“Can't” diễn tả không thể; “because” nêu lý do.
Tôi không thích cà phê vì nó đắng.|I don't like coffee because it's bitter.|“Bitter” là đắng; “it” thay cho cà phê.
Tôi không thích hành tây vì mùi quá mạnh.|I don't like onions because they smell too strong.|“They” thay cho hành tây số nhiều; “too strong” là quá nồng.
Em gái tôi thích vẽ vì em yêu màu sắc.|My younger sister likes drawing because she loves colors.|“Likes” đi với chủ ngữ số ít; “because” nêu lý do.
Bố tôi thích chạy bộ vì bố thấy khỏe.|My father likes running because it makes him feel good.|“Makes him feel good” nghĩa là khiến bố thấy khỏe hoặc dễ chịu.
Mẹ tôi thích làm vườn vì mẹ yêu hoa.|My mother likes gardening because she loves flowers.|“Gardening” là làm vườn; “because” nêu nguyên nhân.
Chị tôi thích thư viện vì ở đó yên tĩnh.|My older sister likes the library because it's quiet there.|“Quiet” là yên tĩnh; “there” thay cho thư viện.
Tôi không thích dậy muộn vì sẽ vội.|I don't like getting up late because then I have to rush.|“Have to rush” nghĩa là phải vội; “then” chỉ kết quả.
Tôi thích ăn sáng vì tôi thấy có năng lượng.|I like having breakfast because it gives me energy.|“Gives me energy” nghĩa là cho tôi năng lượng.
Bạn thích bóng rổ vì sao?|Why do you like basketball?|“Why” hỏi lý do thích bóng rổ.
Vì tôi thích chơi cùng đồng đội.|Because I like playing with my teammates.|“Teammates” là đồng đội; “because” mở đầu câu trả lời.
Tôi chọn áo này vì nó vừa với tôi.|I choose this shirt because it fits me.|“Fits me” nghĩa là vừa người; “because” nêu lý do.
Tôi thích nhà mình vì cả gia đình ở đó.|I love my home because my family is there.|“Because” giải thích lý do; “there” chỉ nhà.
''',
    "a1-20-07": '''
Bạn thích trà hay cà phê hơn?|Do you prefer tea or coffee?|“Prefer” hỏi thích hơn; “or” nối hai lựa chọn.
Tôi thích trà hơn.|I prefer tea.|“Prefer” nêu lựa chọn trong ngữ cảnh đã có hai đồ uống.
Bạn thích táo hay chuối hơn?|Do you prefer apples or bananas?|“Or” nêu hai loại quả; số nhiều nói chung.
Tôi thích chuối hơn.|I prefer bananas.|“Bananas” số nhiều nói chung về loại quả.
Bạn thích đọc sách hay xem phim hơn?|Do you prefer reading or watching movies?|Hai động từ dạng “-ing” giữ cấu trúc song song sau “prefer”.
Tôi thích đọc sách hơn.|I prefer reading.|“Reading” là hoạt động được chọn.
Bạn thích bơi hay chạy bộ hơn?|Do you prefer swimming or running?|“Or” nối hai hoạt động cùng dạng “-ing”.
Tôi thích bơi hơn vì nước mát.|I prefer swimming because the water is cool.|“Because” nêu lý do của lựa chọn.
Em gái bạn thích vẽ hay hát?|Does your younger sister prefer drawing or singing?|“Does” đi với chủ ngữ số ít; sau nó dùng “prefer”.
Em ấy thích hát hơn.|She prefers singing.|“Prefers” đi với “she”; “singing” là hoạt động được chọn.
Bố bạn thích nấu ăn hay làm vườn?|Does your father prefer cooking or gardening?|“Cooking or gardening” là hai lựa chọn song song.
Bố tôi thích làm vườn hơn.|My father prefers gardening.|“Prefers” đi với chủ ngữ số ít; “gardening” là làm vườn.
Bạn thích chơi trong nhà hay ngoài trời?|Do you prefer playing indoors or outdoors?|“Indoors or outdoors” là hai địa điểm chơi để chọn.
Tôi thích chơi ngoài trời hơn.|I prefer playing outdoors.|“Prefer playing” nêu sở thích; “outdoors” là ngoài trời.
Bạn thích mùa hè hay mùa đông?|Do you prefer summer or winter?|“Prefer” hỏi chọn giữa hai mùa; “or” nối lựa chọn.
Tôi thích mùa đông hơn vì trời mát.|I prefer winter because it's cool.|“Because” nêu lý do; “cool” là mát.
Hôm nay bạn muốn áo đỏ hay áo xanh?|Do you want the red shirt or the blue shirt today?|“Or” đưa ra hai món; màu đứng trước “shirt”.
Tôi chọn áo xanh.|I'll take the blue shirt.|“I'll take” dùng khi chọn một món hàng.
Hai sở thích của chúng ta khác nhau.|We have different preferences.|“Different preferences” nghĩa là những sở thích khác nhau.
Không sao, chúng ta vẫn có thể chơi cùng nhau.|That's okay. We can still play together.|“Still” nghĩa là vẫn; sau “can” dùng “play” nguyên mẫu.
''',
    "a1-20-08": '''
Bố tôi thích đọc báo.|My father likes reading the newspaper.|“Likes reading” nêu sở thích; “the newspaper” là báo.
Bố đọc báo mỗi sáng.|He reads it every morning.|“It” thay cho tờ báo; “every morning” chỉ thói quen.
Mẹ tôi thích làm vườn.|My mother likes gardening.|“Gardening” là làm vườn; “likes” đi với chủ ngữ số ít.
Mẹ trồng hoa trước nhà.|She grows flowers in front of the house.|“In front of” chỉ vị trí trước nhà.
Chị tôi thích nghe nhạc.|My older sister likes listening to music.|“Listen to music” cần giới từ “to”.
Chị nghe nhạc sau giờ học.|She listens to music after school.|“Listens” đi với “she”; “after school” chỉ thời gian.
Em trai tôi thích bóng đá.|My younger brother likes soccer.|“Likes” đi với chủ ngữ số ít; “soccer” là bóng đá.
Em chơi ở công viên vào Chủ nhật.|He plays in the park on Sundays.|“On Sundays” chỉ thói quen vào các Chủ nhật.
Ông tôi thích câu cá.|My grandfather likes fishing.|“Fishing” là câu cá; sau “likes” dùng dạng “-ing”.
Ông đi câu cùng bạn.|He goes fishing with a friend.|“Goes fishing” là đi câu; “with” chỉ người cùng đi.
Bà tôi thích nấu ăn.|My grandmother likes cooking.|“Cooking” là nấu ăn; “likes” nói sở thích.
Bà dạy tôi làm bánh.|She teaches me to bake.|“Teaches me to” nghĩa là dạy tôi làm gì.
Cả nhà tôi thích ăn tối cùng nhau.|My whole family likes having dinner together.|“Together” là cùng nhau; “likes” đi với “family” số ít.
Chúng tôi không thích ăn quá muộn.|We don't like eating too late.|“Too late” là quá muộn; “don't like” phủ định sở thích.
Bố và tôi thích đi bộ.|My father and I like walking.|Chủ ngữ gồm hai người nên dùng “like”, không thêm “s”.
Mẹ và chị tôi thích xem phim.|My mother and sister like watching movies.|Chủ ngữ gồm hai người đi với “like”.
Em trai và tôi thích chơi cờ.|My younger brother and I like playing chess.|“Playing chess” là chơi cờ vua; “and” nối hai người.
Gia đình tôi có nhiều sở thích khác nhau.|My family has many different hobbies.|“Has” đi với “my family” như một đơn vị; “hobbies” là số nhiều.
Cuối tuần chúng tôi kể về sở thích của mình.|On weekends, we talk about our hobbies.|“Talk about” là nói về; “on weekends” chỉ thời gian.
Tôi thích khi cả nhà dành thời gian bên nhau.|I like it when our family spends time together.|“When” nêu tình huống yêu thích; “together” là cùng nhau.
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
