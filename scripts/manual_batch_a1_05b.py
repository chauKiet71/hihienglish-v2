import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-05-03": '''
Bạn tôi sống ở Hà Nội.|My friend lives in Hanoi.|“My friend” số ít làm “live” thêm “s”; “in” dùng trước tên thành phố.
Bạn ấy sống gần trường.|She lives near the school.|“Near” nghĩa là gần; chủ ngữ “she” làm “live” thêm “s”.
Nhà bạn ấy ở đâu?|Where does she live?|Câu hỏi hiện tại đơn với “she” dùng “does”; sau “does” dùng “live”.
Bạn ấy sống ở phố Lê Lợi.|She lives on Le Loi Street.|“On” dùng với tên đường; “Street” là một phần tên đường nên viết hoa.
Bạn tôi sống cùng bố mẹ.|My friend lives with his parents.|“Live with” nghĩa là sống cùng; “his” chỉ bố mẹ của bạn nam.
Bạn ấy ở trong một căn hộ.|He lives in an apartment.|“An” đứng trước âm nguyên âm đầu của “apartment”; “in” chỉ nơi ở.
Bạn ấy sống ở tầng ba.|He lives on the third floor.|“On the third floor” chỉ tầng ba; “third” là số thứ tự.
Bạn ấy sống cạnh công viên.|She lives next to a park.|“Next to” nghĩa là ngay bên cạnh; “a park” là một công viên.
Nhà bạn ấy cách đây xa không?|Does she live far from here?|“Far from here” hỏi khoảng cách; câu hỏi với “she” dùng “does”.
Không, nhà bạn ấy gần đây.|No, she lives near here.|“Near here” nghĩa là gần đây; “lives” đi với “she”.
Bạn tôi sống ở một ngôi làng.|My friend lives in a village.|“In a village” chỉ nơi sống; “a” dùng trước danh từ số ít.
Ngôi làng của bạn ấy rất yên tĩnh.|Her village is very quiet.|“Very” đứng trước tính từ “quiet” để tăng mức độ.
Bạn ấy sống cùng anh trai.|She lives with her older brother.|“With” chỉ người sống cùng; “older brother” là anh trai.
Tôi biết đường đến nhà bạn ấy.|I know the way to her house.|“The way to” nghĩa là đường đến; “her house” là nhà của bạn nữ.
Nhà bạn ấy ở gần nhà tôi.|His house is near my house.|“Near” chỉ vị trí gần; “his” và “my” chỉ sở hữu khác nhau.
Chúng tôi đi bộ đến trường cùng nhau.|We walk to school together.|“Walk to school” nghĩa là đi bộ đến trường; “together” là cùng nhau.
Bạn ấy mới chuyển đến đây.|She moved here recently.|“Moved” là quá khứ của “move”; “recently” nghĩa là gần đây.
Trước đây bạn ấy sống ở Huế.|She lived in Hue before.|“Lived” là quá khứ của “live”; “before” chỉ thời gian trước đây.
Bây giờ bạn ấy sống ở Đà Nẵng.|Now she lives in Da Nang.|“Now” chỉ hiện tại; “she” làm “live” thêm “s”.
Tôi thường đến thăm nhà bạn ấy.|I often visit her at home.|“Often” chỉ tần suất; “at home” nói địa điểm ở nhà.
''',
    "a1-05-04": '''
Bạn tôi cao.|My friend is tall.|“Tall” là tính từ đứng sau động từ “is” để mô tả chiều cao.
Bạn ấy không cao lắm.|She is not very tall.|“Not” đặt sau “is” để phủ định; “very” bổ nghĩa cho “tall”.
Bạn ấy thấp hơn tôi.|He is shorter than me.|“Shorter than” là so sánh hơn về chiều cao.
Bạn ấy có tóc đen.|She has black hair.|“Hair” thường là danh từ không đếm được khi nói chung về mái tóc.
Bạn ấy có tóc dài.|She has long hair.|“Long” đứng trước danh từ “hair” để mô tả độ dài.
Bạn ấy có tóc ngắn.|He has short hair.|“He” đi với “has”; “short” mô tả tóc ngắn.
Bạn ấy có tóc xoăn.|She has curly hair.|“Curly” là tính từ đứng trước “hair”, nghĩa là xoăn.
Bạn ấy có tóc thẳng.|He has straight hair.|“Straight” mô tả tóc thẳng; “he” dùng “has”.
Bạn ấy có mắt nâu.|She has brown eyes.|“Eyes” dùng số nhiều vì nói về hai mắt; “brown” đứng trước danh từ.
Bạn ấy có mắt xanh.|He has blue eyes.|“Blue” là tính từ chỉ màu; “eyes” là danh từ số nhiều.
Bạn ấy đeo kính.|She wears glasses.|“She” làm “wear” thêm “s”; “glasses” luôn ở dạng số nhiều khi chỉ kính đeo mắt.
Bạn ấy mặc áo sơ mi trắng.|He is wearing a white shirt.|Hiện tại tiếp diễn “is wearing” mô tả trang phục đang mặc lúc này.
Bạn ấy có một nụ cười đẹp.|She has a nice smile.|“A nice smile” là cụm danh từ số ít; tính từ đứng trước danh từ.
Khuôn mặt bạn ấy tròn.|His face is round.|“His face” là chủ ngữ số ít; “round” là tính từ sau “is”.
Bạn ấy có mái tóc vàng.|She has blonde hair.|“Blonde” chỉ màu tóc vàng; “hair” không thêm “s”.
Bạn ấy còn rất trẻ.|He is still very young.|“Still” diễn tả tình trạng tiếp tục; “very” tăng mức độ của “young”.
Bạn ấy trông giống chị gái mình.|She looks like her older sister.|“Looks like” nghĩa là trông giống; “she” làm “look” thêm “s”.
Trong ảnh, bạn ấy đứng bên trái.|In the photo, he is on the left.|“In the photo” nêu bối cảnh; “on the left” chỉ vị trí bên trái.
Bạn ấy mặc áo khoác đỏ trong ảnh.|She is wearing a red jacket in the photo.|“Is wearing” mô tả trang phục trong ảnh; “red” đứng trước “jacket”.
Tôi có thể nhận ra bạn ấy dễ dàng.|I can recognize him easily.|Sau “can” dùng động từ nguyên mẫu “recognize”; “easily” là trạng từ.
''',
    "a1-05-05": '''
Bạn tôi rất tốt bụng.|My friend is very kind.|“Very” đứng trước tính từ “kind” để tăng mức độ.
Bạn ấy thân thiện với mọi người.|She is friendly to everyone.|“Friendly to” mô tả thái độ với người khác; “everyone” là mọi người.
Bạn ấy hay giúp đỡ.|He is helpful.|“Helpful” là tính từ diễn tả người sẵn lòng giúp đỡ.
Bạn ấy vui tính.|She is funny.|“Funny” là tính từ chỉ người hài hước; đứng sau “is”.
Bạn ấy hơi nhút nhát.|He is a little shy.|“A little” giảm mức độ của tính từ “shy”.
Bạn ấy thường im lặng trong lớp.|She is often quiet in class.|“Often” đứng sau động từ “be” và trước tính từ “quiet”.
Bạn ấy nói chuyện rất nhiều.|He talks a lot.|“He” làm “talk” thêm “s”; “a lot” nghĩa là nhiều.
Bạn ấy luôn đúng giờ.|She is always on time.|“Always” đứng sau “is”; “on time” nghĩa là đúng giờ.
Bạn ấy làm việc chăm chỉ.|He works hard.|“Works” đi với “he”; “hard” là trạng từ nghĩa là chăm chỉ.
Bạn ấy rất kiên nhẫn.|She is very patient.|“Patient” là tính từ chỉ sự kiên nhẫn; “very” tăng mức độ.
Bạn ấy có nhiều ý tưởng.|He has many ideas.|“He” đi với “has”; “ideas” số nhiều sau “many”.
Bạn ấy thích chia sẻ.|She likes sharing.|Sau “likes” có thể dùng động từ dạng “-ing” để nói sở thích.
Bạn ấy lắng nghe tôi.|He listens to me.|“Listen” đi với giới từ “to”; “he” làm “listen” thêm “s”.
Bạn ấy luôn nói thật.|She always tells the truth.|“Tell the truth” là cụm cố định nghĩa là nói thật; “she” dùng “tells”.
Bạn ấy dũng cảm.|He is brave.|“Brave” là tính từ đứng sau “is” để chỉ dũng cảm.
Bạn ấy bình tĩnh khi có vấn đề.|She stays calm when there is a problem.|“Stays calm” nghĩa là giữ bình tĩnh; “there is” giới thiệu một vấn đề.
Bạn ấy lịch sự với giáo viên.|He is polite to teachers.|“Polite to” mô tả cách cư xử với người khác; “teachers” là số nhiều.
Bạn ấy dễ kết bạn.|She makes friends easily.|“Makes friends” nghĩa là kết bạn; “easily” bổ nghĩa cho hành động.
Tôi thích tính cách của bạn ấy.|I like her personality.|“Personality” là tính cách; “her” chỉ người bạn nữ.
Bạn ấy là một người bạn đáng tin cậy.|He is a reliable friend.|“Reliable” là tính từ chỉ sự đáng tin; “a” dùng với danh từ số ít “friend”.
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
