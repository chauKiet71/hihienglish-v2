import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-13-03": '''
Bố tôi là giáo viên.|My father is a teacher.|Tên nghề số ít “teacher” cần mạo từ “a”.
Bố dạy môn Toán.|He teaches math.|Với chủ ngữ “he”, động từ hiện tại đơn thêm “es”: “teaches”.
Bố làm việc ở trường gần nhà.|He works at a school near our home.|“Works at” nêu nơi làm việc; “near” nghĩa là gần.
Mẹ tôi là bác sĩ.|My mother is a doctor.|“A doctor” chỉ nghề bác sĩ của mẹ.
Mẹ khám bệnh cho trẻ em.|She sees children who are sick.|“Sees” ở đây nghĩa là khám cho bệnh nhân; “who are sick” bổ nghĩa cho trẻ em.
Mẹ làm việc ở bệnh viện.|She works at a hospital.|“At a hospital” chỉ nơi mẹ làm việc.
Bố mẹ bạn làm nghề gì?|What do your parents do?|“What do ... do?” là cách hỏi nghề; “parents” là số nhiều.
Bố tôi lái xe buýt.|My father drives a bus.|“Drives” đi với chủ ngữ số ít; “a bus” là xe buýt.
Mẹ tôi làm bánh ở tiệm.|My mother bakes at a bakery.|“Bakes” là nướng bánh; “at a bakery” chỉ nơi làm việc.
Bố tôi về nhà lúc sáu giờ.|My father gets home at six.|“Gets home” nghĩa là về đến nhà; “at six” chỉ giờ.
Mẹ tôi bắt đầu làm việc lúc tám giờ.|My mother starts work at eight.|“Starts work” là bắt đầu làm việc; “at eight” chỉ giờ.
Bố bạn có làm việc vào thứ Bảy không?|Does your father work on Saturdays?|Sau “does” dùng động từ nguyên mẫu “work”; “on Saturdays” là các thứ Bảy.
Không, bố tôi nghỉ vào cuối tuần.|No, my father is off on weekends.|“Is off” nghĩa là không phải đi làm; “on weekends” chỉ cuối tuần.
Mẹ bạn có thích công việc của mình không?|Does your mother like her job?|“Does” dùng với “your mother” số ít; “her job” là công việc của mẹ.
Có, mẹ tôi thích giúp mọi người.|Yes, she likes helping people.|“Likes helping” nói điều mẹ thích làm; “people” là mọi người.
Bố tôi làm đầu bếp trong nhà hàng.|My father is a chef at a restaurant.|“A chef” chỉ nghề đầu bếp; “at” chỉ nơi làm việc.
Mẹ tôi là y tá ở bệnh viện.|My mother is a nurse at a hospital.|“A nurse” là y tá; “at a hospital” chỉ nơi làm việc.
Bố mẹ tôi đều đi làm bằng xe buýt.|Both my parents go to work by bus.|“Both” chỉ cả hai; “by bus” là bằng xe buýt.
Tôi tự hào về công việc của bố mẹ.|I'm proud of my parents' work.|“Proud of” là tự hào về; “parents'” chỉ của cả bố mẹ.
Buổi tối, bố mẹ kể về ngày làm việc.|In the evening, my parents talk about their day at work.|“Talk about” là kể về; “day at work” là ngày đi làm.
''',
    "a1-13-04": '''
Giáo viên làm việc ở trường.|A teacher works at a school.|“Works at” chỉ nơi làm việc; chủ ngữ số ít đi với “works”.
Hãy nối giáo viên với trường học.|Match the teacher with the school.|“Match ... with” là ghép hai mục liên quan.
Bác sĩ làm việc ở bệnh viện.|A doctor works at a hospital.|“At a hospital” chỉ nơi làm việc của bác sĩ.
Hãy nối bác sĩ với bệnh viện.|Match the doctor with the hospital.|“With” nối nghề với địa điểm phù hợp.
Đầu bếp làm việc trong nhà hàng.|A chef works in a restaurant.|“In a restaurant” chỉ bên trong nhà hàng.
Đầu bếp nấu ăn trong bếp.|The chef cooks in the kitchen.|“Cooks” đi với chủ ngữ số ít; “in” chỉ trong bếp.
Nông dân làm việc ở trang trại.|A farmer works on a farm.|Tiếng Anh dùng “on a farm” khi nói làm việc ở trang trại.
Nông dân trồng rau ở đó.|The farmer grows vegetables there.|“There” thay cho trang trại; “grows” đi với chủ ngữ số ít.
Y tá làm việc ở đâu?|Where does a nurse work?|Sau “does” dùng động từ nguyên mẫu “work”.
Y tá làm việc ở bệnh viện.|A nurse works at a hospital.|“Works at” chỉ nơi làm việc.
Lính cứu hỏa làm việc ở trạm cứu hỏa.|A firefighter works at a fire station.|“Fire station” là trạm cứu hỏa; “at” chỉ nơi làm việc.
Xe cứu hỏa đỗ ở trạm.|The fire truck is at the station.|“At the station” chỉ vị trí của xe cứu hỏa.
Cảnh sát làm việc ở đồn cảnh sát.|A police officer works at a police station.|“Police station” là đồn cảnh sát.
Cảnh sát cũng làm việc ngoài đường.|Police officers also work on the streets.|“Also” bổ sung nơi làm việc; “officers” số nhiều đi với “work”.
Thợ làm bánh làm việc ở tiệm bánh.|A baker works at a bakery.|“Baker” là thợ làm bánh; “bakery” là tiệm bánh.
Thợ làm bánh bán bánh mì ở đó.|The baker sells bread there.|“There” thay cho tiệm bánh; “sells” đi với chủ ngữ số ít.
Nhân viên bán hàng làm việc trong cửa hàng.|A shop assistant works in a store.|“In a store” chỉ nơi làm việc bên trong cửa hàng.
Tài xế xe buýt làm việc trên xe buýt.|A bus driver works on a bus.|“On a bus” là cách nói ở trên xe buýt.
Hãy chọn nơi làm việc của tài xế xe buýt.|Choose where a bus driver works.|“Where” giới thiệu địa điểm cần chọn.
Hãy kiểm tra các cặp nghề và nơi làm việc.|Check the job and workplace pairs.|“Workplace” là nơi làm việc; “pairs” là các cặp đã ghép.
''',
    "a1-13-05": '''
Giáo viên dạy học sinh đọc.|A teacher teaches students to read.|“Teaches ... to read” nghĩa là dạy ai đọc.
Giáo viên viết từ mới lên bảng.|The teacher writes new words on the board.|“Writes” đi với chủ ngữ số ít; “on the board” chỉ nơi viết.
Bác sĩ khám bệnh cho tôi.|A doctor examines me.|“Examines” nghĩa là khám bệnh; “me” là tôi ở vị trí tân ngữ.
Bác sĩ hỏi tôi thấy thế nào.|The doctor asks how I feel.|“Asks how I feel” là hỏi tôi cảm thấy ra sao.
Y tá đo nhiệt độ cho bệnh nhân.|A nurse takes a patient's temperature.|“Takes a temperature” là đo nhiệt độ; “patient's” chỉ của bệnh nhân.
Y tá giúp bác sĩ.|The nurse helps the doctor.|“Helps” đi với chủ ngữ số ít; “the doctor” là bác sĩ đã biết.
Đầu bếp cắt rau.|A chef cuts vegetables.|“Cuts” đi với chủ ngữ số ít; “vegetables” là rau.
Đầu bếp nấu bữa tối.|The chef cooks dinner.|“Cooks dinner” là nấu bữa tối.
Thợ làm bánh nướng bánh mì.|A baker bakes bread.|“Bakes” là nướng bánh; “bread” không đếm được.
Thợ làm bánh mở tiệm lúc sáu giờ.|The baker opens the bakery at six.|“Opens” đi với chủ ngữ số ít; “at six” chỉ giờ.
Nông dân trồng lúa.|A farmer grows rice.|“Grows” nghĩa là trồng; “rice” không đếm được.
Nông dân tưới cây mỗi sáng.|The farmer waters the plants every morning.|“Waters” ở đây là tưới; “every morning” chỉ thói quen.
Tài xế đưa học sinh đến trường.|A driver takes students to school.|“Takes ... to” là đưa ai đến một nơi.
Tài xế dừng xe ở trạm.|The driver stops the bus at the stop.|“Stops” là cho xe dừng; “at the stop” chỉ trạm.
Lính cứu hỏa dập lửa.|A firefighter puts out fires.|“Puts out” là dập; “fires” là các đám cháy.
Lính cứu hỏa giúp mọi người ra ngoài.|The firefighter helps people get out.|“Helps ... get out” là giúp ai thoát ra ngoài.
Cảnh sát chỉ đường cho du khách.|A police officer gives tourists directions.|“Gives ... directions” là chỉ đường cho ai.
Nhân viên bán hàng giúp tôi tìm áo.|A shop assistant helps me find a shirt.|“Helps me find” là giúp tôi tìm; “a shirt” là một chiếc áo.
Thợ sửa xe sửa chiếc xe đạp của tôi.|A mechanic fixes my bicycle.|“Mechanic” là thợ sửa máy hoặc xe; “fixes” là sửa.
Mỗi công việc giúp mọi người theo cách khác nhau.|Each job helps people in a different way.|“Each job” là từng công việc, số ít nên đi với “helps”.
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
