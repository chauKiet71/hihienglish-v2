import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-02-12": '''
Tên của tôi là Ben.|My name is Ben.|“My name” là chủ ngữ số ít nên dùng “is”; “Ben” là tên riêng viết hoa.
Ben được đánh vần là B-E-N.|Ben is spelled B-E-N.|“Is spelled” nêu cách viết tên theo từng chữ cái.
Chữ đầu tiên của Ben là B.|The first letter of Ben is B.|“The first letter” là chủ ngữ số ít nên đi với “is”.
Chữ cuối cùng của Ben là N.|The last letter of Ben is N.|“Last” chỉ vị trí cuối; “of Ben” xác định tên đang nói đến.
Tên của cô ấy là Mai.|Her name is Mai.|“Her” chỉ người nữ; “her name” đi với “is”.
Mai có ba chữ cái.|Mai has three letters.|Tên riêng là chủ ngữ số ít nên dùng “has”; sau “three” là “letters”.
Chữ M là chữ đầu tiên của Mai.|M is the first letter of Mai.|“The first letter” chỉ một vị trí duy nhất trong tên Mai.
Chữ I là chữ cuối cùng của Mai.|The letter I is the last letter of Mai.|“The letter I” tránh nhầm chữ I với đại từ “I”.
Tên của bạn ấy là Paul.|His name is Paul.|“His” chỉ người nam; “his name” là chủ ngữ số ít.
Paul được đánh vần là P-A-U-L.|Paul is spelled P-A-U-L.|Các chữ cái được tách để thể hiện cách đánh vần tên Paul.
Chữ P là một phụ âm.|P is a consonant.|“A consonant” là danh từ số ít, cần mạo từ “a”.
Chữ A là một nguyên âm.|A is a vowel.|“A vowel” dùng mạo từ “a” vì “vowel” bắt đầu bằng âm /v/.
Chữ L đứng cuối tên Paul.|L is at the end of the name Paul.|“At the end of” chỉ vị trí cuối của một chuỗi chữ.
Tên của tôi là Kim.|My name is Kim.|“My” chỉ sở hữu; “name” số ít nên dùng “is”.
Kim được đánh vần là K-I-M.|Kim is spelled K-I-M.|“Is spelled” dùng để mô tả cách viết tên.
Chữ K đứng trước chữ I.|K comes before I.|“Comes before” diễn tả thứ tự; chữ K là chủ ngữ số ít.
Chữ M đứng sau chữ I.|M comes after I.|“Comes after” nói chữ M theo sau chữ I trong tên Kim.
Tên nào bắt đầu bằng chữ B?|Which name starts with B?|“Which name” hỏi chọn một tên; chủ ngữ số ít làm “start” thêm “s”.
Tên Ben bắt đầu bằng chữ B.|The name Ben starts with B.|“Starts with” nêu chữ đầu tiên trong tên Ben.
Tên nào có chữ K?|Which name has the letter K?|“Which name” là chủ ngữ số ít nên dùng “has”.
''',
    "a1-02-13": '''
Bạn có thể đánh vần từ này không?|Can you spell this word?|Sau “can” dùng động từ nguyên mẫu “spell”.
Được, từ đó là “sun”.|Yes, the word is “sun”.|“The word” là chủ ngữ số ít nên dùng “is”; dấu ngoặc kép đánh dấu từ được nói tới.
“Sun” được viết là S-U-N.|“Sun” is spelled S-U-N.|“Is spelled” diễn tả cách viết theo thứ tự chữ cái.
Chữ đầu tiên là gì?|What is the first letter?|“First” là số thứ tự; “the first letter” xác định vị trí đầu.
Chữ đầu tiên là S.|The first letter is S.|Chủ ngữ “the first letter” số ít nên đi với “is”.
Bạn có thể nhắc lại chữ cuối không?|Can you repeat the last letter?|Sau “can” dùng “repeat” nguyên mẫu; “last” là cuối cùng.
Chữ cuối là N.|The last letter is N.|“The last letter” xác định chữ ở vị trí cuối.
Bạn có email không?|Do you have an email address?|Câu hỏi hiện tại đơn với “you” dùng “do”; “an” đứng trước “email”.
Có, tôi có email.|Yes, I have an email address.|“Have” ở hiện tại đơn với “I” không thêm “s”.
Bạn đọc email của mình được không?|Can you say your email address?|“Can you” hỏi khả năng hoặc nhờ ai đó nói; sau “can” dùng “say”.
Phần đầu là “lan”.|The first part is “lan”.|“The first part” là phần đầu của địa chỉ và đi với “is”.
Sau đó là dấu @.|Then comes the @ sign.|“Then” nêu thứ tự tiếp theo; “comes” đi với chủ ngữ số ít “the @ sign”.
Dấu @ đọc là “at”.|The @ sign is read as “at”.|“Is read as” diễn tả cách đọc ký hiệu trong email.
Phần cuối là “example.com”.|The last part is “example.com”.|“The last part” là chủ ngữ số ít nên dùng “is”.
Xin hãy nói chữ sau dấu chấm.|Please say the letters after the dot.|“After” chỉ vị trí đứng sau; “letters” là số nhiều vì “com” có nhiều chữ.
Đó là C-O-M.|They are C-O-M.|“They” chỉ các chữ cái nên đi với “are”.
Tôi nghe đúng chưa?|Did I hear that correctly?|“Did” tạo câu hỏi quá khứ về điều vừa nghe; “correctly” bổ nghĩa cho “hear”.
Vâng, bạn nghe đúng.|Yes, you heard it correctly.|“Heard” là quá khứ của “hear”; “it” chỉ địa chỉ vừa đọc.
Tôi sẽ ghi lại địa chỉ này.|I'll write this address down.|“I'll” là “I will”; “write down” nghĩa là ghi lại.
Cảm ơn bạn đã đọc chậm.|Thank you for speaking slowly.|Sau giới từ “for”, động từ “speak” dùng dạng “-ing”; “slowly” là trạng từ.
''',
    "a1-02-14": '''
Tên tôi bắt đầu bằng chữ hoa.|My name starts with a capital letter.|“My name” là chủ ngữ số ít nên “start” thêm “s”.
Hãy viết hoa chữ đầu của tên.|Capitalize the first letter of the name.|“Capitalize” ở đầu câu là mệnh lệnh nghĩa là viết hoa.
Chữ M trong “Mai” được viết hoa.|The M in “Mai” is capitalized.|“Is capitalized” mô tả chữ M được viết hoa.
Các chữ còn lại được viết thường.|The other letters are lowercase.|“Letters” số nhiều đi với “are”; “lowercase” nghĩa là viết thường.
Hãy viết “Lan” với chữ L hoa.|Write “Lan” with a capital L.|“With a capital L” nêu cách viết chữ đầu tên riêng.
Bạn đã viết chữ l thường.|You wrote a lowercase l.|“Wrote” là quá khứ của “write”; “lowercase l” chỉ chữ l viết thường.
Hãy đổi chữ l thành chữ L.|Change the lowercase l to a capital L.|“Change ... to ...” diễn tả thay chữ viết thường bằng chữ viết hoa.
Tôi nghe thấy chữ B.|I hear the letter B.|“Hear” dùng khi nhận biết tên chữ cái qua âm thanh.
Bạn nói B hay P?|Did you say B or P?|“Did” hỏi lại điều vừa nói; “or” đưa ra hai chữ dễ nhầm.
Tôi nói chữ P.|I said P.|“Said” là quá khứ của “say”, nhắc lại chữ đã nói.
Tôi nghe nhầm chữ M.|I misheard the letter M.|“Misheard” là quá khứ của “mishear”, nghĩa là nghe nhầm.
Chữ đúng là N.|The correct letter is N.|“Correct” là tính từ đứng trước danh từ “letter”.
Xin hãy nói lại chữ N.|Please say N again.|“Again” yêu cầu lặp lại; “please” làm lời yêu cầu lịch sự.
Tôi sẽ nói N như trong “name”.|I'll say N as in “name”.|“As in” đưa một từ ví dụ để làm rõ chữ N khi đánh vần.
Chữ thứ hai là chữ E.|The second letter is E.|“Second” là số thứ tự xác định vị trí của chữ E.
Bạn đã viết chữ I.|You wrote the letter I.|“Wrote” chỉ hành động đã xảy ra; “the letter I” tránh nhầm với đại từ.
Hãy thay I bằng E.|Replace I with E.|“Replace ... with ...” diễn tả thay chữ thứ nhất bằng chữ thứ hai.
Bây giờ cách viết đã đúng.|The spelling is correct now.|“Now” cho biết trạng thái sau khi sửa; “correct” là tính từ.
Bạn có thể kiểm tra một lần nữa không?|Can you check it one more time?|Sau “can” dùng “check” nguyên mẫu; “one more time” là thêm một lần.
Vâng, tên này được viết đúng.|Yes, this name is spelled correctly.|“Is spelled correctly” mô tả tên đã được viết đúng; “correctly” là trạng từ.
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
