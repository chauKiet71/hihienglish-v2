import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-06-15": '''
Xin lỗi, tôi muốn đến phòng khám gần đây.|Excuse me, I need to get to the nearby clinic.|“Excuse me” mở lời lịch sự; “get to” là đến nơi.
Tôi nên đi theo đường nào?|Which road should I take?|“Which road” hỏi chọn con đường nào.
Thông thường bạn có thể đi thẳng qua cây cầu nhỏ.|Normally, you can go straight across the small bridge.|“Normally” là thông thường; “across” là qua cầu.
Nhưng hôm nay cây cầu đang đóng để sửa.|But the bridge is closed for repairs today.|“But” nêu trở ngại; “closed for repairs” là đóng để sửa.
Vậy có lối khác không?|Is there another way, then?|“Another way” là lối khác; “then” nối với tình huống vừa nêu.
Có, bạn có thể đi vòng qua chợ.|Yes, you can go around the market.|“Go around” nghĩa là đi vòng qua.
Tôi rẽ ở đâu để đến chợ?|Where do I turn to get to the market?|“Where do I turn” hỏi điểm rẽ; “to get to” nêu đích.
Hãy rẽ trái ở hiệu thuốc.|Turn left at the pharmacy.|“At” chỉ mốc rẽ; “turn left” là rẽ trái.
Tôi cần đi bao xa trước ngã rẽ tiếp theo?|How far should I go before the next turn?|“How far” hỏi quãng đường; “before the next turn” là trước ngã rẽ tới.
Đi khoảng hai trăm mét đến cổng chợ.|Go about two hundred meters to the market gate.|“About” là khoảng; “to” chỉ đích của đoạn đường.
Tôi cần đi vào chợ không?|Do I need to go into the market?|“Go into” là đi vào trong; “need to” hỏi có cần.
Không, hãy đi theo con đường bên phải chợ.|No, follow the road to the right of the market.|“To the right of” là ở phía bên phải của chợ.
Đường đó có dẫn đến phòng khám không?|Does that road lead to the clinic?|“Lead to” nghĩa là dẫn đến; “does” đi với “road”.
Có, phòng khám ở cạnh trường tiểu học.|Yes, the clinic is next to the primary school.|“Next to” nghĩa là sát bên; “primary school” là trường tiểu học.
Lối đi vòng có dài hơn nhiều không?|Is the detour much longer?|“Detour” là lối đi vòng; “much longer” là dài hơn nhiều.
Chỉ dài hơn khoảng năm phút đi bộ.|It's only about five minutes longer on foot.|“Five minutes longer” so sánh thời gian; “on foot” là đi bộ.
Để tôi nhắc lại: rẽ trái ở hiệu thuốc.|Let me repeat: turn left at the pharmacy.|“Let me repeat” là để tôi nhắc lại để kiểm tra.
Rồi đi bên phải chợ đến trường tiểu học.|Then follow the road to the right of the market to the school.|“Then” chỉ bước sau; “follow the road” là đi theo đường.
Đúng rồi, phòng khám ở ngay cạnh trường.|That's right. The clinic is right beside the school.|“That's right” xác nhận; “beside” là cạnh.
Cảm ơn bạn đã chỉ đường khác cho tôi.|Thank you for showing me another way.|Sau “thank you for” dùng động từ thêm “-ing”.
''',
    "a2-07-01": '''
Chúng ta nên đi xe buýt hay tàu hỏa?|Should we take the bus or the train?|“Should we” hỏi lựa chọn; “or” nối hai phương tiện.
Nhà ga ở gần khách sạn hơn bến xe.|The train station is closer to the hotel than the bus station.|“Closer ... than” so sánh khoảng cách.
Nhưng vé tàu đắt hơn vé xe buýt.|But the train ticket is more expensive than the bus ticket.|“More expensive than” so sánh giá vé.
Xe buýt đi mất bao lâu?|How long does the bus take?|“How long” hỏi thời lượng chuyến xe.
Khoảng một tiếng rưỡi.|About an hour and a half.|“An hour and a half” là một tiếng rưỡi.
Tàu hỏa đến nơi sau khoảng một tiếng.|The train takes about an hour.|“Takes” diễn tả thời gian di chuyển.
Nếu vội, chúng ta nên chọn tàu.|If we're in a hurry, we should take the train.|“If” nêu điều kiện; “in a hurry” là đang vội.
Hôm nay chúng ta không cần đến quá sớm.|We don't need to arrive very early today.|“Don't need to” nghĩa là không cần.
Vậy xe buýt có vẻ phù hợp hơn.|Then the bus seems like a better choice.|“Seems like” diễn tả nhận xét; “better choice” là lựa chọn tốt hơn.
Xe buýt có dừng gần bảo tàng không?|Does the bus stop near the museum?|Sau “does” dùng động từ nguyên mẫu “stop”.
Có, trạm cuối ở đối diện bảo tàng.|Yes, the last stop is opposite the museum.|“Opposite” là đối diện; “last stop” là trạm cuối.
Tàu hỏa dừng ở trung tâm thành phố.|The train stops in the city center.|“Stops” thêm “-s” với “train” số ít.
Từ ga chúng ta còn phải đi bộ.|From the station, we'd still have to walk.|“Still have to” nghĩa là vẫn phải; “from” chỉ điểm đầu.
Đi xe buýt giúp chúng ta đến gần bảo tàng hơn.|The bus takes us closer to the museum.|“Takes us closer to” nghĩa là đưa chúng ta đến gần hơn.
Bạn có muốn mua vé xe buýt trực tuyến không?|Would you like to buy bus tickets online?|“Would you like to” hỏi ý muốn lịch sự; “online” là qua mạng.
Có, tôi sẽ kiểm tra chuyến tiếp theo.|Yes, I'll check the next departure.|“Next departure” là chuyến khởi hành tiếp theo.
Xe rời bến lúc chín giờ mười lăm.|The bus leaves at nine fifteen.|Thì hiện tại diễn tả lịch xe cố định.
Chúng ta nên có mặt ở bến trước chín giờ.|We should be at the station before nine.|“Should” là nên; “before nine” chỉ hạn thời gian.
Tôi sẽ đặt hai vé ghế cạnh nhau.|I'll book two seats next to each other.|“Next to each other” nghĩa là cạnh nhau.
Được, hôm nay chúng ta chọn xe buýt.|Okay, we'll take the bus today.|“We'll take” chốt lựa chọn phương tiện.
''',
    "a2-07-02": '''
Hãy xem bảng tuyến xe trước khi lên xe.|Check the route board before getting on.|“Before getting on” chỉ thứ tự; “route board” là bảng tuyến.
Xe buýt số mười hai đi đến trung tâm thành phố.|Bus number twelve goes to the city center.|“Goes to” nêu điểm đến; “number twelve” là số tuyến.
Tuyến này có sáu trạm trên đường.|This route has six stops along the way.|“Along the way” là trên đường; “has six stops” là có sáu trạm.
Trạm đầu tiên là Bưu điện Trung tâm.|The first stop is Central Post Office.|“First stop” là trạm đầu tiên; tên riêng làm mốc.
Trạm thứ hai nằm gần một bệnh viện.|The second stop is near a hospital.|“Second stop” là trạm thứ hai; “near” là gần.
Chúng ta muốn xuống ở trạm thứ tư.|We want to get off at the fourth stop.|“Get off” là xuống xe; “fourth” là thứ tư.
Tên trạm đó là Công viên Hoa.|That stop is called Flower Park.|“Is called” nghĩa là được gọi là.
Trên bản đồ, trạm được đánh dấu bằng chấm xanh.|On the map, the stop is marked with a blue dot.|“Is marked with” là được đánh dấu bằng.
Hãy đếm các trạm từ nơi chúng ta lên.|Count the stops from where we get on.|“From where we get on” lấy điểm lên làm mốc.
Sau Bưu điện Trung tâm là trạm Bệnh viện.|Central Post Office is followed by the Hospital stop.|“Is followed by” nghĩa là tiếp sau bởi.
Trạm thứ ba là Chợ Mới.|The third stop is New Market.|“Third stop” là trạm thứ ba.
Trạm Công viên Hoa đến ngay sau Chợ Mới.|Flower Park comes right after New Market.|“Right after” là ngay sau; “comes” nói thứ tự trạm.
Tôi sẽ xem bảng điện tử trên xe.|I'll watch the display on the bus.|“Display” là bảng hiển thị; “on the bus” là trên xe.
Bảng đó hiện tên trạm tiếp theo.|It shows the name of the next stop.|“Shows” là hiển thị; “next stop” là trạm tiếp theo.
Loa cũng thông báo tên từng trạm.|The speaker also announces the name of each stop.|“Announces” là thông báo; “each stop” là từng trạm.
Nếu không nghe rõ, tôi sẽ nhìn ra cửa sổ.|If I can't hear it clearly, I'll look out the window.|“If” nêu tình huống; “look out the window” là nhìn ra cửa sổ.
Khi thấy công viên, chúng ta chuẩn bị xuống.|When we see the park, we get ready to get off.|“Get ready to” là chuẩn bị; “get off” là xuống xe.
Tôi sẽ bấm nút báo dừng trước trạm.|I'll press the stop button before our stop.|“Press the stop button” là bấm nút báo dừng.
Chúng ta không cần đi đến bến cuối.|We don't need to ride to the last stop.|“Don't need to” là không cần; “last stop” là bến cuối.
Tôi đã ghi tên trạm cần xuống vào điện thoại.|I saved the stop name on my phone.|“Saved” là đã lưu lại; “stop name” là tên trạm.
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
