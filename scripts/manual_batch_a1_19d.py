import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-19-09": '''
Tôi không tìm thấy chìa khóa.|I can't find my keys.|“Can't find” nghĩa là không tìm thấy; “keys” là chìa khóa số nhiều.
Bạn đã nhìn trong túi chưa?|Have you looked in your bag?|“Have you looked” hỏi đã kiểm tra chưa; “in” chỉ bên trong túi.
Rồi, chìa khóa không ở đó.|Yes, the keys aren't there.|“Aren't” phủ định với “keys” số nhiều; “there” là ở đó.
Hãy xem trên bàn bếp.|Look on the kitchen table.|“Look on” là tìm trên bề mặt bàn.
Tôi chỉ thấy một chiếc cốc.|I can only see a cup.|“Only” giới hạn thứ nhìn thấy; “a cup” là một chiếc cốc.
Chìa khóa có ở dưới cốc không?|Are the keys under the cup?|“Under” chỉ phía dưới; “keys” số nhiều đi với “are”.
Không, chúng không ở dưới cốc.|No, they aren't under the cup.|“They” thay cho chìa khóa; “aren't” là phủ định.
Tôi nhớ đã để chúng gần cửa.|I remember putting them near the door.|“Remember putting” là nhớ việc đã đặt; “near” là gần.
Hãy xem trên kệ cạnh cửa.|Check the shelf by the door.|“By the door” nghĩa là cạnh cửa; “check” là kiểm tra.
Đúng rồi, chìa khóa ở trên kệ.|There they are, on the shelf.|“There they are” dùng khi tìm thấy; “on” chỉ trên kệ.
Em trai tôi cũng mất một chiếc bút.|My younger brother has lost a pen too.|“Has lost” diễn tả mất đồ và hiện chưa tìm thấy.
Chiếc bút màu gì?|What color is the pen?|“What color” hỏi màu; “the pen” chỉ bút đã nhắc.
Nó màu xanh lá.|It's green.|“It's” thay cho bút; “green” là màu xanh lá.
Em ấy đã tìm trong cặp chưa?|Has he looked in his schoolbag?|“Has he looked” hỏi đã kiểm tra chưa; “in” là bên trong.
Rồi, bút không ở trong cặp.|Yes, the pen isn't in his bag.|“Isn't” phủ định với “the pen” số ít.
Hãy xem dưới bàn học.|Look under the desk.|“Under” chỉ phía dưới bàn học.
Tôi thấy một chiếc bút ở cạnh chân bàn.|I see a pen next to the desk leg.|“Next to” nghĩa là ở cạnh; “desk leg” là chân bàn.
Đó đúng là chiếc bút màu xanh.|That's the green pen.|“That's” chỉ món vừa phát hiện; “the” chỉ bút đã biết.
Bây giờ cả hai chúng tôi đều tìm thấy đồ.|Now we've both found our things.|“Both” chỉ cả hai; “have found” nói đã tìm thấy.
Tôi sẽ cất chìa khóa vào một chỗ cố định.|I'll keep my keys in one place.|“Keep ... in one place” là cất ở một chỗ; “I'll” nói dự định.
''',
    "a1-19-10": '''
Bạn có thể chỉ tôi đến thư viện không?|Can you show me the way to the library?|“Show me the way to” là chỉ đường đến nơi nào.
Được, hãy đi thẳng theo hành lang.|Sure, go straight down the hallway.|“Go straight down” là đi thẳng dọc theo; “hallway” là hành lang.
Sau đó rẽ trái ở cầu thang.|Then turn left at the stairs.|“Then” chỉ bước tiếp; “at the stairs” là mốc rẽ.
Thư viện ở bên phải bạn.|The library is on your right.|“On your right” chỉ phía phải của người đi.
Nó ở cạnh phòng học à?|Is it next to the classroom?|“Next to” hỏi hai phòng có ở cạnh nhau không.
Đúng, nó ở ngay cạnh phòng học.|Yes, it's right next to the classroom.|“Right next to” nghĩa là ngay bên cạnh.
Tôi muốn tìm phòng học nhạc.|I want to find the music room.|“Want to find” là muốn tìm; “music room” là phòng học nhạc.
Phòng đó ở tầng trên.|It's upstairs.|“Upstairs” nghĩa là ở tầng trên.
Tôi đi cầu thang ở đâu?|Where can I take the stairs?|“Where can I” hỏi vị trí có thể làm việc gì.
Cầu thang ở sau văn phòng.|The stairs are behind the office.|“Stairs” số nhiều đi với “are”; “behind” là sau.
Hãy đi lên một tầng.|Go up one floor.|“Go up” là đi lên; “one floor” là một tầng.
Phòng học nhạc ở cuối hành lang.|The music room is at the end of the hallway.|“At the end of” chỉ ở cuối hành lang.
Bạn có thể chỉ tôi nhà vệ sinh không?|Can you show me where the restroom is?|Trong câu hỏi gián tiếp, “where the restroom is” giữ trật tự câu kể.
Nhà vệ sinh ở bên trái thang máy.|The restroom is to the left of the elevator.|“To the left of” chỉ phía trái của thang máy.
Tôi có cần đi qua phòng học nhạc không?|Do I need to pass the music room?|“Need to pass” là cần đi ngang qua.
Không, nhà vệ sinh ở trước phòng đó.|No, the restroom is before that room.|“Before that room” chỉ gặp nhà vệ sinh trước khi đến phòng ấy.
Biển màu xanh chỉ đường đến đó.|The blue sign points the way there.|“Points the way” nghĩa là chỉ hướng; “there” thay cho nhà vệ sinh.
Cảm ơn bạn, tôi hiểu đường rồi.|Thanks, I know the way now.|“Know the way” là biết đường; “now” là bây giờ.
Nếu cần, cứ hỏi tôi lần nữa.|Ask me again if you need help.|“If” nêu điều kiện; “again” là lần nữa.
Tôi sẽ đi theo biển chỉ dẫn.|I'll follow the signs.|“Follow the signs” là đi theo các biển chỉ dẫn.
''',
    "a1-19-11": '''
Tôi nghe thấy từ “inside”.|I hear the word “inside”.|“Inside” nghĩa là ở bên trong; “the word” giới thiệu từ nghe được.
Con mèo ở trong hộp.|The cat is inside the box.|“Inside the box” nhấn mạnh vị trí bên trong hộp.
Tôi nghe thấy từ “outside”.|I hear the word “outside”.|“Outside” nghĩa là ở bên ngoài.
Con chó ở ngoài nhà.|The dog is outside the house.|“Outside the house” chỉ vị trí bên ngoài nhà.
Tôi nghe thấy từ “in”.|I hear the word “in”.|“In” là giới từ chỉ bên trong.
Quyển sách ở trong cặp.|The book is in the schoolbag.|“In the schoolbag” chỉ sách bên trong cặp.
Tôi nghe thấy từ “on”.|I hear the word “on”.|“On” chỉ vật trên bề mặt khác.
Chiếc cốc ở trên bàn.|The cup is on the table.|“On the table” là trên mặt bàn.
Tôi nghe thấy từ “under”.|I hear the word “under”.|“Under” nghĩa là ở phía dưới.
Quả bóng ở dưới ghế.|The ball is under the chair.|“Under the chair” chỉ vị trí dưới ghế.
Người nói nhắc đến chiếc hộp.|The speaker mentions a box.|“Mentions” là nhắc đến; “a box” là một chiếc hộp.
Chiếc bút ở trong hay ngoài hộp?|Is the pen inside or outside the box?|“Or” đưa ra hai vị trí cần phân biệt.
Chiếc bút ở trong hộp.|The pen is inside the box.|“Inside” xác định vị trí bên trong.
Tôi nghe thấy câu: “Đèn ở trên kệ.”|I hear the sentence, “The lamp is on the shelf.”|“The sentence” giới thiệu cả câu được nghe.
Đèn có ở dưới kệ không?|Is the lamp under the shelf?|Đảo “is” để hỏi vị trí; “under” là dưới.
Không, đèn ở trên kệ.|No, the lamp is on the shelf.|“No” phủ định; “on” nêu vị trí đúng.
Người nói đặt sách dưới bàn.|The speaker puts a book under the table.|“Puts ... under” diễn tả đặt vật phía dưới.
Hãy chọn hình quyển sách dưới bàn.|Choose the picture of the book under the table.|“Under the table” bổ nghĩa cho quyển sách trong hình.
Tôi nghe thấy hai vị trí khác nhau.|I hear two different positions.|“Two positions” là hai vị trí; “different” là khác nhau.
Hãy viết vật ở trong phòng và vật ở ngoài phòng.|Write down what is inside and outside the room.|“Inside and outside” đối chiếu hai vị trí.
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
