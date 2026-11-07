import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-15-06": '''
Bạn chơi bóng đá ở đâu?|Where do you play soccer?|“Where” hỏi địa điểm; “play soccer” là chơi bóng đá.
Tôi chơi bóng đá trên sân trường.|I play soccer on the school field.|“On the field” chỉ địa điểm trên sân.
Em trai tôi chơi ở công viên.|My younger brother plays in the park.|“Plays” đi với chủ ngữ số ít; “in the park” chỉ nơi.
Bạn chơi bóng rổ ở đâu?|Where do you play basketball?|“Where” hỏi nơi chơi; “basketball” là bóng rổ.
Chúng tôi chơi bóng rổ ở sân gần nhà.|We play basketball at a court near home.|“At a court” chỉ sân thể thao; “near home” là gần nhà.
Sân bóng rổ ở sau trường.|The basketball court is behind the school.|“Behind” nghĩa là ở phía sau.
Bạn bơi ở đâu?|Where do you swim?|“Where” hỏi nơi bơi; “do you swim” hỏi thói quen.
Tôi bơi ở hồ bơi công cộng.|I swim at the public pool.|“At the public pool” chỉ địa điểm là hồ bơi công cộng.
Hồ bơi nằm cạnh thư viện.|The pool is next to the library.|“Next to” nghĩa là nằm bên cạnh.
Chị tôi chơi cầu lông trong nhà thi đấu.|My older sister plays badminton in the sports hall.|“In the sports hall” chỉ chơi trong nhà thi đấu.
Bố tôi chơi quần vợt ở sân công viên.|My father plays tennis at the park court.|“At” chỉ sân chơi; “park court” là sân trong công viên.
Tôi chạy bộ quanh hồ.|I run around the lake.|“Around the lake” chỉ đường chạy quanh hồ.
Bạn chạy bộ trong nhà hay ngoài trời?|Do you run indoors or outdoors?|“Indoors or outdoors” đưa ra hai nơi chạy.
Tôi chạy ngoài trời khi trời mát.|I run outdoors when it's cool.|“Outdoors” là ngoài trời; “when” chỉ lúc thời tiết mát.
Chúng tôi đạp xe trên đường dành cho xe đạp.|We cycle on the bike path.|“On the bike path” chỉ đường dành cho xe đạp.
Em gái tôi tập nhảy ở phòng tập.|My younger sister practices dancing at the studio.|“At the studio” chỉ nơi tập nhảy.
Bạn chơi bóng bàn ở nhà không?|Do you play table tennis at home?|“At home” là ở nhà; “do you” hỏi thói quen.
Có, bàn bóng bàn ở trong nhà để xe.|Yes, the table tennis table is in the garage.|“In the garage” chỉ vị trí bên trong nhà để xe.
Chúng tôi chỉ chơi trong khu vực an toàn.|We only play in safe areas.|“Only” giới hạn nơi chơi; “safe areas” là khu vực an toàn.
Sân thể thao yêu thích của tôi ở gần nhà.|My favorite sports field is near my home.|“Favorite” chỉ yêu thích nhất; “near” nghĩa là gần.
''',
    "a1-15-07": '''
Bạn có muốn chơi bóng đá với tôi không?|Would you like to play soccer with me?|“Would you like to” là lời mời lịch sự; “with me” là cùng tôi.
Có, tôi rất muốn.|Yes, I'd love to.|“I'd love to” là cách nhận lời nhiệt tình.
Chúng ta gặp nhau ở sân trường nhé.|Let's meet on the school field.|“Let's” rủ cùng làm; “on the field” chỉ địa điểm.
Bạn có rảnh sau giờ học không?|Are you free after school?|“Are you free” hỏi có thời gian rảnh không.
Có, tôi rảnh lúc bốn giờ.|Yes, I'm free at four.|“At four” chỉ giờ rảnh cụ thể.
Hãy chơi bóng rổ lúc đó.|Let's play basketball then.|“Then” chỉ thời điểm vừa nhắc; “let's” là lời rủ.
Bạn muốn đi bơi cùng chúng tôi không?|Do you want to go swimming with us?|“Go swimming” là đi bơi; “with us” là cùng chúng tôi.
Xin lỗi, hôm nay tôi bận.|Sorry, I'm busy today.|“Sorry” mở đầu lời từ chối lịch sự; “busy” là bận.
Bạn có thể đi vào ngày mai không?|Can you come tomorrow?|“Can you come” hỏi khả năng tham gia; “tomorrow” là ngày mai.
Ngày mai tôi có thể đi.|I can come tomorrow.|“Can” diễn tả có thể tham gia; sau nó dùng “come” nguyên mẫu.
Mời bạn tham gia đội của chúng tôi.|Please join our team.|“Join our team” là tham gia đội; “please” làm lời mời lịch sự.
Cảm ơn, tôi rất vui được tham gia.|Thanks, I'm happy to join.|“Happy to join” là vui khi tham gia.
Chúng tôi cần thêm một người chơi.|We need one more player.|“One more” nghĩa là thêm một; “player” là người chơi.
Bạn có muốn chơi cầu lông không?|Would you like to play badminton?|“Would you like to” là lời mời; “play badminton” là chơi cầu lông.
Tôi chưa biết chơi giỏi.|I'm not very good at it yet.|“Good at” là giỏi một việc; “yet” nghĩa là chưa tới lúc này.
Không sao, chúng tôi sẽ chỉ bạn.|That's okay. We'll show you how.|“Show you how” nghĩa là chỉ cho bạn cách làm.
Hãy mang vợt của bạn theo.|Bring your racket.|“Bring” là mang theo; “racket” là vợt.
Chúng ta bắt đầu lúc năm giờ.|We'll start at five.|“We'll” nói kế hoạch; “at five” chỉ giờ.
Hẹn gặp bạn ở sân.|See you at the court.|“See you” là lời hẹn; “at the court” chỉ nơi gặp.
Tôi mong được chơi cùng mọi người.|I'm looking forward to playing with everyone.|“Look forward to” đi với dạng “-ing”: “playing”.
''',
    "a1-15-08": '''
Bạn tập bóng đá khi nào?|When do you practice soccer?|“When” hỏi thời gian; “practice soccer” là tập bóng đá.
Tôi tập vào thứ Hai và thứ Năm.|I practice on Mondays and Thursdays.|“On” đứng trước ngày trong tuần; dạng số nhiều chỉ thói quen.
Buổi tập bắt đầu lúc mấy giờ?|What time does practice start?|“What time” hỏi giờ; “practice” là buổi tập.
Buổi tập bắt đầu lúc bốn giờ.|Practice starts at four.|“Starts” đi với chủ ngữ số ít; “at four” chỉ giờ.
Em gái tôi bơi vào sáng thứ Bảy.|My younger sister swims on Saturday mornings.|“On Saturday mornings” chỉ các sáng thứ Bảy.
Em ấy đến hồ bơi lúc tám giờ.|She gets to the pool at eight.|“Gets to” nghĩa là đến; “at eight” chỉ giờ.
Bố tôi chạy bộ mỗi sáng.|My father runs every morning.|“Every morning” chỉ thói quen mỗi sáng.
Bố chạy trước khi đi làm.|He runs before work.|“Before work” là trước giờ làm việc.
Chúng tôi chơi cầu lông sau giờ học.|We play badminton after school.|“After school” chỉ thời gian sau giờ học.
Chúng tôi tập trong một giờ.|We practice for an hour.|“For an hour” chỉ thời lượng một giờ.
Bạn chơi bóng rổ bao lâu một lần?|How often do you play basketball?|“How often” hỏi tần suất.
Tôi chơi ba lần một tuần.|I play three times a week.|“Three times a week” nghĩa là ba lần mỗi tuần.
Chị tôi tập nhảy vào buổi tối.|My older sister practices dancing in the evening.|“Practices dancing” là tập nhảy; “in the evening” chỉ buổi tối.
Chị ấy không tập vào Chủ nhật.|She doesn't practice on Sundays.|Sau “doesn't” dùng động từ nguyên mẫu “practice”.
Tôi đạp xe vào cuối tuần.|I cycle on weekends.|“On weekends” chỉ các ngày cuối tuần.
Nếu trời mưa, tôi tập trong nhà.|If it rains, I practice indoors.|“If” nêu điều kiện; “indoors” là trong nhà.
Mùa hè chúng tôi bơi thường xuyên hơn.|We swim more often in summer.|“More often” là thường xuyên hơn; “in summer” chỉ mùa.
Hãy xem lịch tập của đội.|Check the team's practice schedule.|“Team's” chỉ sở hữu; “practice schedule” là lịch tập.
Trận đấu diễn ra vào thứ Sáu.|The game is on Friday.|“On Friday” chỉ ngày trận đấu.
Tôi sẽ đến sớm mười phút.|I'll arrive ten minutes early.|“Ten minutes early” nghĩa là đến trước giờ mười phút.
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
