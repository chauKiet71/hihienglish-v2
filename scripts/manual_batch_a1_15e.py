import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-15-12": '''
Hãy đọc tấm thẻ của Mai.|Read Mai's card.|“Mai's” chỉ thẻ của Mai; “read” là đọc.
Thẻ ghi: “Tôi thích bơi.”|The card says, “I like swimming.”|“Says” dẫn nội dung thẻ; “like swimming” nói sở thích.
Mai thích môn thể thao nào?|Which sport does Mai like?|“Which sport” hỏi chọn môn; sau “does” dùng “like”.
Mai thích bơi.|Mai likes swimming.|“Likes” đi với Mai số ít; “swimming” là bơi.
Hãy xem hình hồ bơi.|Look at the picture of the pool.|“Picture of” chỉ hình về hồ bơi.
Đó là nơi Mai tập bơi.|That's where Mai practices swimming.|“Where” chỉ địa điểm; “practices swimming” là tập bơi.
Đọc thẻ thứ hai của Bình.|Read Binh's second card.|“Second” là thứ hai; “Binh's” chỉ sở hữu.
Bình thích chơi bóng rổ.|Binh likes playing basketball.|“Likes playing” diễn tả sở thích chơi môn thể thao.
Bình có thích bóng đá không?|Does Binh like soccer?|“Does” hỏi sở thích của chủ ngữ số ít.
Không, thẻ không ghi bóng đá.|No, the card doesn't mention soccer.|“Doesn't mention” nghĩa là không nhắc đến.
Hãy chọn hình có quả bóng rổ.|Choose the picture with the basketball.|“With” chỉ hình có vật được nhắc đến.
Quả bóng rổ ở cạnh rổ.|The basketball is next to the hoop.|“Next to” nghĩa là bên cạnh; “hoop” là rổ bóng.
Hãy đọc đoạn văn về An.|Read the passage about An.|“Passage” là đoạn văn; “about” nêu người được nói đến.
Sở thích của An là đạp xe.|An's hobby is cycling.|“An's” chỉ sở hữu; “cycling” là đạp xe.
An đội gì khi đạp xe?|What does An wear when cycling?|“What” hỏi đồ dùng; sau “does” dùng “wear”.
An đội mũ bảo hiểm.|An wears a helmet.|“Wears” đi với chủ ngữ số ít; “helmet” là mũ bảo hiểm.
Hãy tìm tên hai môn thể thao trong bài.|Find the names of two sports in the text.|“Names of” chỉ tên của các môn; “in the text” nêu nơi tìm.
Hai môn đó là bơi và bóng rổ.|The two sports are swimming and basketball.|“Two sports” số nhiều đi với “are”.
Ai thích đạp xe?|Who likes cycling?|“Who” hỏi người; “likes cycling” hỏi sở thích.
An là người thích đạp xe.|An is the one who likes cycling.|“The one who” xác định người có sở thích được hỏi.
''',
    "a1-15-13": '''
Bạn chơi môn thể thao nào?|What sport do you play?|“What sport” hỏi môn; “do you play” hỏi thói quen.
Tôi chơi bóng đá.|I play soccer.|“Play soccer” là chơi bóng đá.
Bạn chơi ở đâu?|Where do you play?|“Where” hỏi địa điểm; “do” tạo câu hỏi hiện tại đơn.
Tôi chơi ở sân trường.|I play on the school field.|“On the field” chỉ vị trí trên sân.
Bạn chơi bóng đá với ai?|Who do you play soccer with?|“Who ... with” hỏi người cùng chơi; giới từ “with” ở cuối câu tự nhiên.
Tôi chơi với các bạn cùng lớp.|I play with my classmates.|“With my classmates” chỉ người cùng chơi.
Còn bạn chơi môn gì?|And what sport do you play?|“And” chuyển lượt hỏi sang người đối thoại.
Tôi chơi cầu lông.|I play badminton.|“Play badminton” là chơi cầu lông.
Bạn chơi cầu lông ở đâu?|Where do you play badminton?|“Where” hỏi nơi chơi cầu lông.
Tôi chơi trong nhà thi đấu.|I play in the sports hall.|“In the sports hall” chỉ trong nhà thi đấu.
Bạn có chơi môn thể thao nào khác không?|Do you play any other sports?|“Any other sports” hỏi thêm môn khác trong câu hỏi.
Có, tôi cũng bơi.|Yes, I also swim.|“Also” nghĩa là cũng; “swim” là bơi.
Bạn bơi ở hồ nào?|Which pool do you swim at?|“Which pool” hỏi hồ cụ thể; “at” ở cuối câu hỏi tự nhiên.
Tôi bơi ở hồ gần công viên.|I swim at the pool near the park.|“Near the park” xác định hồ bơi nào.
Chúng ta có thể cùng chạy bộ không?|Can we go running together?|“Can we” hỏi khả năng hoặc đề nghị; “together” là cùng nhau.
Được, có đường chạy quanh hồ.|Sure, there's a path around the lake.|“There's” nói có một đường; “around” là quanh.
Bạn chạy bộ vào lúc nào?|When do you go running?|“When” hỏi thời gian; “go running” là đi chạy bộ.
Tôi chạy vào sáng Chủ nhật.|I run on Sunday mornings.|“On Sunday mornings” chỉ các sáng Chủ nhật.
Tôi sẽ gặp bạn ở cổng công viên.|I'll meet you at the park gate.|“I'll” nói kế hoạch; “at” chỉ nơi gặp.
Tôi sẽ mang nước cho cả hai.|I'll bring water for both of us.|“Both of us” nghĩa là cả hai chúng ta.
''',
    "a1-15-14": '''
Hãy viết lời mời chơi bóng đá.|Write an invitation to play soccer.|“Invitation to” là lời mời tham gia hoạt động.
Bạn có muốn chơi bóng đá với tôi không?|Would you like to play soccer with me?|“Would you like to” là lời mời lịch sự.
Chúng ta sẽ chơi ở sân trường.|We'll play on the school field.|“We'll” nói kế hoạch; “on the field” chỉ nơi.
Buổi chơi bắt đầu lúc bốn giờ.|The game starts at four.|“Starts” đi với “the game” số ít; “at four” chỉ giờ.
Hãy viết một lời mời đi bơi.|Write an invitation to go swimming.|“Go swimming” là đi bơi; “invitation” là lời mời.
Bạn có muốn đi bơi vào thứ Bảy không?|Would you like to go swimming on Saturday?|“On Saturday” chỉ ngày; “would you like to” là lời mời.
Tôi có thể đi vào buổi sáng.|I can go in the morning.|Sau “can” dùng “go” nguyên mẫu; “in the morning” chỉ thời gian.
Chúng ta gặp nhau lúc tám giờ.|Let's meet at eight.|“Let's” đề nghị cùng làm; “at eight” chỉ giờ.
Hãy hỏi giờ tập cầu lông.|Ask what time badminton practice starts.|“What time” hỏi giờ; “practice starts” là buổi tập bắt đầu.
Buổi tập cầu lông bắt đầu lúc mấy giờ?|What time does badminton practice start?|Sau “does” dùng động từ nguyên mẫu “start”.
Buổi tập bắt đầu lúc năm giờ.|Practice starts at five.|“At five” chỉ giờ; “starts” đi với “practice” số ít.
Tôi tập vào thứ Ba và thứ Năm.|I practice on Tuesdays and Thursdays.|“On” dùng với ngày trong tuần; dạng số nhiều nói thói quen.
Bạn có rảnh vào thứ Năm không?|Are you free on Thursday?|“Are you free” hỏi có thời gian rảnh không.
Có, tôi muốn tập cùng bạn.|Yes, I'd like to practice with you.|“I'd like to” diễn tả mong muốn lịch sự; “with you” là cùng bạn.
Hãy mang theo vợt của bạn.|Bring your racket.|“Bring” là mang theo; “your racket” là vợt của bạn.
Tôi sẽ đến sân sớm mười phút.|I'll get to the court ten minutes early.|“Ten minutes early” nghĩa là đến sớm mười phút.
Bạn có thể rủ Lan tham gia không?|Can you invite Lan to join us?|“Invite ... to join” là mời ai tham gia.
Lan muốn thử chơi cầu lông.|Lan wants to try badminton.|“Wants to try” là muốn thử một môn thể thao.
Ba chúng ta sẽ tập cùng nhau.|The three of us will practice together.|“The three of us” nghĩa là ba chúng ta; “together” là cùng nhau.
Hãy ghi ngày và giờ tập vào lịch.|Write the practice day and time on the calendar.|“On the calendar” chỉ nơi ghi; “day and time” là ngày và giờ.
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
