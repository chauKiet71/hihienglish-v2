import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-09-09": '''
Tôi đang tìm một chiếc áo sơ mi.|I'm looking for a shirt.|“I'm looking for” dùng khi tìm món hàng muốn mua.
Bạn muốn áo màu gì?|What color would you like?|“What color” hỏi màu; “would you like” là cách hỏi lịch sự.
Tôi muốn một chiếc áo màu xanh.|I'd like a blue shirt.|“I'd like” diễn đạt mong muốn lịch sự; màu đứng trước danh từ.
Mời bạn xem chiếc áo này.|Please take a look at this shirt.|“Take a look at” là xem thử; “this” chỉ áo ở gần.
Tôi có thể thử nó không?|Can I try it on?|“Try it on” là mặc thử; đại từ “it” đứng giữa “try” và “on”.
Phòng thử đồ ở phía kia.|The fitting room is over there.|“Fitting room” là phòng thử đồ; “over there” chỉ vị trí xa.
Chiếc áo này hơi chật.|This shirt is a little tight.|“A little tight” diễn tả áo hơi chật, chưa vừa người.
Bạn có cỡ lớn hơn không?|Do you have a larger size?|“Larger” là dạng so sánh hơn của “large”.
Có, đây là cỡ lớn.|Yes, here's a large.|“Here's” dùng khi đưa món đồ; “a large” thay cho cỡ lớn.
Cỡ này vừa với tôi.|This size fits me.|“Fits” thêm “s” vì chủ ngữ “this size” là số ít.
Chiếc áo giá bao nhiêu?|How much is the shirt?|“How much” hỏi giá; “the shirt” chỉ chiếc áo đã chọn.
Nó giá hai mươi đô la.|It's twenty dollars.|“It's” thay cho chiếc áo; giá tiền đứng sau “is”.
Hôm nay có giảm giá không?|Is it on sale today?|“On sale” nghĩa là đang được giảm giá.
Có, giá đã giảm còn mười lăm đô la.|Yes, it's fifteen dollars now.|“Now” cho biết giá hiện tại sau khi giảm.
Được, tôi sẽ lấy chiếc áo này.|Okay, I'll take this shirt.|“I'll take” dùng khi quyết định mua món hàng.
Bạn muốn trả bằng cách nào?|How would you like to pay?|“How” hỏi phương thức; “would you like” giữ giọng lịch sự.
Tôi sẽ trả bằng thẻ.|I'll pay by card.|“Pay by card” là thanh toán bằng thẻ.
Bạn có cần túi không?|Do you need a bag?|“Do you need” hỏi nhu cầu; “a bag” là túi đựng hàng.
Có, cho tôi một chiếc túi nhé.|Yes, a bag, please.|“Please” làm lời yêu cầu lịch sự.
Cảm ơn bạn, chúc một ngày tốt lành.|Thank you. Have a nice day.|“Have a nice day” là lời chào lịch sự khi kết thúc giao dịch.
''',
    "a1-09-10": '''
Tôi cần xếp quần áo vào vali.|I need to pack my clothes in my suitcase.|“Need to + động từ” chỉ việc cần làm; “suitcase” là vali.
Chuyến đi kéo dài ba ngày.|The trip is three days long.|“Three days long” diễn tả độ dài chuyến đi.
Tôi sẽ mang ba chiếc áo phông.|I'll bring three T-shirts.|“I'll bring” nói món đồ dự định mang theo; số đếm đứng trước danh từ số nhiều.
Hãy gấp áo trước khi bỏ vào vali.|Fold the shirts before you put them in the suitcase.|“Before” chỉ hành động gấp xảy ra trước khi bỏ vào vali.
Tôi đặt áo ở đáy vali.|I put the shirts at the bottom of the suitcase.|“At the bottom of” chỉ vị trí ở đáy.
Tôi cũng cần hai chiếc quần.|I also need two pairs of pants.|“Two pairs of pants” là hai chiếc quần; “also” nghĩa là cũng.
Chiếc quần jean này quá nặng.|These jeans are too heavy.|“Jeans” thường dùng dạng số nhiều nên đi với “these” và “are”.
Tôi sẽ mang chiếc quần nhẹ hơn.|I'll bring the lighter pair of pants.|“Lighter” là nhẹ hơn; “pair of pants” chỉ một chiếc quần.
Đừng quên mang tất.|Don't forget to pack socks.|“Don't forget to” nhắc người nghe nhớ làm việc gì.
Tôi đã bỏ tất vào túi nhỏ.|I've put my socks in a small bag.|Hiện tại hoàn thành “I've put” nói việc đã làm xong và còn kết quả.
Bạn đã mang đủ đồ lót chưa?|Have you packed enough underwear?|“Enough” nghĩa là đủ; “underwear” là đồ lót, thường không đếm trực tiếp.
Rồi, tôi đã xếp chúng vào vali.|Yes, I've packed them in my suitcase.|“Them” thay cho những món đồ lót; “I've packed” là đã xếp.
Tôi nên mang áo khoác không?|Should I bring a jacket?|“Should I” hỏi lời khuyên; “bring” là mang theo.
Có, buổi tối có thể lạnh.|Yes, it may be cold at night.|“May” chỉ khả năng có thể xảy ra; “at night” là buổi tối.
Tôi sẽ đặt áo khoác lên trên cùng.|I'll put the jacket on top.|“On top” chỉ vị trí trên cùng trong vali.
Đôi giày này không vừa trong vali.|These shoes don't fit in the suitcase.|“Don't fit” nghĩa là không vừa chỗ; “in” chỉ bên trong vali.
Tôi sẽ đi đôi giày đó.|I'll wear those shoes.|“Wear” nói giày mang trên chân; “those” chỉ đôi giày đã nhắc.
Vali của tôi gần đầy rồi.|My suitcase is almost full.|“Almost” nghĩa là gần như; “full” là đầy.
Tôi cần kiểm tra lại danh sách đồ mang theo.|I need to check my packing list again.|“Packing list” là danh sách đồ cần mang; “again” là lần nữa.
Bây giờ mọi thứ đã sẵn sàng.|Everything is ready now.|“Everything” đi với “is”; “ready” nghĩa là sẵn sàng.
''',
    "a1-09-11": '''
Tôi nghe thấy từ “shirt”.|I hear the word “shirt”.|“The word” giới thiệu từ được nghe; “shirt” nghĩa là áo sơ mi.
Người nói đang mặc áo sơ mi trắng.|The speaker is wearing a white shirt.|“Is wearing” chỉ trang phục hiện tại; “white” đứng trước “shirt”.
Tôi nghe thấy từ “pants”.|I hear the word “pants”.|“Pants” chỉ quần dài và thường ở dạng số nhiều.
Chiếc quần được nhắc đến có màu đen.|The pants mentioned are black.|“Pants” số nhiều nên dùng “are”; “mentioned” nghĩa là được nhắc đến.
Người nói nhắc đến một chiếc váy.|The speaker mentions a dress.|“Mentions” nghĩa là nhắc đến; “a dress” là một chiếc váy.
Chiếc váy đó màu đỏ.|That dress is red.|“That” chỉ chiếc váy đã nói; “is red” nêu màu.
Tôi nghe thấy từ “shoes”.|I hear the word “shoes”.|“Shoes” là giày, ở dạng số nhiều.
Đôi giày màu nâu.|The shoes are brown.|“Shoes” số nhiều đi với “are”; “brown” là màu nâu.
Người nói nhắc đến một chiếc mũ.|The speaker mentions a hat.|“A hat” là một chiếc mũ chưa được xác định trước đó.
Chiếc mũ đó màu vàng.|That hat is yellow.|“That hat” chỉ chiếc mũ vừa nhắc; “yellow” là màu vàng.
Tôi nghe thấy cụm từ “blue jeans”.|I hear the phrase “blue jeans”.|“Phrase” là cụm từ; “blue” đứng trước “jeans”.
Người nói thích quần jean xanh.|The speaker likes blue jeans.|“Likes” đi với chủ ngữ số ít “the speaker”.
Tôi nghe thấy từ “jacket”.|I hear the word “jacket”.|“Jacket” nghĩa là áo khoác.
Áo khoác của người nói có màu xanh lá.|The speaker's jacket is green.|“Speaker's” chỉ sở hữu; “green” là màu xanh lá.
Người nói nhắc đến tất trắng.|The speaker mentions white socks.|“Socks” là tất và ở dạng số nhiều; “white” nói màu.
Tôi nghe thấy từ “sweater”.|I hear the word “sweater”.|“Sweater” là áo len.
Áo len đó màu xám.|That sweater is gray.|“That” chỉ áo vừa nghe; “gray” là màu xám.
Người nói đang tìm một chiếc khăn quàng cổ màu tím.|The speaker is looking for a purple scarf.|“Is looking for” nghĩa là đang tìm; “purple” chỉ màu tím.
Tôi nghe thấy hai màu: xanh và trắng.|I hear two colors: blue and white.|Dấu hai chấm giới thiệu hai màu được liệt kê.
Hãy chọn chiếc áo màu xanh.|Choose the blue shirt.|“Choose” là chọn; “the blue shirt” chỉ chiếc áo theo màu đã nghe.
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
