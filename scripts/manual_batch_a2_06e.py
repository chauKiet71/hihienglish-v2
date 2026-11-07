import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-06-12": '''
Mai muốn tìm một cửa hàng đồ thủ công.|Mai wants to find a craft shop.|“Wants to find” là muốn tìm; “craft shop” là cửa hàng đồ thủ công.
Cô ấy hỏi đường từ trạm xe buýt.|She asks for directions from the bus stop.|“Asks for directions” là hỏi đường; “from” chỉ điểm xuất phát.
Một người phụ nữ chỉ cho Mai tòa nhà màu đỏ.|A woman points out a red building to Mai.|“Points out” là chỉ cho thấy; “red building” là tòa nhà đỏ.
Đó là bưu điện ở góc đường.|It's the post office on the corner.|“On the corner” nghĩa là ở góc đường.
Mai cần đi qua bưu điện.|Mai needs to go past the post office.|“Go past” là đi qua; “needs to” là cần.
Sau đó cô ấy rẽ phải ở hiệu thuốc.|Then she turns right at the pharmacy.|“Then” chỉ bước tiếp; “at” chỉ mốc rẽ.
Hiệu thuốc có biển hiệu màu xanh lá.|The pharmacy has a green sign.|“Has” nêu đặc điểm; “green sign” là biển xanh lá.
Mai hỏi cửa hàng cách hiệu thuốc bao xa.|Mai asks how far the shop is from the pharmacy.|Câu hỏi gián tiếp dùng trật tự “the shop is”.
Người phụ nữ nói chỉ khoảng ba trăm mét.|The woman says it's only about three hundred meters.|“Only about” là chỉ khoảng; “meters” là mét.
Mai có thể thấy một tiệm bánh ở bên trái.|Mai can see a bakery on her left.|“On her left” là bên trái của Mai.
Cửa hàng đồ thủ công nằm đối diện tiệm bánh.|The craft shop is opposite the bakery.|“Opposite” nghĩa là đối diện.
Mai hỏi liệu cô ấy có cần qua đường không.|Mai asks if she needs to cross the street.|“Asks if” dẫn câu hỏi có hoặc không; “cross” là qua.
Có, cửa hàng nằm ở phía bên kia.|Yes, the shop is on the other side.|“On the other side” là phía bên kia đường.
Người phụ nữ nhắc Mai qua đường ở vạch kẻ.|The woman reminds Mai to use the crosswalk.|“Reminds ... to” là nhắc ai làm gì; “crosswalk” là vạch qua đường.
Mai hỏi từ đây đến đó có xa không.|Mai asks if it's far from here.|“If it's far” thuật lại câu hỏi về khoảng cách.
Người phụ nữ nói toàn bộ quãng đường khoảng nửa cây số.|The woman says the whole route is about half a kilometer.|“Whole route” là toàn bộ quãng; “half a kilometer” là nửa cây số.
Mai nhắc lại bưu điện, hiệu thuốc và tiệm bánh.|Mai repeats the landmarks: the post office, pharmacy, and bakery.|“Landmarks” là các mốc đường phố; dấu hai chấm dẫn danh sách.
Người phụ nữ gật đầu xác nhận Mai nhắc đúng.|The woman nods to show that Mai got it right.|“To show” nêu mục đích gật đầu; “got it right” là hiểu đúng.
Mai cảm ơn rồi bắt đầu đi.|Mai thanks her and starts walking.|“Starts walking” là bắt đầu đi bộ; “thanks her” là cảm ơn.
Cuối cùng cô ấy nhìn thấy biển tên cửa hàng.|At last, she sees the shop sign.|“At last” là cuối cùng; “shop sign” là biển tên cửa hàng.
''',
    "a2-06-13": '''
Bạn có bản đồ khu này không?|Do you have a map of this area?|“A map of” là bản đồ của; “this area” là khu vực này.
Có, tôi đang mở bản đồ trên điện thoại.|Yes, I have a map open on my phone.|“Have ... open” là đang mở sẵn; “on my phone” là trên điện thoại.
Chúng ta đang đứng ở đâu?|Where are we standing now?|“Where” hỏi vị trí hiện tại; “now” là bây giờ.
Chúng ta ở chấm xanh gần nhà ga.|We're at the blue dot near the station.|“At the blue dot” chỉ mốc vị trí trên bản đồ.
Tôi muốn đi bộ đến chợ.|I'd like to walk to the market.|“I'd like to” nêu mong muốn; “walk to” là đi bộ đến.
Trên bản đồ chợ được đánh dấu ở đâu?|Where is the market marked on the map?|“Is ... marked” nghĩa là được đánh dấu; “where” hỏi vị trí.
Nó ở cạnh biểu tượng cây cầu.|It's next to the bridge symbol.|“Next to” là bên cạnh; “symbol” là biểu tượng.
Đi bộ đến đó mất bao lâu?|How long does it take to walk there?|“How long does it take” hỏi thời gian cần.
Ứng dụng báo khoảng mười tám phút.|The app says about eighteen minutes.|“Says” chỉ thông tin ứng dụng hiển thị; “about” là khoảng.
Có con đường nào ngắn hơn không?|Is there a shorter route?|“Shorter” so sánh độ dài của tuyến đường.
Lối qua công viên ngắn hơn hai phút.|The path through the park is two minutes shorter.|“Two minutes shorter” nghĩa là ngắn hơn hai phút đi bộ.
Công viên nằm ở đâu trên bản đồ?|Where is the park on the map?|“Where” hỏi vị trí; “on the map” là trên bản đồ.
Nó là vùng màu xanh ở giữa.|It's the green area in the middle.|“In the middle” là ở giữa; “green area” là vùng xanh.
Hãy đi theo đường chấm màu vàng.|Follow the yellow dotted line.|“Dotted line” là đường chấm; “follow” là đi theo.
Chúng ta sẽ ra khỏi công viên ở cổng nào?|Which gate will we leave the park through?|“Which gate” hỏi cổng nào; “through” chỉ đi qua.
Hãy ra ở cổng gần hồ.|Leave through the gate near the lake.|“Through” là qua; “near” chỉ gần hồ.
Từ đó đến chợ còn mấy phút?|How many more minutes is it to the market from there?|“How many more minutes” hỏi số phút còn lại.
Chỉ khoảng năm phút đi bộ.|It's only about five minutes on foot.|“On foot” là đi bộ; “only about” là chỉ khoảng.
Tôi sẽ lưu tuyến đường để không bị lạc.|I'll save the route so I don't get lost.|“So” nêu mục đích; “get lost” là bị lạc.
Tốt, chúng ta có thể bắt đầu đi rồi.|Good, we can start walking now.|“Start walking” là bắt đầu đi bộ; “now” là lúc này.
''',
    "a2-06-14": '''
Hôm qua tôi bị lạc khi tìm nhà bạn.|Yesterday I got lost while looking for my friend's house.|“Got lost” là bị lạc; “while looking for” là khi đang tìm.
Tôi đi nhầm vào một con phố nhỏ.|I turned into the wrong small street.|“Turned into” là rẽ vào; “wrong” là nhầm.
Tôi dừng trước một tiệm tạp hóa.|I stopped in front of a grocery shop.|“In front of” là phía trước; “grocery shop” là tiệm tạp hóa.
Tôi gọi cho bạn để hỏi đường.|I called my friend to ask for directions.|“To ask for” nêu mục đích gọi; “directions” là chỉ đường.
Bạn hỏi tôi đang thấy tòa nhà nào.|My friend asked which building I could see.|“Asked which” dẫn câu hỏi về tòa nhà làm mốc.
Tôi nói có một nhà thuốc ở bên kia đường.|I said there was a pharmacy across the street.|“Across the street” là bên kia đường.
Bạn bảo tôi đang ở phố Hoa, không phải phố Mai.|My friend said I was on Hoa Street, not Mai Street.|“Not” phủ định lựa chọn sai; “on” đi với tên phố.
Tôi cần quay lại ngã tư đầu tiên.|I needed to go back to the first intersection.|“Needed to” là cần; “go back” là quay lại.
Tôi hỏi có phải rẽ trái ở đó không.|I asked if I should turn left there.|“Asked if” thuật lại câu hỏi; “there” chỉ ngã tư.
Bạn nói tôi phải rẽ phải.|My friend said I had to turn right.|“Had to” là phải; “turn right” là rẽ phải.
Tôi nhắc lại: “Quay lại rồi rẽ phải.”|I repeated, “Go back, then turn right.”|“Then” chỉ bước tiếp; lời trong ngoặc là chỉ dẫn.
Bạn xác nhận tôi đã nhắc đúng.|My friend confirmed that I was right.|“Confirmed” là xác nhận; “was right” nghĩa là đã đúng.
Sau khi rẽ, tôi cần đi qua một cửa hàng sách.|After turning, I needed to go past a bookshop.|“After turning” chỉ thứ tự; “go past” là đi qua.
Tôi hỏi cửa hàng nằm bên nào đường.|I asked which side of the street it was on.|Câu hỏi gián tiếp dùng trật tự “it was on”.
Bạn nói cửa hàng nằm bên trái tôi.|My friend said it was on my left.|“On my left” là bên trái của tôi.
Tôi đi chậm và tìm biển hiệu cửa hàng.|I walked slowly and looked for the shop sign.|“Looked for” là tìm; “shop sign” là biển hiệu.
Khi nhìn thấy nó, tôi biết mình đã đi đúng.|When I saw it, I knew I was on the right road.|“Right road” là đúng đường; “when” chỉ thời điểm.
Nhà bạn tôi cách đó thêm một dãy nhà.|My friend's house was one more block away.|“One more block away” là còn một dãy nhà.
Tôi đến nơi và cảm ơn bạn đã chỉ đường.|I arrived and thanked my friend for the directions.|“Thanked ... for” là cảm ơn ai vì điều gì.
Lần sau tôi sẽ kiểm tra tên phố trước khi rẽ.|Next time, I'll check the street name before turning.|“Before turning” chỉ việc kiểm tra trước lúc rẽ.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / lessons[lesson_id]["level"].lower() / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
