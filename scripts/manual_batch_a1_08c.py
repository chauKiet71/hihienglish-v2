import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-08-06": '''
Hãy đứng lên.|Stand up.|“Stand up” là mệnh lệnh ngắn yêu cầu đứng dậy.
Hãy ngồi xuống.|Sit down.|“Sit down” là mệnh lệnh yêu cầu ngồi xuống.
Hãy giơ tay phải.|Raise your right hand.|“Raise” ở đầu là động từ mệnh lệnh; “right” đứng trước “hand”.
Hãy hạ tay xuống.|Put your hand down.|“Put ... down” nghĩa là hạ hoặc đặt xuống.
Hãy chạm vào đầu.|Touch your head.|“Touch” là động từ mệnh lệnh; “your head” là bộ phận của người nghe.
Hãy chỉ vào mũi.|Point to your nose.|“Point to” nghĩa là chỉ vào; “your” chỉ mũi của người nghe.
Hãy nhắm mắt lại.|Close your eyes.|“Eyes” số nhiều vì nói về hai mắt; “close” là mệnh lệnh.
Hãy mở mắt ra.|Open your eyes.|“Open” ở đầu câu là mệnh lệnh; “your eyes” là đôi mắt.
Hãy quay đầu sang trái.|Turn your head to the left.|“To the left” chỉ hướng quay sang trái.
Hãy quay đầu sang phải.|Turn your head to the right.|“To the right” chỉ hướng quay sang phải.
Hãy đưa hai tay lên.|Lift both arms.|“Both arms” chỉ cả hai cánh tay; “lift” nghĩa là nâng lên.
Hãy duỗi cánh tay trái.|Stretch your left arm.|“Stretch” là duỗi; “left” đứng trước “arm”.
Hãy gập đầu gối.|Bend your knees.|“Knees” số nhiều khi nói cả hai đầu gối; “bend” là gập.
Hãy bước một bước về phía trước.|Take one step forward.|“Take one step” nghĩa là bước một bước; “forward” chỉ hướng trước.
Hãy bước một bước về phía sau.|Take one step back.|“Back” ở đây là hướng về phía sau.
Hãy đi bộ chậm thôi.|Walk slowly.|“Slowly” là trạng từ bổ nghĩa cho cách đi bộ.
Hãy chạy tại chỗ.|Run in place.|“In place” nghĩa là tại chỗ; “run” là mệnh lệnh.
Hãy dừng lại.|Stop.|Một động từ nguyên mẫu có thể tạo thành câu mệnh lệnh hoàn chỉnh.
Hãy hít thở chậm.|Breathe slowly.|“Slowly” bổ nghĩa cho động từ “breathe”.
Hãy nghỉ một chút.|Take a short break.|“Take a break” là cụm nghĩa là nghỉ; “short” mô tả thời lượng.
''',
    "a1-08-07": '''
Đây là tay trái của tôi.|This is my left hand.|“Left” đứng trước “hand” để chỉ tay trái.
Đây là tay phải của tôi.|This is my right hand.|“Right” đứng trước “hand” để chỉ tay phải.
Hãy giơ tay trái.|Raise your left hand.|Câu mệnh lệnh bắt đầu bằng “Raise”; “your” chỉ tay của người nghe.
Hãy giơ tay phải.|Raise your right hand.|“Right hand” là tay phải; “raise” nghĩa là giơ lên.
Tôi cầm bút bằng tay phải.|I hold the pen in my right hand.|“In my right hand” nêu tay đang cầm bút.
Tôi cầm sách bằng tay trái.|I hold the book in my left hand.|“In my left hand” nêu tay đang giữ sách.
Tay trái của bạn ở đâu?|Where is your left hand?|“Where” hỏi vị trí; “your left hand” số ít dùng “is”.
Tay trái tôi ở trên bàn.|My left hand is on the desk.|“On” chỉ vị trí trên bàn; “left hand” số ít dùng “is”.
Bạn thuận tay nào?|Which hand do you write with?|“Which hand” hỏi tay thường dùng để viết; “do” tạo câu hỏi với “you”.
Tôi viết bằng tay phải.|I write with my right hand.|“With” chỉ bộ phận hoặc công cụ dùng để viết.
Tôi viết bằng tay trái.|I write with my left hand.|“Left” đứng trước “hand”; “with” chỉ tay dùng để viết.
Bàn chân phải của tôi ở phía trước.|My right foot is in front.|“Foot” là một bàn chân; “in front” chỉ vị trí phía trước.
Bàn chân trái của tôi ở phía sau.|My left foot is behind.|“Behind” nghĩa là ở phía sau; “foot” số ít dùng “is”.
Hãy bước bằng chân trái trước.|Step with your left foot first.|“First” ở cuối câu chỉ thứ tự bước; “with” nêu chân dùng.
Sau đó hãy bước bằng chân phải.|Then step with your right foot.|“Then” nối hành động tiếp theo; “right foot” là bàn chân phải.
Mắt trái của bạn đang nhắm.|Your left eye is closed.|“Closed” là tính từ mô tả mắt đang nhắm; “eye” số ít dùng “is”.
Mắt phải của bạn đang mở.|Your right eye is open.|“Open” là tính từ mô tả mắt đang mở.
Tôi nghe rõ hơn bằng tai trái.|I hear better with my left ear.|“With my left ear” nêu bên tai dùng để nghe; “better” là rõ hơn.
Đầu gối phải của bạn ấy đau.|His right knee hurts.|“Right” đứng trước “knee”; chủ ngữ số ít dùng “hurts”.
Đừng nhầm bên trái với bên phải.|Don't mix up left and right.|“Don't + động từ nguyên mẫu” là mệnh lệnh phủ định; “mix up” là nhầm lẫn.
''',
    "a1-08-08": '''
Đây là bạn tôi, Lan.|This is my friend Lan.|“This is” dùng để giới thiệu người; “my friend” nêu quan hệ.
Lan mười ba tuổi.|Lan is thirteen years old.|Tuổi dùng mẫu “be + số tuổi + years old”.
Bạn ấy khá cao.|She is quite tall.|“Quite” đứng trước tính từ “tall” để chỉ mức độ khá.
Bạn ấy có tóc dài.|She has long hair.|“She” đi với “has”; “long” đứng trước “hair”.
Tóc bạn ấy màu đen.|Her hair is black.|“Hair” thường là danh từ không đếm được nên dùng “is”.
Bạn ấy có mắt nâu.|She has brown eyes.|“Eyes” số nhiều; “brown” đứng trước danh từ.
Lan có khuôn mặt tròn.|Lan has a round face.|“Round” là tính từ đứng trước danh từ “face”.
Bạn ấy đeo kính.|She wears glasses.|“She” làm “wear” thêm “s”; “glasses” là kính đeo mắt.
Hôm nay bạn ấy mặc áo trắng.|She is wearing a white shirt today.|“Is wearing” mô tả trang phục hôm nay; “white” đứng trước “shirt”.
Đây là anh trai bạn ấy, Nam.|This is her older brother, Nam.|“Older brother” là anh trai; dấu phẩy tách tên khỏi quan hệ.
Nam cao hơn Lan.|Nam is taller than Lan.|“Taller than” là dạng so sánh hơn về chiều cao.
Nam có tóc ngắn.|Nam has short hair.|Tên riêng số ít đi với “has”; “short” mô tả tóc.
Mắt Nam màu nâu sẫm.|Nam's eyes are dark brown.|“Nam's” là sở hữu cách; “eyes” số nhiều dùng “are”.
Nam không đeo kính.|Nam doesn't wear glasses.|“Doesn't” phủ định hiện tại đơn với tên riêng số ít; sau đó dùng “wear”.
Anh ấy có một nụ cười lớn.|He has a big smile.|“A big smile” là cụm danh từ số ít; “big” đứng trước “smile”.
Hôm nay anh ấy mặc áo xanh.|He is wearing a blue shirt today.|“Is wearing” nói trang phục đang mặc; “blue” đứng trước “shirt”.
Hai anh em đều có tóc đen.|Both siblings have black hair.|“Both” chỉ hai người; chủ ngữ số nhiều dùng “have”.
Lan thấp hơn Nam.|Lan is shorter than Nam.|“Shorter than” là so sánh hơn về chiều cao.
Tôi dễ nhận ra Lan nhờ chiếc kính.|I recognize Lan by her glasses.|“By her glasses” nêu đặc điểm giúp nhận ra Lan.
Tôi dễ nhận ra Nam nhờ chiếc áo xanh.|I recognize Nam by his blue shirt.|“His” chỉ áo của Nam; “blue” đứng trước “shirt”.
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
