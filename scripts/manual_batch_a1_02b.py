import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-02-06": '''
Địa chỉ email của bạn là gì?|What is your email address?|“Email address” là danh từ số ít nên câu hỏi dùng “is”.
Email của tôi là an@example.com.|My email address is an@example.com.|“My email address” là chủ ngữ số ít nên đi với “is”; địa chỉ email không có khoảng trắng.
Bạn có thể đánh vần email của mình không?|Can you spell your email address?|Sau “can” dùng động từ nguyên mẫu “spell”.
Tên người dùng của tôi là “mai”.|My username is “mai”.|“Username” là phần đứng trước dấu @ trong địa chỉ email.
Tên miền là example.com.|The domain is example.com.|“Domain” là phần sau dấu @; chủ ngữ số ít dùng “is”.
Dấu @ đọc là “at”.|The @ sign is read as “at”.|“Is read as” diễn tả cách đọc một ký hiệu; “at” là tên đọc của @.
Dấu chấm đọc là “dot”.|A period is read as “dot”.|“A period” là dấu chấm; “is read as” nêu cách đọc trong địa chỉ email.
Email của tôi có một dấu chấm.|My email address has one dot.|“My email address” số ít nên động từ “have” đổi thành “has”.
Tôi có dấu gạch dưới trong email.|I have an underscore in my email address.|“An” đứng trước âm nguyên âm đầu của “underscore”; “in” chỉ ký tự nằm trong địa chỉ.
Dấu gạch ngang nằm giữa hai từ.|The hyphen is between two words.|“Between” dùng khi một thứ nằm giữa hai đối tượng.
Xin hãy nói phần trước dấu @.|Please say the part before the @ sign.|“Before” chỉ vị trí đứng trước; “please” làm lời yêu cầu lịch sự.
Xin hãy nói phần sau dấu @.|Please say the part after the @ sign.|“After” chỉ vị trí đứng sau dấu @.
Email của tôi bắt đầu bằng chữ M.|My email address starts with M.|Chủ ngữ số ít làm động từ “start” thêm “s”.
Email của tôi kết thúc bằng “.com”.|My email address ends in “.com”.|“Ends in” dùng để nói phần kết thúc của một chuỗi ký tự.
Hãy đọc từng chữ cái một.|Say each letter one by one.|“One by one” nghĩa là lần lượt; câu mệnh lệnh bắt đầu bằng “Say”.
Bạn nói chữ B hay chữ P?|Did you say B or P?|“Did” tạo câu hỏi về điều vừa nói; “or” đưa ra hai lựa chọn.
Tôi nói chữ B.|I said B.|“Said” là quá khứ của “say”, dùng để nhắc lại điều vừa nói.
Xin hãy nói chậm hơn.|Please say it more slowly.|“More slowly” là dạng so sánh hơn của trạng từ “slowly”.
Tôi sẽ đọc lại email của bạn.|I'll read your email address back.|“I'll” là “I will”; “read back” nghĩa là đọc lại để kiểm tra.
Vâng, địa chỉ đó đúng rồi.|Yes, that address is correct.|“That address” chỉ địa chỉ vừa được đọc; “is correct” xác nhận nó đúng.
''',
    "a1-02-07": '''
Đây là chữ A viết hoa.|This is a capital A.|“A capital A” chỉ chữ A viết hoa; “this is” dùng để chỉ chữ đang nhìn thấy.
Đây là chữ a viết thường.|This is a lowercase a.|“Lowercase” nghĩa là viết thường; “a” đứng trước âm phụ âm đầu của “lowercase”.
Tên của tôi bắt đầu bằng chữ viết hoa.|My name starts with a capital letter.|“My name” số ít nên “start” thêm “s”; tên riêng bắt đầu bằng chữ hoa.
Chữ M trong “Mai” được viết hoa.|The M in “Mai” is capitalized.|“Is capitalized” diễn tả chữ được viết hoa; “the M” xác định chữ M cụ thể.
Chữ a trong “Mai” được viết thường.|The a in “Mai” is lowercase.|“Lowercase” là tính từ sau “is”; chữ a ở giữa tên không viết hoa.
Hãy viết hoa chữ đầu tiên.|Capitalize the first letter.|“Capitalize” ở đầu là động từ mệnh lệnh nghĩa là viết hoa.
Hãy viết tên bạn bằng chữ hoa đầu từ.|Write your name with an initial capital.|“An initial capital” là chữ hoa ở đầu; “write” là mệnh lệnh.
Tôi viết chữ B hoa ở đây.|I write a capital B here.|“A capital B” là một chữ B viết hoa; “here” chỉ vị trí.
Bạn có thể viết chữ b thường không?|Can you write a lowercase b?|Sau “can” dùng động từ nguyên mẫu “write”.
Chữ C hoa lớn hơn chữ c thường.|A capital C is bigger than a lowercase c.|“Bigger than” là dạng so sánh hơn; “a” dùng trước từng chữ được mô tả.
Chữ đầu của câu được viết hoa.|The first letter of a sentence is capitalized.|“Is capitalized” là dạng bị động; chữ đầu câu được viết hoa.
Từ “English” bắt đầu bằng chữ E viết hoa.|“English” starts with a capital E.|Tên ngôn ngữ “English” viết hoa; chủ ngữ số ít đi với “starts”.
Từ “Vietnam” bắt đầu bằng chữ V viết hoa.|“Vietnam” starts with a capital V.|Tên quốc gia viết hoa chữ đầu; “starts with” chỉ ký tự mở đầu.
Đại từ “I” luôn viết hoa.|The pronoun “I” is always capitalized.|“Always” đứng trước động từ bị động “is capitalized” để nêu quy tắc thường xuyên.
Trong câu này, chữ t viết thường.|In this sentence, the t is lowercase.|“In this sentence” nêu ngữ cảnh; “lowercase” mô tả chữ t.
Tôi quên viết hoa tên bạn.|I forgot to capitalize your name.|“Forgot to + động từ nguyên mẫu” nói đã quên làm việc gì.
Xin hãy sửa chữ viết hoa.|Please fix the capital letter.|“Please” làm lời yêu cầu lịch sự; “fix” nghĩa là sửa.
Hai chữ cái này trông khác nhau.|These two letters look different.|“These” đi với danh từ số nhiều “letters”; “look” không thêm “s”.
Chữ đầu tiên là chữ hoa.|The first letter is uppercase.|“Uppercase” là cách nói khác của “capital” khi mô tả chữ viết hoa.
Các chữ còn lại được viết thường.|The other letters are lowercase.|“Letters” số nhiều nên đi với “are”; “lowercase” mô tả dạng chữ.
''',
    "a1-02-08": '''
Tôi nghe thấy chữ B.|I hear the letter B.|“Hear” dùng khi nhận biết âm mình nghe; “the letter B” xác định chữ cái.
Tôi nghe thấy chữ P.|I hear the letter P.|“The letter P” là tên chữ cái đang được nhắc đến.
Chữ đó là B hay P?|Is that B or P?|“Or” nối hai khả năng; câu hỏi với “be” bắt đầu bằng “is”.
Xin hãy nói lại chữ B.|Please say B again.|“Again” yêu cầu lặp lại; “please” làm câu lịch sự.
Chữ G nghe giống chữ J với tôi.|G sounds like J to me.|“Sounds like” diễn tả âm nghe giống; “G” là chủ ngữ số ít nên “sound” thêm “s”.
Đó là chữ G, không phải J.|That's G, not J.|“That's” là “that is”; “not J” bác bỏ chữ bị nghe nhầm.
Tôi nghe thấy chữ E, không phải I.|I hear E, not I.|“Not I” dùng để loại trừ chữ I khỏi điều vừa nghe.
Chữ E đứng trước chữ F.|E comes before F.|“Comes before” giúp phân biệt chữ E bằng vị trí trong bảng chữ cái.
Bạn nói M hay N?|Did you say M or N?|“Did” hỏi lại điều vừa nghe; sau “did” dùng “say” nguyên mẫu.
Tôi nói M như trong từ “moon”.|I said M as in “moon”.|“As in” đưa từ ví dụ để làm rõ một chữ cái khi đánh vần.
Tôi nói N như trong từ “name”.|I said N as in “name”.|“As in” nối chữ N với từ ví dụ dễ nhận biết.
Chữ S có âm khác chữ F.|S sounds different from F.|“Different from” diễn tả sự khác biệt; “S” là chủ ngữ số ít.
Xin hãy nói chậm từng chữ.|Please say each letter slowly.|“Slowly” là trạng từ bổ nghĩa cho động từ “say”.
Tôi sẽ nghe thêm một lần nữa.|I'll listen one more time.|“I'll” là “I will”; “one more time” nghĩa là thêm một lần.
Tôi nghe nhầm chữ T thành chữ D.|I mistook T for D.|“Mistook ... for ...” là quá khứ của “mistake ... for ...”, nói về sự nhầm lẫn.
Chữ đầu tiên nghe như chữ V.|The first letter sounds like V.|“Sounds like” mô tả ấn tượng khi nghe; chủ ngữ số ít làm “sound” thêm “s”.
Tôi không chắc đó là X hay S.|I'm not sure if it's X or S.|“If ... or ...” nêu hai khả năng; “I'm not sure” diễn tả chưa chắc chắn.
Bạn có thể đánh vần tên đó không?|Can you spell that name?|Sau “can” dùng động từ nguyên mẫu “spell”.
Hãy dùng một từ ví dụ nhé.|Please use an example word.|“An” đứng trước âm nguyên âm đầu của “example”; “please” làm câu lịch sự.
Bây giờ tôi nghe rõ rồi.|I can hear it clearly now.|Sau “can” dùng “hear” nguyên mẫu; “clearly” bổ nghĩa cho cách nghe.
''',
    "a1-02-09": '''
Xin hãy nói tên của bạn.|Please say your name.|“Please” làm lời yêu cầu lịch sự; “your name” là tên của người nghe.
Tôi sẽ ghi lại tên bạn.|I'll write down your name.|“I'll” là “I will”; “write down” nghĩa là ghi lại.
Bạn có thể nói chậm hơn không?|Can you speak more slowly?|“More slowly” là dạng so sánh hơn của trạng từ “slowly”.
Tên bạn bắt đầu bằng chữ A phải không?|Does your name start with A?|Câu hỏi hiện tại đơn với chủ ngữ số ít “your name” dùng “does”.
Vâng, chữ đầu tiên là A.|Yes, the first letter is A.|“First” là số thứ tự; “the first letter” là chủ ngữ số ít.
Chữ tiếp theo là chữ N.|The next letter is N.|“Next” chỉ vị trí ngay sau; “is” đi với chủ ngữ số ít “letter”.
Tôi nghe thấy tên An.|I heard the name An.|“Heard” là quá khứ của “hear”, nói về điều vừa nghe.
Tên bạn có phải là An không?|Is your name An?|Câu hỏi với “to be” đảo “is” lên trước “your name”.
Không, tôi tên là Anh.|No, my name is Anh.|“No” bác bỏ tên nghe nhầm; “my name is” nêu tên đúng.
Xin hãy đánh vần tên đó.|Please spell that name.|“Spell” là động từ mệnh lệnh sau “please”; “that name” chỉ tên vừa nói.
Tôi nghe thấy chữ H ở cuối.|I heard an H at the end.|Dùng “an” vì tên chữ H được phát âm bắt đầu bằng âm nguyên âm /eɪtʃ/.
Tôi đã viết A-N-H.|I wrote A-N-H.|“Wrote” là quá khứ của “write”; các chữ cái được tách khi đánh vần.
Bạn có thể kiểm tra tên này không?|Can you check this name?|Sau “can” dùng động từ nguyên mẫu “check”.
Chữ thứ hai là chữ N phải không?|Is the second letter N?|Câu hỏi với “be” đặt “is” trước chủ ngữ “the second letter”.
Tôi nghĩ đó là chữ M.|I think it's M.|“It's” là “it is”; “I think” cho biết người nói chưa hoàn toàn chắc chắn.
Xin hãy nói lại chữ thứ hai.|Please say the second letter again.|“Again” yêu cầu lặp lại; “second” là số thứ tự.
À, đó là chữ N.|Oh, it's N.|“Oh” thể hiện vừa nhận ra; “it's” chỉ chữ vừa nghe rõ.
Bây giờ tôi viết đúng tên rồi.|Now I have the name right.|“Have the name right” diễn tả đã ghi đúng tên; “now” chỉ kết quả hiện tại.
Tên đó có ba chữ cái.|That name has three letters.|“That name” số ít đi với “has”; sau “three” dùng “letters”.
Cảm ơn bạn đã giúp tôi.|Thank you for helping me.|Sau giới từ “for”, động từ “help” dùng dạng “-ing”.
''',
    "a1-02-10": '''
Tôi viết sai tên bạn rồi.|I spelled your name wrong.|“Spelled” là quá khứ của “spell”; “wrong” mô tả cách đánh vần không đúng.
Xin lỗi, để tôi sửa lại.|Sorry, let me correct it.|“Let me + động từ nguyên mẫu” dùng khi xin làm một việc; “it” chỉ lỗi vừa nói.
Tên này thiếu một chữ cái.|This name is missing a letter.|“Is missing” diễn tả tình trạng còn thiếu; “a letter” là một chữ cái.
Tôi đã bỏ quên chữ E.|I left out the letter E.|“Left out” là quá khứ của “leave out”, nghĩa là bỏ sót.
Có thừa một chữ L.|There is an extra L.|“There is” giới thiệu thứ đang có; “an” dùng trước tên chữ L bắt đầu bằng âm /ɛl/.
Hai chữ cái này bị đảo chỗ.|These two letters are in the wrong order.|“These two letters” là số nhiều nên dùng “are”; “wrong order” là sai thứ tự.
Chữ đầu phải là chữ M.|The first letter should be M.|“Should be” nói điều đúng cần có; “first” xác định vị trí chữ.
Chữ cuối không phải là chữ N.|The last letter isn't N.|“Isn't” là “is not”, phủ định chữ N ở vị trí cuối.
Bạn viết A thay vì E.|You wrote A instead of E.|“Instead of” nghĩa là thay vì; “wrote” là quá khứ của “write”.
Hãy đổi chữ A thành chữ E.|Change the A to an E.|“Change ... to ...” nói sự thay thế; “an” dùng trước tên chữ E.
Tên tôi có hai chữ N.|My name has two Ns.|“Has” đi với “my name” số ít; “Ns” là dạng số nhiều khi nói hai chữ N.
Bạn chỉ viết một chữ N.|You wrote only one N.|“Only one” nhấn mạnh số lượng một; “wrote” nói hành động đã viết.
Xin hãy viết hoa chữ đầu.|Please capitalize the first letter.|“Capitalize” nghĩa là viết hoa; “please” làm lời yêu cầu lịch sự.
Chữ này phải viết thường.|This letter should be lowercase.|“Should be” nêu cách viết đúng; “lowercase” nghĩa là viết thường.
Tôi đã sửa chữ cuối rồi.|I corrected the last letter.|“Corrected” là quá khứ của “correct”, nói lỗi vừa được sửa.
Bây giờ tên đã đúng.|Now the name is correct.|“Now” chỉ trạng thái sau khi sửa; “correct” là tính từ sau “is”.
Bạn kiểm tra lại giúp tôi được không?|Could you check it again for me?|“Could you” là lời nhờ lịch sự; “again” nghĩa là một lần nữa.
Vâng, cách viết này đúng.|Yes, this spelling is correct.|“This spelling” là chủ ngữ số ít nên dùng “is”.
Không, chữ thứ ba vẫn sai.|No, the third letter is still wrong.|“Still” diễn tả lỗi còn tồn tại; “third” là số thứ tự.
Cảm ơn, tôi sẽ ghi nhớ cách viết đúng.|Thanks, I'll remember the correct spelling.|“I'll” là “I will”; “correct spelling” chỉ cách viết đã được sửa.
''',
    "a1-02-11": '''
Tôi nghe thấy chữ A.|I hear the letter A.|“Hear” dùng cho điều nghe được; “the letter A” gọi tên chữ cái.
Chữ A là một chữ cái nguyên âm.|A is a vowel letter.|“A vowel letter” là cụm danh từ số ít; “a” đứng trước âm /v/ của “vowel”.
Tôi nghe thấy chữ E.|I hear the letter E.|“The letter E” xác định chữ cái đang được nghe.
Chữ E đứng sau chữ D.|E comes after D.|“Comes after” diễn tả thứ tự trong bảng chữ cái; chủ ngữ số ít làm “come” thêm “s”.
Tôi nghe thấy chữ I.|I hear the letter I.|“Hear” nói về việc nhận biết tên chữ cái qua âm thanh.
Chữ I đứng trước chữ J.|The letter I comes before J.|“The letter I” là chủ ngữ số ít nên dùng “comes before” để nói thứ tự.
Tôi nghe thấy chữ O.|I hear the letter O.|“The letter O” phân biệt tên chữ cái với một âm trong từ.
Chữ O là một chữ cái nguyên âm.|O is a vowel letter.|“Is” đi với một chữ cái được xem là chủ ngữ số ít.
Tôi nghe thấy chữ U.|I hear the letter U.|Câu hiện tại đơn với “I” dùng “hear”, không thêm “s”.
Chữ U đứng sau chữ T.|U comes after T.|“After” nêu thứ tự; “comes” đi với chủ ngữ là một chữ cái.
Bạn nghe thấy chữ B hay D?|Do you hear B or D?|“Do” tạo câu hỏi hiện tại đơn với “you”; “or” đưa ra hai lựa chọn.
Tôi nghe thấy chữ B.|I hear B.|Câu đáp ngắn có thể bỏ “the letter” khi hai người đã biết đang nói về chữ cái.
Xin hãy nói lại chữ cuối.|Please say the last letter again.|“Again” yêu cầu lặp lại; “the last letter” là chữ ở vị trí cuối.
Chữ cuối là chữ E.|The last letter is E.|“The last letter” là chủ ngữ số ít nên đi với “is”.
Bạn có thể đọc chậm không?|Can you say it slowly?|Sau “can” dùng “say” nguyên mẫu; “slowly” bổ nghĩa cho cách nói.
Tôi nghe rõ hơn rồi.|I can hear it better now.|“Better” là dạng so sánh hơn của “well”; “now” nhấn mạnh thời điểm hiện tại.
Chữ này giống chữ nào?|Which letter does this sound like?|Câu hỏi với chủ ngữ số ít “this” dùng “does”; “sound like” hỏi âm nghe giống chữ nào.
Nó nghe giống chữ G.|It sounds like G.|“It” là ngôi thứ ba số ít nên “sound” thêm “s”.
Hãy chọn chữ cái bạn nghe thấy.|Choose the letter you hear.|Câu mệnh lệnh bắt đầu bằng “Choose”; mệnh đề “you hear” xác định chữ cần chọn.
Tôi chọn chữ E.|I choose E.|“Choose” ở hiện tại đơn với “I” không thêm “s”; chữ E là lựa chọn.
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
