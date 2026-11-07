import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-15-03": '''
Sở thích của bạn là gì?|What is your hobby?|“What” hỏi tên sở thích; “your hobby” là sở thích của bạn.
Tôi thích đọc sách.|I like reading.|“Like reading” diễn tả sở thích đọc sách.
Bạn thích đọc loại sách nào?|What kind of books do you like?|“What kind of” hỏi loại sách; “books” số nhiều nói chung.
Tôi thích truyện về động vật.|I like stories about animals.|“About animals” nêu chủ đề của truyện.
Bạn có thích vẽ tranh không?|Do you like drawing?|“Do you like” hỏi sở thích; “drawing” là vẽ.
Có, tôi thường vẽ vào cuối tuần.|Yes, I often draw on weekends.|“Often” chỉ tần suất; “on weekends” chỉ cuối tuần.
Bạn thích làm gì sau giờ học?|What do you like doing after school?|“Like doing” hỏi hoạt động yêu thích; “after school” chỉ thời gian.
Tôi thích chơi với bạn bè.|I like playing with my friends.|“With my friends” chỉ người cùng chơi.
Bạn có thích nghe nhạc không?|Do you like listening to music?|“Listen to music” là nghe nhạc; “do you like” hỏi sở thích.
Có, tôi nghe nhạc mỗi ngày.|Yes, I listen to music every day.|“Every day” chỉ tần suất hằng ngày.
Bạn thích môn thể thao nào?|Which sport do you like?|“Which sport” hỏi chọn một môn thể thao.
Tôi thích bơi.|I like swimming.|“Swimming” là bơi; sau “like” có thể dùng dạng “-ing”.
Em gái bạn thích làm gì?|What does your younger sister like doing?|Sau “does” dùng “like” nguyên dạng; “doing” là làm.
Em ấy thích nhảy múa.|She likes dancing.|“Likes” đi với “she” số ít; “dancing” là nhảy múa.
Bố bạn có sở thích gì?|What does your father do for fun?|“Do for fun” hỏi hoạt động làm để giải trí.
Bố tôi thích làm vườn.|My father likes gardening.|“Gardening” là làm vườn; “likes” đi với “father”.
Bạn thường dành bao lâu để đọc sách?|How long do you usually read?|“How long” hỏi thời lượng; “usually” hỏi thói quen.
Tôi đọc khoảng ba mươi phút.|I read for about thirty minutes.|“For about thirty minutes” chỉ khoảng thời lượng.
Bạn muốn thử sở thích mới không?|Would you like to try a new hobby?|“Would you like to” là lời hỏi lịch sự về mong muốn.
Có, tôi muốn học chơi cờ.|Yes, I'd like to learn to play chess.|“Learn to play” nghĩa là học chơi; “chess” là cờ vua.
''',
    "a1-15-04": '''
Đây là bóng đá.|This is soccer.|“Soccer” là bóng đá trong tiếng Anh Mỹ.
Chúng tôi chơi bóng đá trên sân.|We play soccer on the field.|“Play soccer” là chơi bóng đá; “on the field” chỉ sân.
Đây là bóng rổ.|This is basketball.|“Basketball” là bóng rổ.
Bóng rổ dùng một quả bóng lớn.|Basketball uses a large ball.|“Uses” đi với tên môn số ít; “large ball” là bóng lớn.
Đây là bóng chuyền.|This is volleyball.|“Volleyball” là bóng chuyền.
Hai đội chơi bóng chuyền.|Two teams play volleyball.|“Two teams” số nhiều nên dùng “play”.
Đây là quần vợt.|This is tennis.|“Tennis” là quần vợt.
Người chơi quần vợt dùng vợt.|Tennis players use rackets.|“Rackets” là vợt; “players” số nhiều đi với “use”.
Đây là cầu lông.|This is badminton.|“Badminton” là cầu lông.
Tôi chơi cầu lông trong nhà thi đấu.|I play badminton in the sports hall.|“In the sports hall” chỉ địa điểm chơi trong nhà.
Đây là bóng bàn.|This is table tennis.|“Table tennis” là bóng bàn.
Bóng bàn có một chiếc bàn nhỏ.|Table tennis uses a small table.|“Uses” nói môn này dùng bàn; “small” tả kích thước.
Đây là bơi lội.|This is swimming.|“Swimming” là môn bơi lội.
Chúng tôi bơi trong hồ bơi.|We swim in the pool.|“Swim” là bơi; “in the pool” chỉ nơi bơi.
Đây là chạy bộ.|This is running.|“Running” là chạy bộ như một môn vận động.
Tôi chạy trong công viên.|I run in the park.|“Run” là chạy; “in the park” chỉ địa điểm.
Đây là đạp xe.|This is cycling.|“Cycling” là đạp xe.
Em trai tôi đội mũ bảo hiểm khi đạp xe.|My younger brother wears a helmet when cycling.|“When cycling” chỉ lúc đạp xe; “wears” đi với chủ ngữ số ít.
Bạn biết môn thể thao nào nữa?|What other sports do you know?|“What other sports” hỏi thêm các môn thể thao khác.
Tôi biết bóng đá, bơi lội và cầu lông.|I know soccer, swimming, and badminton.|“And” nối môn cuối trong danh sách.
''',
    "a1-15-05": '''
Tôi chơi bóng đá sau giờ học.|I play soccer after school.|“Play soccer” là chơi bóng đá; “after school” chỉ thời gian.
Tôi chơi với bạn cùng lớp.|I play with my classmates.|“With” chỉ người cùng chơi; “classmates” là bạn cùng lớp.
Em gái tôi chơi cầu lông.|My younger sister plays badminton.|“Plays” đi với chủ ngữ số ít “sister”.
Em ấy tập vào thứ Bảy.|She practices on Saturdays.|“Practices” đi với “she”; “on Saturdays” là các thứ Bảy.
Bố tôi chơi quần vợt.|My father plays tennis.|“Plays” đi với “my father” số ít.
Bố chơi ở sân gần nhà.|He plays at a court near our home.|“At a court” chỉ sân chơi; “near” là gần.
Tôi bơi vào Chủ nhật.|I swim on Sundays.|“On Sundays” nói thói quen vào các ngày Chủ nhật.
Tôi bơi cùng anh trai.|I swim with my older brother.|“With my older brother” chỉ người đi cùng.
Bạn chơi môn thể thao nào?|What sport do you play?|“What sport” hỏi môn thể thao; “do you play” hỏi thói quen.
Tôi chơi bóng rổ.|I play basketball.|“Play basketball” là chơi bóng rổ.
Bạn chơi bóng rổ bao lâu một lần?|How often do you play basketball?|“How often” hỏi tần suất.
Tôi chơi hai lần một tuần.|I play twice a week.|“Twice a week” nghĩa là hai lần mỗi tuần.
Chúng tôi chơi bóng chuyền ở trường.|We play volleyball at school.|“At school” chỉ địa điểm chơi.
Tôi chưa chơi bóng bàn.|I haven't played table tennis yet.|“Haven't played ... yet” nói đến giờ vẫn chưa thử chơi.
Tôi muốn thử môn đó.|I'd like to try it.|“It” thay cho bóng bàn; “I'd like to” diễn tả mong muốn lịch sự.
Mẹ tôi thích đạp xe.|My mother enjoys cycling.|“Enjoys cycling” nêu sở thích đi xe đạp.
Mẹ đạp xe vào buổi sáng.|She cycles in the morning.|“Cycles” là đạp xe; “in the morning” chỉ thời gian.
Tôi chạy bộ khi trời mát.|I run when it's cool.|“When” chỉ điều kiện thời tiết; “cool” là mát.
Chơi thể thao làm tôi vui.|Playing sports makes me happy.|“Playing sports” làm chủ ngữ; “makes me happy” là khiến tôi vui.
Tôi muốn chơi thể thao đều đặn.|I want to play sports regularly.|“Regularly” nghĩa là đều đặn; “want to” chỉ mong muốn.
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
