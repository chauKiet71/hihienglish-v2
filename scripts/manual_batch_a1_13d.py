import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-13-09": '''
Đây là cô Mai.|This is Ms. Mai.|“This is” giới thiệu người; “Ms.” là cách gọi lịch sự.
Cô ấy là y tá.|She is a nurse.|“A nurse” nêu nghề của một người.
Cô ấy làm việc ở bệnh viện gần nhà tôi.|She works at a hospital near my home.|“Works at” chỉ nơi làm việc; “near” nghĩa là gần.
Cô ấy mặc đồng phục màu xanh.|She wears a blue uniform.|“Wears” đi với “she”; màu đứng trước “uniform”.
Cô Mai giúp bệnh nhân mỗi ngày.|Ms. Mai helps patients every day.|“Helps” đi với chủ ngữ số ít; “every day” chỉ thường xuyên.
Cô ấy bắt đầu làm việc lúc bảy giờ.|She starts work at seven.|“Starts work” là bắt đầu làm việc; “at seven” chỉ giờ.
Cô ấy rất tốt bụng.|She is very kind.|“Very” tăng mức độ của tính từ “kind”.
Đây là chú Nam.|This is Mr. Nam.|“Mr.” là cách gọi lịch sự cho nam giới.
Chú ấy là tài xế xe buýt.|He is a bus driver.|“A bus driver” là nghề tài xế xe buýt.
Chú ấy lái xe qua trường tôi.|He drives past my school.|“Drives past” nghĩa là lái xe đi ngang qua.
Chú ấy chào hành khách.|He greets the passengers.|“Greets” là chào; “the passengers” là hành khách cụ thể.
Chú Nam làm việc từ sáng đến chiều.|Mr. Nam works from morning to afternoon.|“From ... to ...” chỉ khoảng thời gian.
Đây là bác Hoa.|This is Ms. Hoa.|“This is” dùng để giới thiệu một người.
Bác ấy là thợ làm bánh.|She is a baker.|“A baker” chỉ nghề làm bánh.
Bác ấy mở tiệm bánh lúc sáu giờ.|She opens the bakery at six.|“Opens” đi với “she”; “at six” là lúc sáu giờ.
Bánh mì của bác ấy rất ngon.|Her bread is delicious.|“Her” chỉ sở hữu; “delicious” là ngon.
Bác Hoa làm việc gần chợ.|Ms. Hoa works near the market.|“Near the market” chỉ vị trí gần chợ.
Tôi gặp bác ấy trên đường đi học.|I see her on my way to school.|“On my way to school” nghĩa là trên đường đi học.
Ba người này làm những nghề khác nhau.|These three people have different jobs.|“Different jobs” chỉ các nghề khác nhau.
Họ đều giúp mọi người.|They all help people.|“All” nghĩa là tất cả; “help people” là giúp mọi người.
''',
    "a1-13-10": '''
Sau này bạn muốn làm nghề gì?|What do you want to be when you grow up?|“When you grow up” chỉ khi lớn lên; “want to be” hỏi nghề mong muốn.
Tôi muốn làm giáo viên.|I want to be a teacher.|Tên nghề số ít “teacher” cần mạo từ “a”.
Tôi muốn dạy trẻ em đọc sách.|I want to teach children to read.|“Teach ... to read” nghĩa là dạy ai đọc.
Bạn tôi muốn làm bác sĩ.|My friend wants to be a doctor.|“Wants” đi với chủ ngữ số ít; “a doctor” là nghề bác sĩ.
Bạn ấy muốn chữa bệnh cho mọi người.|My friend wants to treat sick people.|“Treat sick people” là chữa trị cho người bệnh.
Em gái tôi muốn làm bác sĩ thú y.|My younger sister wants to be a veterinarian.|“Veterinarian” là bác sĩ thú y; “wants to be” nêu ước muốn.
Em ấy rất yêu động vật.|She loves animals very much.|“Very much” tăng mức độ của “loves”.
Anh trai tôi muốn làm đầu bếp.|My older brother wants to be a chef.|“A chef” là đầu bếp chuyên nghiệp.
Anh ấy thích nấu ăn cho gia đình.|He likes cooking for our family.|“Likes cooking” nói sở thích; “for” chỉ người nhận món ăn.
Bạn có muốn làm lính cứu hỏa không?|Do you want to be a firefighter?|“Do you want to be” hỏi nghề muốn làm.
Có, tôi muốn giúp người gặp nguy hiểm.|Yes, I want to help people in danger.|“In danger” nghĩa là đang gặp nguy hiểm.
Tôi không muốn làm việc một mình.|I don't want to work alone.|“Don't want to” phủ định mong muốn; “alone” là một mình.
Tôi thích làm việc cùng người khác.|I like working with other people.|“Like working” nêu sở thích; “with” chỉ cùng ai.
Nghề đầu bếp cần luyện tập.|Being a chef takes practice.|“Being a chef” là việc làm đầu bếp; “takes practice” là cần luyện tập.
Tôi đang học nấu những món đơn giản.|I'm learning to cook simple dishes.|“Am learning to” chỉ quá trình đang học làm việc gì.
Bạn muốn làm việc ở đâu?|Where do you want to work?|“Where” hỏi địa điểm làm việc mong muốn.
Tôi muốn làm việc ở trường học.|I want to work at a school.|“At a school” chỉ nơi muốn làm việc.
Bố mẹ khuyến khích tôi học chăm chỉ.|My parents encourage me to study hard.|“Encourage ... to” nghĩa là khuyến khích ai làm gì.
Tôi có thể đổi ý khi lớn lên.|I may change my mind when I grow up.|“May” chỉ khả năng; “change my mind” là đổi ý.
Bây giờ tôi muốn tìm hiểu nhiều nghề.|For now, I want to learn about many jobs.|“For now” nghĩa là hiện tại; “learn about” là tìm hiểu về.
''',
    "a1-13-11": '''
Tôi nghe thấy từ “teacher”.|I hear the word “teacher”.|“The word” giới thiệu từ được nghe; “teacher” là giáo viên.
Người nói là giáo viên.|The speaker is a teacher.|Tên nghề số ít “teacher” cần “a”.
Tôi nghe thấy từ “doctor”.|I hear the word “doctor”.|“Doctor” nghĩa là bác sĩ.
Bố của người nói là bác sĩ.|The speaker's father is a doctor.|“Speaker's” chỉ sở hữu; “a doctor” nêu nghề.
Tôi nghe thấy từ “nurse”.|I hear the word “nurse”.|“Nurse” là y tá.
Người nói hỏi y tá làm việc ở đâu.|The speaker asks where a nurse works.|“Asks where” dẫn câu hỏi gián tiếp về địa điểm.
Tôi nghe thấy từ “chef”.|I hear the word “chef”.|“Chef” là đầu bếp chuyên nghiệp.
Chị của người nói là đầu bếp.|The speaker's sister is a chef.|“Sister” số ít đi với “is”; “a chef” nêu nghề.
Tôi nghe thấy cụm từ “bus driver”.|I hear the phrase “bus driver”.|“Phrase” là cụm từ; “bus driver” là tài xế xe buýt.
Ai lái xe buýt?|Who drives the bus?|“Who” hỏi người; “drives” nói hành động lái xe.
Tài xế xe buýt lái xe.|The bus driver drives the bus.|“Drives” đi với chủ ngữ số ít.
Tôi nghe thấy từ “farmer”.|I hear the word “farmer”.|“Farmer” nghĩa là nông dân.
Ông của người nói là nông dân.|The speaker's grandfather is a farmer.|“Grandfather” số ít đi với “is”.
Tôi nghe thấy từ “baker”.|I hear the word “baker”.|“Baker” là thợ làm bánh.
Ai làm bánh mì?|Who makes bread?|“Who” hỏi người làm; “bread” không đếm được.
Thợ làm bánh làm bánh mì.|The baker makes bread.|“Makes” đi với chủ ngữ số ít “the baker”.
Người nói nhắc đến cảnh sát.|The speaker mentions a police officer.|“Mentions” là nhắc đến; “a police officer” là một cảnh sát.
Cảnh sát làm việc ở đâu?|Where does the police officer work?|Sau “does”, động từ chính là “work”.
Tôi nghe thấy từ “firefighter”.|I hear the word “firefighter”.|“Firefighter” là lính cứu hỏa.
Hãy chọn hình có lính cứu hỏa.|Choose the picture of the firefighter.|“Picture of” chỉ hình về một người; “choose” là chọn.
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
