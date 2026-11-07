import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-11-09": '''
Tôi sống trong một ngôi nhà nhỏ.|I live in a small house.|“Live in” chỉ nơi ở; “small” đứng trước “house”.
Nhà tôi ở gần trường.|My house is near the school.|“Near” nghĩa là gần; “the school” chỉ ngôi trường đã biết.
Nhà có hai tầng.|The house has two floors.|“Has” đi với chủ ngữ số ít; “two floors” là hai tầng.
Cửa trước màu xanh lá.|The front door is green.|“Front door” là cửa chính phía trước; “is green” nêu màu.
Có một khu vườn nhỏ trước nhà.|There is a small garden in front of the house.|“There is” giới thiệu một khu vườn; “in front of” chỉ phía trước.
Bố tôi trồng hoa trong vườn.|My father grows flowers in the garden.|“Grows” đi với chủ ngữ số ít; “in” chỉ trong vườn.
Phòng khách ở tầng dưới.|The living room is downstairs.|“Downstairs” chỉ ở tầng dưới.
Gia đình tôi ngồi cùng nhau ở đó.|My family sits there together.|“There” thay cho phòng khách; “together” là cùng nhau.
Nhà bếp ở cạnh phòng khách.|The kitchen is next to the living room.|“Next to” chỉ vị trí bên cạnh.
Chúng tôi ăn trong bếp.|We eat in the kitchen.|“In the kitchen” chỉ nơi ăn.
Có một phòng tắm ở tầng dưới.|There is a bathroom downstairs.|“There is” nói có một phòng; “downstairs” chỉ tầng dưới.
Hai phòng ngủ ở tầng trên.|The two bedrooms are upstairs.|“Two bedrooms” số nhiều đi với “are”.
Phòng ngủ của tôi ở bên trái.|My bedroom is on the left.|“On the left” chỉ vị trí bên trái.
Phòng của bố mẹ tôi ở bên phải.|My parents' room is on the right.|“Parents'” chỉ sở hữu của cả bố mẹ; “on the right” là bên phải.
Tôi có một chiếc bàn học trong phòng.|I have a desk in my room.|“In my room” chỉ vị trí của bàn học.
Nhà chúng tôi cũng có một nhà để xe.|Our house also has a garage.|“Also” bổ sung tiện ích; “garage” là nhà để xe.
Xe đạp của tôi ở trong nhà để xe.|My bicycle is in the garage.|“In” chỉ xe ở bên trong nhà để xe.
Nhà tôi không lớn nhưng ấm cúng.|My house isn't big, but it's cozy.|“But” nối hai ý đối lập; “cozy” là ấm cúng.
Bạn bè tôi thích đến chơi nhà.|My friends like visiting my house.|“Like visiting” diễn tả sở thích đến thăm.
Tôi rất yêu ngôi nhà của mình.|I love my home very much.|“Home” nhấn mạnh nơi gắn bó; “very much” tăng mức độ yêu thích.
''',
    "a1-11-10": '''
Hãy vẽ sơ đồ nhà của bạn.|Draw a plan of your house.|“Draw” là vẽ; “a plan” là sơ đồ mặt bằng.
Đầu tiên, hãy vẽ cửa trước.|First, draw the front door.|“First” chỉ bước đầu tiên; “front door” là cửa trước.
Phòng khách ở ngay sau cửa.|The living room is just behind the door.|“Just behind” nghĩa là ngay phía sau.
Hãy vẽ phòng khách ở đây.|Draw the living room here.|“Here” chỉ vị trí được chỉ trên sơ đồ.
Nhà bếp ở bên phải phòng khách.|The kitchen is to the right of the living room.|“To the right of” chỉ vị trí bên phải.
Hãy đặt nhà bếp cạnh phòng khách.|Put the kitchen next to the living room.|“Next to” chỉ hai phòng kề nhau trên sơ đồ.
Phòng ăn ở giữa bếp và phòng khách.|The dining room is between the kitchen and the living room.|“Between” chỉ ở giữa hai phòng.
Hãy vẽ một cửa nối hai phòng.|Draw a door between the two rooms.|“Between the two rooms” chỉ cửa nằm giữa hai phòng.
Phòng tắm ở cuối hành lang.|The bathroom is at the end of the hallway.|“At the end of” chỉ vị trí cuối hành lang.
Hành lang dẫn đến phòng ngủ.|The hallway leads to the bedroom.|“Leads to” nghĩa là dẫn tới.
Phòng ngủ của tôi ở bên trái hành lang.|My bedroom is to the left of the hallway.|“To the left of” chỉ vị trí bên trái.
Phòng ngủ của bố mẹ ở đối diện.|My parents' bedroom is opposite mine.|“Opposite mine” nghĩa là đối diện phòng ngủ của tôi.
Hãy vẽ một cửa sổ trong phòng tôi.|Draw a window in my room.|“A window” chỉ một cửa sổ; “in my room” nêu phòng.
Cửa sổ hướng ra khu vườn.|The window faces the garden.|“Faces” diễn tả hướng nhìn ra.
Nhà để xe ở sau nhà.|The garage is behind the house.|“Behind” chỉ vị trí phía sau nhà.
Hãy vẽ nhà để xe ở góc dưới.|Draw the garage in the bottom corner.|“In the bottom corner” chỉ góc dưới trên sơ đồ.
Khu vườn ở trước nhà.|The garden is in front of the house.|“In front of” nghĩa là phía trước.
Hãy viết tên từng phòng.|Write the name of each room.|“Each room” là từng phòng; “write the name” là ghi tên.
Sơ đồ này có sáu phòng.|This plan shows six rooms.|“Shows” nghĩa là thể hiện; “six rooms” là sáu phòng.
Bây giờ hãy mô tả sơ đồ của bạn.|Now describe your plan.|“Describe” là mô tả; “now” chỉ bước tiếp theo.
''',
    "a1-11-11": '''
Tôi nghe thấy từ “kitchen”.|I hear the word “kitchen”.|“The word” giới thiệu từ được nghe; “kitchen” là nhà bếp.
Người nói đang ở trong bếp.|The speaker is in the kitchen.|“In” chỉ người ở bên trong phòng.
Tôi nghe thấy từ “bedroom”.|I hear the word “bedroom”.|“Bedroom” nghĩa là phòng ngủ.
Em gái đang ở trong phòng ngủ.|The younger sister is in the bedroom.|“Is” đi với chủ ngữ số ít; “in” chỉ trong phòng.
Tôi nghe thấy cụm “living room”.|I hear the phrase “living room”.|“Phrase” là cụm từ; “living room” là phòng khách.
Bố đang ngồi trong phòng khách.|The father is sitting in the living room.|“Is sitting” chỉ hành động đang diễn ra.
Tôi nghe thấy từ “bathroom”.|I hear the word “bathroom”.|“Bathroom” là phòng tắm.
Mẹ đang ở trong phòng tắm.|The mother is in the bathroom.|“In the bathroom” chỉ vị trí của mẹ.
Người nói nhắc đến phòng ăn.|The speaker mentions the dining room.|“Mentions” là nhắc đến; “dining room” là phòng ăn.
Ông đang ở trong phòng ăn.|The grandfather is in the dining room.|“Grandfather” là ông; “in” chỉ vị trí trong phòng.
Tôi nghe thấy từ “garage”.|I hear the word “garage”.|“Garage” là nhà để xe.
Anh trai đang ở trong nhà để xe.|The older brother is in the garage.|“Older brother” là anh trai; “in” chỉ bên trong.
Tôi nghe thấy từ “garden”.|I hear the word “garden”.|“Garden” nghĩa là khu vườn.
Bà đang ở ngoài vườn.|The grandmother is in the garden.|“In the garden” chỉ vị trí ngoài vườn.
Người nói hỏi: “Ai đang ở nhà?”|The speaker asks, “Who is at home?”|“Who” hỏi người; “asks” giới thiệu câu hỏi được nghe.
Chị gái đang ở nhà.|The older sister is at home.|“At home” nghĩa là ở nhà.
Tôi nghe thấy câu: “Con mèo ở trong bếp.”|I hear the sentence, “The cat is in the kitchen.”|“The sentence” giới thiệu cả câu được nghe; “in” chỉ vị trí.
Con mèo ở phòng nào?|Which room is the cat in?|“Which room” hỏi chọn phòng; giới từ “in” đứng cuối câu hỏi tự nhiên.
Con mèo ở trong bếp.|The cat is in the kitchen.|“In the kitchen” trả lời câu hỏi về vị trí.
Hãy chọn hình có bố ở phòng khách.|Choose the picture with the father in the living room.|“With” chỉ đặc điểm của hình cần chọn.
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
