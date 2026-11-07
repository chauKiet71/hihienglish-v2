import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-11-06": '''
Nhà bạn có bao nhiêu phòng?|How many rooms are there in your house?|“How many” hỏi số lượng danh từ đếm được số nhiều “rooms”.
Nhà tôi có năm phòng.|There are five rooms in my house.|“There are” đi với “five rooms” số nhiều.
Có bao nhiêu phòng ngủ?|How many bedrooms are there?|“Bedrooms” là phòng ngủ, số nhiều sau “how many”.
Có hai phòng ngủ.|There are two bedrooms.|“There are” dùng để nói có nhiều hơn một phòng.
Nhà bạn có phòng khách không?|Is there a living room in your house?|“Is there” hỏi sự tồn tại của một phòng số ít.
Có, nhà tôi có một phòng khách.|Yes, there's one living room.|“There's” là “there is”; “one” nhấn mạnh số lượng một.
Có bao nhiêu phòng tắm?|How many bathrooms are there?|“How many” hỏi số phòng tắm đếm được.
Chỉ có một phòng tắm.|There's only one bathroom.|“Only” nhấn mạnh số lượng một.
Nhà bạn có phòng ăn riêng không?|Does your house have a separate dining room?|“Does” tạo câu hỏi với “your house”; “separate” nghĩa là riêng.
Không, chúng tôi ăn trong bếp.|No, we eat in the kitchen.|“In the kitchen” chỉ nơi gia đình ăn.
Nhà bà tôi có sáu phòng.|My grandmother's house has six rooms.|“Grandmother's” chỉ sở hữu; “has” đi với “house”.
Nhà bà có ba phòng ngủ.|Her house has three bedrooms.|“Three” đứng trước danh từ số nhiều “bedrooms”.
Căn hộ của bạn có bao nhiêu phòng?|How many rooms does your apartment have?|Sau “does”, động từ chính giữ dạng “have”.
Căn hộ của tôi có ba phòng.|My apartment has three rooms.|“Has” đi với chủ ngữ số ít “my apartment”.
Có một phòng khách và hai phòng ngủ.|There's a living room and two bedrooms.|“There's” giới thiệu phòng đầu tiên trong danh sách.
Nhà này có bếp không?|Does this house have a kitchen?|“Does this house have” hỏi nhà có phòng bếp hay không.
Có, bếp nằm cạnh phòng khách.|Yes, the kitchen is next to the living room.|“Next to” chỉ vị trí bên cạnh.
Có bao nhiêu phòng ở tầng trên?|How many rooms are upstairs?|“Upstairs” chỉ ở tầng trên; “how many” hỏi số lượng.
Có hai phòng ở tầng trên.|There are two rooms upstairs.|“There are” đi với hai phòng; “upstairs” chỉ vị trí.
Tầng dưới có ba phòng.|There are three rooms downstairs.|“Downstairs” chỉ tầng dưới; “three rooms” là số nhiều.
''',
    "a1-11-07": '''
Đây là căn bếp của chúng tôi.|This is our kitchen.|“Our” chỉ sở hữu của chúng tôi; “kitchen” là căn bếp.
Căn bếp nhỏ nhưng sạch sẽ.|The kitchen is small but clean.|“But” nối hai đặc điểm khác nhau của bếp.
Có một chiếc bàn ở giữa bếp.|There is a table in the middle of the kitchen.|“In the middle of” chỉ ở giữa căn bếp.
Có bốn chiếc ghế quanh bàn.|There are four chairs around the table.|“There are” đi với số nhiều; “around” là xung quanh.
Tủ lạnh ở cạnh cửa.|The refrigerator is next to the door.|“Next to” chỉ vị trí bên cạnh.
Sữa ở trong tủ lạnh.|The milk is in the refrigerator.|“In” chỉ đồ vật ở bên trong tủ lạnh.
Bếp nấu ở cạnh bồn rửa.|The stove is beside the sink.|“Beside” nghĩa là ở cạnh; “sink” là bồn rửa.
Mẹ tôi nấu ăn trên bếp nấu.|My mother cooks on the stove.|“Cooks” đi với chủ ngữ số ít; “on the stove” chỉ nơi nấu.
Tôi rửa bát ở bồn rửa.|I wash the dishes in the sink.|“Wash the dishes” là rửa bát đĩa; “in the sink” chỉ nơi rửa.
Những chiếc cốc ở trong tủ bếp.|The cups are in the kitchen cabinet.|“Cups” số nhiều đi với “are”; “cabinet” là tủ bếp.
Những chiếc đĩa ở trên kệ.|The plates are on the shelf.|“On” chỉ vị trí trên bề mặt kệ.
Có một cửa sổ phía trên bồn rửa.|There is a window above the sink.|“Above” chỉ vị trí cao hơn bồn rửa.
Ánh sáng đi vào qua cửa sổ.|Light comes in through the window.|“Through” chỉ đường ánh sáng đi qua.
Chúng tôi ăn sáng trong bếp.|We have breakfast in the kitchen.|“Have breakfast” là ăn sáng; “in” chỉ nơi ăn.
Bố tôi pha trà trong bếp.|My father makes tea in the kitchen.|“Makes tea” là pha trà; “in the kitchen” chỉ địa điểm.
Trên bàn có một bát trái cây.|There is a bowl of fruit on the table.|“A bowl of” chỉ một bát; “on” chỉ trên bàn.
Tôi đặt táo vào bát.|I put apples in the bowl.|“Put ... in” diễn tả đặt táo vào trong bát.
Chúng tôi giữ căn bếp gọn gàng.|We keep the kitchen tidy.|“Keep ... tidy” nghĩa là giữ cho gọn gàng.
Sau bữa tối, tôi lau bàn.|After dinner, I wipe the table.|“After dinner” chỉ thời gian; “wipe” là lau.
Tôi thích căn bếp sáng sủa này.|I like this bright kitchen.|“Bright” đứng trước “kitchen” để tả căn bếp sáng.
''',
    "a1-11-08": '''
Đây là phòng khách của gia đình tôi.|This is my family's living room.|“Family's” chỉ sở hữu; “living room” là phòng khách.
Phòng khách rộng và sáng.|The living room is large and bright.|“And” nối hai tính từ cùng tả căn phòng.
Có một chiếc ghế sofa màu xanh.|There is a blue sofa.|“There is” giới thiệu một đồ vật; “blue” đứng trước “sofa”.
Ghế sofa ở trước cửa sổ.|The sofa is in front of the window.|“In front of” chỉ vị trí phía trước.
Chúng tôi ngồi trên ghế sofa vào buổi tối.|We sit on the sofa in the evening.|“On the sofa” chỉ vị trí ngồi; “in the evening” chỉ thời gian.
Có một chiếc bàn nhỏ cạnh ghế sofa.|There is a small table beside the sofa.|“Beside” nghĩa là bên cạnh; “small” tả kích thước.
Tôi để sách trên bàn.|I put my books on the table.|“Put ... on” diễn tả đặt sách lên mặt bàn.
Ti vi ở phía đối diện ghế sofa.|The television is opposite the sofa.|“Opposite” nghĩa là ở phía đối diện.
Bố tôi xem tin tức trên ti vi.|My father watches the news on television.|“Watches” đi với chủ ngữ số ít; “the news” là tin tức.
Trên tường có một bức tranh.|There is a picture on the wall.|“On the wall” chỉ tranh treo trên tường.
Bức tranh có nhiều màu.|The picture has many colors.|“Has” đi với chủ ngữ số ít; “many colors” chỉ nhiều màu.
Có một chiếc thảm dưới bàn.|There is a rug under the table.|“Under” chỉ vị trí phía dưới bàn.
Chiếc thảm mềm và ấm.|The rug is soft and warm.|“Soft” và “warm” cùng tả chiếc thảm.
Mẹ tôi đọc sách trong phòng khách.|My mother reads in the living room.|“Reads” đi với chủ ngữ số ít; “in” chỉ trong phòng.
Em trai tôi chơi trên sàn.|My younger brother plays on the floor.|“Plays” đi với chủ ngữ số ít; “on the floor” chỉ trên sàn.
Bạn bè chúng tôi ngồi ở đây khi đến chơi.|Our friends sit here when they visit.|“When they visit” chỉ lúc bạn bè đến chơi.
Phòng khách có hai cửa sổ.|The living room has two windows.|“Has” chỉ phòng có cửa sổ; “windows” số nhiều.
Buổi sáng, nắng chiếu vào phòng.|In the morning, sunlight shines into the room.|“Into” chỉ ánh sáng đi vào trong phòng.
Chúng tôi dọn phòng khách mỗi Chủ nhật.|We clean the living room every Sunday.|“Every Sunday” chỉ thói quen hằng tuần.
Đây là căn phòng cả nhà yêu thích.|This is our family's favorite room.|“Favorite room” là căn phòng được yêu thích nhất.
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
