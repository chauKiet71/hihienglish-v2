import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-02-15": '''
Xin chào, tôi muốn ghi lại tên bạn.|Hello, I'd like to write down your name.|“I'd like to” là cách nói lịch sự; “write down” nghĩa là ghi lại.
Tên tôi là Phúc.|My name is Phuc.|“My name” là chủ ngữ số ít nên dùng “is”; tên riêng viết hoa.
Bạn có thể đánh vần tên mình không?|Can you spell your name?|Sau “can” dùng động từ nguyên mẫu “spell”.
Được, tên tôi là P-H-U-C.|Sure, it's P-H-U-C.|“It's” là “it is”, chỉ tên đang được đánh vần.
Xin hãy nói lại chữ thứ hai.|Please say the second letter again.|“Second” là số thứ tự; “again” yêu cầu lặp lại.
Chữ thứ hai là H.|The second letter is H.|“The second letter” là chủ ngữ số ít nên dùng “is”.
Tôi đã viết P-U-C.|I wrote P-U-C.|“Wrote” là quá khứ của “write”, nói về điều vừa ghi.
Bạn đã bỏ sót chữ H.|You left out the H.|“Left out” là quá khứ của “leave out”, nghĩa là bỏ sót.
Xin lỗi, tôi sẽ thêm chữ H.|Sorry, I'll add the H.|“I'll” là “I will”; “add” nghĩa là thêm vào.
Chữ H đứng sau chữ P phải không?|Does H come after P?|“Does” tạo câu hỏi hiện tại đơn với chủ ngữ số ít “H”; sau “does” dùng “come”.
Đúng, H đứng sau P.|Yes, H comes after P.|“Comes after” diễn tả thứ tự; chữ H là chủ ngữ số ít.
Bây giờ tôi đã viết P-H-U-C.|Now I've written P-H-U-C.|“I've written” nói về việc đã ghi xong và kết quả còn hiện tại.
Bạn có thể kiểm tra giúp tôi không?|Can you check it for me?|“Can you” là lời nhờ; sau “can” dùng động từ nguyên mẫu “check”.
Chữ cuối phải là C.|The last letter should be C.|“Should be” nêu chữ đúng cần có ở vị trí cuối.
Đúng rồi, chữ cuối là C.|That's right, the last letter is C.|“That's right” xác nhận; “the last letter” chỉ vị trí cuối.
Tên bạn có bốn chữ cái.|Your name has four letters.|“Your name” số ít nên dùng “has”; sau “four” là “letters” số nhiều.
Xin hãy viết hoa chữ P.|Please capitalize the P.|“Capitalize” nghĩa là viết hoa; “please” làm yêu cầu lịch sự.
Tôi đã sửa tên rồi.|I've corrected the name.|“I've corrected” nhấn mạnh kết quả sửa xong ở hiện tại.
Bây giờ tên được viết đúng.|The name is spelled correctly now.|“Is spelled correctly” diễn tả tên được viết đúng; “now” là lúc này.
Cảm ơn bạn đã kiểm tra.|Thank you for checking.|Sau giới từ “for”, động từ “check” dùng dạng “-ing”.
''',
    "a1-03-01": '''
Trong hộp không có quả táo nào.|There are zero apples in the box.|“There are” đi với danh từ số nhiều “apples”; “zero” nghĩa là không có quả nào.
Tôi có một quyển sách.|I have one book.|Sau số “one”, danh từ đếm được dùng số ít “book”.
Tôi có hai cây bút.|I have two pens.|Sau số “two”, danh từ “pen” dùng dạng số nhiều “pens”.
Trên bàn có ba chiếc cốc.|There are three cups on the table.|“There are” dùng với ba đồ vật; “on” chỉ vị trí trên bàn.
Chúng tôi có bốn chiếc ghế.|We have four chairs.|“Four” đi với danh từ số nhiều “chairs”; “we” là chúng tôi.
Tôi đi học năm ngày mỗi tuần.|I go to school five days a week.|“Five days a week” nghĩa là năm ngày mỗi tuần; “days” số nhiều sau “five”.
Sáu người đang ở đây.|Six people are here.|“People” là danh từ số nhiều nên dùng “are”.
Tôi thấy bảy con chim.|I see seven birds.|“Birds” dùng số nhiều vì có bảy con; “see” đi với “I”.
Có tám quả cam trong túi.|There are eight oranges in the bag.|“There are” giới thiệu số nhiều; “oranges” thêm “-s”.
Lớp tôi có chín học sinh.|My class has nine students.|“My class” là chủ ngữ số ít nên dùng “has”; “students” số nhiều.
Tôi đếm được mười ngón tay.|I can count ten fingers.|Sau “can” dùng động từ nguyên mẫu “count”; “fingers” số nhiều.
Bạn tôi mười một tuổi.|My friend is eleven years old.|Tuổi dùng động từ “be”; “eleven” đi với “years” số nhiều.
Hộp này có mười hai quả trứng.|This box has twelve eggs.|“This box” số ít nên dùng “has”; “eggs” số nhiều.
Chúng tôi cần mười ba chiếc vé.|We need thirteen tickets.|“Need” diễn tả nhu cầu; “tickets” số nhiều sau “thirteen”.
Có mười bốn trang trong bài này.|There are fourteen pages in this lesson.|“There are” đi với danh từ số nhiều “pages”.
Tôi có mười lăm phút.|I have fifteen minutes.|“Minutes” số nhiều vì số lượng lớn hơn một.
Xe buýt có mười sáu ghế.|The bus has sixteen seats.|“The bus” số ít nên dùng “has”; “seats” số nhiều.
Chúng tôi có mười bảy bức ảnh.|We have seventeen photos.|“Photos” là dạng số nhiều của “photo” sau số “seventeen”.
Em trai tôi mười tám tuổi.|My younger brother is eighteen years old.|“Younger brother” là em trai; chủ ngữ số ít đi với “is”.
Tôi đếm được mười chín ngôi sao và hai mươi đám mây.|I count nineteen stars and twenty clouds.|Hai số nối bằng “and”; “stars” và “clouds” đều ở dạng số nhiều.
''',
    "a1-03-02": '''
Tôi có hai mươi mốt quyển sách.|I have twenty-one books.|Số từ 21 đến 99 không tròn chục dùng dấu gạch nối như “twenty-one”.
Cô ấy hai mươi hai tuổi.|She is twenty-two years old.|Tuổi dùng “be”; “twenty-two” là số ghép có dấu gạch nối.
Chúng tôi cần hai mươi lăm chiếc ghế.|We need twenty-five chairs.|Sau số lớn hơn một, “chair” dùng dạng số nhiều “chairs”.
Có ba mươi người ở đây.|There are thirty people here.|“There are” đi với “people” số nhiều; “thirty” là ba mươi.
Tôi có ba mươi mốt tấm thiệp.|I have thirty-one cards.|“Thirty-one” nối chục và đơn vị bằng dấu gạch nối.
Anh ấy bốn mươi tuổi.|He is forty years old.|“Forty” là cách viết đúng của số 40, không phải “fourty”.
Cửa hàng có bốn mươi hai chiếc áo.|The shop has forty-two shirts.|“The shop” số ít nên dùng “has”; “shirts” số nhiều.
Chuyến đi dài năm mươi phút.|The trip takes fifty minutes.|“Takes” dùng với chủ ngữ số ít “the trip” để nói thời lượng.
Tôi đếm được năm mươi sáu chiếc lá.|I count fifty-six leaves.|“Fifty-six” có dấu gạch nối; “leaves” là số nhiều của “leaf”.
Ông tôi sáu mươi tuổi.|My grandfather is sixty years old.|Mẫu “be + số tuổi + years old” nói tuổi của một người.
Tôi có sáu mươi ba tấm ảnh.|I have sixty-three photos.|“Sixty-three” là số ghép; “photos” ở dạng số nhiều.
Có bảy mươi trang trong cuốn sách.|There are seventy pages in the book.|“There are” giới thiệu số nhiều “pages”.
Lớp học bắt đầu sau bảy mươi lăm phút nữa.|The class starts in seventy-five minutes.|“In + khoảng thời gian” diễn tả sau bao lâu; “starts” đi với “the class”.
Tôi thấy tám mươi chiếc xe.|I see eighty cars.|“Eighty” là tám mươi; danh từ “cars” số nhiều.
Bài kiểm tra có tám mươi tám câu hỏi.|The test has eighty-eight questions.|“Has” đi với chủ ngữ số ít “the test”; “eighty-eight” có dấu gạch nối.
Có chín mươi ngày trong kế hoạch.|There are ninety days in the plan.|“Ninety” là chín mươi; “days” số nhiều.
Tôi đếm được chín mươi chín viên bi.|I count ninety-nine marbles.|“Ninety-nine” nối hai phần bằng dấu gạch nối; “marbles” số nhiều.
Một trăm học sinh tham gia.|One hundred students take part.|“One hundred” không thêm “s” vào “hundred” khi có số đứng trước.
Con số này là một trăm.|This number is one hundred.|“This number” là chủ ngữ số ít nên đi với “is”.
Hãy đếm từ hai mươi đến một trăm.|Count from twenty to one hundred.|“From ... to ...” nêu điểm bắt đầu và kết thúc của dãy số.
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
