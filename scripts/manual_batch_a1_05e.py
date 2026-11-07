import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-05-12": '''
Đây là bạn tôi, An.|This is my friend An.|“This is” dùng để giới thiệu người; “my friend” nêu mối quan hệ.
An sống ở Hà Nội.|An lives in Hanoi.|Tên riêng số ít làm “live” thêm “s”; “in” dùng với thành phố.
Bạn ấy sống gần một công viên.|He lives near a park.|“Near” nghĩa là gần; “a park” là một công viên chưa xác định.
Nhà An ở đường Trần Phú.|An's house is on Tran Phu Street.|“An's” là sở hữu cách; “on” dùng với tên đường.
An cao và có tóc ngắn.|An is tall and has short hair.|“Is” nối với tính từ “tall”; “has” diễn tả đặc điểm tóc.
An đeo kính.|An wears glasses.|Chủ ngữ số ít làm “wear” thêm “s”; “glasses” là kính đeo mắt.
Trong ảnh, An mặc áo xanh.|In the photo, An is wearing a blue shirt.|“Is wearing” mô tả trang phục trong ảnh; “blue” đứng trước “shirt”.
Bạn nào trong ảnh là An?|Which person in the photo is An?|“Which person” hỏi chọn một người; chủ ngữ số ít dùng “is”.
An là người đứng bên trái.|An is the person on the left.|“On the left” chỉ vị trí bên trái trong ảnh.
Đây là bạn tôi, Mai.|This is my friend Mai.|“This is” giới thiệu người đang nói tới; tên riêng viết hoa.
Mai sống ở Đà Nẵng.|Mai lives in Da Nang.|“Lives” đi với chủ ngữ số ít; “in” dùng trước thành phố.
Nhà Mai ở gần biển.|Mai's house is near the sea.|“Mai's” chỉ sở hữu; “near the sea” là gần biển.
Mai không cao lắm.|Mai isn't very tall.|“Isn't” là “is not”; “very” đứng trước tính từ “tall”.
Mai có tóc dài.|Mai has long hair.|“Has” đi với chủ ngữ số ít; “hair” nói chung không dùng số nhiều.
Mai có mắt nâu.|Mai has brown eyes.|“Eyes” số nhiều; tính từ “brown” đứng trước danh từ.
Trong ảnh, Mai mặc áo đỏ.|In the photo, Mai is wearing a red shirt.|“Is wearing” nói trang phục lúc chụp ảnh; “red” mô tả áo.
Bạn nào trong ảnh là Mai?|Which person in the photo is Mai?|“Which person” yêu cầu chọn người phù hợp trong ảnh.
Mai là người đứng bên phải.|Mai is the person on the right.|“On the right” chỉ vị trí bên phải.
An và Mai có sống cùng thành phố không?|Do An and Mai live in the same city?|Hai người tạo chủ ngữ số nhiều nên câu hỏi hiện tại đơn dùng “do”.
Không, họ sống ở hai thành phố khác nhau.|No, they live in different cities.|“They” số nhiều dùng “live”; “cities” là số nhiều của “city”.
''',
    "a1-05-13": '''
Bạn thân của bạn như thế nào?|What is your best friend like?|“What ... like?” hỏi tính cách hoặc đặc điểm của một người.
Bạn ấy rất tốt bụng.|She is very kind.|“Very” đứng trước tính từ “kind” để tăng mức độ.
Bạn ấy có hay cười không?|Does she smile a lot?|Câu hỏi hiện tại đơn với “she” dùng “does”; “a lot” là thường xuyên hoặc nhiều.
Có, bạn ấy rất vui tính.|Yes, she is very funny.|“Funny” là tính từ sau “is”; “yes” xác nhận.
Bạn ấy hơi nhút nhát à?|Is she a little shy?|Câu hỏi với “be” đảo “is” lên trước “she”; “a little” giảm mức độ.
Không, bạn ấy rất tự tin.|No, she is very confident.|“No” phủ định ý trước; “confident” là tính từ chỉ tự tin.
Bạn ấy thích làm gì?|What does she like doing?|“She” số ít nên câu hỏi dùng “does”; sau “like” có thể dùng “doing”.
Bạn ấy thích đọc sách.|She likes reading books.|“She” làm “like” thêm “s”; “reading” chỉ sở thích.
Bạn ấy thích thể thao không?|Does she like sports?|Sau “does” dùng “like” nguyên mẫu; “sports” là thể thao nói chung.
Có, bạn ấy chơi cầu lông.|Yes, she plays badminton.|“She” làm “play” thêm “s”; “yes” xác nhận.
Bạn ấy chơi vào khi nào?|When does she play?|“When” hỏi thời gian; “does” dùng với chủ ngữ số ít.
Bạn ấy chơi vào Chủ nhật.|She plays on Sunday.|“On” dùng trước ngày trong tuần; “plays” đi với “she”.
Bạn ấy có thích âm nhạc không?|Does she like music?|Câu hỏi hiện tại đơn với “she” dùng “does”.
Có, bạn ấy thích nhạc pop.|Yes, she likes pop music.|“Likes” đi với “she”; “pop music” là nhạc pop.
Bạn ấy có chơi nhạc cụ không?|Does she play an instrument?|“An” đứng trước âm nguyên âm đầu của “instrument”.
Có, bạn ấy chơi đàn piano.|Yes, she plays the piano.|Dùng “the” trước tên nhạc cụ trong cách nói “play the piano”.
Bạn ấy có thích nấu ăn không?|Does she like cooking?|Sau “like” dùng dạng “-ing” để chỉ hoạt động.
Không, bạn ấy thích vẽ hơn.|No, she prefers drawing.|“Prefers” diễn tả thích hơn; chủ ngữ “she” làm động từ thêm “s”.
Hai bạn có sở thích chung không?|Do you share a hobby?|“Do” tạo câu hỏi với “you”; “share a hobby” là có chung sở thích.
Có, chúng tôi đều thích đọc sách.|Yes, we both like reading books.|“Both” nhấn mạnh cả hai; “reading books” nêu sở thích chung.
''',
    "a1-05-14": '''
Bạn muốn làm gì chiều nay?|What do you want to do this afternoon?|“Want to + động từ nguyên mẫu” hỏi mong muốn; “this afternoon” không cần giới từ.
Tôi muốn đi công viên.|I want to go to the park.|“Want to go” diễn tả mong muốn đi; “to” chỉ điểm đến.
Chúng ta cùng đi nhé?|Shall we go together?|“Shall we” đưa ra lời đề nghị; “together” là cùng nhau.
Bạn rảnh lúc nào?|When are you free?|Câu hỏi với “be” đảo “are” lên trước “you”.
Tôi rảnh sau ba giờ.|I'm free after three o'clock.|“After” chỉ thời điểm muộn hơn ba giờ; “I'm” là “I am”.
Bạn có muốn gặp lúc bốn giờ không?|Would you like to meet at four?|“Would you like to” là lời mời lịch sự; “at” đứng trước giờ.
Được, bốn giờ rất tốt.|Yes, four o'clock is good.|“Four o'clock” là thời điểm được đề xuất; “is good” nghĩa là phù hợp.
Chúng ta gặp ở đâu?|Where shall we meet?|“Where” hỏi địa điểm; “shall we” dùng khi cùng quyết định.
Chúng ta gặp ở cổng công viên nhé.|Let's meet at the park gate.|“Let's” đề nghị cùng làm; “at” chỉ điểm gặp cụ thể.
Bạn có muốn rủ Nam không?|Do you want to invite Nam?|Sau “want to” dùng động từ nguyên mẫu “invite”.
Có, Nam cũng thích công viên.|Yes, Nam likes the park too.|“Too” ở cuối nghĩa là cũng; “Nam” số ít làm “like” thêm “s”.
Nam có rảnh vào thứ Bảy không?|Is Nam free on Saturday?|Câu hỏi với “be” bắt đầu bằng “is”; “on” dùng trước thứ.
Tôi sẽ hỏi Nam.|I'll ask Nam.|“I'll” là “I will”; “ask” là hỏi.
Nam nói bạn ấy bận.|Nam says he is busy.|“Says” đi với chủ ngữ số ít; mệnh đề sau nêu lời Nam nói.
Vậy chúng ta đi vào Chủ nhật nhé.|Then let's go on Sunday.|“Then” nối với thông tin trước; “on” dùng với Chủ nhật.
Chủ nhật bạn có rảnh không?|Are you free on Sunday?|Câu hỏi với tính từ “free” dùng “are”; “on” đi với ngày.
Có, tôi rảnh cả ngày.|Yes, I'm free all day.|“All day” nghĩa là cả ngày; “I'm” là “I am”.
Tôi sẽ nhắn giờ hẹn cho bạn.|I'll text you the meeting time.|“Text + người + thông tin” nghĩa là nhắn thông tin cho người đó.
Hẹn gặp bạn vào Chủ nhật.|See you on Sunday.|“See you” là lời chào khi đã hẹn; “on” dùng với ngày.
Cảm ơn bạn đã rủ tôi.|Thank you for inviting me.|Sau giới từ “for”, động từ “invite” dùng dạng “-ing”.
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
