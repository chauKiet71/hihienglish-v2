import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-05-06": '''
Bạn tôi thích đọc sách.|My friend likes reading books.|Chủ ngữ số ít “my friend” làm “like” thêm “s”; “reading” chỉ hoạt động.
Bạn ấy thích nghe nhạc.|She likes listening to music.|“Listen” đi với giới từ “to”; sau “likes” dùng dạng “-ing”.
Bạn ấy thích chơi bóng đá.|He likes playing football.|“He” làm “like” thêm “s”; “playing” là hoạt động chơi thể thao.
Bạn ấy thích vẽ tranh.|She likes drawing pictures.|“Drawing” là dạng “-ing” sau “likes”; “pictures” chỉ các bức tranh.
Bạn ấy thích nấu ăn.|He likes cooking.|“Cooking” là hoạt động nấu ăn, dùng sau động từ “likes”.
Bạn ấy thích bơi.|She likes swimming.|“Swim” đổi thành “swimming” với hai chữ m khi thêm “-ing”.
Bạn ấy thích chạy bộ.|He likes running.|“Run” đổi thành “running” khi thêm “-ing”.
Bạn ấy thích xem phim.|She likes watching films.|“Watching” dùng với phim được xem; “films” là nhiều phim nói chung.
Bạn ấy thích chơi trò chơi.|He likes playing games.|“Playing games” là cụm chỉ hoạt động chơi trò chơi.
Bạn ấy thích chụp ảnh.|She likes taking photos.|“Take photos” nghĩa là chụp ảnh; sau “likes” dùng “taking”.
Sở thích của bạn ấy là âm nhạc.|Her hobby is music.|“Her hobby” số ít đi với “is”; “her” chỉ bạn nữ.
Sở thích của bạn ấy là chơi thể thao.|His hobby is playing sports.|“Playing sports” là hoạt động chơi thể thao; “his hobby” số ít dùng “is”.
Bạn ấy thường đọc sách vào buổi tối.|She often reads in the evening.|“Often” đứng trước động từ thường; “she” làm “read” thêm “s”.
Bạn ấy chơi bóng rổ vào thứ Bảy.|He plays basketball on Saturday.|“On” dùng với thứ; “he” làm “play” thêm “s”.
Bạn ấy học đàn piano.|She is learning the piano.|Hiện tại tiếp diễn “is learning” nói hoạt động đang học; “the piano” là nhạc cụ.
Bạn ấy không thích hát.|He doesn't like singing.|“Doesn't” phủ định hiện tại đơn với “he”; sau đó dùng “like” nguyên mẫu.
Bạn ấy thích đọc truyện tranh hơn.|She prefers reading comics.|“Prefers” đi với “she”; “reading comics” là hoạt động được thích hơn.
Chúng tôi cùng thích bơi.|We both like swimming.|“Both” nói cả hai cùng có sở thích; “we” dùng “like”.
Bạn ấy muốn thử cầu lông.|He wants to try badminton.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “he” dùng “wants”.
Tôi thích nghe bạn ấy nói về sở thích của mình.|I like hearing about her hobbies.|“Hearing about” nghĩa là nghe nói về; “hobbies” là số nhiều của “hobby”.
''',
    "a1-05-07": '''
Chúng ta làm gì sau giờ học?|What do we do after school?|“What” hỏi hoạt động; “do” tạo câu hỏi hiện tại đơn với “we”.
Chúng ta có thể chơi bóng đá không?|Can we play football?|Sau “can” dùng động từ nguyên mẫu “play”.
Bạn muốn đi bộ cùng tôi không?|Do you want to walk with me?|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “with me” là cùng tôi.
Bạn muốn xem một bộ phim cùng tôi không?|Would you like to watch a film with me?|“Would you like to” là lời mời lịch sự; sau “to” dùng “watch”.
Chiều nay chúng ta làm gì?|What shall we do this afternoon?|“Shall we” dùng khi cùng đề xuất hoặc quyết định hoạt động.
Chúng ta có thể đến công viên.|We can go to the park.|Sau “can” dùng động từ nguyên mẫu “go”; “to” chỉ điểm đến.
Bạn thường làm gì với bạn bè?|What do you usually do with your friends?|“Usually” hỏi thói quen; “with your friends” nêu người cùng tham gia.
Chúng tôi thường chơi cầu lông.|We usually play badminton.|“Usually” đứng trước động từ thường “play”.
Bạn và tôi có thể đọc sách cùng nhau.|You and I can read books together.|Sau “can” dùng “read” nguyên mẫu; “books” là tân ngữ của “read”.
Bạn muốn học tiếng Anh cùng tôi không?|Do you want to study English with me?|“Do you want to” hỏi mong muốn; “English” là tên ngôn ngữ viết hoa.
Chúng ta gặp nhau ở thư viện nhé?|Shall we meet at the library?|“Shall we” đưa ra lời đề nghị; “at” chỉ địa điểm gặp.
Bạn rảnh vào thứ Sáu không?|Are you free on Friday?|Câu hỏi với “be” đặt “are” trước “you”; “on” dùng với thứ.
Tôi rảnh sau ba giờ.|I'm free after three o'clock.|“After” chỉ thời điểm muộn hơn ba giờ; “I'm” là “I am”.
Chúng ta cùng làm bài tập nhé.|Let's do our homework together.|“Let's + động từ nguyên mẫu” là lời đề nghị; “our” chỉ bài tập của cả hai.
Bạn có muốn uống nước không?|Would you like a drink?|“Would you like” là cách mời lịch sự; “a drink” là một đồ uống.
Chúng ta có thể ăn trưa cùng nhau.|We can have lunch together.|“Have lunch” nghĩa là ăn trưa; sau “can” dùng “have”.
Bạn thích hoạt động nào hơn?|Which activity do you prefer?|“Which” hỏi chọn giữa các hoạt động; “do” tạo câu hỏi với “you”.
Tôi thích đi bộ hơn.|I prefer walking.|Sau “prefer” có thể dùng động từ dạng “-ing” để nêu hoạt động.
Chúng ta làm việc đó vào ngày mai nhé.|Let's do that tomorrow.|“Let's” là lời đề nghị; “tomorrow” tự chỉ ngày mai, không cần giới từ.
Tôi rất vui khi làm việc này với bạn.|I'm happy to do this with you.|“Happy to + động từ nguyên mẫu” diễn tả niềm vui khi làm một việc.
''',
    "a1-05-08": '''
Bạn muốn đi chơi không?|Do you want to go out?|“Want to + động từ nguyên mẫu” hỏi mong muốn; “go out” là đi chơi.
Chúng ta đi công viên nhé?|Shall we go to the park?|“Shall we” dùng để đề xuất cùng làm một việc; “to” chỉ điểm đến.
Bạn có rảnh chiều nay không?|Are you free this afternoon?|Câu hỏi với “be” đặt “are” trước “you”; “this afternoon” không cần giới từ.
Tôi rảnh sau bốn giờ.|I'm free after four o'clock.|“After” chỉ thời điểm muộn hơn; “I'm” là “I am”.
Bạn muốn gặp lúc năm giờ không?|Would you like to meet at five?|“Would you like to” là lời mời lịch sự; “at” nêu giờ.
Được, năm giờ phù hợp.|Sure, five o'clock works for me.|“Works for me” nghĩa là phù hợp với tôi; thời điểm là chủ ngữ số ít.
Chúng ta gặp ở đâu?|Where shall we meet?|“Where” hỏi địa điểm; “shall we” dùng để cùng sắp xếp kế hoạch.
Chúng ta gặp ở cổng trường.|Let's meet at the school gate.|“Let's” là lời đề nghị; “at” nêu điểm gặp.
Bạn có muốn mời Lan không?|Do you want to invite Lan?|“Invite” nghĩa là mời; sau “want to” dùng động từ nguyên mẫu.
Có, hãy mời Lan nữa.|Yes, let's invite Lan too.|“Too” đặt cuối câu nghĩa là cũng; “let's” đưa ra lời đề nghị.
Bạn có thể đến vào thứ Bảy không?|Can you come on Saturday?|Sau “can” dùng “come” nguyên mẫu; “on” đi với thứ.
Xin lỗi, thứ Bảy tôi bận.|Sorry, I'm busy on Saturday.|“Busy” là tính từ sau “am”; “on” dùng trước thứ trong tuần.
Chủ nhật thì sao?|How about Sunday?|“How about” đề xuất thời điểm thay thế.
Chủ nhật tôi rảnh.|I'm free on Sunday.|“On” dùng trước ngày trong tuần; “free” là rảnh.
Chúng ta đi xem phim nhé?|Let's go to the cinema.|“Let's” đề nghị cùng đi; “the cinema” là rạp chiếu phim.
Tôi muốn xem phim mới.|I'd like to see the new film.|“I'd like to” là cách nói lịch sự về mong muốn; “the new film” là phim cụ thể.
Tôi sẽ mua vé.|I'll buy the tickets.|“I'll” là “I will”; “the tickets” chỉ vé cho buổi xem phim đã nói.
Tôi sẽ nhắn địa điểm cho bạn.|I'll text you the place.|“Text + người + thông tin” nghĩa là nhắn thông tin cho người đó.
Hẹn gặp bạn vào Chủ nhật!|See you on Sunday!|“See you” dùng khi đã hẹn gặp; “on” đi với ngày.
Cảm ơn bạn đã rủ tôi.|Thanks for inviting me.|Sau giới từ “for”, động từ “invite” dùng dạng “-ing”.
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
