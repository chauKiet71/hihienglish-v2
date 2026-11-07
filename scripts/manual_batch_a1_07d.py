import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-07-09": '''
Quả chuối chín thường màu vàng.|A ripe banana is usually yellow.|“Usually” chỉ điều thường gặp; “yellow” là tính từ sau “is”.
Lá cây thường màu xanh lá.|Leaves are usually green.|“Leaves” là số nhiều của “leaf” nên dùng “are”.
Bầu trời ban ngày thường màu xanh dương.|The daytime sky is usually blue.|“Usually” đứng sau “is”; “blue” mô tả bầu trời.
Cỏ thường màu xanh lá.|Grass is usually green.|“Grass” là danh từ không đếm được khi nói chung nên dùng “is”.
Than thường màu đen.|Coal is usually black.|“Coal” là danh từ không đếm được khi nói chung; “black” là màu đen.
Tuyết thường màu trắng.|Snow is usually white.|“Snow” không đếm được trong nghĩa chung nên dùng “is”.
Quả dâu tây chín thường màu đỏ.|A ripe strawberry is usually red.|“Ripe” nghĩa là chín, đứng trước “strawberry”; “red” chỉ màu.
Quả cam thường màu cam.|An orange is usually orange.|“Orange” thứ nhất là danh từ quả cam; thứ hai là tính từ màu cam.
Đất ở đây màu nâu.|The soil here is brown.|“Soil” nói chung là danh từ không đếm được nên dùng “is”.
Chanh này màu xanh lá.|This lime is green.|“This lime” là một quả chanh xanh cụ thể; “green” đứng sau “is”.
Tôi có một quả táo xanh.|I have a green apple.|Tính từ màu “green” đứng trước danh từ “apple”.
Áo đồng phục của chúng tôi màu trắng.|Our uniforms are white.|“Uniforms” số nhiều nên dùng “are”; “our” chỉ của chúng tôi.
Chiếc xe buýt này màu vàng.|This bus is yellow.|“This bus” số ít đi với “is”; “yellow” là màu vàng.
Bút mực của tôi màu xanh dương.|My pen is blue.|“My pen” số ít dùng “is”; “blue” mô tả màu.
Gạch này màu đỏ.|This brick is red.|“This brick” chỉ viên gạch cụ thể; “red” đứng sau “is”.
Hòn đá này màu xám.|This stone is grey.|“Grey” là cách viết Anh-Anh cho màu xám; “stone” số ít dùng “is”.
Bông hoa này màu tím.|This flower is purple.|“Purple” là tính từ màu sắc đứng sau “is”.
Chiếc cốc này màu hồng.|This cup is pink.|“This cup” số ít nên đi với “is”; “pink” là màu hồng.
Vật nào có màu giống bầu trời?|Which object is the same color as the sky?|“The same color as” diễn tả hai thứ cùng màu.
Cây bút xanh có màu giống bầu trời.|The blue pen is the same color as the sky.|“Blue” đứng trước “pen”; “the same color as” nối hai vật cùng màu.
''',
    "a1-07-10": '''
Trong tranh có một ngôi nhà.|There is a house in the picture.|“There is” giới thiệu một vật; “in the picture” nêu bối cảnh.
Ngôi nhà màu trắng.|The house is white.|“The house” chỉ ngôi nhà vừa nói; “white” là màu trắng.
Mái nhà màu đỏ.|The roof is red.|“The roof” là mái nhà xác định trong tranh; “red” đứng sau “is”.
Cửa ra vào màu xanh dương.|The door is blue.|“The door” số ít nên đi với “is”; “blue” chỉ màu.
Có hai cửa sổ hình vuông.|There are two square windows.|“There are” dùng với số nhiều; “square” đứng trước “windows”.
Bên trái nhà có một cái cây.|There is a tree to the left of the house.|“To the left of” chỉ vị trí bên trái của nhà.
Lá cây màu xanh lá.|The leaves are green.|“Leaves” số nhiều nên đi với “are”.
Bên phải nhà có một chiếc xe.|There is a car to the right of the house.|“To the right of” chỉ vị trí bên phải.
Chiếc xe màu vàng.|The car is yellow.|“The car” chỉ xe đã nhắc; “yellow” mô tả màu.
Trên trời có một mặt trời hình tròn.|There is a round sun in the sky.|“Round” đứng trước “sun”; “in the sky” nêu vị trí.
Mặt trời màu cam.|The sun is orange.|“Orange” ở đây là tính từ màu sắc đứng sau “is”.
Có ba đám mây trắng.|There are three white clouds.|“There are” đi với số nhiều; “white” đứng trước “clouds”.
Dưới cái cây có một con mèo.|There is a cat under the tree.|“Under” chỉ vị trí phía dưới; “there is” giới thiệu một con mèo.
Con mèo màu đen.|The cat is black.|“The cat” chỉ con mèo vừa nhắc; “black” là màu đen.
Có một quả bóng cạnh con mèo.|There is a ball next to the cat.|“Next to” nghĩa là ngay bên cạnh; “a ball” là một quả bóng.
Quả bóng màu hồng.|The ball is pink.|“The ball” là quả bóng đã nhắc; “pink” đứng sau “is”.
Bạn thấy bao nhiêu người trong tranh?|How many people do you see in the picture?|“How many” hỏi số lượng; “do” tạo câu hỏi với “you”.
Tôi thấy hai người.|I see two people.|“People” là danh từ số nhiều sau “two”.
Một người đứng trước nhà.|One person is standing in front of the house.|“In front of” chỉ vị trí phía trước; “is standing” mô tả hành động trong tranh.
Người kia đứng cạnh xe.|The other person is standing next to the car.|“The other person” chỉ người còn lại; “next to” là bên cạnh.
''',
    "a1-07-11": '''
Tôi nghe thấy từ “red”.|I hear the word “red”.|“Hear” nói từ được nghe; “red” là màu đỏ.
Hãy chọn màu đỏ.|Choose red.|Câu mệnh lệnh bắt đầu bằng “Choose”; tên màu có thể đứng một mình.
Người nói vừa nhắc đến màu xanh dương.|The speaker mentioned blue.|“Mentioned” là quá khứ của “mention”; “blue” là màu được nhắc.
Tôi chọn cây bút xanh dương.|I choose the blue pen.|“Blue” đứng trước “pen” để xác định cây bút.
Màu đó là xanh lá hay xanh dương?|Is that color green or blue?|“Or” đưa ra hai lựa chọn; câu hỏi với “be” bắt đầu bằng “is”.
Đó là màu xanh lá.|That color is green.|“That color” số ít đi với “is”; “green” là xanh lá.
Tôi nghe thấy từ “light”.|I hear the word “light”.|“Light” có thể chỉ màu nhạt khi đứng trước tên màu.
Người nói muốn màu hồng nhạt.|The speaker wants light pink.|“Wants” đi với chủ ngữ số ít; “light pink” là hồng nhạt.
Tôi nghe thấy từ “dark”.|I hear the word “dark”.|“Dark” đứng trước tên màu để chỉ sắc đậm hoặc tối.
Người nói muốn màu xanh đậm.|The speaker wants dark blue.|“Dark blue” chỉ xanh dương đậm; “wants” đi với “the speaker”.
Hai màu đó có giống nhau không?|Are those two colors the same?|“Those two colors” số nhiều nên dùng “are”.
Không, màu thứ hai đậm hơn.|No, the second color is darker.|“Second” là số thứ tự; “darker” là so sánh hơn.
Tôi nghe thấy “white”, không phải “yellow”.|I heard “white”, not “yellow”.|“Heard” là quá khứ của “hear”; “not” sửa màu bị nghe nhầm.
Xin hãy nói lại màu cuối.|Please say the last color again.|“Again” yêu cầu lặp lại; “please” làm lời nhờ lịch sự.
Màu cuối là màu tím.|The last color is purple.|“The last color” là chủ ngữ số ít nên dùng “is”.
Hãy nhìn vào hai chiếc áo.|Look at the two shirts.|“Look” đi với giới từ “at”; “two shirts” là số nhiều.
Chiếc áo bên trái sáng màu hơn.|The shirt on the left is lighter.|“Lighter” là so sánh hơn về sắc độ; “on the left” xác định áo.
Chiếc áo bên phải đậm màu hơn.|The shirt on the right is darker.|“Darker” diễn tả sắc độ đậm hơn; “on the right” xác định áo.
Tôi chọn hình tròn màu vàng nhạt.|I choose the light yellow circle.|“Light yellow” đứng trước “circle” để xác định hình.
Tôi đã nghe đúng màu.|I heard the correct color.|“Heard” là quá khứ của “hear”; “correct” đứng trước “color”.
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
