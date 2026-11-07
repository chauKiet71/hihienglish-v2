import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-13-15": '''
Đây là cô Hoa, hàng xóm của tôi.|This is Ms. Hoa, my neighbor.|“This is” dùng để giới thiệu; “my neighbor” nói quan hệ với người giới thiệu.
Cô ấy làm nghề gì?|What does she do?|“What does ... do?” là cách hỏi nghề nghiệp.
Cô ấy là bác sĩ thú y.|She's a veterinarian.|“She's” là “she is”; tên nghề số ít cần mạo từ “a”.
Cô ấy làm việc ở phòng khám gần nhà.|She works at a clinic near our home.|“Works at” chỉ nơi làm việc; “near” là gần.
Cô ấy chăm sóc chó và mèo.|She takes care of dogs and cats.|“Takes care of” nghĩa là chăm sóc.
Bạn có thích công việc của cô ấy không?|Do you like her job?|“Do you like” hỏi sở thích; “her job” là công việc của cô ấy.
Có, tôi rất yêu động vật.|Yes, I love animals.|“Love” diễn tả sự yêu thích mạnh; “animals” nói chung.
Tôi muốn làm bác sĩ thú y sau này.|I want to be a veterinarian one day.|“Want to be” chỉ nghề mong muốn; “one day” nói về tương lai.
Còn người kia là ai?|And who is that person?|“Who” hỏi danh tính; “that person” chỉ người ở xa.
Đó là chú Minh, bạn của bố tôi.|That's Mr. Minh, my father's friend.|“That's” dùng để giới thiệu người ở xa; “father's” chỉ sở hữu.
Chú ấy là lính cứu hỏa.|He's a firefighter.|“He's” là “he is”; “a firefighter” nêu nghề.
Chú ấy làm việc ở trạm cứu hỏa.|He works at a fire station.|“At a fire station” chỉ nơi làm việc.
Chú ấy mặc đồ bảo hộ khi làm việc.|He wears protective clothing at work.|“Wears” đi với “he”; “at work” là khi làm việc.
Chú ấy giúp mọi người khi có cháy.|He helps people when there's a fire.|“When” chỉ tình huống; “there's a fire” là có cháy.
Bạn có muốn làm lính cứu hỏa không?|Do you want to be a firefighter?|“Want to be” hỏi nghề muốn làm.
Không, tôi muốn làm giáo viên.|No, I want to be a teacher.|“No” phủ định lựa chọn trước; “a teacher” là nghề giáo viên.
Vì sao bạn muốn làm giáo viên?|Why do you want to be a teacher?|“Why” hỏi lý do; “want to be” hỏi mong muốn.
Vì tôi thích giúp trẻ em học.|Because I like helping children learn.|“Because” đưa ra lý do; “helping ... learn” là giúp ai học.
Tôi sẽ học chăm chỉ để đạt ước mơ.|I'll study hard to reach my dream.|“To reach” nêu mục đích học chăm chỉ.
Hai chúng ta đều muốn giúp mọi người.|We both want to help people.|“Both” chỉ cả hai chúng ta; “want to help” là muốn giúp.
''',
    "a1-14-01": '''
Tôi thức dậy lúc sáu giờ.|I wake up at six.|“Wake up” là thức dậy; “at” đứng trước giờ cụ thể.
Đồng hồ báo thức reo lúc sáu giờ.|My alarm clock rings at six.|“Rings” đi với chủ ngữ số ít “alarm clock”.
Tôi ra khỏi giường ngay.|I get out of bed right away.|“Get out of bed” là ra khỏi giường; “right away” là ngay lập tức.
Em trai tôi thức dậy muộn hơn.|My younger brother wakes up later.|“Wakes up” thêm “s” với chủ ngữ số ít; “later” là muộn hơn.
Bạn thức dậy lúc mấy giờ?|What time do you wake up?|“What time” hỏi giờ; sau “do” dùng “wake up” nguyên dạng.
Tôi thường thức dậy lúc bảy giờ.|I usually wake up at seven.|“Usually” chỉ thói quen; “at seven” là lúc bảy giờ.
Hôm nay tôi dậy sớm.|I got up early today.|“Got up” là quá khứ của “get up”; “early” là sớm.
Tôi mở rèm sau khi thức dậy.|I open the curtains after I wake up.|“After” nối hai hành động theo thứ tự thời gian.
Buổi tối tôi thấy buồn ngủ.|I feel sleepy in the evening.|“Feel sleepy” là thấy buồn ngủ; “in the evening” chỉ buổi tối.
Tôi đi ngủ lúc chín giờ.|I go to bed at nine.|“Go to bed” là đi ngủ; “at nine” chỉ giờ.
Bạn đi ngủ lúc mấy giờ?|What time do you go to bed?|“What time” hỏi giờ của thói quen đi ngủ.
Tôi không đi ngủ muộn.|I don't go to bed late.|“Don't” phủ định thói quen với chủ ngữ “I”.
Mẹ tôi đọc sách trước khi đi ngủ.|My mother reads before bed.|“Reads” đi với chủ ngữ số ít; “before bed” là trước giờ ngủ.
Tôi tắt đèn trước khi ngủ.|I turn off the light before I sleep.|“Turn off” là tắt; “before” chỉ thứ tự.
Em gái tôi ngủ lúc tám rưỡi.|My younger sister goes to bed at eight thirty.|“Goes to bed” diễn tả đi ngủ với chủ ngữ số ít.
Cuối tuần tôi thức dậy muộn hơn.|I wake up later on weekends.|“On weekends” chỉ cuối tuần; “later” là muộn hơn.
Tối qua tôi đi ngủ sớm.|I went to bed early last night.|“Went” là quá khứ của “go”; “last night” là tối qua.
Sáng nay tôi thức dậy lúc sáu rưỡi.|I woke up at six thirty this morning.|“Woke up” là quá khứ của “wake up”.
Tôi ngủ đủ giấc.|I get enough sleep.|“Enough sleep” là đủ giấc ngủ; “sleep” ở đây là danh từ.
Một giấc ngủ ngon giúp tôi khỏe hơn.|A good night's sleep helps me feel better.|“Helps me feel” là giúp tôi cảm thấy; “better” là tốt hơn.
''',
    "a1-14-02": '''
Tôi ăn sáng mỗi ngày.|I have breakfast every day.|“Have breakfast” là ăn sáng; “every day” chỉ thói quen.
Tôi ăn sáng lúc bảy giờ.|I have breakfast at seven.|“At seven” nêu giờ cụ thể.
Bạn ăn sáng ở đâu?|Where do you have breakfast?|“Where” hỏi địa điểm; “do you have” hỏi thói quen.
Tôi ăn sáng ở nhà.|I have breakfast at home.|“At home” nghĩa là ở nhà.
Tôi thường ăn bánh mì và trứng.|I usually have bread and eggs.|“Usually” chỉ thói quen; “and” nối hai món.
Tôi uống một cốc sữa.|I drink a glass of milk.|“A glass of” chỉ một cốc sữa.
Em gái tôi thích ăn ngũ cốc.|My younger sister likes cereal.|“Likes” đi với chủ ngữ số ít; “cereal” là ngũ cốc ăn sáng.
Em ấy thêm sữa vào ngũ cốc.|She adds milk to her cereal.|“Adds ... to” là thêm một thứ vào thứ khác.
Bố tôi làm bánh mì kẹp cho cả nhà.|My father makes sandwiches for the family.|“Makes ... for” là làm món ăn cho ai.
Mẹ tôi ăn một quả chuối.|My mother eats a banana.|“Eats” đi với chủ ngữ số ít; “a banana” là một quả chuối.
Hôm nay tôi muốn ăn một bát mì.|Today I'd like a bowl of noodles.|“A bowl of” chỉ một bát; “I'd like” nói mong muốn lịch sự.
Mì còn nóng.|The noodles are still hot.|“Noodles” số nhiều nên đi với “are”; “still” là vẫn còn.
Tôi ăn chậm vì mì nóng.|I eat slowly because the noodles are hot.|“Because” nêu lý do; “slowly” bổ nghĩa cho “eat”.
Bạn có ăn sáng trước khi đi học không?|Do you have breakfast before school?|“Before school” chỉ thời điểm trước khi đến trường.
Có, tôi không muốn đến lớp khi đói.|Yes, I don't want to go to class hungry.|“Go to class hungry” nghĩa là đến lớp trong trạng thái đói.
Sáng nay tôi không có nhiều thời gian.|I don't have much time this morning.|“Much” dùng với “time” không đếm được.
Tôi ăn nhanh một quả táo.|I eat an apple quickly.|“An” đứng trước “apple”; “quickly” nói cách ăn.
Sau bữa sáng, tôi rửa cốc.|After breakfast, I wash my glass.|“After breakfast” chỉ thời điểm sau bữa ăn.
Tôi mang cặp đi học.|I take my schoolbag to school.|“Take ... to” là mang vật đến một nơi.
Bữa sáng cho tôi năng lượng để học.|Breakfast gives me energy to study.|“Gives me energy” là cho tôi năng lượng; “to study” nêu mục đích.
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
