import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-05-06": '''
Điều thú vị nhất trong kỳ nghỉ là một chuyến đi thuyền.|The most interesting part of my holiday was a boat trip.|“The most interesting” là thú vị nhất; “was” kể chuyện đã qua.
Chúng tôi lên thuyền vào sáng sớm.|We got on the boat early in the morning.|“Got on” nghĩa là lên thuyền; “early” là sớm.
Mặt nước rất yên và trong.|The water was calm and clear.|“Calm and clear” mô tả mặt nước yên, trong.
Người hướng dẫn chỉ cho chúng tôi một đàn chim.|Our guide pointed out a group of birds to us.|“Pointed out” nghĩa là chỉ cho thấy; “a group of” là một đàn.
Đó là lần đầu tôi nhìn thấy nhiều chim như vậy.|It was my first time seeing so many birds.|“My first time seeing” nghĩa là lần đầu nhìn thấy.
Một con chim bay rất gần thuyền.|One bird flew very close to the boat.|“Flew” là quá khứ của “fly”; “close to” là gần.
Tôi chụp một bức ảnh nhưng ảnh hơi mờ.|I took a photo, but it was a little blurry.|“But” nối hai ý; “blurry” nghĩa là mờ.
Chúng tôi cũng nhìn thấy những cây mọc trong nước.|We also saw trees growing in the water.|“Growing in the water” mô tả vị trí mọc của cây.
Người hướng dẫn giải thích vì sao chúng sống được ở đó.|The guide explained why they could grow there.|“Explained why” là giải thích lý do; “they” thay cho cây.
Tôi học được một điều mới về thiên nhiên.|I learned something new about nature.|“Learned ... about” là học được điều gì về một chủ đề.
Em gái tôi thích nhìn những con cá nhỏ.|My younger sister enjoyed watching the small fish.|Sau “enjoyed” dùng động từ thêm “-ing”.
Chúng bơi dưới bóng của thuyền.|They swam in the boat's shadow.|“Swam” là quá khứ của “swim”; “boat's” chỉ sở hữu.
Chuyến đi kéo dài gần một tiếng.|The trip lasted almost an hour.|“Lasted” nói thời lượng; “almost” là gần.
Trước khi xuống thuyền, chúng tôi cảm ơn người hướng dẫn.|Before getting off the boat, we thanked our guide.|“Before getting off” chỉ việc xảy ra trước khi xuống.
Trên bờ có một quầy bán nước nhỏ.|There was a small drinks stand on the shore.|“There was” chỉ có một nơi; “on the shore” là trên bờ.
Tôi mua nước chanh cho cả nhà.|I bought lemonade for my family.|“Bought” là đã mua; “for” chỉ người nhận.
Chúng tôi ngồi nghỉ và nói về những con chim, những cái cây.|We rested and talked about the birds and trees.|“Talked about” là nói về; “rested” là đã nghỉ.
Tôi vẫn nhớ màu của mặt nước buổi sáng.|I still remember the color of the water that morning.|“Still remember” là vẫn nhớ; “that morning” chỉ buổi sáng ấy.
Tối đó tôi viết về chuyến đi trong nhật ký.|That evening, I wrote about the trip in my journal.|“Wrote about” là viết về; “in my journal” là trong nhật ký.
Chuyến đi làm kỳ nghỉ của tôi đặc biệt hơn.|The boat trip made my holiday more special.|“Made ... more special” nghĩa là làm điều gì đặc biệt hơn.
''',
    "a2-05-07": '''
Trong kỳ nghỉ, tôi gặp một sự cố nhỏ.|I had a small problem during my holiday.|“Had a problem” là gặp sự cố; “during” chỉ trong kỳ nghỉ.
Sáng hôm đó, tôi để quên mũ trên xe buýt.|That morning, I left my hat on the bus.|“Left ... on the bus” là để quên trên xe.
Tôi chỉ nhận ra sau khi đến bãi biển.|I only noticed after I got to the beach.|“Only noticed” là chỉ nhận ra; “after” chỉ thời điểm.
Trời rất nắng nên tôi cần chiếc mũ.|It was very sunny, so I needed the hat.|“So” nêu kết quả; “needed” là đã cần.
Tôi quay lại trạm nhưng xe đã đi.|I went back to the stop, but the bus was gone.|“Went back” là quay lại; “was gone” là đã đi mất.
Tôi hỏi nhân viên ở trạm phải làm gì.|I asked the worker at the stop what to do.|“Asked ... what to do” là hỏi cách xử lý.
Anh ấy đưa tôi số điện thoại của hãng xe.|He gave me the bus company's phone number.|“Gave me” là đưa cho tôi; “company's” chỉ sở hữu.
Tôi gọi và tả chiếc mũ màu xanh.|I called and described my blue hat.|“Described” nghĩa là mô tả; “blue hat” là mũ xanh.
Nhân viên nói họ sẽ kiểm tra xe.|The staff said they would check the bus.|“Would check” thuật lại việc họ dự định làm.
Trong lúc chờ, tôi mượn mũ của anh trai.|While I waited, I borrowed my brother's hat.|“While” chỉ khoảng thời gian chờ; “borrowed” là mượn.
Chiếc mũ đó hơi rộng nhưng vẫn dùng được.|It was a little big, but it worked.|“A little big” là hơi rộng; “but” nối ý tương phản.
Chúng tôi vẫn đi dạo gần biển.|We still walked near the sea.|“Still” nhấn mạnh việc đi dạo vẫn diễn ra.
Một giờ sau, hãng xe gọi lại.|An hour later, the bus company called back.|“Called back” nghĩa là gọi lại; “an hour later” là một giờ sau.
Họ tìm thấy mũ dưới ghế.|They found my hat under a seat.|“Found” là đã tìm thấy; “under” là bên dưới.
Tôi có thể nhận mũ ở bến xe chiều đó.|I could collect it at the bus station that afternoon.|“Could collect it” là có thể đến nhận; “that afternoon” là chiều đó.
Tôi cảm ơn nhân viên đã giúp.|I thanked the staff for their help.|“Thanked ... for” là cảm ơn ai vì việc gì.
Buổi chiều, bố đưa tôi đến bến xe.|In the afternoon, my father took me to the bus station.|“Took me to” là đưa tôi đến một nơi.
Tôi nhận lại chiếc mũ và kiểm tra túi.|I got my hat back and checked my bag.|“Got ... back” là nhận lại; “checked” là kiểm tra.
Sự cố nhỏ đó không làm hỏng kỳ nghỉ.|That small problem didn't ruin the holiday.|“Didn't ruin” nghĩa là không làm hỏng; “holiday” là kỳ nghỉ.
Từ đó tôi luôn kiểm tra ghế trước khi xuống xe.|Now I always check my seat before getting off a bus.|“Before getting off” chỉ việc kiểm tra trước khi xuống xe.
''',
    "a2-05-08": '''
Trong kỳ nghỉ, thứ Hai và thứ Ba rất khác nhau.|On holiday, Monday and Tuesday were very different.|“Were” nói về hai ngày đã qua; “very different” là rất khác.
Thứ Hai trời nắng, còn thứ Ba trời mưa.|Monday was sunny, while Tuesday was rainy.|“While” dùng để đối chiếu hai ngày.
Chúng tôi ra bãi biển vào thứ Hai.|We went to the beach on Monday.|“Went” là quá khứ của “go”; “on” đi với ngày.
Thứ Ba chúng tôi ở trong thành phố.|On Tuesday, we stayed in the city.|“Stayed” là đã ở lại; “in the city” là trong thành phố.
Thứ Hai tôi dậy sớm hơn.|I got up earlier on Monday.|“Earlier” là dạng so sánh hơn của “early”.
Thứ Ba tôi ngủ thêm một tiếng.|On Tuesday, I slept for an extra hour.|“An extra hour” là thêm một tiếng.
Bữa sáng thứ Hai rất nhanh.|Monday's breakfast was quick.|“Monday's” chỉ sở hữu; “quick” nghĩa là nhanh.
Thứ Ba chúng tôi ăn sáng thong thả.|On Tuesday, we took our time over breakfast.|“Took our time” là không vội; “over breakfast” chỉ bữa sáng.
Tôi bơi vào buổi sáng thứ Hai.|I swam on Monday morning.|“Swam” là quá khứ của “swim”.
Sáng thứ Ba, tôi đi thăm bảo tàng.|On Tuesday morning, I visited a museum.|“Visited” là đã tham quan; “on” đi với buổi của ngày.
Ở bãi biển, chúng tôi chụp nhiều ảnh.|At the beach, we took many photos.|“Took photos” là chụp ảnh; “at” chỉ nơi.
Ở bảo tàng, tôi học được nhiều điều mới.|At the museum, I learned many new things.|“Learned” là đã học được; “many new things” là nhiều điều mới.
Bữa trưa thứ Hai là bánh mì kẹp.|On Monday, we had sandwiches for lunch.|“Had ... for lunch” là ăn món gì vào bữa trưa.
Bữa trưa thứ Ba là cơm với gà.|On Tuesday, we had rice and chicken for lunch.|“Had ... for lunch” nêu món ăn của ngày thứ Ba.
Tôi thích món ăn ngày thứ Ba hơn.|I preferred Tuesday's food.|“Preferred” là đã thích hơn; “Tuesday's” chỉ món của thứ Ba.
Nhưng tôi thích thời tiết thứ Hai hơn.|But I preferred Monday's weather.|“But” đối chiếu sở thích đồ ăn và thời tiết.
Chúng tôi hoạt động nhiều hơn vào thứ Hai.|We were more active on Monday.|“More active” so sánh mức độ hoạt động giữa hai ngày.
Ngày thứ Ba yên tĩnh hơn.|Tuesday was quieter.|“Quieter” là yên tĩnh hơn.
Mỗi ngày cho tôi một kỷ niệm khác nhau.|Each day gave me a different memory.|“Each day” dùng động từ số ít; “gave me” là mang lại.
Tôi vui vì đã trải nghiệm cả hai ngày.|I'm glad I experienced both days.|“Both” chỉ cả hai ngày; “experienced” là đã trải nghiệm.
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
