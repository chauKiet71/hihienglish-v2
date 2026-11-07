import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-07-15": '''
Bạn thấy gì trong bức tranh?|What do you see in the picture?|“What” hỏi sự vật; “do” tạo câu hỏi hiện tại đơn với “you”.
Tôi thấy một ngôi nhà.|I see a house.|“A house” là một ngôi nhà chưa được nhắc đến trước đó.
Ngôi nhà màu gì?|What color is the house?|“What color” hỏi màu; “the house” là ngôi nhà vừa nói.
Ngôi nhà màu vàng nhạt.|The house is light yellow.|“Light yellow” là màu vàng nhạt; chủ ngữ số ít dùng “is”.
Mái nhà màu gì?|What color is the roof?|“The roof” là mái của ngôi nhà trong tranh; “is” đi với chủ ngữ số ít.
Mái nhà màu đỏ.|The roof is red.|“Red” là tính từ màu sắc đứng sau “is”.
Có cái cây nào không?|Is there a tree?|“Is there” hỏi xem có một vật hiện diện hay không.
Có, một cái cây ở bên trái.|Yes, there is a tree on the left.|“There is” giới thiệu một cây; “on the left” chỉ vị trí.
Lá cây màu xanh lá.|The leaves are green.|“Leaves” số nhiều nên dùng “are”; “green” là màu xanh lá.
Có quả táo nào trên cây không?|Are there any apples on the tree?|“Any” thường dùng trong câu hỏi; “apples” số nhiều nên dùng “are”.
Có, có hai quả táo đỏ.|Yes, there are two red apples.|“There are” đi với “two apples”; “red” đứng trước danh từ.
Bạn thấy bầu trời màu gì?|What color is the sky?|“What color” hỏi màu; “the sky” là bầu trời trong tranh.
Bầu trời màu xanh dương nhạt.|The sky is light blue.|“Light” đứng trước màu “blue” để chỉ sắc độ nhạt.
Mặt trời hình gì?|What shape is the sun?|“What shape” hỏi hình dạng; “the sun” số ít dùng “is”.
Mặt trời hình tròn.|The sun is round.|“Round” là tính từ chỉ hình tròn sau “is”.
Con mèo ở đâu?|Where is the cat?|“Where” hỏi vị trí; “the cat” chỉ con mèo trong tranh.
Nó ở trước ngôi nhà.|It's in front of the house.|“In front of” chỉ vị trí phía trước; “it” thay cho con mèo.
Con mèo màu đen hay màu trắng?|Is the cat black or white?|“Or” đưa ra hai lựa chọn màu; câu hỏi với “be” bắt đầu bằng “is”.
Nó màu đen.|It's black.|“It's” là “it is”; “black” là tính từ chỉ màu.
Bức tranh có nhiều màu đẹp.|The picture has many beautiful colors.|“The picture” số ít dùng “has”; “colors” số nhiều sau “many”.
''',
    "a1-08-01": '''
Đây là đầu của tôi.|This is my head.|“This is” dùng để chỉ một bộ phận; “my” chỉ của người nói.
Tôi có hai mắt.|I have two eyes.|Sau số “two”, danh từ “eye” dùng số nhiều “eyes”.
Tôi có một cái mũi.|I have one nose.|Sau số “one”, danh từ “nose” dùng số ít.
Đây là miệng của tôi.|This is my mouth.|“Mouth” là miệng; “my” đứng trước danh từ bộ phận cơ thể.
Tôi có hai tai.|I have two ears.|“Ears” là số nhiều sau “two”.
Tóc của tôi màu đen.|My hair is black.|“Hair” khi nói chung về mái tóc thường là danh từ không đếm được nên dùng “is”.
Đây là cổ của tôi.|This is my neck.|“Neck” nghĩa là cổ; “this is” chỉ bộ phận đang được nói tới.
Đây là vai của tôi.|This is my shoulder.|“Shoulder” là một bên vai; danh từ số ít dùng sau “this is”.
Tôi có hai cánh tay.|I have two arms.|“Arms” số nhiều vì có hai cánh tay.
Tôi có hai bàn tay.|I have two hands.|“Hands” là số nhiều của “hand” sau số “two”.
Tôi có mười ngón tay.|I have ten fingers.|“Fingers” số nhiều sau số “ten”.
Đây là ngực của tôi.|This is my chest.|“Chest” là phần ngực; “my” chỉ bộ phận của người nói.
Đây là bụng của tôi.|This is my stomach.|“Stomach” có thể chỉ vùng bụng trong cách nói hằng ngày.
Đây là lưng của tôi.|This is my back.|“Back” ở đây là lưng, không phải phía sau của đồ vật.
Tôi có hai chân.|I have two legs.|“Legs” số nhiều sau số “two”.
Đây là đầu gối của tôi.|This is my knee.|“Knee” nghĩa là đầu gối; chữ k đầu từ không được phát âm.
Tôi có hai bàn chân.|I have two feet.|“Feet” là số nhiều bất quy tắc của “foot”.
Tôi có mười ngón chân.|I have ten toes.|“Toes” số nhiều sau “ten”; “toe” là ngón chân.
Tôi có thể cử động các ngón tay.|I can move my fingers.|Sau “can” dùng động từ nguyên mẫu “move”.
Hãy chỉ vào cánh tay trái của bạn.|Point to your left arm.|“Point to” nghĩa là chỉ vào; “left” đứng trước “arm”.
''',
    "a1-08-02": '''
Đây là khuôn mặt của tôi.|This is my face.|“Face” nghĩa là khuôn mặt; “my” chỉ của người nói.
Mặt tôi hình tròn.|My face is round.|“Round” là tính từ chỉ hình dạng sau “is”.
Bạn ấy có khuôn mặt dài.|She has a long face.|“Has” đi với “she”; “long” đứng trước danh từ “face”.
Mắt của tôi màu nâu.|My eyes are brown.|“Eyes” số nhiều nên dùng “are”; “brown” chỉ màu mắt.
Mắt bạn ấy màu xanh.|His eyes are blue.|“His” chỉ sở hữu của bạn nam; “eyes” số nhiều đi với “are”.
Mũi của tôi nhỏ.|My nose is small.|“My nose” số ít dùng “is”; “small” mô tả kích thước.
Mũi của bạn ấy dài.|Her nose is long.|“Her” chỉ bạn nữ; “long” là tính từ sau “is”.
Bạn ấy có đôi môi hồng.|She has pink lips.|“Lips” dùng số nhiều; “pink” đứng trước danh từ.
Bạn ấy đang mỉm cười.|She is smiling.|“Is smiling” là hiện tại tiếp diễn, diễn tả nét mặt lúc này.
Bạn ấy có một nụ cười đẹp.|He has a nice smile.|“A nice smile” là cụm danh từ số ít; “nice” đứng trước “smile”.
Tai tôi nhỏ.|My ears are small.|“Ears” số nhiều nên dùng “are”.
Tai bạn ấy hơi lớn.|His ears are a little big.|“A little” giảm mức độ của tính từ “big”.
Lông mày của bạn ấy đậm.|Her eyebrows are dark.|“Eyebrows” số nhiều nên dùng “are”; “dark” chỉ sắc đậm.
Bạn ấy có lông mi dài.|She has long eyelashes.|“Eyelashes” là số nhiều; “long” đứng trước danh từ.
Trán bạn ấy rộng.|His forehead is wide.|“Forehead” là trán; “wide” là tính từ chỉ độ rộng.
Má em bé ửng hồng.|The baby's cheeks are rosy.|“Baby's” là sở hữu cách; “cheeks” số nhiều dùng “are”.
Bạn ấy có một vết tàn nhang trên mũi.|She has a freckle on her nose.|“A freckle” là một vết tàn nhang; “on” chỉ vị trí trên mũi.
Tóc bạn ấy che một bên mắt.|Her hair covers one eye.|“Hair” là chủ ngữ số ít nên “cover” thêm “s”; “one eye” là một mắt.
Bạn ấy đeo kính.|He wears glasses.|“Wears” đi với “he”; “glasses” là danh từ số nhiều.
Bạn ấy có khuôn mặt rất thân thiện.|She has a very friendly face.|“Very” bổ nghĩa cho “friendly”; cả cụm tính từ đứng trước “face”.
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
