import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-05-03": '''
Trong kỳ nghỉ ở Hội An, tôi ở một nhà khách nhỏ.|During my holiday in Hoi An, I stayed at a small guesthouse.|“Stayed at” là đã lưu trú; “guesthouse” là nhà khách.
Nhà khách nằm trên một con phố yên tĩnh.|The guesthouse was on a quiet street.|“Was on” nêu vị trí trong quá khứ; “quiet street” là phố yên tĩnh.
Từ đó đi bộ đến phố cổ chỉ mất mười phút.|It was only a ten-minute walk to the old town.|“A ten-minute walk” là quãng đi bộ mười phút.
Tôi đặt phòng trước chuyến đi một tuần.|I booked the room a week before the trip.|“Booked” là đã đặt; “a week before” chỉ thời điểm.
Chúng tôi nhận phòng lúc hai giờ chiều.|We checked in at two in the afternoon.|“Checked in” là làm thủ tục nhận phòng.
Người ở quầy lễ tân chào chúng tôi rất thân thiện.|The receptionist greeted us warmly.|“Receptionist” là lễ tân; “warmly” là thân thiện, niềm nở.
Phòng của chúng tôi ở tầng hai.|Our room was on the second floor.|“On the second floor” chỉ tầng hai.
Phòng có hai chiếc giường và một bàn nhỏ.|The room had two beds and a small table.|“Had” là đã có; liệt kê đồ trong phòng.
Cửa sổ nhìn ra một khu vườn.|The window looked out onto a garden.|“Looked out onto” nghĩa là hướng nhìn ra.
Buổi sáng, tôi nghe tiếng chim từ khu vườn.|In the morning, I heard birds in the garden.|“Heard” là quá khứ của “hear”; “in the garden” chỉ nơi.
Phòng tắm sạch và có nước nóng.|The bathroom was clean and had hot water.|“Was” mô tả phòng; “had” nêu tiện nghi.
Wi-Fi hoạt động tốt trong phòng.|The Wi-Fi worked well in the room.|“Worked well” nghĩa là hoạt động tốt.
Bữa sáng được phục vụ ở tầng dưới.|Breakfast was served downstairs.|“Was served” là được phục vụ; “downstairs” là tầng dưới.
Tôi ăn bánh mì và uống trà mỗi sáng.|I had bread and tea every morning.|“Had” có thể chỉ ăn và uống; “every morning” là mỗi sáng.
Chúng tôi ở đó hai đêm.|We stayed there for two nights.|“For two nights” chỉ thời gian lưu trú.
Đêm đầu tiên, ngoài phố hơi ồn.|The street was a little noisy on the first night.|“A little noisy” là hơi ồn; “on the first night” chỉ đêm đầu.
Đêm thứ hai yên tĩnh hơn.|The second night was quieter.|“Quieter” là dạng so sánh hơn của “quiet”.
Nhân viên giúp chúng tôi gọi xe khi trả phòng.|The staff helped us call a car when we checked out.|“Checked out” là trả phòng; “helped us call” là giúp gọi.
Tôi thích nhà khách vì mọi người rất tử tế.|I liked the guesthouse because everyone was kind.|“Because” nêu lý do; “kind” là tử tế.
Nếu quay lại Hội An, tôi muốn ở đó lần nữa.|If I return to Hoi An, I'd like to stay there again.|“If” nêu điều kiện; “again” là lần nữa.
''',
    "a2-05-04": '''
Trong kỳ nghỉ, gia đình tôi đến một hòn đảo nhỏ.|During our holiday, my family visited a small island.|“Visited” là đã đến thăm; “island” là hòn đảo.
Buổi sáng đầu tiên, chúng tôi đi dạo dọc bãi biển.|On the first morning, we walked along the beach.|“Along” nghĩa là dọc theo; “walked” là đã đi bộ.
Tôi nhặt vài vỏ sò gần mép nước.|I picked up a few shells near the water.|“Picked up” là nhặt lên; “near” là gần.
Sau đó tôi chụp ảnh với em gái.|Then I took photos with my younger sister.|“Then” nối việc tiếp theo; “took photos” là chụp ảnh.
Chúng tôi bơi ở chỗ nước nông.|We swam in shallow water.|“Swam” là quá khứ của “swim”; “shallow” là nông.
Bố tôi ngồi đọc sách dưới bóng cây.|My father sat under a tree and read a book.|“Sat” là đã ngồi; “under a tree” là dưới cây.
Buổi chiều, cả nhà đi thuyền quanh đảo.|In the afternoon, we took a boat around the island.|“Took a boat” là đi thuyền; “around” là quanh.
Tôi thấy nhiều con chim bay trên biển.|I saw many birds flying over the sea.|“Saw” là đã thấy; “flying over” là bay phía trên.
Người hướng dẫn trên thuyền kể về một ngọn hải đăng.|Our guide on the boat told us about a lighthouse.|“Told us about” là kể cho chúng tôi về; “guide” là người hướng dẫn.
Chúng tôi dừng lại để nhìn ngọn hải đăng.|We stopped to look at the lighthouse.|“To look” nêu mục đích dừng lại.
Ngày thứ hai, chúng tôi thuê xe đạp.|On the second day, we rented bicycles.|“Rented” là đã thuê; “on the second day” chỉ ngày.
Con đường ven biển khá bằng phẳng.|The road by the sea was quite flat.|“Quite flat” nghĩa là khá bằng phẳng.
Tôi đạp xe chậm để ngắm cảnh.|I cycled slowly to enjoy the view.|“To enjoy” nêu mục đích; “slowly” là chậm.
Chúng tôi nghỉ ở một quán nhỏ.|We took a break at a small café.|“Took a break” là nghỉ; “at” chỉ nơi.
Tôi uống nước dừa lạnh.|I drank cold coconut water.|“Drank” là quá khứ của “drink”; “coconut water” là nước dừa.
Buổi tối, chúng tôi xem mặt trời lặn.|In the evening, we watched the sunset.|“Watched” là đã ngắm; “sunset” là hoàng hôn.
Em gái tôi vẽ lại cảnh đó trong sổ.|My younger sister drew the scene in her notebook.|“Drew” là quá khứ của “draw”; “scene” là cảnh.
Tôi viết vài dòng về chuyến đi.|I wrote a few lines about the trip.|“Wrote” là quá khứ của “write”; “a few lines” là vài dòng.
Chuyến đi cho tôi nhiều kỷ niệm vui.|The trip gave me many happy memories.|“Gave me” nghĩa là mang lại cho tôi; “memories” là kỷ niệm.
Tôi muốn trở lại hòn đảo vào một mùa hè khác.|I'd like to return to the island another summer.|“Return to” là quay lại; “another summer” là mùa hè khác.
''',
    "a2-05-05": '''
Trong chuyến đi, tôi đã thử nhiều món ăn mới.|On the trip, I tried many new foods.|“Tried” là đã ăn thử; “on the trip” chỉ chuyến đi.
Buổi sáng đầu tiên, tôi ăn một bát phở.|On the first morning, I had a bowl of pho.|“A bowl of” chỉ một bát; “had” ở đây là đã ăn.
Nước dùng nóng và thơm.|The broth was hot and fragrant.|“Broth” là nước dùng; “was” mô tả món đã ăn.
Tôi thêm một ít rau thơm vào bát.|I added some herbs to the bowl.|“Added ... to” là thêm vào; “herbs” là rau thơm.
Tôi thích món đó vì vị không quá cay.|I liked it because it wasn't too spicy.|“Because” nêu lý do; “not too spicy” là không quá cay.
Buổi trưa, chúng tôi ăn bánh cuốn.|For lunch, we had steamed rice rolls.|“For lunch” chỉ bữa trưa; tên món được diễn tả bằng tiếng Anh.
Bánh mềm và có nhân thịt.|The rolls were soft and filled with meat.|“Filled with” nghĩa là có nhân; “soft” là mềm.
Tôi chấm bánh vào nước mắm.|I dipped the rolls in fish sauce.|“Dipped ... in” là chấm vào; “fish sauce” là nước mắm.
Em trai tôi thích bánh cuốn hơn phở.|My younger brother preferred the rolls to pho.|“Preferred ... to” nghĩa là thích món đầu hơn món sau.
Buổi chiều, tôi mua một cốc chè.|In the afternoon, I bought a cup of chè, a sweet Vietnamese dessert.|“Bought” là đã mua; phần sau dấu phẩy giải thích món chè.
Chè có đậu và một ít đá.|It had beans and a little ice.|“Had” mô tả thành phần; “a little” dùng với lượng đá.
Tôi ăn chậm vì món đó khá ngọt.|I ate it slowly because it was quite sweet.|“Because” nêu lý do; “quite sweet” là khá ngọt.
Tối đó, gia đình tôi chọn một quán nhỏ.|That evening, my family chose a small restaurant.|“Chose” là quá khứ của “choose”; “that evening” chỉ tối ấy.
Chúng tôi gọi cá nướng và rau.|We ordered grilled fish and vegetables.|“Ordered” nghĩa là gọi món; “grilled” là nướng.
Cá được phục vụ với cơm nóng.|The fish was served with hot rice.|“Was served with” nghĩa là được dọn cùng.
Tôi thích mùi của món cá nướng.|I liked the smell of the grilled fish.|“The smell of” là mùi của món ăn.
Mẹ tôi hỏi món nào tôi thích nhất.|My mother asked which dish I liked best.|“Which dish” hỏi món nào; “liked best” là thích nhất.
Tôi chọn phở vì nước dùng rất ngon.|I chose the pho because the broth was delicious.|“Chose” là đã chọn; “because” nêu lý do.
Tôi ghi tên các món vào nhật ký.|I wrote the names of the dishes in my journal.|“Names of the dishes” là tên các món; “in my journal” là trong nhật ký.
Khi về nhà, tôi muốn thử nấu một món trong số đó.|When I get home, I want to try cooking one of them.|“When I get home” chỉ lúc về nhà; “try cooking” là thử nấu.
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
