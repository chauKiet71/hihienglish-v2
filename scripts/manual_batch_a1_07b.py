import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-07-03": '''
Đây là một hình tròn.|This is a circle.|“A circle” là một hình tròn; danh từ đếm được số ít cần “a”.
Đây là một hình vuông.|This is a square.|“A square” là một hình vuông; “this is” dùng để chỉ hình ở gần.
Hình tròn này màu đỏ.|This circle is red.|“This circle” số ít đi với “is”; “red” là tính từ màu sắc.
Hình vuông kia màu xanh.|That square is blue.|“That” chỉ hình ở xa hơn; “blue” là màu xanh dương.
Đồng hồ này hình tròn.|This clock is round.|“Round” là tính từ chỉ hình tròn, đứng sau “is”.
Viên gạch này hình vuông.|This tile is square.|“Square” cũng là tính từ chỉ hình vuông khi đứng sau “is”.
Cái đĩa có hình tròn.|The plate is round.|“Round” mô tả hình dạng của cái đĩa.
Cái hộp có mặt hình vuông.|The box has a square face.|“Has” đi với “the box” số ít; “square” đứng trước “face”.
Hình nào là hình tròn?|Which shape is a circle?|“Which shape” hỏi chọn một hình; “a circle” là tên hình cần tìm.
Hình bên trái là hình tròn.|The shape on the left is a circle.|“On the left” xác định vị trí; “shape” số ít đi với “is”.
Hình nào là hình vuông?|Which shape is a square?|“Which” hỏi chọn giữa các hình; “a square” là tên hình.
Hình bên phải là hình vuông.|The shape on the right is a square.|“On the right” chỉ vị trí bên phải.
Hình tròn không có góc.|A circle has no corners.|“A circle” số ít dùng “has”; “no corners” nghĩa là không có góc.
Hình vuông có bốn góc.|A square has four corners.|“Has” đi với chủ ngữ số ít; “corners” số nhiều sau “four”.
Hình vuông có bốn cạnh.|A square has four sides.|“Sides” là các cạnh; số lượng bốn làm danh từ ở dạng số nhiều.
Hãy vẽ một hình tròn.|Draw a circle.|Câu mệnh lệnh bắt đầu bằng “Draw”; “a circle” là một hình tròn.
Hãy vẽ một hình vuông.|Draw a square.|“Draw” ở đầu câu là mệnh lệnh; “a square” là hình vuông.
Hãy tô màu hình tròn.|Color the circle.|“The circle” chỉ hình tròn đã được nhắc đến; “color” là động từ tô màu.
Hãy tô hình vuông màu xanh.|Color the square blue.|“Color + vật + màu” nghĩa là tô vật thành màu đó.
Tôi thấy hai hình tròn và một hình vuông.|I see two circles and one square.|Sau “two” dùng “circles” số nhiều; sau “one” dùng “square” số ít.
''',
    "a1-07-04": '''
Hôm nay tôi mặc áo màu đỏ.|I'm wearing a red shirt today.|“Am wearing” mô tả trang phục đang mặc; “red” đứng trước “shirt”.
Bạn ấy mặc áo màu xanh dương.|She is wearing a blue shirt.|Hiện tại tiếp diễn “is wearing” nói trang phục lúc này.
Áo khoác của anh ấy màu đen.|His jacket is black.|“His” chỉ sở hữu của người nam; “black” đứng sau “is”.
Váy của cô ấy màu vàng.|Her dress is yellow.|“Her dress” là chủ ngữ số ít nên dùng “is”.
Quần của tôi màu xanh dương.|My trousers are blue.|“Trousers” là danh từ số nhiều nên dùng “are”.
Giày của bạn màu trắng.|Your shoes are white.|“Shoes” số nhiều đi với “are”; “white” là màu trắng.
Mũ của tôi màu xanh lá.|My hat is green.|“My hat” số ít đi với “is”; “green” là xanh lá.
Khăn quàng của mẹ tôi màu tím.|My mother's scarf is purple.|Dấu sở hữu “'s” chỉ khăn của mẹ; “scarf” số ít dùng “is”.
Bạn thích chiếc áo màu nào?|What color shirt do you like?|“What color” hỏi màu; “do” tạo câu hỏi hiện tại đơn với “you”.
Tôi thích chiếc áo màu hồng.|I like the pink shirt.|“Pink” đứng trước “shirt”; “the” chỉ chiếc áo đang nói đến.
Bạn muốn mặc áo trắng không?|Do you want to wear a white shirt?|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “white” đứng trước “shirt”.
Không, tôi muốn áo xanh.|No, I want a blue one.|“One” thay cho “shirt” để tránh lặp; “blue” đứng trước “one”.
Hai chiếc áo này cùng màu.|These two shirts are the same color.|“These two shirts” số nhiều nên dùng “are”.
Áo của tôi nhạt hơn áo bạn.|My shirt is lighter than yours.|“Lighter than” là so sánh hơn về sắc màu; “yours” thay cho “your shirt”.
Áo của bạn đậm hơn áo tôi.|Your shirt is darker than mine.|“Darker than” là đậm hơn; “mine” thay cho “my shirt”.
Đôi tất này màu xám.|These socks are grey.|“Socks” số nhiều đi với “are”; “these” chỉ đồ ở gần.
Găng tay của tôi màu nâu.|My gloves are brown.|“Gloves” là số nhiều nên dùng “are”.
Cô ấy có một chiếc túi màu cam.|She has an orange bag.|“An” đứng trước âm nguyên âm đầu của “orange”; “has” đi với “she”.
Tôi sẽ chọn áo khoác màu xanh lá.|I'll choose the green jacket.|“I'll” là “I will”; “green” đứng trước “jacket”.
Trang phục của chúng tôi rất nhiều màu.|Our clothes are very colorful.|“Clothes” là danh từ số nhiều nên dùng “are”; “colorful” nghĩa là nhiều màu.
''',
    "a1-07-05": '''
Chiếc bàn này hình tròn.|This table is round.|“Round” là tính từ chỉ hình tròn đứng sau “is”.
Chiếc bàn kia hình vuông.|That table is square.|“That” chỉ bàn ở xa hơn; “square” mô tả hình dạng.
Cánh cửa này hình chữ nhật.|This door is rectangular.|“Rectangular” là tính từ chỉ hình chữ nhật.
Quả bóng có hình cầu.|The ball is spherical.|“Spherical” chỉ hình cầu ba chiều, khác với hình tròn phẳng.
Tấm biển này hình tam giác.|This sign is triangular.|“Triangular” là tính từ chỉ hình tam giác.
Đồng hồ trên tường hình tròn.|The clock on the wall is round.|“On the wall” xác định đồng hồ; “round” mô tả hình dạng.
Tôi có một chiếc hộp hình vuông.|I have a square box.|Tính từ “square” đứng trước danh từ “box”.
Bạn ấy mang một chiếc túi hình chữ nhật.|She carries a rectangular bag.|“Rectangular” đứng trước “bag”; “she” làm “carry” đổi thành “carries”.
Cái đĩa có hình bầu dục.|The plate is oval.|“Oval” là tính từ chỉ hình bầu dục sau “is”.
Quả trứng có hình bầu dục.|The egg is oval.|“The egg” số ít đi với “is”; “oval” mô tả hình dạng.
Hình dạng của cửa sổ là gì?|What shape is the window?|“What shape” hỏi hình dạng; “window” số ít dùng “is”.
Cửa sổ hình vuông.|The window is square.|“Square” là tính từ mô tả cửa sổ.
Vật nào có hình tròn?|Which object is round?|“Which object” hỏi chọn một vật; “round” là tính từ.
Cái nắp có hình tròn.|The lid is round.|“Lid” là cái nắp; “round” mô tả hình dạng.
Vật nào có bốn góc?|Which object has four corners?|“Which object” số ít nên dùng “has”; “corners” số nhiều.
Quyển sách có bốn góc.|The book has four corners.|“The book” số ít đi với “has”; “four corners” là bốn góc.
Hãy tìm một vật hình chữ nhật.|Find a rectangular object.|“Rectangular” đứng trước “object”; “find” là mệnh lệnh.
Tôi tìm thấy một chiếc điện thoại.|I found a phone.|“Found” là quá khứ của “find”, nói vật vừa tìm thấy.
Điện thoại thường có mặt trước hình chữ nhật.|A phone usually has a rectangular front.|“Usually” đứng trước “has”; “rectangular” mô tả mặt trước.
Hãy vẽ hình dạng của chiếc hộp.|Draw the shape of the box.|“Draw” là mệnh lệnh; “of the box” nêu hình dạng thuộc về chiếc hộp.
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
