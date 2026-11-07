import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-18-15": '''
Xin chào, tôi đang tìm một chiếc mũ.|Hello, I'm looking for a hat.|“Looking for” nghĩa là đang tìm món muốn mua.
Bạn thích mũ màu gì?|What color hat would you like?|“What color” hỏi màu; “would you like” lịch sự.
Tôi muốn một chiếc mũ màu xanh lá.|I'd like a green hat.|“I'd like” nói mong muốn lịch sự; màu đứng trước danh từ.
Đây là chiếc mũ màu xanh lá.|Here's a green hat.|“Here's” dùng khi đưa hoặc chỉ món hàng.
Tôi có thể thử nó không?|Can I try it on?|“Try it on” là đội thử; “it” nằm giữa “try” và “on”.
Chiếc mũ vừa với tôi.|The hat fits me.|“Fits” đi với chủ ngữ số ít và nghĩa là vừa.
Nó giá bao nhiêu?|How much is it?|“How much” hỏi giá; “it” thay cho chiếc mũ.
Nó giá tám đô la.|It's eight dollars.|“It's” thay cho mũ; giá tiền đứng sau “is”.
Bạn có chiếc mũ rẻ hơn không?|Do you have a cheaper hat?|“Cheaper” là rẻ hơn; “do you have” hỏi hàng sẵn có.
Có, chiếc mũ kia giá sáu đô la.|Yes, that hat is six dollars.|“That” chỉ chiếc mũ khác ở xa; “is” nối với giá.
Tôi sẽ lấy chiếc mũ đầu tiên.|I'll take the first hat.|“I'll take” dùng khi quyết định mua; “first” là đầu tiên.
Bạn cần thêm món gì không?|Do you need anything else?|“Anything else” là món gì khác trong câu hỏi.
Có, tôi cần một chai nước.|Yes, I need a bottle of water.|“A bottle of” chỉ một chai nước.
Tổng cộng là mười đô la.|The total is ten dollars.|“The total” là tổng tiền phải trả.
Tôi sẽ trả bằng tiền mặt.|I'll pay in cash.|“Pay in cash” nghĩa là trả bằng tiền mặt.
Đây là hóa đơn của bạn.|Here's your receipt.|“Here's” dùng khi đưa hóa đơn; “receipt” là hóa đơn.
Cảm ơn bạn đã giúp tôi chọn mũ.|Thank you for helping me choose a hat.|Sau “for” dùng dạng “-ing”: “helping”.
Rất vui được giúp bạn.|I'm happy to help.|“Happy to help” là cách người bán đáp lại lời cảm ơn.
Chiếc mũ này rất đẹp.|This hat looks great.|“Looks great” diễn tả vẻ ngoài của mũ.
Cảm ơn, hẹn gặp lại.|Thanks. See you again.|“See you again” là lời chào khi rời cửa hàng.
''',
    "a1-19-01": '''
Quả táo ở trong hộp.|The apple is in the box.|“In” chỉ quả táo ở bên trong hộp.
Chiếc hộp ở trong phòng.|The box is in the room.|“In the room” chỉ vị trí bên trong phòng.
Con mèo ở trong nhà.|The cat is inside the house.|“Inside” nhấn mạnh vị trí ở bên trong.
Con chó ở ngoài nhà.|The dog is outside the house.|“Outside” nghĩa là ở bên ngoài.
Bạn có ở trong lớp không?|Are you in the classroom?|“In the classroom” hỏi người có ở bên trong lớp không.
Có, tôi đang ở trong lớp.|Yes, I'm in the classroom.|“I'm” là “I am”; “in” chỉ bên trong.
Em trai tôi ở ngoài sân.|My younger brother is outside in the yard.|“Outside” là bên ngoài nhà; “in the yard” là ở sân.
Chúng tôi chơi ở ngoài.|We play outside.|“Outside” đứng cuối câu để chỉ nơi chơi ngoài trời.
Trời đang mưa, hãy vào trong.|It's raining. Come inside.|“Come inside” là đi vào trong; “is raining” chỉ mưa đang diễn ra.
Tôi cất giày trong tủ.|I keep my shoes in the cupboard.|“Keep ... in” là cất vật bên trong tủ.
Chìa khóa có ở trong túi không?|Are the keys in the bag?|“Keys” số nhiều nên dùng “are”; “in” là bên trong.
Không, chìa khóa ở ngoài túi.|No, the keys are outside the bag.|“Outside the bag” nghĩa là ở ngoài túi.
Chúng tôi ăn trong nhà khi trời lạnh.|We eat indoors when it's cold.|“Indoors” là trong nhà; “when” chỉ lúc trời lạnh.
Mẹ tôi làm vườn ở ngoài trời.|My mother gardens outdoors.|“Outdoors” nghĩa là ngoài trời; “gardens” là làm vườn.
Nước ở trong chai.|The water is in the bottle.|“In the bottle” chỉ nước bên trong chai.
Chai nước ở ngoài cặp.|The water bottle is outside the schoolbag.|“Outside” chỉ chai không ở trong cặp.
Hãy đặt sách vào trong hộp.|Put the books in the box.|“Put ... in” là đặt vật vào bên trong.
Hãy lấy sách ra khỏi hộp.|Take the books out of the box.|“Out of” chỉ chuyển động từ trong ra ngoài.
Người bán đang ở trong cửa hàng.|The shop assistant is inside the store.|“Inside the store” chỉ người ở bên trong cửa hàng.
Khách hàng đang chờ ngoài cửa.|The customer is waiting outside the door.|“Outside the door” chỉ vị trí bên ngoài cửa.
''',
    "a1-19-02": '''
Quyển sách ở trên bàn.|The book is on the table.|“On” chỉ vật nằm trên bề mặt bàn.
Chiếc cặp ở dưới bàn.|The schoolbag is under the table.|“Under” nghĩa là ở phía dưới bàn.
Chiếc đèn ở trên kệ.|The lamp is on the shelf.|“On the shelf” chỉ vị trí trên mặt kệ.
Đôi giày ở dưới giường.|The shoes are under the bed.|“Shoes” số nhiều đi với “are”; “under” là dưới.
Con mèo đang ngủ trên ghế sofa.|The cat is sleeping on the sofa.|“Is sleeping” chỉ hành động đang diễn ra; “on” chỉ vị trí.
Quả bóng ở dưới ghế sofa.|The ball is under the sofa.|“Under the sofa” chỉ quả bóng ở phía dưới ghế.
Có gì trên bàn?|What is on the table?|“What” hỏi vật; “on the table” chỉ vị trí.
Có một chiếc cốc trên bàn.|There is a cup on the table.|“There is” giới thiệu một vật số ít.
Có gì dưới bàn?|What is under the table?|“Under the table” hỏi vật ở dưới bàn.
Có một đôi dép dưới bàn.|There is a pair of slippers under the table.|“A pair of” chỉ một đôi dép; “under” là dưới.
Tôi treo tranh phía trên giường.|I hang a picture above the bed.|“Above” chỉ vị trí cao hơn, không nhất thiết chạm giường.
Chiếc giường ở dưới bức tranh.|The bed is below the picture.|“Below” chỉ vị trí thấp hơn bức tranh.
Đồng hồ ở phía trên cửa.|The clock is above the door.|“Above the door” là ở phía trên cửa.
Cửa ở dưới đồng hồ.|The door is below the clock.|“Below” nghĩa là nằm thấp hơn.
Mũ của tôi ở trên đầu.|My hat is on my head.|“On my head” là trên đầu tôi; “on” chỉ tiếp xúc.
Tôi đặt mũ xuống dưới ghế.|I put my hat under the chair.|“Put ... under” là đặt vật xuống vị trí dưới ghế.
Chiếc máy bay bay trên những đám mây.|The plane flies above the clouds.|“Above the clouds” chỉ vị trí cao hơn mây.
Những đám mây ở dưới máy bay.|The clouds are below the plane.|“Clouds” số nhiều đi với “are”; “below” là bên dưới.
Hãy để quyển vở trên bàn học.|Put the notebook on the desk.|“Put ... on” là đặt vật lên bề mặt.
Đừng để vở trên sàn.|Don't leave the notebook on the floor.|“On the floor” chỉ vật nằm trên mặt sàn.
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
