import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-07-09": '''
Tôi sẽ giải thích lộ trình từ trường đến bảo tàng.|I'll explain the route from school to the museum.|“From ... to” chỉ điểm đầu và cuối; “explain” là giải thích.
Trước tiên hãy đi bộ đến trạm trước cổng trường.|First, walk to the stop in front of the school gate.|“First” chỉ bước đầu; “in front of” là trước cổng.
Ở đó bạn lên xe buýt số tám.|Get on bus number eight there.|“Get on” là lên xe; “number eight” là tuyến số tám.
Xe đi qua bưu điện và công viên.|The bus passes the post office and the park.|“Passes” nghĩa là đi qua; hai nơi là các mốc.
Đừng xuống ở trạm công viên.|Don't get off at the park stop.|“Don't get off” là đừng xuống; “at” chỉ trạm.
Hãy ngồi thêm hai trạm nữa.|Stay on for two more stops.|“Stay on” là tiếp tục ở trên xe; “two more” là thêm hai.
Bạn sẽ xuống ở trạm Ga Trung tâm.|Get off at Central Station.|“Get off at” là xuống tại một trạm.
Từ đó bạn cần đổi sang tàu điện.|From there, you need to change to the metro.|“Change to” là chuyển sang phương tiện khác.
Lối vào ga tàu nằm cạnh trạm xe buýt.|The metro entrance is next to the bus stop.|“Next to” nghĩa là ngay cạnh.
Hãy đi tuyến màu xanh về hướng phía đông.|Take the blue line heading east.|“Blue line” là tuyến màu xanh; “heading east” là về phía đông.
Tàu sẽ đi qua ba ga trước khi đến bảo tàng.|The train passes three stations before the museum.|“Before” chỉ thứ tự các ga.
Hãy xuống ở ga Bảo tàng.|Get off at Museum Station.|“Get off at” là xuống ở ga; tên riêng dùng chữ hoa.
Biển chỉ dẫn từ ga sẽ dẫn đến cửa bảo tàng.|Signs from the station will lead you to the museum entrance.|“Lead you to” là dẫn bạn đến.
Đoạn đi bộ cuối chỉ mất khoảng năm phút.|The final walk takes only about five minutes.|“Final walk” là đoạn đi bộ cuối; “takes” nói thời lượng.
Toàn bộ chuyến đi mất gần bốn mươi phút.|The whole trip takes almost forty minutes.|“Almost” là gần; “whole trip” là toàn chuyến.
Bạn nên mang theo thẻ đi lại.|You should bring your travel card.|“Should” là nên; “travel card” là thẻ đi lại.
Thẻ đó dùng được trên cả xe buýt và tàu điện.|That card works on both the bus and the metro.|“Both ... and ...” là cả hai phương tiện.
Nếu lỡ trạm, hãy xuống ở trạm kế tiếp.|If you miss your stop, get off at the next one.|“If” nêu tình huống; “next one” thay cho trạm kế.
Bạn có thể hỏi nhân viên cách quay lại.|You can ask a staff member how to get back.|“How to get back” là cách quay lại tuyến đúng.
Tôi đã gửi bản đồ lộ trình vào điện thoại của bạn.|I sent the route map to your phone.|“Sent ... to” là gửi đến; “route map” là bản đồ lộ trình.
''',
    "a2-07-10": '''
Hôm qua tôi đi xe buýt đến thăm dì.|Yesterday I took a bus to visit my aunt.|“Took a bus” là đã đi xe buýt; “to visit” nêu mục đích.
Tôi ra bến lúc tám giờ sáng.|I got to the bus station at eight in the morning.|“Got to” là đã đến; “at eight” chỉ giờ.
Tôi mua vé tại quầy gần cửa vào.|I bought a ticket at the counter near the entrance.|“Bought” là quá khứ của “buy”; “at” chỉ nơi mua.
Nhân viên chỉ cho tôi xe ở cửa số bốn.|The clerk showed me the bus at gate four.|“Showed me” là chỉ cho tôi; “gate four” là cửa số bốn.
Tôi lên xe và tìm ghế gần cửa sổ.|I got on and found a seat by the window.|“Got on” là lên xe; “by the window” là cạnh cửa sổ.
Xe rời bến lúc tám giờ hai mươi.|The bus left at eight twenty.|“Left” là quá khứ của “leave”; “at” chỉ giờ.
Lúc đầu, đường trong thành phố khá đông.|At first, the city streets were quite busy.|“At first” là lúc đầu; “quite busy” là khá đông.
Sau nửa tiếng, chúng tôi ra khỏi thành phố.|After half an hour, we left the city.|“After” chỉ thời gian đã trôi qua; “left” là rời đi.
Tôi nhìn những cánh đồng qua cửa sổ.|I looked at the fields through the window.|“Through the window” là qua cửa sổ; “fields” là cánh đồng.
Một em bé ngồi cạnh tôi hỏi giờ.|A child sitting next to me asked for the time.|“Next to me” là cạnh tôi; “asked for the time” là hỏi giờ.
Tôi nói lúc đó là chín giờ kém mười.|I told the child it was ten to nine.|“Ten to nine” là chín giờ kém mười.
Xe dừng ở một điểm dọc đường.|The bus made a stop along the way.|“Made a stop” là dừng lại; “along the way” là dọc đường.
Một vài hành khách lên xe ở đó.|A few passengers got on there.|“Got on” là lên xe; “a few” là một vài.
Chuyến đi dài khoảng một tiếng rưỡi.|The journey lasted about an hour and a half.|“Lasted” nói thời lượng; “about” là khoảng.
Tôi xuống ở bến cuối gần nhà dì.|I got off at the last stop near my aunt's house.|“Got off” là xuống xe; “aunt's” chỉ sở hữu.
Dì đợi tôi trước cổng bến xe.|My aunt waited for me outside the bus station.|“Waited for me” là chờ tôi; “outside” là bên ngoài.
Chúng tôi đi bộ đến nhà dì trong mười phút.|We walked to her house in ten minutes.|“In ten minutes” nêu thời gian hoàn thành quãng đi.
Dì đang nấu bữa trưa khi tôi đến.|My aunt was cooking lunch when I arrived.|“Was cooking” nói việc đang diễn ra khi tôi tới.
Tôi kể cho dì nghe về chuyến xe.|I told her about the bus ride.|“Told her about” là kể cho dì về một việc.
Đó là một chuyến đi đơn giản và dễ chịu.|It was a simple and pleasant trip.|“Was” kể lại chuyến đi; “pleasant” là dễ chịu.
''',
    "a2-07-11": '''
Chúng ta đi đến chợ mới bằng gì?|How should we get to the new market?|“How should we get to” hỏi chọn cách di chuyển.
Có một chuyến tàu điện và một tuyến xe buýt.|There's a metro line and a bus route.|“There is” giới thiệu hai lựa chọn phương tiện.
Tàu điện có đi thẳng đến chợ không?|Does the metro go directly to the market?|“Directly” là thẳng, không cần đổi tuyến.
Không, ga gần nhất cách chợ mười phút đi bộ.|No, the nearest station is a ten-minute walk from the market.|“Ten-minute walk” là quãng đi bộ mười phút.
Xe buýt dừng ở ngay trước chợ.|The bus stops right in front of the market.|“Right in front of” là ngay trước mặt.
Vậy chúng ta nên chọn xe buýt.|Then we should take the bus.|“Then” rút kết luận; “should” đưa đề xuất.
Chúng ta cần lên tuyến số mấy?|Which bus number do we need?|“Which bus number” hỏi số tuyến cần đi.
Tuyến số sáu đi đến chợ.|Bus number six goes to the market.|“Goes to” nêu điểm đến của tuyến xe.
Nó có đi qua bến này không?|Does it stop at this station?|“Does it stop at” hỏi tuyến có dừng ở bến này.
Có, nhìn bảng tuyến ở đây này.|Yes, look at the route board here.|“Look at” hướng chú ý; “route board” là bảng tuyến.
Trạm đầu là Nhà ga phía Đông.|The first stop is East Station.|“First stop” là trạm đầu; tên trạm viết hoa.
Chúng ta đang ở trạm thứ hai.|We're at the second stop.|“Second stop” là trạm thứ hai trong tuyến.
Chợ Mới là trạm thứ năm.|New Market is the fifth stop.|“Fifth” là số thứ tự thứ năm.
Vậy sau khi lên, ta còn đi ba trạm.|So we'll ride for three stops after getting on.|“For three stops” là đi qua ba chặng trạm.
Trạm thứ ba là Bệnh viện Hoa.|The third stop is Hoa Hospital.|“Third stop” là trạm thứ ba.
Trạm thứ tư là Công viên Sông.|The fourth stop is River Park.|“Fourth stop” là trạm thứ tư.
Hãy xuống ở trạm ngay sau công viên.|Get off at the stop right after the park.|“Right after” nghĩa là ngay sau; “get off” là xuống.
Tôi sẽ xem bảng hiển thị trong xe.|I'll watch the display inside the bus.|“Display” là bảng hiển thị; “inside” là bên trong.
Nếu lỡ trạm, chúng ta sẽ xuống trạm sau.|If we miss our stop, we'll get off at the next one.|“If” nêu tình huống; “next one” là trạm kế.
Tốt, tôi đã nhớ tuyến và nơi cần xuống.|Good, I remember the route and where to get off.|“Where to get off” là nơi cần xuống xe.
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
