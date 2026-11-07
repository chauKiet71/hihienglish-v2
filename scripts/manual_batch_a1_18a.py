import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-17-15": '''
Đây là bản đồ khu phố của tôi.|This is a map of my neighborhood.|“A map of” là bản đồ của; “my neighborhood” là khu phố tôi.
Nhà bạn ở đâu trên bản đồ?|Where is your house on the map?|“Where” hỏi vị trí; “on the map” chỉ trên bản đồ.
Nhà tôi ở cạnh công viên.|My house is next to the park.|“Next to” nghĩa là ở cạnh.
Công viên có lớn không?|Is the park big?|Đảo “is” lên đầu để hỏi đặc điểm.
Có, công viên có một sân chơi.|Yes, the park has a playground.|“Has” đi với “the park” số ít; “playground” là sân chơi.
Thư viện ở đâu?|Where is the library?|“Where” hỏi vị trí của thư viện.
Nó ở đối diện cổng công viên.|It's opposite the park gate.|“Opposite” nghĩa là đối diện; “it” thay cho thư viện.
Bạn có thể chỉ tôi đường từ đây không?|Can you show me the way from here?|“Show me the way” là chỉ đường cho tôi; “from here” là từ đây.
Đầu tiên, đi thẳng một con phố.|First, go straight for one block.|“First” chỉ bước đầu; “one block” là một dãy phố.
Sau đó rẽ phải ở hiệu sách.|Then turn right at the bookstore.|“Then” chỉ bước tiếp; “at the bookstore” là mốc rẽ.
Thư viện sẽ ở bên trái.|The library will be on the left.|“On the left” chỉ vị trí bên trái.
Khu phố bạn có siêu thị không?|Is there a supermarket in your neighborhood?|“Is there” hỏi có một nơi hay không.
Có, siêu thị ở gần nhà ga.|Yes, the supermarket is near the train station.|“Near” chỉ vị trí gần.
Tiệm bánh ở đâu trên bản đồ?|Where is the bakery on the map?|“On the map” giới hạn nơi tìm vị trí.
Tiệm bánh ở giữa siêu thị và bưu điện.|The bakery is between the supermarket and the post office.|“Between” chỉ ở giữa hai địa điểm.
Bạn thường đến tiệm bánh không?|Do you often go to the bakery?|“Often” hỏi tần suất; “do you go” là thói quen.
Có, tôi mua bánh mì ở đó mỗi sáng.|Yes, I buy bread there every morning.|“There” thay cho tiệm bánh; “every morning” là mỗi sáng.
Trạm xe buýt nằm ở đâu?|Where is the bus stop?|“Where” hỏi vị trí của trạm xe buýt.
Nó ở trước nhà tôi.|It's in front of my house.|“In front of” nghĩa là ở phía trước.
Khu phố của bạn thật tiện lợi.|Your neighborhood is very convenient.|“Convenient” nghĩa là thuận tiện; “your” chỉ khu phố của người nghe.
''',
    "a1-18-01": '''
Chiếc bút này giá bao nhiêu?|How much is this pen?|“How much” hỏi giá; “this pen” chỉ bút ở gần.
Nó giá hai đô la.|It's two dollars.|“It's” thay cho bút; số tiền theo sau “is”.
Quyển vở kia giá bao nhiêu?|How much is that notebook?|“That” chỉ vở ở xa; “how much” hỏi giá.
Nó giá ba đô la.|It's three dollars.|“It's” thay cho quyển vở đã nhắc.
Hai quả táo này giá bao nhiêu?|How much are these two apples?|“Two apples” số nhiều nên câu hỏi dùng “are”.
Chúng giá bốn đô la.|They're four dollars.|“They're” thay cho hai quả táo.
Bạn có biết giá chiếc túi này không?|Do you know the price of this bag?|“The price of” là giá của món đồ.
Nhãn giá ghi mười đô la.|The price tag says ten dollars.|“Says” diễn tả nội dung ghi trên nhãn giá.
Chiếc áo khoác đó có đắt không?|Is that coat expensive?|Đảo “is” để hỏi; “expensive” là đắt.
Có, nó giá năm mươi đô la.|Yes, it's fifty dollars.|“It's” thay cho áo khoác; giá là “fifty dollars”.
Chiếc mũ này rẻ hơn không?|Is this hat cheaper?|“Cheaper” là dạng so sánh hơn của “cheap”.
Có, nó chỉ giá tám đô la.|Yes, it's only eight dollars.|“Only” nhấn mạnh giá thấp.
Một chai nước giá bao nhiêu?|How much is a bottle of water?|“A bottle of” xác định một chai nước.
Một chai giá một đô la.|One bottle is one dollar.|“One dollar” là số ít nên “dollar” không thêm “s”.
Giá chiếc bánh này là bao nhiêu?|What's the price of this cake?|“The price of” chỉ giá của chiếc bánh.
Chiếc bánh giá sáu đô la.|The cake costs six dollars.|“Costs” đi với chủ ngữ số ít và có nghĩa là có giá.
Tôi có thể hỏi giá cuốn sách không?|May I ask how much this book is?|“May I” là lời xin phép lịch sự; “how much” hỏi giá.
Cuốn sách giá mười hai đô la.|The book is twelve dollars.|“Is + số tiền” là cách nói giá đơn giản.
Cảm ơn, tôi sẽ suy nghĩ thêm.|Thank you. I'll think about it.|“Think about it” nghĩa là suy nghĩ thêm về món hàng.
Giá này phù hợp với tôi.|This price works for me.|“Works for me” nghĩa là phù hợp với điều kiện của tôi.
''',
    "a1-18-02": '''
Nhãn này ghi một đô la.|This tag says one dollar.|“Says” dùng khi đọc giá ghi trên nhãn; “one dollar” là số ít.
Tôi đọc giá đó là một đô la.|I read that price as one dollar.|“Read ... as” là đọc một ký hiệu thành lời.
Nhãn kia ghi hai đô la.|That tag says two dollars.|“Two dollars” là số nhiều nên “dollars” thêm “s”.
Chiếc bút giá hai đô la.|The pen costs two dollars.|“Costs” đi với chủ ngữ số ít; “two dollars” là giá.
Giá trên bảng là năm đô la.|The price on the sign is five dollars.|“On the sign” chỉ nơi ghi giá.
Tôi thấy số năm trên nhãn.|I see the number five on the tag.|“The number five” là số năm; “on” chỉ trên nhãn.
Một cuốn vở giá ba đô la năm mươi xu.|A notebook is three dollars and fifty cents.|“And fifty cents” là thêm năm mươi xu sau đô la.
Ba đô la năm mươi xu viết là 3,50 đô la.|Three dollars and fifty cents is written as $3.50.|“Is written as” chỉ cách viết bằng ký hiệu tiền.
Nửa đô la là năm mươi xu.|Half a dollar is fifty cents.|“Half a dollar” là nửa đô la; “cents” là xu.
Một đô la có một trăm xu.|One dollar has one hundred cents.|“One hundred cents” là một trăm xu.
Giá món này là mười đô la.|This item is ten dollars.|“Item” là món hàng; “is ten dollars” nêu giá.
Giá món kia là mười lăm đô la.|That item is fifteen dollars.|“That” chỉ món ở xa; “fifteen” là mười lăm.
Hãy đọc giá trên nhãn màu đỏ.|Read the price on the red tag.|“On the red tag” chỉ nhãn đỏ có ghi giá.
Nhãn đỏ ghi hai mươi đô la.|The red tag says twenty dollars.|“Says” diễn tả giá được in trên nhãn.
Giá này có số không ở cuối.|This price has a zero at the end.|“At the end” nghĩa là ở cuối; “zero” là số không.
Hãy đọc giá 25 đô la thành lời.|Read $25 aloud.|“Aloud” nghĩa là thành tiếng; ký hiệu “$” là đô la.
Tôi đọc là hai mươi lăm đô la.|I say twenty-five dollars.|“Twenty-five” là số hai mươi lăm; “say” là đọc thành lời.
Giá 19 đô la rẻ hơn 20 đô la.|Nineteen dollars is less than twenty dollars.|“Less than” so số tiền thấp hơn.
Hãy kiểm tra đơn vị tiền trên nhãn.|Check the currency on the tag.|“Currency” là đơn vị tiền; “on the tag” chỉ nơi ghi.
Trên nhãn có ký hiệu đô la.|The tag has a dollar sign.|“Dollar sign” là ký hiệu đô la; “has” đi với “the tag”.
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
