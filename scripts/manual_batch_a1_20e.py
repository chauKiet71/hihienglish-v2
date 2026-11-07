import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-20-12": '''
Hãy đọc tấm thẻ của Mai.|Read Mai's card.|“Mai's” chỉ sở hữu; “read” là đọc.
Thẻ ghi: “Tôi thích vẽ tranh.”|The card says, “I like drawing.”|“Says” dẫn nội dung thẻ; “like drawing” nói sở thích.
Mai thích hoạt động nào?|Which activity does Mai like?|“Which activity” hỏi chọn hoạt động; sau “does” dùng “like”.
Mai thích vẽ.|Mai likes drawing.|“Likes” đi với Mai số ít; “drawing” là vẽ.
Hãy chọn hình có bút màu.|Choose the picture with colored pencils.|“With” chỉ hình có bút màu; “colored pencils” là bút chì màu.
Mai dùng bút màu để vẽ.|Mai uses colored pencils to draw.|“To draw” nêu mục đích dùng bút màu.
Hãy đọc đoạn văn về Bình.|Read the passage about Binh.|“Passage” là đoạn văn; “about” nêu người được nói đến.
Bình thích chơi bóng rổ sau giờ học.|Binh likes playing basketball after school.|“Likes playing” nói sở thích; “after school” chỉ thời gian.
Bình chơi môn gì?|What sport does Binh play?|Sau “does” động từ chính giữ “play”.
Bình chơi bóng rổ.|Binh plays basketball.|“Plays” đi với Bình số ít; “basketball” là bóng rổ.
Bình có thích đọc sách không?|Does Binh like reading?|“Does” hỏi sở thích của chủ ngữ số ít.
Đoạn văn không nói điều đó.|The passage doesn't say.|“Doesn't say” nghĩa là đoạn văn không cung cấp thông tin ấy.
Hãy đọc thẻ của Lan.|Read Lan's card.|“Lan's” chỉ thẻ của Lan.
Lan thích nghe nhạc mỗi tối.|Lan likes listening to music every evening.|“Listen to music” cần giới từ “to”; “every evening” chỉ tần suất.
Lan nghe nhạc khi nào?|When does Lan listen to music?|“When” hỏi thời gian; sau “does” dùng “listen”.
Lan nghe nhạc mỗi tối.|Lan listens to music every evening.|“Listens” đi với Lan số ít; “every evening” là mỗi tối.
Hãy chọn hoạt động Lan thích.|Choose the activity Lan likes.|“Lan likes” bổ nghĩa cho hoạt động cần chọn.
Hình có tai nghe là phù hợp.|The picture with headphones matches.|“With headphones” chỉ hình có tai nghe; “matches” là phù hợp.
Ba bạn thích các hoạt động khác nhau.|The three friends like different activities.|“Different activities” là các hoạt động khác nhau.
Hãy viết một hoạt động bạn cũng thích.|Write one activity you like too.|“Too” nghĩa là cũng; “you like” bổ nghĩa cho hoạt động.
''',
    "a1-20-13": '''
Bạn có thích chạy bộ không?|Do you like running?|“Do you like” hỏi sở thích; “running” là chạy bộ.
Không, tôi không thích chạy khi trời nóng.|No, I don't like running when it's hot.|“When” chỉ lúc trời nóng; “don't like” phủ định sở thích.
Vì sao bạn không thích?|Why don't you like it?|“Why” hỏi lý do; “it” thay cho việc chạy.
Vì tôi thấy rất mệt.|Because I feel very tired.|“Because” nêu lý do; “very” tăng mức độ của “tired”.
Bạn có thích bơi không?|Do you like swimming?|“Swimming” là bơi; “do you like” hỏi sở thích.
Có, tôi thích nước mát.|Yes, I like cool water.|“Cool water” là nước mát; “like” diễn tả yêu thích.
Tôi không thích bơi khi trời lạnh.|I don't like swimming when it's cold.|“When” nêu tình huống; “don't like” là không thích.
Tôi cũng không thích trời lạnh.|I don't like cold weather either.|“Either” nghĩa là cũng không trong câu phủ định.
Bạn không thích hoạt động nào?|What activity don't you like?|“What activity” hỏi hoạt động; “don't like” là không thích.
Tôi không thích dậy sớm vào Chủ nhật.|I don't like getting up early on Sundays.|“Getting up” là dậy khỏi giường; “on Sundays” chỉ các Chủ nhật.
Vì sao?|Why not?|“Why not?” hỏi ngắn gọn lý do của việc không thích.
Vì tôi muốn nghỉ ngơi thêm.|Because I want to rest longer.|“Want to rest” là muốn nghỉ; “longer” là lâu hơn.
Bạn có không thích làm bài tập không?|Do you dislike doing homework?|“Dislike” nghĩa là không thích; “doing homework” là làm bài tập.
Tôi không thích bài tập quá khó.|I don't like homework that's too hard.|“Too hard” là quá khó; “that's” bổ nghĩa cho bài tập.
Tôi thích bài tập ngắn hơn.|I prefer shorter homework assignments.|“Prefer” là thích hơn; “shorter” là ngắn hơn.
Tôi không thích chờ xe buýt lâu.|I don't like waiting a long time for the bus.|“Waiting for” là chờ; “a long time” là lâu.
Tôi thích đi bộ hơn vì trường gần nhà.|I prefer walking because school is near my home.|“Because” nêu lý do; “near” là gần.
Chúng ta có sở thích khác nhau.|We have different likes and dislikes.|“Likes and dislikes” là những điều thích và không thích.
Điều đó hoàn toàn bình thường.|That's perfectly normal.|“Perfectly” tăng mức độ cho “normal”, bình thường.
Tôi tôn trọng điều bạn thích.|I respect what you like.|“What you like” là những điều bạn thích; “respect” là tôn trọng.
''',
    "a1-20-14": '''
Hãy viết hai hoạt động bạn thích.|Write two activities you like.|“Two activities” là hai hoạt động; “you like” xác định chúng.
Tôi thích đọc sách và bơi.|I like reading and swimming.|Hai hoạt động cùng dạng “-ing” được nối bằng “and”.
Bạn thích hoạt động nào hơn?|Which activity do you prefer?|“Which activity” hỏi chọn một hoạt động; “prefer” là thích hơn.
Tôi thích đọc sách hơn.|I prefer reading.|“Prefer” nêu lựa chọn từ hai hoạt động vừa nói.
Hãy viết lý do ngắn.|Write a short reason.|“A short reason” là một lý do ngắn.
Tôi thích đọc vì có thể học điều mới.|I like reading because I can learn new things.|“Because” đưa ra lý do; sau “can” dùng “learn”.
Hãy hỏi mẹ bạn thích hoạt động nào.|Ask your mother which activity she likes.|“Which activity she likes” là câu hỏi gián tiếp, giữ trật tự câu kể.
Mẹ tôi thích làm vườn hơn xem phim.|My mother prefers gardening to watching movies.|“Prefer A to B” so sánh hai sở thích.
Mẹ thích chăm sóc hoa.|She likes taking care of flowers.|“Taking care of” nghĩa là chăm sóc.
Hãy viết sở thích của bố.|Write your father's hobby.|“Father's” chỉ sở hữu; “hobby” là sở thích.
Bố tôi thích nấu ăn.|My father likes cooking.|“Likes” đi với chủ ngữ số ít; “cooking” là nấu ăn.
Bố thích nấu ăn hơn đi mua sắm.|He prefers cooking to shopping.|“Prefers” đi với “he”; “to” dùng trong so sánh sở thích.
Chị tôi thích nghe nhạc.|My older sister likes listening to music.|“Listening to music” là nghe nhạc; “likes” đi với “sister”.
Chị thích nhạc hơn phim.|She prefers music to movies.|“Prefer A to B” nghĩa là thích A hơn B.
Em trai tôi thích chơi bóng đá.|My younger brother likes playing soccer.|“Likes playing” diễn tả sở thích chơi bóng đá.
Em ấy thích bóng đá hơn bóng rổ.|He prefers soccer to basketball.|“Prefers” đi với “he”; “to” nối hai môn được so.
Ông tôi thích câu cá.|My grandfather likes fishing.|“Fishing” là câu cá; “likes” đi với “grandfather”.
Bà tôi thích đọc sách.|My grandmother likes reading.|“Reading” là đọc sách; “likes” đi với “grandmother”.
Gia đình tôi có nhiều sở thích khác nhau.|My family has many different hobbies.|“Family” dùng như số ít nên động từ là “has”.
Chúng tôi vẫn thích dành thời gian bên nhau.|We still like spending time together.|“Still” nghĩa là vẫn; “spending time together” là ở bên nhau.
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
