import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-02-03": '''
Tôi thích đi bộ vì nó giúp tôi thư giãn.|I like walking because it helps me relax.|“Because” nêu lý do; “helps me relax” là giúp tôi thư giãn.
Tôi thích nghe nhạc khi đi bộ.|I enjoy listening to music while I walk.|Sau “enjoy” dùng động từ thêm “-ing”; “while” chỉ hai việc cùng lúc.
Âm nhạc làm chuyến đi dễ chịu hơn.|Music makes the walk more enjoyable.|“Makes ... more enjoyable” nghĩa là làm điều gì thú vị hơn.
Em gái tôi thích vẽ vì em ấy mê màu sắc.|My younger sister likes drawing because she loves colors.|“Because” giải thích vì sao em gái thích vẽ.
Em ấy có thể tạo ra những bức tranh của riêng mình.|She can create her own pictures.|“Can” chỉ khả năng; “her own” là của riêng em ấy.
Tôi thích đọc truyện vì luôn học được từ mới.|I like reading stories because I always learn new words.|“Always” nhấn mạnh điều thường xảy ra khi đọc.
Tôi thấy những nhân vật trong truyện rất thú vị.|I find the characters in the stories interesting.|Mẫu “find ... interesting” diễn tả nhận xét.
Bạn tôi thích nấu ăn vì muốn thử món mới.|My friend likes cooking because she wants to try new dishes.|“Wants to try” là muốn thử; “new dishes” là món mới.
Cô ấy vui khi gia đình thích món mình nấu.|She is happy when her family enjoys her food.|“When” nêu tình huống khiến cô ấy vui.
Bố tôi thích câu cá vì nơi đó yên tĩnh.|My father likes fishing because the place is peaceful.|“Peaceful” nghĩa là yên tĩnh; “because” nêu lý do.
Ông ấy không cần phải nói chuyện nhiều khi câu cá.|He doesn't have to talk much while fishing.|“Doesn't have to” nghĩa là không cần; “while fishing” là lúc câu cá.
Tôi thích chơi bóng rổ vì được vận động.|I like playing basketball because it keeps me active.|“Keeps me active” nghĩa là giúp tôi vận động.
Chơi cùng bạn bè cũng làm tôi vui.|Playing with friends makes me happy too.|Cụm “Playing with friends” làm chủ ngữ; “too” là cũng.
Bạn thích làm gì sau giờ học?|What do you like doing after school?|“Like doing” hỏi về hoạt động yêu thích; “after school” chỉ thời điểm.
Tôi thích chăm cây vì nhìn chúng lớn lên rất vui.|I enjoy caring for plants because I like watching them grow.|“Enjoy caring for” là thích chăm sóc; “watch ... grow” là nhìn chúng lớn lên.
Tôi tưới cây mỗi sáng để chúng khỏe mạnh.|I water them every morning to keep them healthy.|“To keep” nêu mục đích; “them” thay cho cây.
Tôi không thích chạy đường dài vì nhanh mệt.|I don't like long runs because I get tired quickly.|“Get tired quickly” nghĩa là nhanh mệt; “because” nêu lý do.
Nhưng tôi vẫn thích đi bộ quãng ngắn.|But I still enjoy short walks.|“Still” nghĩa là vẫn; “short walks” là những lần đi bộ ngắn.
Sở thích khác nhau phù hợp với những người khác nhau.|Different hobbies suit different people.|“Suit” nghĩa là phù hợp; hai cụm số nhiều dùng động từ nguyên dạng.
Khi giải thích sở thích, hãy nói thêm lý do của bạn.|When you explain a hobby, give a reason too.|“When” chỉ tình huống; “give a reason” là nêu lý do.
''',
    "a2-02-04": '''
Bạn thường làm gì sau giờ học?|What do you usually do after school?|“What do you usually do” hỏi hoạt động thường ngày.
Tôi thường đến thư viện với bạn.|I usually go to the library with a friend.|“Usually” chỉ thói quen; “with” nói người đi cùng.
Bạn đến đó mấy lần một tuần?|How many times a week do you go there?|“How many times a week” hỏi tần suất mỗi tuần.
Tôi đến đó khoảng hai lần một tuần.|I go there about twice a week.|“About twice a week” nghĩa là khoảng hai lần mỗi tuần.
Bạn làm gì ở thư viện?|What do you do at the library?|“At the library” chỉ nơi diễn ra hoạt động.
Tôi đọc sách và đôi khi làm bài tập.|I read books and sometimes do my homework.|“Sometimes” nghĩa là đôi khi.
Bạn có thường mượn sách không?|Do you often borrow books?|“Often” hỏi tần suất; “borrow” là mượn.
Có, tôi mượn một cuốn mỗi tuần.|Yes, I borrow one book every week.|“Every week” chỉ việc lặp lại hằng tuần.
Ngoài việc đọc sách, bạn còn thích gì?|What else do you enjoy besides reading?|“What else” hỏi thêm điều khác; “besides” là ngoài ra.
Tôi thích chăm sóc khu vườn nhỏ của nhà mình.|I enjoy taking care of our small garden.|Sau “enjoy” dùng “taking”; “take care of” là chăm sóc.
Bạn thường chăm vườn vào lúc nào?|When do you usually work in the garden?|“When” hỏi thời gian; “work in the garden” là làm vườn.
Tôi tưới cây vào mỗi buổi chiều.|I water the plants every afternoon.|“Every afternoon” chỉ thói quen mỗi chiều.
Bạn làm việc đó một mình à?|Do you do that by yourself?|“By yourself” nghĩa là một mình, không có ai giúp.
Không, bố tôi thường giúp tôi.|No, my father usually helps me.|“Helps” thêm “-s” vì chủ ngữ “my father” số ít.
Hai bố con trồng gì trong vườn?|What do you and your father grow in the garden?|“Grow” ở đây nghĩa là trồng cây.
Chúng tôi trồng cà chua và vài loại rau.|We grow tomatoes and some vegetables.|“Tomatoes” là cà chua; “some” chỉ một lượng không xác định.
Bạn có nấu món gì từ rau đó không?|Do you cook anything with those vegetables?|“Anything” dùng trong câu hỏi; “with” chỉ nguyên liệu.
Đôi khi mẹ tôi nấu súp từ chúng.|Sometimes my mother makes soup with them.|“Them” thay cho rau; “sometimes” chỉ đôi khi.
Nghe như bạn có một thói quen rất thú vị.|That sounds like an interesting routine.|“Sounds like” là nghe có vẻ; “routine” là thói quen.
Đúng vậy, tôi mong đến giờ làm vườn mỗi ngày.|Yes, I look forward to gardening every day.|“Look forward to” là mong chờ; sau “to” này dùng “gardening”.
''',
    "a2-02-05": '''
Tôi thích bơi và đạp xe.|I enjoy swimming and cycling.|Sau “enjoy” dùng các động từ thêm “-ing”.
Bơi dễ chịu hơn vào ngày nóng.|Swimming is more pleasant on hot days.|“More pleasant” so sánh mức độ dễ chịu.
Đạp xe thuận tiện hơn khi tôi muốn đi xa.|Cycling is more convenient when I want to go farther.|“More convenient” là thuận tiện hơn; “farther” là xa hơn.
Tôi cần hồ bơi để bơi.|I need a pool to go swimming.|“Need ... to” nêu điều kiện để thực hiện hoạt động.
Tôi chỉ cần một chiếc xe đạp để đạp xe.|I only need a bike to go cycling.|“Only” nhấn mạnh điều cần thiết ít hơn.
Bơi giúp tôi thấy mát mẻ.|Swimming helps me feel cool.|“Helps me feel” là giúp tôi cảm thấy.
Đạp xe giúp tôi khám phá những con đường mới.|Cycling helps me explore new streets.|“Explore” nghĩa là khám phá; “new streets” là đường mới.
Tôi đi bơi hai lần một tuần.|I go swimming twice a week.|“Twice a week” chỉ tần suất hai lần mỗi tuần.
Tôi đạp xe gần như mỗi ngày.|I ride my bike almost every day.|“Almost every day” là gần như mỗi ngày.
Vì thế, tôi đạp xe thường xuyên hơn bơi.|So I cycle more often than I swim.|“More often than” so sánh tần suất.
Bạn tôi thích đọc sách và xem phim.|My friend enjoys reading books and watching movies.|“Enjoys” thêm “-s” vì “my friend” số ít.
Đọc một cuốn sách thường tốn nhiều thời gian hơn xem một bộ phim.|Reading a book usually takes longer than watching a movie.|“Takes longer than” so sánh thời gian của hai hoạt động.
Xem phim dễ làm cùng bạn bè hơn.|Watching movies is easier to do with friends.|“Easier” là dạng so sánh hơn của “easy”.
Một cuốn sách cho cô ấy nhiều chi tiết hơn.|A book gives her more details.|“More details” là nhiều chi tiết hơn.
Một bộ phim cho cô ấy nghe giọng nhân vật.|A movie lets her hear the characters' voices.|“Lets her hear” là cho phép cô ấy nghe; “characters'” chỉ sở hữu số nhiều.
Cô ấy chọn đọc sách khi muốn yên tĩnh.|She chooses reading when she wants some quiet time.|“When” nêu tình huống lựa chọn; “quiet time” là thời gian yên tĩnh.
Cô ấy chọn xem phim khi muốn nghỉ ngơi.|She chooses a movie when she wants to relax.|“Wants to relax” là muốn thư giãn.
Hai sở thích đều giúp cô ấy vui.|Both hobbies make her happy.|“Both” chỉ cả hai; “make her happy” là khiến cô ấy vui.
Không sở thích nào tốt hơn cho mọi người.|Neither hobby is better for everyone.|“Neither” nghĩa là không cái nào trong hai cái; động từ là “is”.
Hãy chọn sở thích phù hợp với thời gian của bạn.|Choose a hobby that fits your schedule.|“That fits your schedule” là phù hợp với thời gian biểu.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / lessons[lesson_id]["level"].lower() / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
