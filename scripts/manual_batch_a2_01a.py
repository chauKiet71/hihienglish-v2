import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-01-03": '''
Sáng nay tôi thức dậy lúc sáu giờ.|I woke up at six this morning.|“Woke up” là quá khứ của “wake up”; “this morning” chỉ sáng nay.
Tôi tắt chuông báo thức ngay.|I turned off my alarm right away.|“Turned off” nói hành động tắt đã xảy ra.
Tôi mở cửa sổ để phòng thoáng hơn.|I opened the window to let some fresh air in.|“To let” nêu mục đích; “fresh air” là không khí trong lành.
Sau đó tôi rửa mặt bằng nước lạnh.|Then I washed my face with cold water.|“Then” chỉ việc tiếp theo; “washed” là dạng quá khứ.
Tôi đánh răng trước khi ăn sáng.|I brushed my teeth before breakfast.|“Brushed” kể việc đã làm; “before” chỉ thứ tự.
Tôi mặc áo sơ mi màu xanh.|I put on a blue shirt.|“Put on” nghĩa là mặc; dạng quá khứ của “put” vẫn là “put”.
Mẹ tôi đã làm bánh mì cho cả nhà.|My mother made sandwiches for the family.|“Made” là quá khứ của “make”; “for” chỉ người nhận.
Tôi ăn một chiếc bánh mì và một quả chuối.|I ate a sandwich and a banana.|“Ate” là quá khứ của “eat”.
Tôi uống một cốc sữa trước khi ra khỏi nhà.|I drank a glass of milk before leaving home.|“Drank” là quá khứ của “drink”; “before leaving” chỉ thứ tự.
Em trai tôi đã không ăn sáng.|My younger brother didn't have breakfast.|Sau “didn't” dùng động từ nguyên mẫu “have”.
Tôi đã nhắc em ấy mang theo hộp cơm.|I reminded him to take his lunchbox.|“Reminded him to” diễn tả nhắc ai làm gì.
Chúng tôi rời nhà lúc bảy giờ.|We left home at seven.|“Left” là quá khứ của “leave”; “at” đứng trước giờ.
Trên đường đi, tôi gặp một người bạn.|On the way, I met a friend.|“Met” là quá khứ của “meet”; “on the way” nghĩa là trên đường.
Bạn ấy hỏi: “Bạn ngủ ngon không?”|She asked, “Did you sleep well?”|“Did” mở câu hỏi về giấc ngủ đêm trước; “asked” là đã hỏi.
Tôi đáp: “Tôi ngủ rất ngon.”|I replied, “I slept very well.”|“Slept” là quá khứ của “sleep”; “replied” là đã trả lời.
Chúng tôi đi bộ cùng nhau đến trạm xe buýt.|We walked to the bus stop together.|“Walked” kể hành động đã xảy ra; “together” là cùng nhau.
Xe buýt đến sớm hơn thường lệ.|The bus arrived earlier than usual.|“Earlier than usual” nghĩa là sớm hơn thường lệ.
Tôi đến trường lúc bảy giờ ba mươi.|I got to school at seven thirty.|“Got to” là đã đến một nơi; “at” chỉ giờ.
Trước giờ học, tôi đọc lại ghi chú của mình.|Before class, I read over my notes.|“Read over” là xem lại; “read” ở quá khứ vẫn viết giống hiện tại.
Buổi sáng của tôi bắt đầu khá suôn sẻ.|My morning started quite smoothly.|“Started” là quá khứ; “quite smoothly” nghĩa là khá suôn sẻ.
''',
    "a2-01-04": '''
Chiều qua tôi học xong lúc bốn giờ.|Yesterday afternoon, I finished class at four.|“Yesterday afternoon” chỉ chiều hôm qua; “finished” là quá khứ.
Tôi cất sách vào cặp trước khi ra về.|I put my books in my bag before leaving.|“Put” ở quá khứ không đổi dạng; “before leaving” là trước khi đi.
Một người bạn rủ tôi đến thư viện.|A friend invited me to the library.|“Invited” nghĩa là đã mời; “to” chỉ nơi đến.
Chúng tôi tìm một cuốn sách về thiên nhiên.|We looked for a book about nature.|“Looked for” nghĩa là đã tìm kiếm.
Tôi mượn sách bằng thẻ thư viện.|I borrowed a book with my library card.|“Borrowed” là mượn; “with” chỉ công cụ dùng để mượn.
Bạn tôi trả lại hai cuốn sách cũ.|My friend returned two old books.|“Returned” diễn tả hành động trả lại đã xảy ra.
Sau đó chúng tôi mua nước ở cửa hàng nhỏ.|After that, we bought drinks at a small shop.|“After that” nối các sự việc; “bought” là quá khứ của “buy”.
Trời khá nóng nên tôi chọn nước lạnh.|It was quite hot, so I chose a cold drink.|“So” nêu kết quả; “chose” là quá khứ của “choose”.
Tôi về nhà bằng xe buýt lúc năm giờ.|I took the bus home at five.|“Took the bus” là đã đi xe buýt.
Xe buýt đông nhưng tôi vẫn tìm được chỗ ngồi.|The bus was crowded, but I still found a seat.|“But” nối ý trái ngược; “found” là quá khứ của “find”.
Khi về đến nhà, tôi tưới cây trên ban công.|When I got home, I watered the plants on the balcony.|“When” chỉ thời điểm; “watered” là đã tưới.
Tôi thấy một bông hoa mới nở.|I saw a new flower in bloom.|“Saw” là quá khứ của “see”; “in bloom” là đang nở.
Em gái tôi giúp tôi cho mèo ăn.|My younger sister helped me feed the cat.|“Helped me feed” nghĩa là giúp tôi cho ăn.
Con mèo ăn hết thức ăn rất nhanh.|The cat ate all its food very quickly.|“Ate” là đã ăn; “very quickly” chỉ tốc độ.
Tôi làm bài tập toán trước bữa tối.|I did my math homework before dinner.|“Did” là quá khứ của “do”; “before” chỉ thứ tự.
Có một bài khó nên tôi hỏi bố.|One question was difficult, so I asked my father.|“So” chỉ lý do dẫn đến việc hỏi bố.
Bố giải thích bài đó cho tôi từng bước.|My father explained it to me step by step.|“Explained ... to me” là giải thích cho tôi; “step by step” là từng bước.
Cuối cùng tôi đã tự giải được bài.|In the end, I solved it by myself.|“In the end” nêu kết quả cuối; “by myself” là tự mình.
Tôi nghỉ một lát sau khi xong bài tập.|I rested for a while after finishing my homework.|“After finishing” chỉ việc nghỉ xảy ra sau khi làm xong.
Buổi chiều ấy bận rộn nhưng vui.|That afternoon was busy but enjoyable.|“Was” kể về một buổi chiều đã qua; “but” nối hai đặc điểm.
''',
    "a2-01-05": '''
Tối qua tôi ăn cơm cùng gia đình.|I had dinner with my family last night.|“Had dinner” kể bữa tối đã qua; “last night” là tối qua.
Chúng tôi ăn cá và rau.|We ate fish and vegetables.|“Ate” là quá khứ của “eat”.
Mẹ hỏi tôi hôm nay ở trường thế nào.|My mother asked about my day at school.|“Asked about” nghĩa là hỏi về một việc.
Tôi kể cho mẹ nghe về bài kiểm tra.|I told her about the test.|“Told her about” là kể cho mẹ về điều gì.
Em trai tôi nói một câu chuyện vui.|My younger brother told a funny story.|“Told” là quá khứ của “tell”; “funny” là vui.
Cả nhà đã cười rất nhiều.|Everyone laughed a lot.|“Laughed” nói hành động cười đã diễn ra.
Sau bữa tối, tôi giúp bố rửa bát.|After dinner, I helped my father wash the dishes.|“Helped ... wash” là giúp ai làm việc gì.
Tôi lau bàn trong khi bố cất bát.|I wiped the table while my father put the dishes away.|“While” nối hai việc cùng lúc; “put ... away” là cất đi.
Sau đó tôi gọi điện cho bà.|Then I called my grandmother.|“Then” chỉ việc tiếp theo; “called” là đã gọi điện.
Bà hỏi liệu tôi có khỏe không.|She asked if I was well.|“Asked if” kể lại câu hỏi có hoặc không.
Tôi bảo bà rằng tôi vẫn khỏe.|I told her that I was fine.|“Told her that” dẫn điều tôi đã nói với bà.
Chúng tôi trò chuyện trong mười phút.|We talked for ten minutes.|“For ten minutes” chỉ khoảng thời gian trò chuyện.
Tôi xem dự báo thời tiết trước khi đi ngủ.|I checked the weather forecast before bed.|“Checked” nghĩa là đã xem; “before bed” là trước giờ ngủ.
Dự báo nói sáng mai sẽ mưa.|The forecast said it would rain the next morning.|“Would rain” diễn tả tương lai nhìn từ tối hôm trước.
Tôi đặt một chiếc ô cạnh cửa.|I put an umbrella by the door.|“Put” không đổi ở quá khứ; “by the door” là cạnh cửa.
Tôi chuẩn bị quần áo cho ngày hôm sau.|I prepared my clothes for the next day.|“Prepared” là đã chuẩn bị; “for” nêu mục đích.
Tôi đọc một chương sách trên giường.|I read one chapter in bed.|“Read” dạng quá khứ viết giống hiện tại; “chapter” là chương sách.
Cuốn sách hay đến mức tôi muốn đọc tiếp.|The book was so good that I wanted to keep reading.|“So ... that” diễn tả mức độ và kết quả.
Nhưng tôi tắt đèn lúc mười giờ.|But I turned off the light at ten.|“Turned off” là đã tắt; “at ten” chỉ thời điểm.
Tôi ngủ ngon vì mệt sau một ngày bận rộn.|I slept well because I was tired after a busy day.|“Because” nêu lý do; “after a busy day” là sau một ngày bận rộn.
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
