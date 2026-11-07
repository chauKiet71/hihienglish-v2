import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-11-15": '''
Mời bạn vào nhà tôi.|Please come into my house.|“Come into” chỉ đi từ ngoài vào trong; “please” làm lời mời lịch sự.
Cảm ơn, nhà bạn rất đẹp.|Thank you. Your house is very nice.|“Your” chỉ nhà của người nghe; “very” tăng mức độ khen.
Nhà tôi có hai tầng.|My house has two floors.|“Has” đi với “my house” số ít; “two floors” là hai tầng.
Phòng khách ở đâu?|Where is the living room?|“Where” hỏi vị trí của phòng khách.
Nó ở ngay sau cửa trước.|It's just behind the front door.|“Just behind” nghĩa là ngay phía sau.
Nhà bếp ở cạnh phòng khách à?|Is the kitchen next to the living room?|Đảo “is” lên đầu để hỏi vị trí; “next to” là bên cạnh.
Đúng, chúng nằm cạnh nhau.|Yes, they're next to each other.|“They're” thay cho hai phòng; “next to each other” là cạnh nhau.
Bạn có thể vẽ sơ đồ nhà không?|Can you draw a plan of your house?|“Can you” hỏi khả năng hoặc nhờ làm; “plan” là sơ đồ.
Được, tôi sẽ vẽ tầng dưới trước.|Sure, I'll draw the ground floor first.|“I'll” nêu quyết định; “first” chỉ bước đầu tiên.
Đây là cửa trước trên sơ đồ.|This is the front door on the plan.|“On the plan” chỉ vị trí biểu diễn trên sơ đồ.
Tôi sẽ vẽ phòng khách ở bên trái.|I'll draw the living room on the left.|“On the left” chỉ phía trái của sơ đồ.
Nhà bếp ở bên phải.|The kitchen is on the right.|“On the right” chỉ phía phải.
Có phòng tắm ở tầng dưới không?|Is there a bathroom downstairs?|“Is there” hỏi có một phòng hay không; “downstairs” là tầng dưới.
Có, nó ở cuối hành lang.|Yes, it's at the end of the hallway.|“At the end of” chỉ ở cuối; “hallway” là hành lang.
Tầng trên có bao nhiêu phòng ngủ?|How many bedrooms are upstairs?|“How many” hỏi số lượng; “upstairs” chỉ tầng trên.
Có hai phòng ngủ ở tầng trên.|There are two bedrooms upstairs.|“There are” đi với “two bedrooms” số nhiều.
Hãy vẽ cầu thang giữa hai phòng.|Draw the stairs between the two rooms.|“Between” chỉ vị trí ở giữa hai phòng.
Phòng ngủ của bạn là phòng nào?|Which one is your bedroom?|“Which one” hỏi chọn một trong các phòng đã vẽ.
Phòng bên trái là phòng của tôi.|The room on the left is mine.|“Mine” thay cho “my room”; “on the left” chỉ vị trí.
Bây giờ sơ đồ nhà đã hoàn thành.|Now the plan of the house is complete.|“Complete” nghĩa là hoàn thành; “now” chỉ lúc này.
''',
    "a1-12-01": '''
Hôm nay tôi có tiết Toán.|I have math today.|Tên môn “math” không cần mạo từ khi nói chung.
Tôi thích môn Toán.|I like math.|“Like” diễn tả sở thích; “math” là môn Toán.
Em gái tôi học tiếng Anh.|My younger sister studies English.|“Studies” đi với chủ ngữ số ít; “English” viết hoa.
Môn tiếng Anh rất thú vị.|English is interesting.|Tên môn học làm chủ ngữ; “interesting” là thú vị.
Chúng tôi có tiết Khoa học vào thứ Hai.|We have science on Mondays.|“On Mondays” chỉ lịch học vào các thứ Hai.
Tôi làm thí nghiệm trong giờ Khoa học.|I do experiments in science class.|“Do experiments” là làm thí nghiệm; “in ... class” chỉ giờ học.
Bạn có thích môn Lịch sử không?|Do you like history?|“Do you like” hỏi sở thích; “history” là môn Lịch sử.
Tôi học về quá khứ trong giờ Lịch sử.|I learn about the past in history class.|“Learn about” là học về; “the past” là quá khứ.
Môn Địa lý nói về các nơi trên thế giới.|Geography is about places around the world.|“Is about” nêu chủ đề; “geography” là Địa lý.
Tôi xem bản đồ trong giờ Địa lý.|I look at maps in geography class.|“Look at” là xem; “maps” là bản đồ số nhiều.
Hôm nay chúng tôi có tiết Thể dục.|We have PE today.|“PE” là viết tắt của “physical education”, môn Thể dục.
Tôi chạy trong giờ Thể dục.|I run in PE class.|“In PE class” chỉ giờ học Thể dục.
Tôi thích tiết Mĩ thuật.|I like art class.|“Art class” là tiết Mĩ thuật; “like” nói sở thích.
Chúng tôi vẽ tranh trong giờ Mĩ thuật.|We draw pictures in art class.|“Draw pictures” là vẽ tranh; “in ... class” chỉ giờ học.
Môn Âm nhạc là môn yêu thích của tôi.|Music is my favorite subject.|“Favorite subject” nghĩa là môn học yêu thích nhất.
Chúng tôi hát trong giờ Âm nhạc.|We sing in music class.|“Sing” là hát; “in music class” chỉ giờ học.
Tôi học Tin học vào thứ Sáu.|I study computer science on Fridays.|“Computer science” là môn Tin học; “on Fridays” là vào các thứ Sáu.
Chúng tôi dùng máy tính trong giờ Tin học.|We use computers in computer science class.|“Use computers” là sử dụng máy tính; “computers” số nhiều.
Bạn có môn học nào vào ngày mai?|What subjects do you have tomorrow?|“What subjects” hỏi những môn học; “tomorrow” là ngày mai.
Ngày mai tôi có Toán, tiếng Anh và Âm nhạc.|Tomorrow I have math, English, and music.|“And” nối môn cuối trong danh sách; “English” viết hoa.
''',
    "a1-12-02": '''
Trường của bạn tên gì?|What is the name of your school?|“The name of” hỏi tên của một nơi cụ thể.
Trường tôi tên là Trường Tiểu học Hoa Sen.|My school is called Hoa Sen Primary School.|“Is called” dùng để giới thiệu tên trường.
Tôi học ở Trường Tiểu học Hoa Sen.|I go to Hoa Sen Primary School.|“Go to school” có thể nói nơi đang theo học.
Trường bạn ở đâu?|Where is your school?|“Where” hỏi vị trí của trường.
Trường tôi ở gần nhà.|My school is near my home.|“Near” nghĩa là gần; “my home” là nhà của tôi.
Bạn học trường nào?|Which school do you go to?|“Which school” hỏi ngôi trường cụ thể đang học.
Tôi học ở Trường Trung học Bình Minh.|I go to Binh Minh Secondary School.|“Go to” chỉ đang theo học tại trường được nêu.
Tên trường đó có nghĩa là bình minh.|The school's name means sunrise.|“Means” đi với chủ ngữ số ít; “sunrise” là bình minh.
Hãy viết tên trường của bạn.|Write the name of your school.|“Write the name of” là viết tên của một nơi.
Tên trường tôi có ba từ.|My school's name has three words.|“School's” chỉ sở hữu; “three words” là ba từ.
Trường bạn có lớn không?|Is your school big?|Đảo “is” lên đầu để hỏi đặc điểm của trường.
Có, trường tôi khá lớn.|Yes, my school is quite big.|“Quite” chỉ mức độ khá; “big” tả kích thước.
Em trai tôi học cùng trường với tôi.|My younger brother goes to the same school as me.|“The same ... as” nghĩa là cùng một trường với.
Bạn thân của tôi học ở trường khác.|My best friend goes to a different school.|“A different school” là một ngôi trường khác.
Trường của bạn ấy tên là Trường Hòa Bình.|That school is called Hoa Binh School.|“Is called” giới thiệu tên; “that school” chỉ trường của bạn ấy.
Tôi nhìn thấy tên trường trên cổng.|I can see the school's name on the gate.|“Can see” là có thể nhìn thấy; “on the gate” chỉ vị trí.
Tên trường được viết bằng chữ màu xanh.|The school's name is written in blue letters.|“Is written” nói chữ được viết; “in blue letters” nêu màu chữ.
Chúng tôi thường nói tên trường khi tự giới thiệu.|We often say our school's name when we introduce ourselves.|“When” chỉ lúc tự giới thiệu; “often” nói thói quen.
Tôi tự hào về trường của mình.|I'm proud of my school.|“Proud of” nghĩa là tự hào về.
Tôi nhớ tên trường mới của mình.|I remember the name of my new school.|“Remember” là nhớ; “new school” là trường mới.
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
