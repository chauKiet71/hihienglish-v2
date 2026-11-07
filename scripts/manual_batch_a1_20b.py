import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-20-03": '''
Bạn thích ăn gì?|What do you like to eat?|“What” hỏi món ăn; “do you like to eat” hỏi sở thích.
Tôi thích ăn mì.|I like to eat noodles.|“Like to eat” nêu sở thích; “noodles” là mì.
Bạn thích uống gì?|What do you like to drink?|“What” hỏi đồ uống; “like to drink” là thích uống.
Tôi thích nước cam.|I like orange juice.|“Orange juice” không đếm được khi nói chung.
Bạn thích môn học nào?|Which subject do you like?|“Which subject” hỏi chọn môn học; “do you like” hỏi sở thích.
Tôi thích môn Khoa học.|I like science.|“Science” là môn Khoa học, không cần mạo từ khi nói chung.
Bạn thích làm gì sau giờ học?|What do you like doing after school?|“Like doing” hỏi hoạt động yêu thích; “after school” chỉ thời gian.
Tôi thích đọc sách.|I like reading.|“Like reading” là thích đọc sách.
Bạn có thích bơi không?|Do you like swimming?|“Do you like” hỏi sở thích; “swimming” là bơi.
Có, tôi thích bơi vào mùa hè.|Yes, I like swimming in summer.|“In summer” chỉ mùa; “like swimming” nêu sở thích.
Em gái bạn thích màu gì?|What color does your younger sister like?|“Does” đi với chủ ngữ số ít; động từ chính giữ “like”.
Em ấy thích màu vàng.|She likes yellow.|“Likes” đi với “she”; tên màu đứng một mình.
Bố bạn thích món ăn nào?|What food does your father like?|“What food” hỏi loại món ăn; “does” đi với bố số ít.
Bố tôi thích cá.|My father likes fish.|“Likes” đi với chủ ngữ số ít; “fish” nói chung về món cá.
Bạn của bạn thích chơi môn gì?|What sport does your friend like playing?|“What sport” hỏi môn; sau “does” dùng “like”.
Bạn ấy thích chơi bóng rổ.|My friend likes playing basketball.|“Likes playing” diễn tả sở thích chơi một môn.
Bạn thích ngày nắng hay ngày mưa?|Do you prefer sunny days or rainy days?|“Prefer” hỏi lựa chọn thích hơn; “or” nối hai phương án.
Tôi thích ngày nắng.|I prefer sunny days.|“Prefer” nêu lựa chọn; “sunny days” nói chung.
Vì sao bạn thích ngày nắng?|Why do you like sunny days?|“Why” hỏi lý do thích.
Vì tôi có thể chơi ngoài trời.|Because I can play outside.|“Because” nêu lý do; sau “can” dùng “play” nguyên mẫu.
''',
    "a1-20-04": '''
Tôi thích đọc sách vào buổi tối.|I like reading in the evening.|“Like reading” nói sở thích; “in the evening” chỉ thời gian.
Tôi thích nghe nhạc nhẹ.|I enjoy listening to quiet music.|“Enjoy listening” diễn tả thích nghe; “listen to” cần giới từ “to”.
Tôi thích đi bộ trong công viên.|I like walking in the park.|“In the park” chỉ nơi đi bộ.
Tôi thích chơi cầu lông với bạn.|I like playing badminton with my friends.|“With my friends” chỉ người cùng chơi.
Tôi thích vẽ hoa.|I like drawing flowers.|“Like drawing” nêu hoạt động yêu thích; “flowers” là hoa.
Tôi thích nấu ăn với bố.|I like cooking with my father.|“With my father” chỉ người cùng nấu.
Tôi thích học tiếng Anh.|I like learning English.|“English” viết hoa; “like learning” nêu sở thích.
Tôi thích chụp ảnh gia đình.|I like taking family photos.|“Taking photos” là chụp ảnh.
Tôi thích đi bơi vào Chủ nhật.|I like going swimming on Sundays.|“On Sundays” chỉ thói quen vào các ngày Chủ nhật.
Tôi thích chơi với em trai.|I like playing with my younger brother.|“With” chỉ người cùng chơi.
Tôi thích chăm sóc cây ở vườn.|I like taking care of plants in the garden.|“Taking care of” là chăm sóc; “in the garden” chỉ nơi.
Tôi thích kể chuyện cho bà.|I like telling stories to my grandmother.|“Tell ... to” là kể cho ai nghe.
Tôi thích làm bài tập khi phòng yên tĩnh.|I like doing homework when the room is quiet.|“When” chỉ điều kiện; “quiet” là yên tĩnh.
Tôi thích thử món ăn mới.|I like trying new foods.|“Like trying” nêu sở thích; “new foods” là món mới.
Tôi thích xem phim hoạt hình.|I enjoy watching cartoons.|“Enjoy watching” diễn tả thích xem; “cartoons” là phim hoạt hình.
Tôi thích đạp xe vào buổi sáng.|I like cycling in the morning.|“Cycling” là đạp xe; “in the morning” chỉ thời gian.
Tôi thích đến thư viện mỗi tuần.|I like going to the library every week.|“Going to” chỉ hoạt động đến nơi; “every week” là mỗi tuần.
Tôi thích giúp mẹ dọn bàn.|I like helping my mother set the table.|“Helping ... set” là giúp ai dọn hoặc bày bàn.
Tôi thích dành thời gian ngoài trời.|I like spending time outdoors.|“Spending time outdoors” là dành thời gian ngoài trời.
Hoạt động yêu thích của tôi là đọc truyện.|My favorite activity is reading stories.|“Favorite activity” là hoạt động thích nhất.
''',
    "a1-20-05": '''
Tôi không thích dậy quá sớm.|I don't like getting up too early.|“Too early” là quá sớm; “don't like” phủ định sở thích.
Tôi không thích chờ xe buýt lâu.|I don't like waiting a long time for the bus.|“Waiting for” là chờ; “a long time” chỉ thời gian lâu.
Tôi không thích chạy dưới trời nóng.|I don't like running in hot weather.|“In hot weather” chỉ điều kiện trời nóng.
Tôi không thích bơi khi nước lạnh.|I don't like swimming when the water is cold.|“When” nêu tình huống nước lạnh.
Em trai tôi không thích rửa bát.|My younger brother doesn't like washing dishes.|“Doesn't” đi với chủ ngữ số ít; “washing dishes” là rửa bát.
Em ấy thích lau bàn hơn.|He prefers wiping the table.|“Prefers” là thích hơn; “wiping” là lau.
Tôi không thích làm bài tập muộn vào buổi tối.|I don't like doing homework late at night.|“Late at night” là muộn vào buổi tối hoặc ban đêm.
Tôi làm bài tập sau giờ học.|I do my homework after school.|“After school” chỉ thời gian tôi chọn làm bài.
Bạn tôi không thích chơi bóng bàn.|My friend doesn't like playing table tennis.|“Doesn't like” phủ định sở thích của chủ ngữ số ít.
Bạn ấy thích cầu lông hơn.|My friend prefers badminton.|“Prefers” đi với “my friend” và chỉ thích hơn.
Tôi không thích nghe nhạc quá to.|I don't like listening to loud music.|“Loud music” là nhạc quá lớn; “listen to” cần “to”.
Tôi thích nhạc nhẹ hơn.|I prefer quiet music.|“Prefer” nêu lựa chọn thích hơn; “quiet” là nhẹ, êm.
Mẹ tôi không thích đi mua sắm khi đông người.|My mother doesn't like shopping in crowds.|“In crowds” nghĩa là ở nơi đông người; “doesn't” đi với mẹ số ít.
Mẹ đi chợ vào sáng sớm.|She goes to the market early in the morning.|“Early in the morning” chỉ sáng sớm.
Tôi không thích đi bộ khi trời mưa lớn.|I don't like walking in heavy rain.|“In heavy rain” là dưới mưa lớn.
Tôi thường ở nhà vào ngày mưa.|I usually stay home on rainy days.|“Usually” chỉ thói quen; “on rainy days” chỉ ngày mưa.
Chị tôi không thích xem phim đáng sợ.|My older sister doesn't like watching scary movies.|“Scary movies” là phim đáng sợ; “doesn't like” là không thích.
Tôi không thích chơi một mình.|I don't like playing alone.|“Alone” nghĩa là một mình; “like playing” nói sở thích.
Bạn có không thích hoạt động nào không?|Is there an activity you don't like?|“Is there” hỏi có một hoạt động hay không; “don't like” bổ nghĩa cho nó.
Tôi không thích ngồi yên quá lâu.|I don't like sitting still for too long.|“Sitting still” là ngồi yên; “for too long” là quá lâu.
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
