import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-01-15": '''
Hôm nay tôi quên mang sổ nhật ký đến trường.|Today I forgot to bring my journal to school.|“Forgot to bring” là quên mang theo; “journal” là sổ nhật ký.
Tôi muốn ghi lại những việc đã làm trong ngày.|I wanted to write down what I did today.|“Wanted to” nói mong muốn; “write down” là ghi lại.
Bạn tôi cho tôi mượn một tờ giấy.|My friend gave me a sheet of paper.|“Gave me” là đã đưa cho tôi; “a sheet of paper” là một tờ giấy.
Tôi viết ngày tháng ở đầu trang.|I wrote the date at the top of the page.|“Wrote” là quá khứ của “write”; “at the top” là ở đầu trang.
Sáng nay tôi đến lớp sớm để tập hát.|This morning, I came to class early to practice singing.|“To practice” nêu mục đích đến sớm.
Chúng tôi tập cho buổi biểu diễn tuần sau.|We practiced for next week's performance.|“Practiced for” là tập luyện để chuẩn bị cho sự kiện.
Sau đó tôi làm một bài kiểm tra ngắn.|After that, I took a short test.|“After that” chỉ việc tiếp theo; “took a test” là làm bài kiểm tra.
Bài kiểm tra không khó như tôi lo.|The test wasn't as hard as I feared.|“Wasn't as hard as” nghĩa là không khó như đã lo.
Giờ ăn trưa, tôi giúp bạn tìm chiếc bút bị mất.|At lunchtime, I helped a friend find a lost pen.|“Helped ... find” là giúp ai tìm; “lost pen” là bút bị mất.
Chúng tôi tìm thấy nó dưới bàn.|We found it under a desk.|“Found” là đã tìm thấy; “under” nghĩa là ở dưới.
Buổi chiều, tôi dự buổi họp câu lạc bộ.|In the afternoon, I attended a club meeting.|“Attended” là đã tham dự; “club meeting” là buổi họp câu lạc bộ.
Tôi nhận nhiệm vụ làm tấm áp phích.|I agreed to make a poster.|“Agreed to” là đồng ý nhận việc; “poster” là áp phích.
Tôi về nhà muộn hơn thường lệ.|I got home later than usual.|“Later than usual” là muộn hơn thường ngày.
Tôi cần nấu cơm trước khi mẹ về.|I needed to cook rice before my mother got home.|“Needed to” là cần làm; “before” chỉ thứ tự.
Tôi kiểm tra nồi cơm rồi bắt đầu làm bài tập.|I checked the rice cooker and then started my homework.|“Then” nối việc sau; “rice cooker” là nồi cơm điện.
Điện thoại reo khi tôi đang học.|My phone rang while I was studying.|“While I was studying” mô tả việc đang diễn ra khi điện thoại reo.
Bạn gọi để hỏi về tấm áp phích.|My friend called to ask about the poster.|“To ask” nêu mục đích gọi điện.
Tôi ghi ý tưởng của bạn vào tờ giấy.|I wrote my friend's idea on the paper.|“Wrote ... on” là viết lên; “friend's” chỉ sở hữu.
Buổi tối, tôi chép những ghi chú này vào nhật ký.|In the evening, I copied these notes into my journal.|“Copied ... into” là chép nội dung vào nơi khác.
Dù bận, tôi vẫn vui vì đã giúp được mọi người.|Although I was busy, I was happy to help others.|“Although” nối hai ý đối lập; “happy to help” là vui khi giúp.
''',
    "a2-02-01": '''
Mỗi tuần tôi đi bơi hai lần.|I go swimming twice a week.|“Twice a week” nghĩa là hai lần mỗi tuần.
Tôi thường bơi vào thứ Ba và thứ Sáu.|I usually swim on Tuesdays and Fridays.|“On” dùng với thứ trong tuần; dạng số nhiều chỉ thói quen.
Các ngày thứ Hai, tôi tập đàn sau giờ học.|On Mondays, I practice the piano after school.|“On Mondays” chỉ mỗi thứ Hai; “practice” là luyện tập.
Tôi dành khoảng nửa tiếng cho việc tập đàn.|I spend about half an hour practicing.|“Spend ... practicing” diễn tả dành thời gian luyện tập.
Vào thứ Tư, tôi giúp mẹ đi chợ.|On Wednesdays, I help my mother with the shopping.|“Help ... with” là giúp ai làm việc gì.
Chúng tôi thường mua rau và trái cây.|We usually buy vegetables and fruit.|“Usually” chỉ thói quen mua sắm.
Tôi gặp bạn trong công viên vào chiều thứ Năm.|I meet my friends in the park on Thursday afternoons.|“On Thursday afternoons” chỉ các chiều thứ Năm.
Chúng tôi chơi cầu lông nếu trời đẹp.|We play badminton if the weather is nice.|“If” nêu điều kiện để chơi cầu lông.
Thứ Sáu là ngày bận nhất của tôi.|Friday is my busiest day.|“Busiest” là dạng so sánh nhất của “busy”.
Vào thứ Sáu, tôi đi bơi và học tiếng Anh.|On Fridays, I go swimming and study English.|“On Fridays” chỉ thói quen mỗi thứ Sáu; hai động từ kể hai hoạt động.
Sáng thứ Bảy, tôi dọn phòng.|On Saturday mornings, I clean my room.|“On Saturday mornings” nói thói quen mỗi sáng thứ Bảy.
Tôi giặt quần áo mỗi cuối tuần.|I do the laundry every weekend.|“Do the laundry” nghĩa là giặt quần áo.
Chiều thứ Bảy, tôi có thời gian đọc truyện.|On Saturday afternoons, I have time to read stories.|“Have time to read” là có thời gian đọc.
Tôi thường gọi cho ông bà vào Chủ nhật.|I often call my grandparents on Sundays.|“Often” chỉ tần suất; “on Sundays” chỉ mỗi Chủ nhật.
Đôi khi cả nhà đến thăm ông bà.|Sometimes the whole family visits them.|“Sometimes” nghĩa là đôi khi; “visits” đi với chủ ngữ số ít.
Tôi lập kế hoạch cho tuần mới vào tối Chủ nhật.|I plan the new week on Sunday evenings.|“Plan” là lập kế hoạch; “on Sunday evenings” chỉ thời điểm.
Tôi viết các việc quan trọng vào sổ.|I write important tasks in a notebook.|“Write ... in” là viết vào sổ; “tasks” là các việc cần làm.
Thói quen này giúp tôi không quên việc.|This habit helps me remember what I need to do.|“Helps me remember” là giúp tôi nhớ việc cần làm.
Tôi vẫn dành thời gian nghỉ ngơi mỗi ngày.|I still make time to rest every day.|“Make time to” là dành thời gian để làm gì.
Một tuần của tôi bận nhưng khá cân bằng.|My week is busy but fairly balanced.|“But” nối hai đặc điểm; “balanced” là cân bằng.
''',
    "a2-02-02": '''
Gần đây tôi bắt đầu một sở thích mới.|I recently started a new hobby.|“Recently” là gần đây; “started” là đã bắt đầu.
Tôi đang học cách chụp ảnh.|I am learning how to take photos.|“How to” diễn tả cách làm; “take photos” là chụp ảnh.
Trước đây tôi chỉ dùng điện thoại để chụp.|Before, I only used my phone to take pictures.|“Before” chỉ trước đây; “to take” nêu mục đích.
Bây giờ tôi mang theo một chiếc máy ảnh nhỏ.|Now I carry a small camera with me.|“Carry ... with me” là mang theo bên mình.
Tôi thích chụp hoa trong công viên.|I enjoy taking pictures of flowers in the park.|Sau “enjoy” dùng động từ thêm “-ing”.
Ánh sáng buổi sáng làm ảnh đẹp hơn.|Morning light makes my photos look better.|“Makes ... look better” nghĩa là làm cho trông đẹp hơn.
Tôi luyện chụp ảnh vào mỗi thứ Bảy.|I practice taking photos every Saturday.|Sau “practice” có thể dùng động từ thêm “-ing”.
Bạn tôi chỉ cho tôi cách chọn góc chụp.|My friend showed me how to choose an angle.|“Showed me how to” là chỉ cho tôi cách làm.
Tôi chưa giỏi, nhưng tôi học được điều mới mỗi tuần.|I'm not very good yet, but I learn something new every week.|“Yet” nghĩa là chưa; “every week” chỉ sự lặp lại.
Một sở thích mới của chị tôi là làm bánh.|My sister's new hobby is baking.|“Sister's” chỉ sở hữu; “baking” là làm bánh.
Chị ấy học công thức từ một cuốn sách.|She learns recipes from a book.|“Learns ... from” là học từ nguồn nào; “recipes” là công thức.
Đôi khi tôi giúp chị trộn bột.|Sometimes I help her mix the batter.|“Help her mix” là giúp chị trộn; “batter” là bột bánh đã pha.
Chúng tôi chia bánh cho hàng xóm.|We share the cakes with our neighbors.|“Share ... with” là chia cho người khác.
Bạn có muốn thử một sở thích mới không?|Would you like to try a new hobby?|“Would you like to” hỏi mong muốn một cách lịch sự.
Tôi muốn học vẽ bằng màu nước.|I'd like to learn watercolor painting.|“I'd like to” nghĩa là tôi muốn; “watercolor painting” là vẽ màu nước.
Tôi cần mua cọ và giấy trước.|I need to buy brushes and paper first.|“Need to” nói việc cần làm; “first” là trước tiên.
Tôi có thể bắt đầu bằng những bức tranh đơn giản.|I can start with simple pictures.|“Start with” là bắt đầu bằng; “can” chỉ khả năng.
Tôi không cần phải làm thật giỏi ngay.|I don't have to be good at it right away.|“Don't have to” nghĩa là không bắt buộc; “right away” là ngay.
Thử điều mới khiến thời gian rảnh thú vị hơn.|Trying something new makes free time more interesting.|Cụm “Trying something new” làm chủ ngữ của câu.
Tôi sẽ chọn một sở thích phù hợp với mình.|I'll choose a hobby that suits me.|“That suits me” nghĩa là phù hợp với tôi.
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
