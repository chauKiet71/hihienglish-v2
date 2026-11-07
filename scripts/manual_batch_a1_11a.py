import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-10-15": '''
Bạn có đói không?|Are you hungry?|Đảo “are” lên trước “you” để hỏi tình trạng.
Có, tôi chưa ăn sáng.|Yes, I haven't had breakfast.|“Haven't had” diễn tả đến giờ vẫn chưa ăn sáng.
Tôi thường ăn trứng và bánh mì vào bữa sáng.|I usually have eggs and bread for breakfast.|“Usually” chỉ thói quen; “for breakfast” nêu bữa ăn.
Hôm nay bạn muốn ăn gì?|What would you like to eat today?|“Would you like to” hỏi mong muốn một cách lịch sự.
Tôi muốn một bát mì.|I'd like a bowl of noodles.|“A bowl of” chỉ một bát; “I'd like” là muốn lịch sự.
Bạn có khát không?|Are you thirsty?|“Thirsty” là khát; đảo “are” để tạo câu hỏi.
Có, cho tôi một cốc nước nhé.|Yes, a glass of water, please.|“A glass of” là một cốc; “please” làm lời yêu cầu lịch sự.
Bữa trưa của bạn thường có món gì?|What do you usually have for lunch?|“Usually” hỏi thói quen; “for lunch” chỉ bữa trưa.
Tôi thường ăn cơm với cá.|I usually have rice with fish.|“With” giới thiệu món cá ăn cùng cơm.
Bạn có ăn rau không?|Do you eat vegetables?|“Do you” hỏi thói quen ở hiện tại đơn.
Có, tôi ăn rau mỗi ngày.|Yes, I eat vegetables every day.|“Every day” chỉ thói quen hằng ngày.
Tôi hơi đói vào buổi chiều.|I get a little hungry in the afternoon.|“Get hungry” là bắt đầu thấy đói; “a little” giảm mức độ.
Bạn thường ăn gì khi đó?|What do you usually eat then?|“Then” chỉ thời điểm vừa nhắc; “usually” hỏi thói quen.
Tôi ăn một quả chuối hoặc một quả táo.|I eat a banana or an apple.|“Or” đưa ra lựa chọn; “an” đứng trước “apple”.
Gia đình bạn ăn tối lúc mấy giờ?|What time does your family have dinner?|“Does” dùng với “your family” số ít; “have dinner” là ăn tối.
Chúng tôi ăn tối lúc bảy giờ.|We have dinner at seven.|“At seven” chỉ giờ ăn cụ thể.
Bữa tối thường có món gì?|What's usually for dinner?|“Usually” hỏi món ăn thường có; “for dinner” chỉ bữa tối.
Chúng tôi thường ăn súp và thịt gà.|We usually have soup and chicken.|“And” nối hai món; “usually” nói tần suất.
Sau bữa tối, tôi không còn đói.|After dinner, I'm not hungry anymore.|“Anymore” trong câu phủ định nghĩa là không còn nữa.
Tôi chỉ cần thêm một ít nước.|I just need a little more water.|“A little more” chỉ thêm một lượng nhỏ; “water” không đếm được.
''',
    "a1-11-01": '''
Đây là nhà của tôi.|This is my house.|“This is” dùng để giới thiệu; “my” chỉ sở hữu.
Nhà tôi có bốn phòng.|My house has four rooms.|“Has” đi với “my house” số ít; “rooms” số nhiều sau số bốn.
Đây là phòng khách.|This is the living room.|“Living room” là phòng khách; “the” chỉ phòng cụ thể.
Chúng tôi ngồi trong phòng khách.|We sit in the living room.|“In” chỉ vị trí bên trong phòng.
Đây là nhà bếp.|This is the kitchen.|“Kitchen” là bếp hoặc phòng bếp.
Mẹ tôi nấu ăn trong bếp.|My mother cooks in the kitchen.|“Cooks” đi với chủ ngữ số ít; “in” chỉ bên trong bếp.
Đây là phòng ngủ của tôi.|This is my bedroom.|“Bedroom” là phòng ngủ; “my” chỉ phòng của tôi.
Tôi ngủ trong phòng ngủ.|I sleep in my bedroom.|“Sleep” là ngủ; “in my bedroom” chỉ địa điểm.
Đây là phòng tắm.|This is the bathroom.|“Bathroom” là phòng tắm; “the” chỉ phòng cụ thể.
Phòng tắm ở cạnh phòng ngủ.|The bathroom is next to the bedroom.|“Next to” nghĩa là ở bên cạnh.
Nhà tôi có một phòng ăn.|My house has a dining room.|“Dining room” là phòng ăn; “a” chỉ một phòng.
Gia đình tôi ăn trong phòng ăn.|My family eats in the dining room.|“Eats” đi với “my family” số ít; “in” chỉ nơi ăn.
Đây là phòng làm việc của bố.|This is my father's study.|Dấu sở hữu trong “father's” chỉ phòng của bố; “study” là phòng làm việc.
Chị tôi học trong phòng học.|My sister studies in the study room.|“Studies” đi với chủ ngữ số ít; “study room” là phòng học.
Nhà để xe ở phía sau nhà.|The garage is behind the house.|“Garage” là nhà để xe; “behind” chỉ phía sau.
Tôi để xe đạp trong nhà để xe.|I keep my bicycle in the garage.|“Keep” là để hoặc cất; “in” chỉ bên trong.
Hành lang nối các phòng.|The hallway connects the rooms.|“Hallway” là hành lang; “connects” là nối.
Cầu thang dẫn lên tầng trên.|The stairs lead upstairs.|“Stairs” là cầu thang, số nhiều nên động từ là “lead”.
Bạn thích phòng nào nhất?|Which room do you like best?|“Which room” hỏi chọn một phòng; “best” chỉ thích nhất.
Tôi thích phòng khách nhất.|I like the living room best.|“Best” nhấn mạnh mức độ thích nhất.
''',
    "a1-11-02": '''
Ai đang ở nhà?|Who is at home?|“Who” hỏi người; “at home” nghĩa là ở nhà.
Mẹ tôi đang ở nhà.|My mother is at home.|Chủ ngữ số ít “my mother” đi với “is”.
Bố tôi đang ở trong bếp.|My father is in the kitchen.|“In the kitchen” chỉ bên trong nhà bếp.
Bố đang nấu bữa tối.|He's cooking dinner.|“Is cooking” chỉ hành động đang diễn ra lúc này.
Chị tôi đang ở phòng khách.|My sister is in the living room.|“In” chỉ vị trí bên trong phòng khách.
Chị ấy đang đọc sách.|She's reading a book.|“Is reading” là hiện tại tiếp diễn; “a book” là một cuốn sách.
Em trai tôi đang ở đâu?|Where is my younger brother?|“Where” hỏi vị trí của người được nhắc.
Em ấy đang ở trong phòng ngủ.|He's in the bedroom.|“He's” là “he is”; “in” chỉ bên trong phòng.
Ông bà tôi đang ở nhà.|My grandparents are at home.|“Grandparents” số nhiều nên dùng “are”.
Ông tôi đang ngồi trong phòng ăn.|My grandfather is sitting in the dining room.|“Is sitting” chỉ hành động đang diễn ra.
Bà tôi đang ở ngoài vườn.|My grandmother is in the garden.|“In the garden” chỉ vị trí ngoài vườn.
Bạn của tôi đang ở cửa trước.|My friend is at the front door.|“At the front door” chỉ vị trí tại cửa trước.
Có ai trong phòng tắm không?|Is anyone in the bathroom?|“Anyone” dùng trong câu hỏi về một người nào đó.
Có, em gái tôi đang ở đó.|Yes, my younger sister is in there.|“In there” nghĩa là ở bên trong nơi vừa nhắc.
Còn bạn đang ở đâu?|And where are you?|“Where are you” hỏi vị trí của người đối thoại.
Tôi đang ở phòng làm việc.|I'm in the study.|“I'm” là “I am”; “study” chỉ phòng làm việc.
Chúng tôi đều đang ở trong nhà.|We're all inside the house.|“All” chỉ toàn bộ chúng tôi; “inside” là bên trong.
Con mèo cũng ở trong nhà.|The cat is inside the house too.|“Too” nghĩa là cũng; “inside” chỉ vị trí bên trong.
Bây giờ không có ai ở ngoài sân.|No one is in the yard now.|“No one” nghĩa là không ai và đi với “is”.
Cả gia đình đang ở nhà tối nay.|The whole family is at home tonight.|“The whole family” chỉ cả nhà và đi với “is”.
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
