import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-19-15": '''
Tôi không tìm thấy chiếc cặp của mình.|I can't find my schoolbag.|“Can't find” nghĩa là không tìm thấy.
Bạn đã để nó ở đâu lần cuối?|Where did you last leave it?|“Did ... leave” hỏi nơi đã để trong quá khứ; “last” là lần cuối.
Tôi nghĩ tôi để nó trong thư viện.|I think I left it in the library.|“Left” là quá khứ của “leave”; “in” chỉ trong thư viện.
Bạn có thể chỉ tôi đường đến thư viện không?|Can you show me the way to the library?|“Show me the way to” là chỉ đường đến nơi nào.
Được, hãy đi thẳng theo hành lang.|Sure, go straight down the hallway.|“Go straight down” là đi thẳng dọc theo hành lang.
Sau đó rẽ trái ở cầu thang.|Then turn left at the stairs.|“Then” chỉ bước tiếp; “turn left” là rẽ trái.
Thư viện ở phía bên phải.|The library is on the right.|“On the right” chỉ phía bên phải.
Tôi có cần lên tầng trên không?|Do I need to go upstairs?|“Need to” là cần; “upstairs” chỉ tầng trên.
Không, thư viện ở tầng này.|No, the library is on this floor.|“On this floor” nghĩa là ở tầng này.
Cảm ơn bạn, tôi sẽ đi xem.|Thanks, I'll go and check.|“I'll” nói dự định; “go and check” là đi kiểm tra.
Tôi thấy chiếc cặp ở cạnh bàn đọc.|I see my schoolbag next to a reading table.|“Next to” nghĩa là ở cạnh; “reading table” là bàn đọc sách.
Nó có ở dưới chiếc ghế không?|Is it under the chair?|Đảo “is” để hỏi vị trí; “under” là dưới.
Không, nó ở trên ghế.|No, it's on the chair.|“On the chair” chỉ cặp nằm trên ghế.
Sách của tôi vẫn ở trong cặp.|My books are still in the bag.|“Still” nghĩa là vẫn; “in” chỉ bên trong cặp.
Nhưng tôi không thấy chiếc bút.|But I can't see my pen.|“But” chuyển sang vấn đề khác; “can't see” là không thấy.
Hãy nhìn dưới bàn đọc.|Look under the reading table.|“Under” chỉ vị trí phía dưới bàn.
Chiếc bút ở bên trái chân bàn.|The pen is to the left of the table leg.|“To the left of” chỉ vị trí bên trái.
Đúng rồi, đó là bút của tôi.|Yes, that's my pen.|“That's” chỉ vật vừa thấy; “my” chỉ sở hữu.
Bây giờ tôi đã tìm được cả hai món.|Now I've found both items.|“Both items” nghĩa là cả hai món; “I've found” nói đã tìm thấy.
Cảm ơn bạn đã chỉ đường và giúp tôi tìm đồ.|Thank you for showing me the way and helping me look.|Sau “for” dùng dạng “-ing”: “showing” và “helping”.
''',
    "a1-20-01": '''
Tôi thích cơm.|I like rice.|“Like” diễn tả sở thích; “rice” không đếm được.
Tôi thích ăn cơm với cá.|I like eating rice with fish.|“Like eating” nói sở thích ăn; “with” chỉ món đi kèm.
Tôi thích món súp này.|I like this soup.|“This soup” chỉ món súp cụ thể.
Món súp có vị ngon.|The soup tastes good.|“Tastes good” diễn tả vị món ăn.
Tôi thích trứng vào bữa sáng.|I like eggs for breakfast.|“For breakfast” chỉ bữa ăn; “eggs” nói chung về trứng.
Tôi thích một quả trứng luộc.|I like a boiled egg.|“Boiled” nghĩa là luộc, đứng trước “egg”.
Tôi thích bánh mì nóng.|I like warm bread.|“Warm” là còn ấm; “bread” không đếm được.
Tôi thích ăn bánh mì với bơ.|I like bread with butter.|“With butter” chỉ bơ ăn cùng bánh mì.
Tôi thích thịt gà.|I like chicken.|“Chicken” chỉ thịt gà khi nói món ăn.
Tôi thích thịt gà nướng.|I like grilled chicken.|“Grilled” nghĩa là nướng; đứng trước “chicken”.
Tôi thích cà rốt.|I like carrots.|“Carrots” số nhiều khi nói chung về loại rau.
Tôi thích cà rốt trong món súp.|I like carrots in soup.|“In soup” chỉ cà rốt là thành phần món súp.
Tôi thích táo đỏ.|I like red apples.|Màu “red” đứng trước “apples”; số nhiều nói chung.
Tôi thích chuối chín.|I like ripe bananas.|“Ripe” là chín; đứng trước danh từ số nhiều.
Tôi thích mì với rau.|I like noodles with vegetables.|“With vegetables” chỉ rau ăn cùng mì.
Tôi thích ăn mì vào bữa trưa.|I like having noodles for lunch.|“For lunch” chỉ bữa trưa; “like having” nêu sở thích.
Tôi thích món ăn mẹ nấu.|I like my mother's cooking.|“Mother's” chỉ của mẹ; “cooking” ở đây là món mẹ nấu.
Món yêu thích của tôi là bánh kếp.|My favorite food is pancakes.|“Favorite food” là món thích nhất; “pancakes” số nhiều.
Tôi thích thử món mới.|I like trying new foods.|“Like trying” là thích thử; “new foods” là các món mới.
Tôi thích ăn cùng gia đình.|I like eating with my family.|“With my family” chỉ người ăn cùng.
''',
    "a1-20-02": '''
Tôi không thích hành tây.|I don't like onions.|“Don't like” phủ định sở thích; “onions” số nhiều nói chung.
Hành tây có mùi quá mạnh đối với tôi.|Onions smell too strong for me.|“Too strong” nghĩa là quá nồng; “for me” nêu cảm nhận riêng.
Tôi không thích món súp mặn này.|I don't like this salty soup.|“This” chỉ món cụ thể; “salty” là mặn.
Nó quá mặn.|It's too salty.|“Too salty” nghĩa là mặn quá mức.
Tôi không thích cà phê đắng.|I don't like bitter coffee.|“Bitter” là đắng; “coffee” không đếm được.
Tôi thích trà hơn.|I prefer tea.|“Prefer” nói chọn trà thay cho cà phê đã nhắc.
Em gái tôi không thích cá.|My younger sister doesn't like fish.|“Doesn't” đi với chủ ngữ số ít; động từ chính là “like”.
Em ấy không thích mùi cá.|She doesn't like the smell of fish.|“The smell of” là mùi của; “doesn't like” là không thích.
Bố tôi không thích bánh quá ngọt.|My father doesn't like very sweet cake.|“Very sweet” nghĩa là rất ngọt; “doesn't” đi với “father”.
Bố chỉ ăn một miếng nhỏ.|He only eats a small piece.|“Only” giới hạn lượng ăn; “a small piece” là một miếng nhỏ.
Tôi không thích rau sống.|I don't like raw vegetables.|“Raw” là sống, chưa nấu; “vegetables” số nhiều.
Tôi thích rau đã nấu chín.|I prefer cooked vegetables.|“Prefer” nêu lựa chọn thích hơn; “cooked” là đã nấu.
Bạn có không thích món cay không?|Do you dislike spicy food?|“Dislike” là không thích; “spicy food” là đồ ăn cay.
Có, tôi không ăn ớt.|Yes, I don't eat chili peppers.|“Don't eat” nói thói quen không ăn; “chili peppers” là ớt.
Tôi không thích món ăn lạnh vào mùa đông.|I don't like cold food in winter.|“In winter” chỉ mùa; “cold food” là đồ ăn lạnh.
Tôi không thích sữa quá nóng.|I don't like milk that's too hot.|“That's too hot” bổ nghĩa cho loại sữa không thích.
Bạn tôi không thích chuối chưa chín.|My friend doesn't like unripe bananas.|“Unripe” nghĩa là chưa chín; “doesn't” đi với “friend”.
Chúng tôi không thích bỏ phí thức ăn.|We don't like wasting food.|“Wasting food” là lãng phí thức ăn; “don't like” là không thích.
Tôi có thể từ chối món ăn một cách lịch sự.|I can politely refuse a dish.|“Politely” chỉ cách từ chối; sau “can” dùng “refuse”.
Tôi nói: “Cảm ơn, nhưng tôi không thích món này.”|I say, “Thank you, but I don't like this dish.”|“But” nối lời cảm ơn với lý do từ chối.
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
