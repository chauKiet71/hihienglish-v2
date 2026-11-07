import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-02-12": '''
Hãy đọc câu chuyện về sở thích của Hoa và Bình.|Read the story about Hoa and Binh's hobbies.|“About” nêu chủ đề câu chuyện; “hobbies” là các sở thích.
Hoa thường đến trung tâm thể thao sau giờ học.|Hoa often goes to the sports center after school.|“Often” chỉ tần suất; “after school” là sau giờ học.
Bạn ấy tập cầu lông vào thứ Hai và thứ Tư.|She plays badminton on Mondays and Wednesdays.|Dạng số nhiều của ngày chỉ hoạt động lặp lại hằng tuần.
Hoa thích môn đó vì có thể chơi cùng bạn.|Hoa likes it because she can play with her friends.|“Because” nêu lý do; “it” thay cho cầu lông.
Bạn ấy cũng thấy khỏe hơn sau khi chơi.|She also feels healthier after playing.|“Healthier” là khỏe hơn; “after playing” chỉ thời điểm.
Bình thường mang theo một quyển sách.|Binh usually carries a book.|“Usually” chỉ thói quen; “carries” đi với Bình số ít.
Cậu ấy đọc trên xe buýt mỗi sáng.|He reads on the bus every morning.|“Every morning” nói việc làm mỗi sáng.
Bình thích truyện phiêu lưu vì chúng thú vị.|Binh enjoys adventure stories because they are exciting.|“Because” giải thích sở thích; “they” thay cho các truyện.
Vào giờ nghỉ, Hoa hỏi Bình đang đọc cuốn nào.|At break time, Hoa asks Binh which book he is reading.|“Which book” hỏi cuốn cụ thể; “is reading” là đang đọc.
Bình cho Hoa xem bìa sách.|Binh shows Hoa the book cover.|“Shows ... the book cover” là cho xem bìa sách.
Hoa hỏi Bình thường đọc bao lâu mỗi ngày.|Hoa asks how long Binh usually reads each day.|“How long” hỏi thời lượng; “each day” là mỗi ngày.
Bình nói cậu đọc khoảng hai mươi phút.|Binh says he reads for about twenty minutes.|“For about twenty minutes” chỉ khoảng thời gian đọc.
Bình hỏi Hoa có tập môn thể thao nào khác không.|Binh asks if Hoa plays any other sports.|“Asks if” dẫn câu hỏi có hoặc không; “any other” là môn khác.
Hoa nói thỉnh thoảng bạn ấy đi bơi.|Hoa says she sometimes goes swimming.|“Sometimes” chỉ thỉnh thoảng; “goes swimming” là đi bơi.
Hoa thích bơi vì nước giúp bạn ấy thư giãn.|Hoa likes swimming because the water helps her relax.|“Helps her relax” là giúp cô ấy thư giãn.
Bình chưa từng thử chơi cầu lông.|Binh has never tried badminton.|“Has never tried” nói chưa từng thử tính đến hiện tại.
Hoa rủ Bình đến chơi vào thứ Tư.|Hoa invites Binh to play on Wednesday.|“Invites ... to play” là rủ ai chơi; “on” đi với thứ.
Bình đồng ý vì muốn thử điều mới.|Binh agrees because he wants to try something new.|“Because” giải thích lý do đồng ý.
Hai bạn dự định gặp nhau lúc bốn giờ.|They plan to meet at four o'clock.|“Plan to meet” nói dự định gặp; “at” chỉ giờ.
Bình sẽ mang sách để đọc trên đường đến đó.|Binh will bring his book to read on the way there.|“To read” nêu mục đích mang sách; “on the way” là trên đường.
''',
    "a2-02-13": '''
Bạn thích chạy bộ hay đi bộ hơn?|Do you prefer running or walking?|“Prefer ... or ...” hỏi lựa chọn giữa hai hoạt động.
Trước đây tôi thích chạy bộ hơn.|I used to prefer running.|“Used to” chỉ sở thích trước đây đã thay đổi.
Bây giờ tôi đi bộ thường xuyên hơn.|Now I go walking more often.|“More often” so sánh tần suất hiện nay.
Tại sao bạn thay đổi vậy?|Why did you change your mind?|“Why” hỏi lý do; “change your mind” là đổi ý.
Tôi muốn có thời gian trò chuyện với chị.|I wanted more time to talk with my sister.|“Wanted” nêu mong muốn dẫn đến thay đổi.
Chị tôi thích đi bộ nhưng không thích chạy.|She likes walking but doesn't enjoy running.|“But” nối hai sở thích khác nhau.
Hai bạn đi bộ cùng nhau bao lâu một lần?|How often do you walk together?|“How often” hỏi tần suất; “together” là cùng nhau.
Chúng tôi đi vào ba buổi tối mỗi tuần.|We go three evenings a week.|“Three evenings a week” chỉ tần suất hằng tuần.
Đi bộ có dễ hơn chạy không?|Is walking easier than running?|“Easier than” so sánh độ dễ của hai hoạt động.
Với tôi thì dễ hơn, và tôi vẫn được vận động.|For me, it is, and I still get exercise.|“For me” giới hạn ý kiến; “get exercise” là được vận động.
Bạn còn chạy bộ nữa không?|Do you still go running?|“Still” hỏi liệu thói quen cũ còn tiếp tục.
Có, nhưng chỉ vào sáng Chủ nhật.|Yes, but only on Sunday mornings.|“Only” nhấn mạnh chỉ còn một buổi.
Tôi cũng đang đổi một thói quen.|I'm changing a habit too.|“Am changing” nói việc thay đổi đang diễn ra.
Bạn đang đổi thói quen gì?|What habit are you changing?|“What habit” hỏi thói quen cụ thể.
Tôi từng xem tivi mỗi tối.|I used to watch TV every evening.|“Used to” diễn tả thói quen cũ.
Bây giờ tôi đọc sách vào ba tối trong tuần.|Now I read on three evenings a week.|“On three evenings a week” nêu tần suất mới.
Bạn thấy đọc thú vị hơn xem tivi à?|Do you find reading more interesting than watching TV?|“More interesting than” so sánh mức độ thú vị.
Thường là vậy, nhất là khi truyện hay.|Usually, yes, especially when the story is good.|“Especially” nghĩa là nhất là; “when” chỉ trường hợp.
Chúng ta đều đã thay đổi một chút.|We have both changed a little.|“Both” chỉ cả hai người; “have changed” nói thay đổi đến hiện tại.
Đúng vậy, những thay đổi nhỏ cũng có ích.|Yes, small changes can be helpful.|“Can be helpful” nghĩa là có thể có ích.
''',
    "a2-02-14": '''
Tuần trước, Mai rủ tôi đi xem chim ở công viên.|Last week, Mai invited me to go birdwatching in the park.|“Invited me to” là rủ tôi; “birdwatching” là xem chim.
Đó là lần đầu tôi thử hoạt động này.|It was my first time trying this activity.|“My first time trying” nghĩa là lần đầu thử một hoạt động.
Tôi hỏi Mai chúng tôi cần mang gì.|I asked Mai what we needed to bring.|“Asked ... what” dẫn câu hỏi về đồ cần mang.
Mai bảo tôi mang nước và một quyển sổ.|Mai told me to bring water and a notebook.|“Told me to bring” là bảo tôi mang theo.
Chúng tôi gặp nhau ở cổng công viên lúc bảy giờ.|We met at the park gate at seven.|“Met” là quá khứ của “meet”; hai “at” chỉ nơi và giờ.
Mai mang theo một chiếc ống nhòm nhỏ.|Mai brought a small pair of binoculars.|“Brought” là quá khứ của “bring”; “binoculars” là ống nhòm.
Bạn ấy chỉ tôi cách nhìn qua ống nhòm.|She showed me how to use them.|“Showed me how to” là chỉ cách dùng; “them” thay cho ống nhòm.
Lúc đầu tôi không thấy con chim nào.|At first, I couldn't see any birds.|“At first” là lúc đầu; “couldn't” phủ định khả năng khi ấy.
Chúng tôi đứng yên và lắng nghe.|We stood still and listened.|“Stood” là quá khứ của “stand”; “still” nghĩa là đứng yên.
Tôi nghe một tiếng hót rất gần.|I heard a bird singing nearby.|“Heard” là quá khứ của “hear”; “nearby” là gần đó.
Mai chỉ lên một cành cây cao.|Mai pointed to a high branch.|“Pointed to” nghĩa là chỉ về phía; “branch” là cành cây.
Một con chim nhỏ có ngực màu vàng đang đậu ở đó.|A small bird with a yellow chest was sitting there.|“With a yellow chest” mô tả con chim; “was sitting” là đang đậu.
Tôi ghi màu sắc của con chim vào sổ.|I wrote down the bird's colors in my notebook.|“Wrote down” là ghi lại; “bird's” chỉ sở hữu.
Sau đó chúng tôi nhìn thấy thêm hai con nữa.|After that, we spotted two more birds.|“Spotted” là nhìn thấy; “two more” là thêm hai con.
Tôi thấy bất ngờ vì công viên có nhiều loài chim.|I was surprised that the park had so many birds.|“Was surprised” là thấy bất ngờ; “so many” là nhiều như vậy.
Chúng tôi ở đó khoảng một tiếng.|We stayed there for about an hour.|“For about an hour” chỉ thời lượng ở công viên.
Khi về nhà, tôi kể cho em trai nghe.|When I got home, I told my younger brother about it.|“Told ... about it” là kể cho ai nghe về việc đó.
Em ấy cũng muốn thử xem chim.|He wanted to try birdwatching too.|“Wanted to try” là muốn thử; “too” là cũng.
Tôi rủ em ấy đi cùng vào Chủ nhật tới.|I invited him to join us next Sunday.|“Invited him to join” là rủ em cùng tham gia.
Sau lần đi đầu tiên, xem chim trở thành sở thích mới của tôi.|After that first outing, birdwatching became a new hobby for me.|“Became” là đã trở thành; “first outing” là lần đi đầu tiên.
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
