import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-02-09": '''
Sở thích yêu thích của tôi là chăm cây.|My favorite hobby is caring for plants.|“Favorite hobby” là sở thích yêu thích; “caring for” là chăm sóc.
Tôi bắt đầu sở thích này vào năm ngoái.|I started this hobby last year.|“Started” kể thời điểm bắt đầu; “last year” là năm ngoái.
Ban đầu tôi chỉ có một cây nhỏ.|At first, I had only one small plant.|“At first” là ban đầu; “had” là quá khứ của “have”.
Hiện nay tôi có năm cây trên ban công.|Now I have five plants on the balcony.|“Now” đối chiếu với trước đây; “on the balcony” là trên ban công.
Tôi tưới cây vào mỗi buổi sáng.|I water the plants every morning.|“Every morning” chỉ việc làm thường xuyên.
Tôi kiểm tra đất trước khi thêm nước.|I check the soil before adding water.|“Before adding” chỉ việc kiểm tra xảy ra trước khi tưới.
Một số cây cần nhiều ánh sáng hơn những cây khác.|Some plants need more light than others.|“More ... than” so sánh nhu cầu ánh sáng.
Tôi chuyển chậu cây đến chỗ có nắng.|I move the pots to a sunny place.|“Move ... to” là chuyển đến; “sunny place” là chỗ có nắng.
Tôi thích nhìn lá mới xuất hiện.|I enjoy watching new leaves appear.|Sau “enjoy” dùng “watching”; “appear” là xuất hiện.
Điều đó khiến tôi thấy công sức của mình có ích.|It makes me feel that my work matters.|“Makes me feel” là khiến tôi cảm thấy; “matters” là có ý nghĩa.
Tôi học tên cây từ sách và bạn bè.|I learn plant names from books and friends.|“Learn ... from” là học từ nguồn nào.
Tôi cũng ghi lại ngày mình mua từng cây.|I also write down when I bought each plant.|“Write down” là ghi lại; “when I bought” chỉ ngày mua.
Khi đi xa, tôi nhờ chị tưới cây giúp.|When I travel, I ask my sister to water them.|“Ask ... to” là nhờ ai làm gì; “them” thay cho cây.
Chị ấy gửi ảnh để tôi biết cây vẫn khỏe.|She sends me photos so I know the plants are doing well.|“So” nêu mục đích; “doing well” là phát triển ổn.
Tôi không cần nhiều tiền cho sở thích này.|I don't need much money for this hobby.|“Much money” dùng với danh từ không đếm được.
Tôi có thể dùng lại những chiếc chậu cũ.|I can reuse old pots.|“Reuse” nghĩa là dùng lại; “can” chỉ khả năng.
Đôi khi tôi tặng một cây nhỏ cho bạn.|Sometimes I give a small plant to a friend.|“Give ... to” là tặng cho; “sometimes” chỉ đôi khi.
Bạn tôi thích món quà vì có thể chăm nó.|My friend likes the gift because she can care for it.|“Because” nêu lý do; “care for it” là chăm cây.
Chăm cây giúp tôi kiên nhẫn hơn.|Caring for plants helps me become more patient.|Cụm “Caring for plants” làm chủ ngữ; “more patient” là kiên nhẫn hơn.
Tôi hy vọng tiếp tục sở thích này lâu dài.|I hope to continue this hobby for a long time.|“Hope to continue” nghĩa là mong tiếp tục.
''',
    "a2-02-10": '''
Tôi muốn hình thành thói quen đọc sách mỗi ngày.|I want to make reading a daily habit.|“Make ... a daily habit” là biến việc đọc thành thói quen hằng ngày.
Tôi sẽ bắt đầu bằng mười phút mỗi tối.|I'll start with ten minutes every evening.|“Start with” là bắt đầu bằng; “every evening” chỉ tần suất.
Tôi đặt một cuốn sách cạnh giường.|I put a book beside my bed.|“Beside” nghĩa là cạnh; vị trí này giúp dễ nhớ đọc.
Tôi sẽ đọc trước khi dùng điện thoại.|I'll read before using my phone.|“Before using” chỉ thứ tự; “I'll” nói kế hoạch.
Tôi chọn sách ngắn để bắt đầu dễ hơn.|I choose short books to make it easier to start.|“To make it easier” nêu mục đích chọn sách ngắn.
Nếu bận, tôi chỉ đọc hai trang.|If I'm busy, I'll read just two pages.|“If” nêu tình huống; “just” nhấn mạnh số trang ít.
Quan trọng là tôi không bỏ hẳn một ngày.|The important thing is not to skip a day completely.|“Not to skip” là không bỏ qua; “completely” là hoàn toàn.
Tôi sẽ đánh dấu mỗi ngày đã đọc trên lịch.|I'll mark each day I read on a calendar.|“Mark ... on a calendar” là đánh dấu trên lịch.
Nhìn các dấu đó giúp tôi có động lực.|Seeing those marks helps me stay motivated.|Cụm “Seeing those marks” làm chủ ngữ; “motivated” là có động lực.
Tôi đặt mục tiêu đọc một cuốn sách mỗi tháng.|I set a goal of reading one book a month.|“Set a goal of” là đặt mục tiêu; “a month” là mỗi tháng.
Tôi không cần đọc quá nhanh.|I don't need to read too fast.|“Don't need to” là không cần; “too fast” là quá nhanh.
Tôi sẽ chọn giờ đọc cố định.|I'll choose a regular time to read.|“Regular time” là khung giờ cố định.
Bạn tôi muốn tạo thói quen tập thể dục.|My friend wants to build an exercise habit.|“Build a habit” là hình thành thói quen; “exercise” là tập thể dục.
Bạn ấy dự định đi bộ sau bữa trưa.|She plans to walk after lunch.|“Plans to” diễn tả dự định; “after lunch” chỉ thời điểm.
Bạn ấy để giày gần cửa để dễ nhớ.|She keeps her shoes by the door as a reminder.|“As a reminder” nêu mục đích để giày gần cửa.
Chúng tôi sẽ hỏi thăm tiến độ của nhau mỗi tuần.|We'll ask each other about our progress every week.|“Each other” là lẫn nhau; “progress” là tiến độ.
Nếu bỏ lỡ một ngày, chúng tôi sẽ bắt đầu lại hôm sau.|If we miss a day, we'll start again the next day.|“If” nêu điều kiện; “the next day” là ngày hôm sau.
Một ngày bỏ lỡ không có nghĩa là kế hoạch thất bại.|Missing one day doesn't mean the plan has failed.|Cụm “Missing one day” làm chủ ngữ; “doesn't mean” là không có nghĩa.
Thói quen tốt cần thời gian để phát triển.|A good habit takes time to develop.|“Takes time to” nghĩa là cần thời gian để làm được.
Tôi sẽ xem lại kế hoạch sau một tháng.|I'll review my plan after a month.|“Review” là xem lại; “after a month” chỉ thời điểm.
''',
    "a2-02-11": '''
Bạn thường làm gì vào các tối thứ Ba?|What do you usually do on Tuesday evenings?|“On Tuesday evenings” hỏi việc lặp lại mỗi tối thứ Ba.
Tôi thường đi học nhảy.|I usually go to a dance class.|“Usually” chỉ thói quen; “dance class” là lớp học nhảy.
Bạn bắt đầu học nhảy từ khi nào?|When did you start taking dance classes?|“When did you start” hỏi thời điểm bắt đầu trong quá khứ.
Tôi mới bắt đầu ba tuần trước.|I started just three weeks ago.|“Just three weeks ago” là mới ba tuần trước.
Vậy đó là sở thích mới của bạn à?|So is that your new hobby?|“So” nối với thông tin vừa nghe; “new hobby” là sở thích mới.
Đúng vậy, trước đây tôi chỉ chơi bóng rổ.|Yes. Before that, I only played basketball.|“Before that” chỉ thời gian trước khi học nhảy.
Bạn còn chơi bóng rổ không?|Do you still play basketball?|“Still” hỏi liệu việc cũ còn tiếp tục không.
Có, tôi chơi vào các sáng Chủ nhật.|Yes, I play on Sunday mornings.|“On Sunday mornings” chỉ thói quen mỗi sáng Chủ nhật.
Một tuần bạn học nhảy mấy lần?|How many times a week do you have dance class?|“How many times a week” hỏi tần suất.
Chỉ một lần, vào tối thứ Ba.|Just once, on Tuesday evenings.|“Once” là một lần; “on” đi với buổi của thứ.
Bạn thích điều gì ở lớp học đó?|What do you like about the class?|“Like about” hỏi điểm yêu thích của một điều.
Tôi thích âm nhạc và những người bạn mới.|I like the music and my new friends.|“The music” chỉ nhạc trong lớp; “new friends” là bạn mới.
Học những bước nhảy có khó không?|Is it hard to learn the dance steps?|“Is it hard to” hỏi một việc có khó không; “steps” là bước nhảy.
Lúc đầu hơi khó, nhưng giờ dễ hơn rồi.|It was a little hard at first, but it's easier now.|“At first” đối chiếu với “now”; “easier” là dễ hơn.
Bạn có tập ở nhà không?|Do you practice at home?|“Do you” hỏi thói quen; “at home” chỉ nơi tập.
Có, tôi tập khoảng mười phút mỗi ngày.|Yes, I practice for about ten minutes a day.|“For about ten minutes” chỉ thời lượng; “a day” là mỗi ngày.
Tôi có thể đến xem lớp của bạn không?|Can I come and watch your class?|“Can I” hỏi xin phép; “come and watch” là đến xem.
Được chứ, khách có thể xem buổi học tuần sau.|Sure. Visitors can watch next week's class.|“Visitors” là khách; “next week's” chỉ buổi học tuần sau.
Tôi sẽ đến và cổ vũ bạn.|I'll come and cheer you on.|“Cheer you on” nghĩa là cổ vũ bạn.
Cảm ơn, có bạn ở đó tôi sẽ bớt lo.|Thanks. I'll feel less nervous with you there.|“Less nervous” là bớt lo; “with you there” nêu điều giúp yên tâm.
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
