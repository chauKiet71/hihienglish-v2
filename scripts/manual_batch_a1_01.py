import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-01-02": '''
Tạm biệt!|Goodbye!|“Goodbye” là lời chào khi rời đi, dùng được trong cả tình huống thân mật và lịch sự.
Chào nhé!|Bye!|“Bye” là cách nói ngắn, thân mật của “Goodbye”.
Hẹn gặp lại!|See you later!|“See you later” dùng khi dự kiến gặp lại; “later” nghĩa là vào lúc sau.
Hẹn gặp bạn ngày mai!|See you tomorrow!|“Tomorrow” là ngày mai; đặt sau “See you” để nói thời điểm gặp lại.
Hẹn gặp bạn vào thứ Hai!|See you on Monday!|Dùng giới từ “on” trước ngày trong tuần như “Monday”.
Hẹn gặp lại ở trường!|See you at school!|Dùng “at school” để chỉ địa điểm gặp lại là trường học.
Hẹn gặp bạn sớm!|See you soon!|“Soon” diễn tả thời điểm gần trong tương lai, không cần nêu ngày cụ thể.
Chúc bạn một ngày tốt lành!|Have a nice day!|Câu chúc bắt đầu bằng động từ “Have”; “a” đứng trước danh từ số ít “day”.
Chúc bạn một buổi tối vui vẻ!|Have a nice evening!|“Evening” chỉ buổi tối; “Have a nice evening” là lời chúc lúc chia tay.
Chúc bạn ngủ ngon!|Good night!|“Good night” thường nói lúc chia tay vào đêm muộn hoặc trước khi ngủ.
Tôi phải đi rồi.|I have to go now.|“Have to + động từ nguyên mẫu” diễn tả việc cần làm; “now” là lúc này.
Đến giờ tôi về nhà rồi.|It's time for me to go home.|“It's time for + người + to + động từ” nói đã đến lúc ai đó làm việc gì.
Tôi sẽ gặp lại bạn sau.|I'll see you later.|“I'll” là dạng rút gọn của “I will”, dùng để nói về lần gặp sau.
Hãy giữ liên lạc nhé!|Keep in touch!|“Keep in touch” là cụm cố định nghĩa là tiếp tục liên lạc.
Hãy nhắn tin cho tôi nhé.|Text me later.|“Text” ở đầu câu là động từ mệnh lệnh; “me” là người nhận tin nhắn.
Cảm ơn vì hôm nay.|Thank you for today.|Dùng “thank you for + danh từ” để nói lời cảm ơn về một việc hoặc khoảng thời gian.
Tôi rất vui vì được gặp bạn.|It was nice to meet you.|“It was nice to meet you” thường dùng khi kết thúc lần gặp đầu tiên; “was” chỉ việc vừa qua.
Chúng ta sẽ nói chuyện sau nhé.|Let's talk later.|“Let's + động từ nguyên mẫu” là lời đề nghị cùng làm việc gì; “later” là sau này.
Về nhà an toàn nhé!|Have a safe trip home!|“Have a safe trip home” chúc người khác về nhà an toàn; “safe” bổ nghĩa cho “trip”.
Tạm biệt mọi người!|Goodbye, everyone!|“Everyone” gọi cả nhóm; dấu phẩy tách lời chào và người được chào.
''',
    "a1-01-03": '''
Tôi tên là Mai.|My name is Mai.|“My name” là chủ ngữ số ít nên dùng “is”; tên riêng “Mai” viết hoa.
Tôi là Nam.|I'm Nam.|“I'm” là dạng rút gọn của “I am”, dùng để tự giới thiệu tên.
Tên đầy đủ của tôi là Nguyễn Thị Mai.|My full name is Nguyen Thi Mai.|“Full name” nghĩa là họ và tên đầy đủ; dùng “is” vì chủ ngữ số ít.
Họ của tôi là Nguyễn.|My last name is Nguyen.|“Last name” chỉ họ trong biểu mẫu tiếng Anh; “my” đứng trước danh từ chỉ sở hữu.
Tên của tôi là Mai.|My first name is Mai.|“First name” chỉ tên riêng khi điền biểu mẫu; câu dùng “is” với chủ ngữ số ít.
Bạn có thể gọi tôi là Mai.|You can call me Mai.|Sau động từ khuyết thiếu “can”, dùng động từ nguyên mẫu “call”.
Mọi người gọi tôi là Mimi.|People call me Mimi.|“People” là chủ ngữ số nhiều nên động từ “call” không thêm “s”.
Biệt danh của tôi là Mimi.|My nickname is Mimi.|“Nickname” là biệt danh; chủ ngữ “my nickname” số ít đi với “is”.
Tôi thường dùng tên Mai.|I usually use the name Mai.|“Usually” diễn tả thói quen và đứng trước động từ thường “use”.
Tên tôi được viết là M-A-I.|My name is spelled M-A-I.|“Is spelled” diễn tả cách viết tên; các chữ cái được tách bằng dấu gạch nối khi đánh vần.
Tôi là Linh, không phải Minh.|I'm Linh, not Minh.|“Not Minh” phủ định tên được nêu sau; dấu phẩy giúp tách hai ý đối lập.
Tôi tên là Hoa, còn đây là An.|My name is Hoa, and this is An.|“And” nối hai mệnh đề đơn giản; “this is” dùng khi giới thiệu người ở gần.
Xin chào, tôi là Bình.|Hello, I'm Binh.|Dấu phẩy tách lời chào và câu tự giới thiệu; “I'm” là “I am”.
Tôi muốn giới thiệu bản thân. Tôi là Lan.|I'd like to introduce myself. I'm Lan.|“I'd like to” là cách nói lịch sự về điều muốn làm; “myself” chỉ chính người nói.
Tên tôi bắt đầu bằng chữ L.|My name starts with L.|“My name” là chủ ngữ số ít nên động từ “start” thêm “s”.
Tên tôi có ba chữ cái.|My name has three letters.|“Has” là dạng của “have” với chủ ngữ số ít “my name”.
Tôi dùng tên tiếng Anh là Anna.|I use the English name Anna.|“The English name Anna” chỉ tên tiếng Anh cụ thể mà người nói sử dụng.
Tôi là An từ lớp A1.|I'm An from the A1 class.|“From the A1 class” cho biết người nói thuộc lớp nào.
Tôi tên là Huy. Rất vui được gặp bạn.|My name is Huy. Nice to meet you.|Câu đầu tự giới thiệu tên; câu sau là lời nói tự nhiên khi gặp lần đầu.
Tôi là Minh. Bạn có thể gọi tôi là Min.|I'm Minh. You can call me Min.|“Can call me” nêu tên người khác có thể dùng để gọi mình; sau “can” dùng “call”.
''',
    "a1-01-04": '''
Bạn tên là gì?|What is your name?|“What” hỏi thông tin; trong câu hỏi với “to be”, “is” đứng trước chủ ngữ “your name”.
Tên của bạn là gì?|What's your name?|“What's” là dạng rút gọn của “What is”, thường dùng trong hội thoại.
Tôi có thể biết tên bạn không?|May I have your name?|“May I” là cách hỏi lịch sự để xin phép; “have your name” là cách xin thông tin tên tự nhiên trong tình huống này.
Tôi nên gọi bạn là gì?|What should I call you?|Sau “should” dùng động từ nguyên mẫu “call”; “what” hỏi tên muốn được gọi.
Tôi có thể gọi bạn là An không?|Can I call you An?|“Can I” hỏi xin phép; “call you An” nghĩa là gọi bạn bằng tên An.
Bạn có biệt danh không?|Do you have a nickname?|Câu hỏi hiện tại đơn với động từ “have” dùng trợ động từ “do” trước “you”.
Biệt danh của bạn là gì?|What is your nickname?|“Your nickname” là chủ ngữ số ít nên dùng “is” trong câu hỏi.
Tên đầy đủ của bạn là gì?|What is your full name?|“Full name” hỏi họ và tên đầy đủ; “your” chỉ tên của người nghe.
Họ của bạn là gì?|What is your last name?|“Last name” là cách hỏi họ trong biểu mẫu tiếng Anh.
Tên riêng của bạn là gì?|What is your first name?|“First name” là tên riêng trong cách ghi biểu mẫu tiếng Anh.
Bạn đánh vần tên mình được không?|Can you spell your name?|Sau “can” dùng động từ nguyên mẫu “spell”; câu này hỏi cách viết từng chữ cái.
Tên bạn bắt đầu bằng chữ gì?|What letter does your name start with?|Chủ ngữ “your name” số ít nên câu hỏi hiện tại đơn dùng “does”.
Tôi nghe chưa rõ tên bạn.|I didn't catch your name.|“Didn't catch” là cách nói tự nhiên khi không nghe rõ; sau “didn't” dùng “catch”.
Bạn có thể nhắc lại tên không?|Could you say your name again?|“Could you” là lời nhờ lịch sự; “again” nghĩa là một lần nữa.
Xin lỗi, bạn tên là gì nhỉ?|Sorry, what was your name again?|“What was your name again?” là cách hỏi lại tên sau khi quên hoặc nghe chưa rõ.
Tên bạn được viết thế nào?|How do you spell your name?|“How” hỏi cách làm; câu hỏi hiện tại đơn với “you” dùng “do”.
Bạn có dùng tên tiếng Anh không?|Do you use an English name?|“Do you use” hỏi về thói quen; “an” đứng trước âm nguyên âm đầu của “English”.
Ở nhà mọi người gọi bạn là gì?|What do people call you at home?|“People” là chủ ngữ số nhiều; “at home” chỉ bối cảnh ở nhà.
Tôi phát âm tên bạn đúng không?|Am I saying your name correctly?|Câu hỏi hiện tại tiếp diễn đảo “am” lên trước “I”; “correctly” bổ nghĩa cho “saying”.
Tôi có thể hỏi tên bạn một lần nữa không?|Can I ask your name one more time?|“One more time” nghĩa là thêm một lần; “can I” dùng để xin phép hỏi.
''',
    "a1-01-05": '''
Tôi đến từ Việt Nam.|I'm from Vietnam.|“Be from + nơi chốn” dùng để nói xuất xứ; “I'm” là “I am”.
Tôi đến từ Hà Nội.|I'm from Hanoi.|Tên thành phố “Hanoi” viết hoa; “from” cho biết nơi xuất thân.
Quê tôi ở Đà Nẵng.|My hometown is Da Nang.|“Hometown” là quê nhà; chủ ngữ số ít “my hometown” dùng “is”.
Tôi sinh ra ở Huế.|I was born in Hue.|“Was born in + nơi chốn” diễn tả nơi sinh; “was” đi với “I” trong cấu trúc này.
Tôi sống ở Cần Thơ.|I live in Can Tho.|“Live in + thành phố” nói nơi đang cư trú; hiện tại đơn diễn tả tình trạng hiện nay.
Tôi đến từ một ngôi làng nhỏ.|I'm from a small village.|“A” dùng trước danh từ đếm được số ít “village”; “small” đứng trước danh từ.
Quê tôi gần biển.|My hometown is near the sea.|“Near” chỉ vị trí gần; “the sea” nói về biển như một vùng tự nhiên.
Quê tôi ở miền Bắc Việt Nam.|My hometown is in northern Vietnam.|“In” dùng với vùng địa lý; “northern” bổ nghĩa cho “Vietnam”.
Gia đình tôi đến từ Hải Phòng.|My family is from Hai Phong.|“My family” được xem là một đơn vị nên dùng “is” trong cách nói này.
Tôi lớn lên ở Nha Trang.|I grew up in Nha Trang.|“Grew up” là quá khứ của “grow up”, nói nơi mình đã trải qua tuổi thơ.
Tôi đến từ một thành phố lớn.|I'm from a big city.|“A big city” là cụm danh từ số ít; tính từ “big” đứng trước “city”.
Quê tôi rất yên bình.|My hometown is very peaceful.|“Very” đứng trước tính từ “peaceful” để tăng mức độ.
Ở quê tôi có một con sông.|There is a river in my hometown.|“There is” giới thiệu một sự vật tồn tại; “a river” là danh từ số ít.
Quê tôi nổi tiếng về cà phê.|My hometown is famous for coffee.|Cụm “famous for + danh từ” nêu điều làm một nơi nổi tiếng.
Tôi nhớ quê mình.|I miss my hometown.|“Miss” là động từ diễn tả nỗi nhớ; “my hometown” là tân ngữ.
Tôi thường về quê vào mùa hè.|I often visit my hometown in the summer.|“Often” chỉ tần suất, đứng trước động từ thường “visit”; “in” dùng với mùa.
Quê tôi cách đây hai giờ đi xe.|My hometown is two hours away by car.|“Two hours away” diễn tả khoảng thời gian di chuyển; “by car” chỉ phương tiện.
Tôi mới chuyển đến đây từ Hải Dương.|I recently moved here from Hai Duong.|“Moved” là quá khứ của “move”; “from” chỉ nơi khởi hành.
Tôi tự hào về quê hương mình.|I'm proud of my hometown.|“Proud of + danh từ” là cấu trúc diễn tả niềm tự hào về điều gì.
Tôi muốn giới thiệu quê tôi với bạn.|I want to show you my hometown.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “show you” là giới thiệu cho bạn xem.
''',
    "a1-01-06": '''
Bạn là người nước nào?|What nationality are you?|“What nationality” hỏi quốc tịch; động từ “are” đứng trước chủ ngữ “you”.
Bạn đến từ nước nào?|Which country are you from?|“Which country” hỏi tên quốc gia; “from” chỉ xuất xứ.
Bạn có phải người Việt Nam không?|Are you Vietnamese?|Với động từ “to be”, đảo “are” lên trước “you” để tạo câu hỏi có hoặc không.
Vâng, tôi là người Việt Nam.|Yes, I'm Vietnamese.|“I'm” là “I am”; tính từ quốc tịch “Vietnamese” viết hoa.
Không, tôi không phải người Việt Nam.|No, I'm not Vietnamese.|Đặt “not” sau “am” để phủ định; “Vietnamese” viết hoa vì là tên quốc tịch.
Tôi là người Thái Lan.|I'm Thai.|Sau “I'm” dùng tính từ quốc tịch “Thai”; không cần mạo từ “a”.
Anh ấy là người Nhật Bản.|He is Japanese.|“He” là ngôi thứ ba số ít nên đi với “is”; “Japanese” viết hoa.
Cô ấy là người Hàn Quốc.|She is Korean.|“She” đi với “is”; “Korean” là tính từ quốc tịch viết hoa.
Họ là người Úc.|They are Australian.|“They” là số nhiều nên dùng “are”; “Australian” có thể dùng sau “be”.
Bạn tôi là người Pháp.|My friend is French.|“My friend” là chủ ngữ số ít nên dùng “is”; “French” chỉ quốc tịch.
Mẹ tôi là người Singapore.|My mother is Singaporean.|“Singaporean” là tính từ quốc tịch; sau “is” không cần thêm “a”.
Chúng tôi là người Canada.|We are Canadian.|“We” là chủ ngữ số nhiều nên đi với “are”; “Canadian” viết hoa.
Bạn có phải người Trung Quốc không?|Are you Chinese?|Câu hỏi với “are” đặt động từ trước chủ ngữ; “Chinese” là quốc tịch viết hoa.
Không, tôi là người Malaysia.|No, I'm Malaysian.|Dấu phẩy tách lời đáp “No”; “Malaysian” chỉ quốc tịch.
Quốc tịch của bạn là gì?|What is your nationality?|“Your nationality” là chủ ngữ số ít, vì vậy câu hỏi dùng “is”.
Quốc tịch của tôi là Việt Nam.|My nationality is Vietnamese.|Sau “is” dùng tính từ quốc tịch “Vietnamese”, không dùng tên nước “Vietnam”.
Anh ấy đến từ Anh.|He is from England.|“England” là tên nước; “from” chỉ nơi xuất thân, khác với tính từ “English”.
Anh ấy là người Anh.|He is English.|“English” là tính từ quốc tịch dùng sau “is”; không thêm mạo từ.
Chúng tôi đến từ hai nước khác nhau.|We are from two different countries.|“Countries” là dạng số nhiều của “country” sau số “two”; “different” đứng trước danh từ.
Tôi muốn biết quốc tịch của bạn.|I'd like to know your nationality.|“I'd like to” là cách nói lịch sự về mong muốn; sau “to” dùng động từ nguyên mẫu “know”.
''',
    "a1-01-07": '''
Bạn bao nhiêu tuổi?|How old are you?|“How old” là cụm hỏi tuổi; “are” đứng trước “you” trong câu hỏi.
Tôi mười tuổi.|I'm ten years old.|“I'm” là “I am”; mẫu “be + số tuổi + years old” diễn tả tuổi.
Tôi mười một tuổi.|I'm eleven years old.|Số tuổi lớn hơn một dùng “years” ở dạng số nhiều.
Em gái tôi bảy tuổi.|My sister is seven years old.|“My sister” là chủ ngữ số ít nên dùng “is”.
Anh trai tôi mười lăm tuổi.|My brother is fifteen years old.|Dùng “is” với chủ ngữ số ít “my brother”; “fifteen” là số tuổi.
Bạn của tôi bằng tuổi tôi.|My friend is the same age as me.|“The same age as” diễn tả hai người bằng tuổi nhau.
Tôi lớn hơn bạn một tuổi.|I'm one year older than you.|“Older than” là dạng so sánh hơn; “one year” dùng số ít.
Bạn nhỏ hơn tôi hai tuổi.|You are two years younger than me.|“Younger than” diễn tả ít tuổi hơn; “two years” dùng số nhiều.
Hôm nay tôi tròn mười tám tuổi.|I turn eighteen today.|“Turn + số tuổi” nói đến việc bước sang tuổi mới; “today” cho biết thời điểm.
Ngày mai cô ấy tròn hai mươi tuổi.|She turns twenty tomorrow.|Chủ ngữ “she” làm động từ “turn” thêm “s” ở hiện tại đơn.
Bố tôi bốn mươi tuổi.|My father is forty years old.|Tuổi trong tiếng Anh đi với động từ “be”; “my father” dùng “is”.
Mẹ tôi ba mươi chín tuổi.|My mother is thirty-nine years old.|Số ghép “thirty-nine” viết với dấu gạch nối.
Ông tôi bảy mươi tuổi.|My grandfather is seventy years old.|“Grandfather” là ông; chủ ngữ số ít đi với “is”.
Em bé được một tuổi.|The baby is one year old.|Với số “one”, dùng “year” số ít, không dùng “years”.
Con bạn mấy tuổi?|How old is your child?|Trong câu hỏi với chủ ngữ số ít “your child”, dùng “is”.
Tôi sắp mười sáu tuổi.|I'm almost sixteen.|“Almost” diễn tả gần đạt đến một độ tuổi, đứng trước số tuổi.
Tôi chưa đủ mười tám tuổi.|I'm not eighteen yet.|“Not ... yet” diễn tả chưa đạt tới mốc tuổi ở hiện tại.
Tuổi của bạn tôi là hai mươi hai.|My friend is twenty-two years old.|Cách tự nhiên để nói tuổi dùng “be ... years old”; số ghép “twenty-two” có dấu gạch nối.
Chúng tôi đều mười ba tuổi.|We are both thirteen years old.|“Both” nói về hai người; “we” đi với “are”.
Tôi đã mười hai tuổi rồi.|I'm twelve now.|“Now” nhấn mạnh tuổi ở thời điểm hiện tại; “I'm” là “I am”.
''',
    "a1-01-08": '''
Bạn làm nghề gì?|What do you do?|“What do you do?” là cách hỏi nghề nghiệp phổ biến; “do” đầu câu là trợ động từ.
Bạn làm công việc gì?|What is your job?|“Your job” là chủ ngữ số ít nên dùng “is” trong câu hỏi.
Bạn có phải giáo viên không?|Are you a teacher?|Đảo “are” lên trước “you”; “a” đứng trước nghề nghiệp số ít “teacher”.
Tôi là giáo viên.|I'm a teacher.|Khi nói nghề nghiệp bằng danh từ đếm được số ít, cần mạo từ “a”.
Tôi là học sinh.|I'm a student.|“Student” là danh từ đếm được số ít, vì vậy dùng “a”.
Anh ấy là bác sĩ.|He is a doctor.|“He” đi với “is”; thêm “a” trước nghề nghiệp số ít “doctor”.
Cô ấy là y tá.|She is a nurse.|“She” dùng “is”; “a nurse” chỉ một người làm nghề y tá.
Bố bạn làm nghề gì?|What does your father do?|“Your father” là ngôi thứ ba số ít nên câu hỏi hiện tại đơn dùng “does”.
Bố tôi là kỹ sư.|My father is an engineer.|Dùng “an” trước âm nguyên âm đầu của “engineer”.
Mẹ tôi làm ở bệnh viện.|My mother works at a hospital.|“My mother” là ngôi thứ ba số ít nên “work” thêm “s”; “at” chỉ nơi làm việc.
Bạn làm việc ở đâu?|Where do you work?|“Where” hỏi địa điểm; câu hỏi hiện tại đơn với “you” dùng “do”.
Tôi làm việc ở một cửa hàng.|I work at a shop.|“At a shop” chỉ địa điểm làm việc; “a” dùng vì “shop” là danh từ số ít.
Anh ấy làm việc ở trường học.|He works at a school.|“He” khiến động từ hiện tại đơn “work” thêm “s”.
Chị bạn làm nghề gì?|What does your sister do?|Câu hỏi hiện tại đơn với chủ ngữ số ít “your sister” dùng “does”.
Chị tôi là đầu bếp.|My sister is a chef.|“Chef” là danh từ nghề nghiệp số ít nên có mạo từ “a”.
Bạn của bạn có phải tài xế không?|Is your friend a driver?|“Your friend” là chủ ngữ số ít nên câu hỏi với “to be” bắt đầu bằng “is”.
Vâng, anh ấy là tài xế.|Yes, he is a driver.|“He” đi với “is”; danh từ nghề nghiệp số ít “driver” có “a”.
Không, anh ấy là thợ máy.|No, he is a mechanic.|“No” trả lời phủ định câu hỏi trước; “a mechanic” nêu nghề đúng của anh ấy.
Tôi muốn trở thành bác sĩ.|I want to be a doctor.|“Want to be” diễn tả mong muốn trở thành; nghề nghiệp số ít cần “a”.
Bạn muốn làm nghề gì?|What do you want to be?|“Want to be” hỏi nghề mong muốn trong tương lai; “do” tạo câu hỏi hiện tại đơn.
''',
    "a1-01-09": '''
Đây là bạn tôi, An.|This is my friend, An.|“This is” dùng để giới thiệu người ở gần; dấu phẩy tách tên khỏi cụm “my friend”.
Đây là bạn thân của tôi.|This is my best friend.|“Best friend” nghĩa là bạn thân nhất; “my” cho biết mối quan hệ với người nói.
Tên bạn ấy là Lan.|Her name is Lan.|“Her” chỉ sự sở hữu của một bạn nữ; “her name” là chủ ngữ số ít nên dùng “is”.
Tên bạn ấy là Minh.|His name is Minh.|“His” chỉ sự sở hữu của một bạn nam; tên riêng “Minh” viết hoa.
Bạn ấy học cùng lớp với tôi.|She is in my class.|“In my class” diễn tả học cùng lớp; “she” đi với “is”.
Bạn ấy sống gần nhà tôi.|He lives near my house.|Chủ ngữ “he” khiến động từ hiện tại đơn “live” thêm “s”.
Chúng tôi là bạn cùng lớp.|We are classmates.|“We” là chủ ngữ số nhiều nên dùng “are”; “classmates” cũng ở dạng số nhiều.
Tôi muốn giới thiệu bạn tôi với bạn.|I'd like you to meet my friend.|“I'd like you to meet” là cách lịch sự để giới thiệu một người với người khác.
An, đây là bạn tôi, Hoa.|An, this is my friend Hoa.|Tên “An” ở đầu câu là người được gọi nên theo sau bằng dấu phẩy.
Hoa, đây là An.|Hoa, this is An.|“This is + tên” giới thiệu người đang có mặt; dấu phẩy sau “Hoa” đánh dấu lời gọi.
Bạn tôi đến từ Đà Lạt.|My friend is from Da Lat.|“Be from + nơi chốn” nói xuất xứ; “my friend” số ít nên dùng “is”.
Bạn tôi là người Việt Nam.|My friend is Vietnamese.|Sau “is” dùng tính từ quốc tịch “Vietnamese”; không cần mạo từ.
Bạn ấy mười ba tuổi.|She is thirteen years old.|Mẫu “be + số tuổi + years old” diễn tả tuổi; “she” đi với “is”.
Bạn ấy thích đọc sách.|He likes reading books.|“He” khiến “like” thêm “s”; sau “likes” có thể dùng động từ dạng “-ing”.
Bạn ấy rất thân thiện.|She is very friendly.|“Very” đứng trước tính từ “friendly” để tăng mức độ.
Đây là bạn mới của tôi.|This is my new friend.|Tính từ “new” đứng trước danh từ “friend”.
Các bạn có thể chào nhau không?|Can you say hello to each other?|Sau “can” dùng động từ nguyên mẫu “say”; “each other” chỉ hai người chào nhau.
Tôi rất vui vì hai bạn đã gặp nhau.|I'm glad you two met.|“You two” chỉ hai người được nói tới; “met” là quá khứ của “meet”.
Hãy làm quen với bạn tôi nhé.|Please meet my friend.|“Please” làm lời mời lịch sự hơn; “meet” ở dạng nguyên mẫu trong câu mệnh lệnh.
Đây là Nam. Chúng tôi là bạn.|This is Nam. We are friends.|“This is” giới thiệu tên; “we” số nhiều đi với “are” và “friends”.
''',
    "a1-01-10": '''
Chào mọi người, tôi là Linh.|Hello, everyone. I'm Linh.|“Hello, everyone” chào cả lớp; “I'm” là dạng rút gọn của “I am”.
Tên tôi là Huy.|My name is Huy.|“My name” là chủ ngữ số ít nên dùng “is”; tên riêng viết hoa.
Tôi mười hai tuổi.|I'm twelve years old.|Dùng “be + số tuổi + years old” để nói tuổi; “I'm” là “I am”.
Tôi đến từ Hải Phòng.|I'm from Hai Phong.|“From” giới thiệu nơi xuất thân; tên địa danh viết hoa.
Tôi sống ở Hà Nội.|I live in Hanoi.|“Live in + thành phố” nói nơi đang sống; dùng hiện tại đơn cho tình trạng hiện tại.
Tôi là học sinh lớp A1.|I'm a student in the A1 class.|“A student” cần mạo từ vì “student” là danh từ đếm được số ít.
Đây là lớp đầu tiên của tôi.|This is my first class.|“First” là số thứ tự đứng trước danh từ “class”.
Tôi thích học tiếng Anh.|I like learning English.|Sau “like” có thể dùng động từ “learning”; tên ngôn ngữ “English” viết hoa.
Tôi thích nghe nhạc.|I like listening to music.|“Listen” đi với giới từ “to” trước đối tượng được nghe.
Môn thể thao yêu thích của tôi là bóng đá.|My favorite sport is football.|“My favorite sport” là chủ ngữ số ít nên dùng “is”.
Tôi có một anh trai.|I have an older brother.|Dùng “an” trước âm nguyên âm đầu của “older”; “older brother” là anh trai.
Tôi có hai em gái.|I have two younger sisters.|Sau số “two”, danh từ “sister” dùng dạng số nhiều “sisters”.
Tôi muốn nói tiếng Anh tốt hơn.|I want to speak English better.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “better” bổ nghĩa cho “speak”.
Tôi hơi lo lắng hôm nay.|I'm a little nervous today.|“A little” đứng trước tính từ “nervous” để giảm mức độ.
Nhưng tôi rất vui khi ở đây.|But I'm happy to be here.|“But” nối ý đối lập với câu trước; “to be here” nói lý do vui.
Tôi muốn kết bạn với mọi người.|I want to make friends with everyone.|“Make friends with” là cụm cố định nghĩa là kết bạn với ai.
Mọi người có thể gọi tôi là Ben.|You can call me Ben.|Sau “can” dùng động từ nguyên mẫu “call”; “me” là người được gọi.
Tên tôi được đánh vần là B-E-N.|My name is spelled B-E-N.|“Is spelled” diễn tả cách viết tên; các chữ cái tách nhau khi đánh vần.
Rất vui được gặp cả lớp.|It's nice to meet everyone.|“It's nice to meet” là cách nói lịch sự khi mới gặp; “everyone” chỉ cả lớp.
Cảm ơn mọi người đã lắng nghe.|Thank you for listening.|Sau giới từ “for”, động từ “listen” chuyển thành dạng “listening”.
''',
    "a1-01-11": '''
Chào buổi sáng, tôi là Mai.|Good morning, I'm Mai.|“Good morning” là lời chào buổi sáng; “I'm” giới thiệu tên người nói.
Chào Mai, tôi là An.|Hi, Mai. I'm An.|“Hi” là lời chào thân mật; dấu phẩy tách tên người được chào.
Rất vui được gặp bạn, An.|Nice to meet you, An.|“Nice to meet you” dùng khi gặp lần đầu; tên người được gọi đặt sau dấu phẩy.
Tôi cũng rất vui được gặp bạn.|Nice to meet you too.|“Too” ở cuối câu thể hiện lời đáp “tôi cũng vậy”.
Chào buổi chiều, cô Lan.|Good afternoon, Ms. Lan.|“Good afternoon” chào vào buổi chiều; “Ms.” là cách gọi lịch sự trước tên phụ nữ.
Chào buổi chiều, cả lớp.|Good afternoon, class.|“Class” có thể dùng để gọi cả lớp; dấu phẩy tách lời chào và người nghe.
Bạn khỏe không, Nam?|How are you, Nam?|“How are you?” hỏi thăm; tên “Nam” sau dấu phẩy chỉ người được hỏi.
Tôi khỏe, cảm ơn cô.|I'm fine, thank you.|“I'm” là “I am”; “thank you” bày tỏ lời cảm ơn sau khi trả lời.
Chào buổi tối, mọi người.|Good evening, everyone.|“Good evening” là lời chào khi gặp vào buổi tối; “everyone” chỉ cả nhóm.
Chào Huy, lâu rồi không gặp!|Hi, Huy. Long time no see!|“Long time no see” là lời chào thân mật khi gặp lại sau thời gian dài.
Rất vui khi gặp lại bạn.|It's good to see you again.|“Again” cho biết đây là lần gặp lại, không phải lần đầu.
Tôi cũng rất vui khi gặp lại bạn.|It's good to see you again too.|“Too” thêm vào cuối để đáp lại cảm xúc của người kia.
Xin chào, bạn là bạn mới à?|Hello, are you new here?|“Are you ...?” là câu hỏi với động từ “be”; “here” chỉ nơi đang nói chuyện.
Vâng, đây là ngày đầu tiên của tôi.|Yes, it's my first day.|“It's” là “it is”; “first day” chỉ ngày đầu tiên ở nơi này.
Chào mừng bạn đến lớp chúng tôi!|Welcome to our class!|“Welcome to” dùng để chào đón; “our” chỉ lớp của người nói và các bạn.
Tôi có thể ngồi đây không?|Can I sit here?|“Can I” dùng để xin phép; sau “can” dùng động từ nguyên mẫu “sit”.
Được chứ, mời bạn ngồi.|Of course, please sit down.|“Of course” thể hiện đồng ý; “please” làm lời mời lịch sự.
Chào An, hẹn gặp lại sau.|Bye, An. See you later.|“Bye” là lời chào lúc rời đi; “later” nói thời điểm gặp lại chưa cụ thể.
Hẹn gặp bạn ngày mai, Mai.|See you tomorrow, Mai.|“Tomorrow” cho biết lần gặp tiếp theo vào ngày mai; tên được tách bằng dấu phẩy.
Chúc mọi người một ngày tốt lành!|Have a nice day, everyone!|Câu chúc dùng “Have” ở đầu; “everyone” gọi cả nhóm.
''',
    "a1-01-12": '''
Tôi là Kim.|I'm Kim.|“I'm” là dạng rút gọn của “I am”, dùng để tự giới thiệu tên.
Tên tôi là Kim.|My name is Kim.|Chủ ngữ “my name” số ít nên đi với động từ “is”.
Bạn tên là gì?|What's your name?|“What's” rút gọn từ “What is”; dùng để hỏi tên người đối thoại.
Bạn ấy tên là Ben.|His name is Ben.|“His” chỉ người nam; “his name” là chủ ngữ số ít nên dùng “is”.
Cô ấy tên là Amy.|Her name is Amy.|“Her” chỉ người nữ; tên riêng “Amy” viết hoa.
Đây là bạn tôi, Lily.|This is my friend Lily.|“This is” dùng để giới thiệu người đang ở gần; “my” chỉ quan hệ với người nói.
Bạn có thể gọi tôi là Tom.|You can call me Tom.|Sau “can” dùng động từ nguyên mẫu “call”.
Biệt danh của tôi là Jo.|My nickname is Jo.|“Nickname” là biệt danh; chủ ngữ số ít đi với “is”.
Bạn ấy muốn được gọi là Sam.|She likes to be called Sam.|“To be called” là dạng bị động, diễn tả tên mà người ấy muốn được gọi.
Tên của bạn có phải là Mai không?|Is your name Mai?|Câu hỏi với “to be” đảo “is” lên trước chủ ngữ “your name”.
Vâng, tên tôi là Mai.|Yes, my name is Mai.|“Yes” trả lời khẳng định; dấu phẩy tách lời đáp khỏi câu giải thích.
Không, tên tôi là Lan.|No, my name is Lan.|“No” phủ định giả định trước đó; câu sau cho biết tên đúng.
Tên bạn viết thế nào?|How do you spell your name?|“How” hỏi cách làm; “do” tạo câu hỏi hiện tại đơn với “you”.
Tên tôi viết là A-N.|My name is spelled A-N.|“Is spelled” nói cách viết tên; từng chữ cái tách bằng dấu gạch nối.
Tên đầy đủ của anh ấy là Trần Văn Nam.|His full name is Tran Van Nam.|“Full name” chỉ họ và tên; “his” xác định người nam được nói tới.
Tên riêng của bạn là gì?|What is your first name?|“First name” là mục hỏi tên riêng trong biểu mẫu; câu dùng “is” với chủ ngữ số ít.
Họ của tôi là Nguyễn.|My last name is Nguyen.|“Last name” là họ trong biểu mẫu tiếng Anh; “my” chỉ sở hữu.
Tôi chưa biết tên bạn.|I don't know your name yet.|“Don't know” phủ định hiện tại đơn với “I”; “yet” nhấn mạnh chưa biết lúc này.
Xin hãy nhắc lại tên bạn.|Please say your name again.|“Please” làm câu yêu cầu lịch sự; “again” nghĩa là một lần nữa.
Rất vui được gặp bạn, Mia.|Nice to meet you, Mia.|Đây là lời chào khi gặp lần đầu; dấu phẩy tách tên người được nói tới.
''',
    "a1-01-13": '''
Bạn đến từ đâu?|Where are you from?|“Where” hỏi nơi chốn; “are” đứng trước “you” trong câu hỏi với “be”.
Tôi đến từ Việt Nam.|I'm from Vietnam.|“From” chỉ nơi xuất thân; “I'm” là “I am”.
Bạn là người Việt Nam à?|Are you Vietnamese?|Tính từ quốc tịch “Vietnamese” đứng sau “are”; câu hỏi đảo “are” lên trước.
Vâng, tôi là người Việt Nam.|Yes, I am Vietnamese.|Sau “I am” dùng tính từ quốc tịch, không cần mạo từ.
Bạn đến từ thành phố nào?|Which city are you from?|“Which city” hỏi một thành phố cụ thể; “from” chỉ nơi xuất thân.
Tôi đến từ Hội An.|I'm from Hoi An.|“Be from + địa điểm” nói quê quán; tên thành phố viết hoa.
Quê bạn ở đâu?|Where is your hometown?|“Your hometown” là chủ ngữ số ít nên câu hỏi dùng “is”.
Quê tôi ở Vinh.|My hometown is Vinh.|“My hometown” là chủ ngữ số ít; “is” nối với tên thành phố.
Bạn có phải người Nhật Bản không?|Are you Japanese?|“Japanese” là tính từ quốc tịch viết hoa; không dùng “a” sau “are”.
Không, tôi là người Hàn Quốc.|No, I'm Korean.|“No” trả lời phủ định câu trước; “Korean” là tính từ quốc tịch.
Bạn sống ở Hà Nội à?|Do you live in Hanoi?|Với động từ thường “live”, câu hỏi hiện tại đơn dùng trợ động từ “do”.
Không, tôi sống ở Huế.|No, I live in Hue.|Câu trả lời phủ định địa điểm đã hỏi; “live in” chỉ nơi đang cư trú.
Bạn sinh ra ở đâu?|Where were you born?|“Were born” là cấu trúc hỏi nơi sinh với chủ ngữ “you”.
Tôi sinh ra ở Đà Lạt.|I was born in Da Lat.|“Was born in” diễn tả nơi sinh; “I” đi với “was”.
Gia đình bạn đến từ đâu?|Where is your family from?|“Your family” được xem như một nhóm thống nhất nên dùng “is” trong câu này.
Gia đình tôi đến từ Cần Thơ.|My family is from Can Tho.|“From” chỉ nguồn gốc gia đình; “my family” đi với “is”.
Bạn là người nước nào?|What nationality are you?|“What nationality” hỏi quốc tịch; động từ “are” đi với “you”.
Tôi là người Thái Lan.|I'm Thai.|“Thai” là tính từ quốc tịch đứng sau “am”, không cần “a”.
Bạn có thích quê mình không?|Do you like your hometown?|Câu hỏi hiện tại đơn với “you” dùng “do”; “your hometown” là quê của người nghe.
Có, tôi rất thích quê mình.|Yes, I like my hometown very much.|“Very much” đặt cuối câu để nhấn mạnh mức độ yêu thích.
''',
    "a1-01-14": '''
Tôi tám tuổi.|I'm eight years old.|Mẫu “be + số tuổi + years old” nói tuổi; “I'm” là “I am”.
Tôi mười sáu tuổi.|I'm sixteen years old.|Với số lớn hơn một, “year” dùng dạng số nhiều “years”.
Bạn tôi mười hai tuổi.|My friend is twelve years old.|“My friend” là chủ ngữ số ít nên dùng “is”.
Em trai tôi năm tuổi.|My younger brother is five years old.|“Younger brother” là em trai; chủ ngữ số ít đi với “is”.
Em bé một tuổi.|The baby is one year old.|Sau số “one”, dùng “year” số ít.
Bạn bao nhiêu tuổi?|How old are you?|“How old” là cụm hỏi tuổi; “are” đặt trước “you”.
Chị bạn bao nhiêu tuổi?|How old is your sister?|“Your sister” là chủ ngữ số ít nên dùng “is”.
Tôi là học sinh.|I'm a student.|“Student” là danh từ nghề hoặc vai trò đếm được số ít, vì vậy cần “a”.
Tôi là giáo viên.|I'm a teacher.|Sau “am” dùng mạo từ “a” trước danh từ nghề nghiệp số ít.
Anh ấy là bác sĩ.|He is a doctor.|“He” đi với “is”; “a doctor” chỉ một bác sĩ.
Mẹ tôi là kỹ sư.|My mother is an engineer.|Dùng “an” trước âm nguyên âm đầu của “engineer”.
Bố tôi là đầu bếp.|My father is a chef.|“My father” đi với “is”; nghề “chef” số ít có mạo từ “a”.
Bạn làm nghề gì?|What do you do?|“What do you do?” là cách hỏi nghề nghiệp tự nhiên; “do” đầu là trợ động từ.
Anh ấy làm nghề gì?|What does he do?|Chủ ngữ “he” là ngôi thứ ba số ít nên câu hỏi dùng “does”.
Bạn có phải là y tá không?|Are you a nurse?|Đảo “are” lên trước “you”; nghề số ít “nurse” có “a”.
Vâng, tôi là y tá.|Yes, I'm a nurse.|“Yes” xác nhận; “I'm a nurse” dùng mạo từ trước nghề số ít.
Không, tôi là giáo viên.|No, I'm a teacher.|“No” bác bỏ nghề đã hỏi; câu sau nêu nghề đúng.
Anh ấy mười tám tuổi và là học sinh.|He is eighteen and he is a student.|Lặp “he is” để nối rõ tuổi và vai trò; “a” đứng trước “student”.
Chị tôi hai mươi tuổi và là sinh viên.|My sister is twenty and she is a university student.|“University student” là sinh viên đại học; “a” dùng trước âm phụ âm /j/ của “university”.
Tôi muốn trở thành bác sĩ.|I want to be a doctor.|“Want to be” diễn tả nghề mong muốn; “doctor” số ít cần “a”.
''',
    "a1-01-15": '''
Chào cả lớp, tôi là Vy.|Hello, class. I'm Vy.|“Hello, class” chào cả nhóm; “I'm” là dạng rút gọn của “I am”.
Hôm nay tôi muốn giới thiệu bạn tôi.|Today, I'd like to introduce my friend.|“I'd like to” là cách nói lịch sự; “introduce” nghĩa là giới thiệu.
Đây là bạn tôi, Nam.|This is my friend Nam.|“This is” dùng khi giới thiệu người đang có mặt; “my friend” nêu quan hệ.
Nam là bạn cùng lớp của tôi.|Nam is my classmate.|Tên riêng “Nam” là chủ ngữ số ít nên dùng “is”; “classmate” là bạn cùng lớp.
Bạn ấy mười bốn tuổi.|He is fourteen years old.|Mẫu “be + số tuổi + years old” diễn tả tuổi; “he” đi với “is”.
Bạn ấy đến từ Huế.|He is from Hue.|“Is from + địa điểm” cho biết nơi xuất thân của Nam.
Bạn ấy thích chơi bóng đá.|He likes playing football.|Chủ ngữ “he” khiến “like” thêm “s”; sau “likes” có thể dùng dạng “-ing”.
Nam rất thân thiện.|Nam is very friendly.|“Very” đứng trước tính từ “friendly” để tăng mức độ.
Nam, hãy chào cả lớp đi.|Nam, please say hello to the class.|Dấu phẩy sau “Nam” đánh dấu lời gọi; “please” làm yêu cầu lịch sự.
Chào mọi người, tôi là Nam.|Hi, everyone. I'm Nam.|“Hi” là lời chào thân mật; “I'm” dùng để tự giới thiệu.
Tôi rất vui được ở đây.|I'm happy to be here.|“Happy to + động từ nguyên mẫu” diễn tả niềm vui khi làm điều gì.
Đây là ngày đầu tiên của tôi ở lớp này.|This is my first day in this class.|“First” là số thứ tự; “in this class” chỉ lớp học cụ thể.
Tôi mong được làm quen với các bạn.|I hope to get to know you.|“Hope to + động từ nguyên mẫu” nêu mong muốn; “get to know” nghĩa là làm quen.
Tôi có thể ngồi cạnh bạn không?|Can I sit next to you?|“Can I” xin phép; “next to” nghĩa là bên cạnh.
Được chứ, chỗ này còn trống.|Sure, this seat is free.|“This seat” là chủ ngữ số ít nên đi với “is”; “free” nghĩa là còn trống.
Bạn tên là gì?|What is your name?|Trong câu hỏi với “be”, “is” đứng trước chủ ngữ “your name”.
Tôi là Hoa. Rất vui được gặp bạn.|I'm Hoa. Nice to meet you.|Câu đầu giới thiệu tên; câu sau là lời chào khi gặp lần đầu.
Tôi cũng rất vui được gặp bạn, Hoa.|Nice to meet you too, Hoa.|“Too” thể hiện lời đáp; tên người nghe được tách bằng dấu phẩy.
Chúng ta đều là bạn cùng lớp.|We are all classmates.|“We” đi với “are”; “all” nhấn mạnh cả nhóm.
Cảm ơn vì đã chào đón tôi.|Thank you for welcoming me.|Sau giới từ “for”, động từ “welcome” dùng dạng “-ing”.
''',
    "a1-02-01": '''
Bảng chữ cái tiếng Anh có hai mươi sáu chữ cái.|The English alphabet has twenty-six letters.|“The English alphabet” là chủ ngữ số ít nên động từ “have” đổi thành “has”.
Đây là chữ A.|This is the letter A.|“The letter A” gọi tên một chữ cái cụ thể; “this is” dùng để chỉ vật ở gần.
Đây là chữ B.|This is the letter B.|Dùng “the letter” trước tên chữ cái khi xác định chữ đang chỉ.
Đó là chữ C.|That is the letter C.|“That is” dùng khi chỉ một chữ cái ở xa hơn người nói.
Chữ D đứng sau chữ C.|D comes after C.|“Comes after” nêu thứ tự; chủ ngữ “D” số ít làm “come” thêm “s”.
Chữ E đứng trước chữ F.|E comes before F.|“Comes before” nêu chữ đứng trước trong bảng chữ cái.
Chữ A là chữ cái đầu tiên.|A is the first letter.|“First” là số thứ tự, đứng trước danh từ “letter”.
Chữ Z là chữ cái cuối cùng.|Z is the last letter.|“Last” nghĩa là cuối cùng; “the” dùng với vị trí xác định.
Chữ này là chữ gì?|What letter is this?|“What letter” hỏi tên chữ cái; “is” đứng trước “this” trong câu hỏi.
Đây là chữ M.|It's the letter M.|“It's” rút gọn từ “it is”; dùng để trả lời câu hỏi về một chữ cái.
Hãy chỉ vào chữ N.|Point to the letter N.|Câu mệnh lệnh bắt đầu bằng động từ nguyên mẫu “point”; “to” chỉ đối tượng.
Hãy tìm chữ O.|Find the letter O.|“Find” ở đầu câu là mệnh lệnh; “the letter O” chỉ chữ cần tìm.
Tôi thấy chữ P.|I can see the letter P.|Sau động từ khuyết thiếu “can”, dùng động từ nguyên mẫu “see”.
Chữ Q ở bên cạnh chữ R.|Q is next to R.|“Next to” diễn tả vị trí bên cạnh; “Q” đi với “is”.
Tôi viết chữ S.|I write the letter S.|“Write” ở hiện tại đơn với “I” không thêm “s”.
Chữ T ở đầu từ này.|T is at the start of this word.|“At the start of” chỉ vị trí đầu của một từ.
Chữ U ở giữa từ này.|U is in the middle of this word.|“In the middle of” nói vị trí ở giữa.
Chữ V ở cuối từ này.|V is at the end of this word.|“At the end of” chỉ vị trí cuối của một từ.
Tôi biết chữ W.|I know the letter W.|“Know” là động từ chỉ sự hiểu biết, dùng hiện tại đơn với “I”.
Hãy đọc các chữ X, Y và Z.|Read the letters X, Y, and Z.|Có ba chữ cái nên dùng danh từ số nhiều “letters”; “read” ở đầu là mệnh lệnh.
''',
    "a1-02-02": '''
Tiếng Anh có năm chữ cái nguyên âm chính.|English has five main vowel letters.|“English” là chủ ngữ số ít nên “have” đổi thành “has”; “letters” số nhiều sau “five”.
Các chữ cái nguyên âm là A, E, I, O và U.|The vowel letters are A, E, I, O, and U.|“Vowel letters” là chủ ngữ số nhiều nên dùng “are”.
Chữ A là một chữ cái nguyên âm.|A is a vowel letter.|“A vowel letter” là cụm danh từ số ít; mạo từ “a” đứng trước âm /v/ của “vowel”.
Chữ E là một chữ cái nguyên âm.|E is a vowel letter.|Chủ ngữ là một chữ cái nên dùng “is”; “vowel letter” là danh từ số ít.
Chữ I là một chữ cái nguyên âm.|The letter I is a vowel.|“The letter I” là chủ ngữ số ít nên dùng “is”; “a vowel” gọi một chữ nguyên âm.
Chữ O là một chữ cái nguyên âm.|O is a vowel letter.|“O” ở đây là tên một chữ cái, vì vậy dùng động từ số ít “is”.
Chữ U là một chữ cái nguyên âm.|U is a vowel letter.|“U” là một chữ cái nên chủ ngữ số ít đi với “is”.
Từ “apple” bắt đầu bằng chữ A.|The word “apple” starts with A.|“The word” là chủ ngữ số ít, làm “start” thêm “s”.
Từ “egg” bắt đầu bằng chữ E.|The word “egg” starts with E.|“Starts with” diễn tả chữ cái đầu của một từ.
Từ “in” bắt đầu bằng chữ I.|The word “in” starts with I.|“The word” là chủ ngữ số ít nên dùng “starts”.
Từ “orange” bắt đầu bằng chữ O.|The word “orange” starts with O.|“With O” nêu chữ cái mở đầu của từ được đặt trong dấu ngoặc kép.
Từ “umbrella” bắt đầu bằng chữ U.|The word “umbrella” starts with U.|“Starts with U” nói về chữ viết đầu tiên, không phải cách phát âm.
Tôi nghe thấy âm nguyên âm ở đầu từ “apple”.|I hear a vowel sound at the start of “apple”.|“A vowel sound” là một âm nguyên âm; “at the start of” chỉ vị trí đầu từ.
Tôi nghe thấy âm nguyên âm ở đầu từ “egg”.|I hear a vowel sound at the start of “egg”.|“Hear” nói về âm được nghe, khác với “see” nói về chữ viết.
Từ “cat” có chữ A.|The word “cat” has the letter A.|“The word” là chủ ngữ số ít nên dùng “has”; câu nói về chữ viết trong từ.
Từ “pen” có chữ E.|The word “pen” has the letter E.|“Has the letter E” chỉ chữ E xuất hiện trong cách viết từ.
Từ “sit” có chữ I.|The word “sit” has the letter I.|“Has” đi với chủ ngữ số ít “the word”.
Từ “dog” có chữ O.|The word “dog” has the letter O.|“The letter O” là chữ cái xuất hiện trong từ “dog”.
Từ “sun” có chữ U.|The word “sun” has the letter U.|“Has” diễn tả từ chứa một chữ cái; “sun” được đặt trong dấu ngoặc kép.
Hãy đọc to các chữ cái nguyên âm.|Say the vowel letters aloud.|“Say ... aloud” nghĩa là đọc thành tiếng; câu mệnh lệnh bắt đầu bằng “Say”.
''',
    "a1-02-03": '''
Chữ B là một chữ cái phụ âm.|The letter B is a consonant.|“The letter B” là chủ ngữ số ít nên dùng “is”; “a consonant” nghĩa là một phụ âm.
Chữ C là một chữ cái phụ âm.|The letter C is a consonant.|Mạo từ “a” đứng trước âm phụ âm đầu của “consonant”.
Chữ D đứng đầu từ “dog”.|The letter D starts the word “dog”.|“The letter D” số ít nên động từ “start” thêm “s”.
Từ “ball” bắt đầu bằng chữ B.|The word “ball” starts with B.|“Starts with” nêu chữ cái đầu tiên của một từ.
Từ “cat” bắt đầu bằng chữ C.|The word “cat” starts with C.|“The word” là chủ ngữ số ít nên dùng “starts”.
Từ “fish” bắt đầu bằng chữ F.|The word “fish” starts with F.|Câu nói về chữ viết đầu từ; “with F” chỉ chữ F.
Từ “go” bắt đầu bằng chữ G.|The word “go” starts with G.|“Starts with G” diễn tả vị trí chữ G trong cách viết.
Từ “hat” bắt đầu bằng chữ H.|The word “hat” starts with H.|“Hat” được đặt trong dấu ngoặc kép vì đang nói về từ, không phải chiếc mũ.
Từ “jam” bắt đầu bằng chữ J.|The word “jam” starts with J.|“The word” là chủ ngữ số ít; “starts” có đuôi “s”.
Từ “kite” bắt đầu bằng chữ K.|The word “kite” starts with K.|“Starts with” chỉ chữ cái mở đầu, không nói toàn bộ cách phát âm.
Tôi nghe âm /b/ ở đầu từ “ball”.|I hear /b/ at the start of “ball”.|“Hear” nói về âm thanh; âm /b/ xuất hiện ở đầu cách phát âm “ball”.
Tôi nghe âm /m/ ở đầu từ “man”.|I hear /m/ at the start of “man”.|“At the start of” chỉ vị trí âm /m/ trong từ được đọc.
Âm /n/ ở đầu từ “net”.|The sound /n/ is at the start of “net”.|“The sound /n/” là chủ ngữ số ít nên đi với “is”.
Hãy đọc âm /p/ trong từ “pen”.|Say the /p/ sound in “pen”.|Câu mệnh lệnh bắt đầu bằng “Say”; “the /p/ sound” chỉ âm cần luyện.
Tôi nghe âm /r/ trong từ “red”.|I hear /r/ in “red”.|Giới từ “in” cho biết âm /r/ nằm trong cách phát âm từ “red”.
Hãy kéo dài âm /s/ trong từ “sun”.|Hold the /s/ sound in “sun”.|“Hold the sound” là cách hướng dẫn kéo dài âm; /s/ có thể được kéo dài khi luyện nói.
Âm /t/ ở đầu từ “top”.|The /t/ sound is at the start of “top”.|“The /t/ sound” là chủ ngữ số ít nên dùng “is”.
Tôi nghe âm /v/ ở đầu từ “van”.|I hear /v/ at the start of “van”.|“Hear” nhấn mạnh âm nghe được, không chỉ chữ V trong cách viết.
Hãy đọc âm /j/ ở đầu từ “yes”.|Say the /j/ sound at the start of “yes”.|Chữ Y trong “yes” biểu thị âm /j/; “at the start of” nêu vị trí âm.
Tôi nghe âm /z/ ở đầu từ “zoo”.|I hear /z/ at the start of “zoo”.|Âm /z/ ở đầu “zoo”; “hear” dùng khi nói về cách phát âm.
''',
    "a1-02-04": '''
Tên tôi là An.|My name is An.|“My name” là chủ ngữ số ít nên dùng “is”.
Tên tôi viết là A-N.|My name is spelled A-N.|“Is spelled” diễn tả cách đánh vần; mỗi chữ cái được đọc riêng.
Tôi tên là Mai.|I'm Mai.|“I'm” rút gọn từ “I am” khi tự giới thiệu tên.
Mai được đánh vần là M-A-I.|Mai is spelled M-A-I.|“Is spelled” nêu thứ tự các chữ cái tạo thành tên Mai.
Tên anh ấy là Ben.|His name is Ben.|“His” chỉ người nam; “his name” số ít đi với “is”.
Ben được viết là B-E-N.|Ben is spelled B-E-N.|Tên riêng “Ben” viết hoa; các chữ cái tách nhau bằng dấu gạch nối.
Tên cô ấy là Lan.|Her name is Lan.|“Her” chỉ người nữ; “Lan” là tên riêng nên viết hoa.
Lan được viết là L-A-N.|Lan is spelled L-A-N.|“Is spelled” là cấu trúc bị động nói cách viết một từ hoặc tên.
Tên bạn tôi là Tom.|My friend's name is Tom.|Dấu sở hữu “'s” sau “friend” diễn tả tên thuộc về người bạn.
Tom được viết là T-O-M.|Tom is spelled T-O-M.|Ba chữ cái được nêu theo đúng thứ tự trong tên Tom.
Tên tôi bắt đầu bằng chữ H.|My name starts with H.|“My name” số ít nên động từ “start” thêm “s”.
Tên tôi kết thúc bằng chữ Y.|My name ends with Y.|“Ends with” diễn tả chữ cái cuối cùng của tên.
Tên tôi có ba chữ cái.|My name has three letters.|“My name” số ít đi với “has”; sau “three” dùng “letters” số nhiều.
Tên bạn có bốn chữ cái.|Your name has four letters.|“Your name” là chủ ngữ số ít nên dùng “has”.
Chữ đầu tiên là M.|The first letter is M.|“First” là số thứ tự; chủ ngữ số ít “the first letter” đi với “is”.
Chữ cuối cùng là N.|The last letter is N.|“Last” nói vị trí cuối; “the” xác định chữ cuối của tên.
Hãy nói từng chữ cái một.|Say each letter one by one.|“One by one” nghĩa là lần lượt từng cái; câu mệnh lệnh bắt đầu bằng “Say”.
Hãy nói chậm hơn nhé.|Please say it more slowly.|“More slowly” là dạng so sánh hơn của trạng từ “slowly”.
Tôi đã nghe chữ A rồi.|I heard the letter A.|“Heard” là quá khứ của “hear”, nói điều vừa nghe thấy.
Tôi đã ghi lại tên bạn.|I wrote down your name.|“Wrote down” là quá khứ của “write down”, nghĩa là ghi lại.
''',
    "a1-02-05": '''
Từ này viết thế nào?|How do you spell this word?|“How” hỏi cách làm; “do” tạo câu hỏi hiện tại đơn với “you”.
Bạn đánh vần từ đó được không?|Can you spell that word?|Sau động từ khuyết thiếu “can”, dùng động từ nguyên mẫu “spell”.
Bạn có thể đánh vần lại không?|Could you spell it again?|“Could you” là lời nhờ lịch sự; “again” nghĩa là thêm một lần.
Chữ đầu tiên là gì?|What is the first letter?|“First” là số thứ tự đứng trước danh từ “letter”.
Chữ tiếp theo là gì?|What is the next letter?|“Next” chỉ chữ đứng ngay sau trong thứ tự đánh vần.
Chữ cuối cùng là gì?|What is the last letter?|“The last letter” là chữ cuối xác định nên có “the”.
Có bao nhiêu chữ cái?|How many letters are there?|“How many” hỏi số lượng danh từ đếm được số nhiều “letters”.
Từ này có năm chữ cái không?|Does this word have five letters?|Chủ ngữ “this word” số ít nên câu hỏi hiện tại đơn dùng “does”; sau “does” dùng “have”.
Đây có phải chữ B không?|Is this the letter B?|Câu hỏi với “to be” đảo “is” lên trước “this”.
Đây là chữ P hay chữ B?|Is this P or B?|“Or” đưa ra hai lựa chọn trong cùng một câu hỏi.
Bạn có thể viết từ đó ra không?|Can you write that word down?|“Write down” nghĩa là ghi ra; sau “can” dùng “write”.
Xin hãy viết chậm thôi.|Please write slowly.|“Slowly” là trạng từ bổ nghĩa cho động từ “write”; “please” làm câu lịch sự.
Tôi chưa nghe rõ chữ thứ hai.|I didn't catch the second letter.|“Didn't catch” diễn tả không nghe rõ; sau “didn't” dùng động từ nguyên mẫu “catch”.
Bạn nói chữ M phải không?|Did you say M?|Câu hỏi quá khứ dùng “did”; sau “did” động từ giữ dạng nguyên mẫu “say”.
Không, tôi nói chữ N.|No, I said N.|“Said” là quá khứ của “say”; “No” bác bỏ chữ đã nghe nhầm.
Bạn có thể nói lại chữ cuối không?|Can you say the last letter again?|“Again” yêu cầu lặp lại; “the last letter” chỉ chữ cuối đã được nhắc đến.
Tôi viết đúng chưa?|Did I spell it correctly?|“Did” tạo câu hỏi về hành động vừa làm; “correctly” bổ nghĩa cho “spell”.
Vâng, bạn viết đúng rồi.|Yes, you spelled it correctly.|“Spelled” là quá khứ của “spell”; “correctly” cho biết cách đánh vần đúng.
Không, thiếu một chữ A.|No, an A is missing.|“Is missing” diễn tả chữ A còn thiếu; dùng “an” trước âm nguyên âm khi đọc tên chữ A.
Cảm ơn vì đã đánh vần giúp tôi.|Thank you for spelling it for me.|Sau giới từ “for”, động từ “spell” dùng dạng “-ing”.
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
