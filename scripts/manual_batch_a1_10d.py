import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-10-09": '''
Tôi đói.|I'm hungry.|“I'm” là “I am”; “hungry” diễn tả cảm giác đói.
Bạn có đói không?|Are you hungry?|Đảo “are” lên trước “you” để hỏi tình trạng.
Có, tôi rất đói.|Yes, I'm very hungry.|“Very” tăng mức độ của “hungry”.
Tôi muốn ăn một chiếc bánh mì kẹp.|I want to eat a sandwich.|“Want to eat” diễn tả mong muốn ăn; “a sandwich” là một chiếc bánh mì kẹp.
Tôi khát.|I'm thirsty.|“Thirsty” nghĩa là khát nước.
Bạn muốn uống gì?|What would you like to drink?|“Would you like” hỏi mong muốn một cách lịch sự.
Tôi muốn một cốc nước.|I'd like a glass of water.|“A glass of” chỉ một cốc nước; “I'd like” là muốn lịch sự.
Tôi hơi đói.|I'm a little hungry.|“A little” chỉ mức độ đói nhẹ.
Tôi chưa đói.|I'm not hungry yet.|“Not ... yet” nghĩa là vẫn chưa trong tình huống này.
Em tôi đói sau khi chơi bóng.|My younger sibling is hungry after playing soccer.|“After playing” chỉ thời điểm sau khi chơi.
Em ấy muốn ăn một quả chuối.|My younger sibling wants a banana.|“Wants” đi với chủ ngữ số ít; “a banana” là một quả chuối.
Chúng tôi khát sau khi chạy.|We're thirsty after running.|“We're” là “we are”; “after running” chỉ thời điểm sau khi chạy.
Hãy uống một ít nước.|Drink some water.|“Some water” chỉ một lượng nước không xác định.
Bạn đã ăn trưa chưa?|Have you had lunch yet?|“Have you had” hỏi đã ăn chưa; “yet” dùng trong câu hỏi.
Chưa, vì thế tôi đói.|No, not yet. That's why I'm hungry.|“That's why” chỉ kết quả của việc chưa ăn.
Tôi không khát, cảm ơn.|I'm not thirsty, thank you.|“Not thirsty” phủ định cảm giác khát; “thank you” lịch sự.
Bạn có cần đồ ăn không?|Do you need some food?|“Do you need” hỏi nhu cầu; “some food” là một ít thức ăn.
Có, tôi muốn một bát súp.|Yes, I'd like a bowl of soup.|“A bowl of” đếm một bát súp.
Sau bữa tối, tôi không còn đói.|After dinner, I'm not hungry anymore.|“Anymore” nghĩa là không còn nữa trong câu phủ định.
Tôi vẫn hơi khát.|I'm still a little thirsty.|“Still” nghĩa là vẫn; “a little” giảm mức độ khát.
''',
    "a1-10-10": '''
Tôi ăn ba bữa mỗi ngày.|I eat three meals a day.|“Three meals a day” chỉ số bữa ăn hằng ngày.
Bữa sáng, tôi ăn bánh mì và trứng.|For breakfast, I have bread and eggs.|“For breakfast” nói món ăn trong bữa sáng.
Tôi uống một cốc sữa.|I drink a glass of milk.|“A glass of” chỉ một cốc sữa.
Thỉnh thoảng tôi ăn một quả chuối.|Sometimes I eat a banana.|“Sometimes” diễn tả thói quen không thường xuyên.
Bữa trưa, tôi thường ăn cơm.|For lunch, I usually have rice.|“Usually” nói điều thường làm; “rice” không đếm được.
Tôi ăn cơm với thịt gà và rau.|I have rice with chicken and vegetables.|“With” liệt kê các món ăn cùng cơm.
Tôi uống nước vào bữa trưa.|I drink water with lunch.|“With lunch” nghĩa là cùng bữa trưa.
Buổi chiều, tôi ăn một quả táo.|In the afternoon, I eat an apple.|“In the afternoon” chỉ thời gian; “an” đứng trước “apple”.
Đó là bữa ăn nhẹ của tôi.|That's my snack.|“Snack” là bữa ăn nhẹ; “that's” trỏ món vừa nói.
Bữa tối, gia đình tôi ăn cùng nhau.|For dinner, my family eats together.|“My family” là chủ ngữ số ít trong cách dùng này nên “eats”.
Chúng tôi thường ăn cá hoặc thịt gà.|We usually have fish or chicken.|“Or” đưa ra các lựa chọn thay thế.
Mẹ tôi nấu một món súp nhỏ.|My mother makes a small pot of soup.|“A small pot of soup” là một nồi súp nhỏ.
Tôi ăn rau mỗi ngày.|I eat vegetables every day.|“Every day” chỉ thói quen hằng ngày.
Tôi không uống cà phê vào buổi tối.|I don't drink coffee in the evening.|“Don't drink” phủ định thói quen; “in the evening” chỉ buổi tối.
Tôi uống trà sau bữa tối.|I drink tea after dinner.|“After dinner” chỉ thời điểm sau bữa tối.
Vào thứ Bảy, chúng tôi ăn mì.|On Saturdays, we have noodles.|“On Saturdays” chỉ thói quen vào các ngày thứ Bảy.
Tôi thích mì với trứng.|I like noodles with eggs.|“With” cho biết món trứng ăn kèm mì.
Chủ nhật, bố tôi làm bánh kếp.|On Sundays, my father makes pancakes.|“On Sundays” chỉ thói quen; “makes” đi với chủ ngữ số ít.
Chúng tôi ăn bánh kếp với trái cây.|We eat pancakes with fruit.|“With fruit” chỉ trái cây ăn cùng bánh.
Thực đơn hằng ngày của tôi khá đơn giản.|My daily menu is quite simple.|“Daily” nghĩa là hằng ngày; “quite” chỉ mức độ khá.
''',
    "a1-10-11": '''
Tôi nghe thấy từ “rice”.|I hear the word “rice”.|“The word” giới thiệu từ nghe được; “rice” là cơm hoặc gạo.
Người nói muốn ăn cơm.|The speaker wants to eat rice.|“Wants to eat” đi với chủ ngữ số ít “the speaker”.
Tôi nghe thấy từ “bread”.|I hear the word “bread”.|“Bread” là bánh mì, danh từ không đếm được.
Người nói mua một ổ bánh mì.|The speaker buys a loaf of bread.|“A loaf of” chỉ một ổ bánh mì.
Tôi nghe thấy từ “egg”.|I hear the word “egg”.|“Egg” là trứng; một quả trứng dùng “an egg”.
Người nói ăn một quả trứng.|The speaker eats an egg.|“An” đứng trước “egg”; “eats” đi với chủ ngữ số ít.
Tôi nghe thấy từ “soup”.|I hear the word “soup”.|“Soup” nghĩa là súp; khi nói chung không cần mạo từ.
Món súp được nhắc đến là súp gà.|The soup mentioned is chicken soup.|“Mentioned” nghĩa là được nhắc đến; “chicken soup” là súp gà.
Tôi nghe thấy từ “water”.|I hear the word “water”.|“Water” là nước và không đếm được.
Người nói muốn một cốc nước.|The speaker wants a glass of water.|“A glass of” chỉ một cốc nước.
Tôi nghe thấy từ “milk”.|I hear the word “milk”.|“Milk” nghĩa là sữa, danh từ không đếm được.
Sữa trong câu này lạnh.|The milk in this sentence is cold.|“The milk” chỉ sữa trong câu cụ thể; “cold” là lạnh.
Tôi nghe thấy cụm từ “orange juice”.|I hear the phrase “orange juice”.|“Phrase” là cụm từ; “orange juice” là nước cam.
Người nói uống nước cam vào buổi sáng.|The speaker drinks orange juice in the morning.|“Drinks” đi với chủ ngữ số ít; “in the morning” chỉ thời gian.
Tôi nghe thấy từ “tea”.|I hear the word “tea”.|“Tea” nghĩa là trà; khi nói chung không cần “a”.
Trà của người nói còn nóng.|The speaker's tea is still hot.|“Speaker's” chỉ sở hữu; “still” nghĩa là vẫn còn.
Tôi nghe thấy từ “coffee”.|I hear the word “coffee”.|“Coffee” là cà phê, không đếm được khi nói chung.
Người nói không thích cà phê.|The speaker doesn't like coffee.|“Doesn't” đi với chủ ngữ số ít; động từ chính là “like”.
Tôi nghe thấy hai món: cá và rau.|I hear two foods: fish and vegetables.|Dấu hai chấm giới thiệu hai món được nghe.
Hãy chọn hình có cá và rau.|Choose the picture with fish and vegetables.|“With” chỉ các món xuất hiện trong hình; “choose” là chọn.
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
