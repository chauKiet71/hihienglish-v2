# Hihi English

Website luyện dịch Việt → Anh với giao diện 3D mềm mại, viết bằng Next.js, React và TypeScript.

## Chạy dự án

Yêu cầu Node.js 22.12+ hoặc 24+.

```sh
npm install
npm run dev
```

Mở http://localhost:5173. `npm run dev` khởi động Next.js cùng các API Route Handlers. Có thể học thử mà không cấu hình cơ sở dữ liệu; các chức năng tài khoản cần `DATABASE_URL`. `npm run build` tạo bản phát hành trong `.next`; `npm run start` chạy bản production trên cổng 3001. Chạy `npm test` để kiểm tra logic và nội dung.

## Cấu trúc MVVM

- **Model:** `src/data/lessons.ts`, `src/lib/`, `server/db.mjs`, `server/app-auth.mjs`, `server/api.mjs` chứa dữ liệu, quy tắc học, lưu trữ và nghiệp vụ API.
- **ViewModel:** `src/useStudyViewModel.ts`, `src/usePracticeViewModel.ts`, `src/useUpgradeViewModel.ts`, `src/useProfileViewModel.ts`, `src/admin/useAdminViewModel.ts` quản lý trạng thái, dữ liệu hiển thị và thao tác người dùng.
- **View:** `src/App.tsx`, `src/admin/AdminApp.tsx` và `src/components/` hiển thị giao diện. `src/app/` định tuyến Next.js và nhận yêu cầu API.

## Thanh toán Pro qua SePay

Trang Nâng cấp tạo đơn thanh toán cho tài khoản đã đăng nhập. Máy chủ lấy giá và thời hạn từ gói Pro đang mở, sinh nội dung chuyển khoản riêng cho đơn, rồi đưa số tiền và nội dung đó vào QR VietQR. Giao dịch chỉ kích hoạt Pro sau khi webhook SePay xác nhận đúng tài khoản nhận, số tiền và nội dung chuyển khoản. Webhook xử lý mã giao dịch lặp một lần duy nhất.

Để bật thanh toán, điền thông tin ngân hàng và `SEPAY_WEBHOOK_API_KEY` trong `.env` theo `.env.example`. Trong SePay, kết nối tài khoản ngân hàng nhận tiền, tạo webhook cho **tiền vào** tới `https://<ten-mien-cua-ban>/api/sepay/webhook`, chọn xác thực **API Key** với cùng khóa, và cấu hình nhận diện mã thanh toán bắt đầu bằng `HIHI` cùng 10 ký tự chữ/số. Webhook phải truy cập được bằng HTTPS công khai. Khi chưa cấu hình khóa webhook, máy chủ sẽ từ chối tạo mã QR thanh toán để tránh nhận tiền khi chưa thể tự động kích hoạt Pro.

## Bản nháp giao diện quản trị

Mở http://localhost:5173/admin để xem khu admin. Giao diện có tổng quan, danh sách người dùng và giao dịch, quản lý gói Pro theo ngày/tháng/năm, tìm kiếm bài học và đánh dấu quyền Free/Pro theo bài hoặc theo câu. Thời lượng tối đa là 3650 ngày, 120 tháng hoặc 10 năm. Nếu API chưa chạy, trang ở chế độ xem trước và lưu bản nháp vào `localStorage`; khi API kết nối Neon, dữ liệu quản trị được lưu trong PostgreSQL. Quyền nội dung chưa được áp dụng cho ứng dụng học.

### Kết nối Neon PostgreSQL

Sao chép `.env.example` thành `.env`, rồi điền `DATABASE_URL` lấy từ Neon (dùng chuỗi kết nối pooled, có `sslmode=require`). Giữ `.env` trên máy chủ; không đặt chuỗi này vào biến `NEXT_PUBLIC_` hoặc mã frontend. `npm run start` cập nhật schema trước khi mở cổng; nếu cập nhật thất bại, bản production không khởi động. Khi phát triển, API cập nhật schema trước yêu cầu đầu tiên. Các thay đổi được thực hiện trong một giao dịch có khóa để tránh hai phiên cùng sửa schema. Có thể chạy `npm run db:migrate` riêng.

```sh
npm run db:create-admin
npm run build
npm run start
```

Lệnh tạo admin dùng `ADMIN_EMAIL` và `ADMIN_PASSWORD` trong `.env`; mật khẩu cần ít nhất 12 ký tự. Khi phát triển, mở `/admin` qua cổng 5173. Khi triển khai, `npm run start` phục vụ cả giao diện và API trên cổng 3001. Dùng HTTPS ở reverse proxy.

Route Handler không có địa chỉ socket trực tiếp. Nếu reverse proxy ghi đè header IP của mọi yêu cầu, có thể đặt `TRUSTED_CLIENT_IP_HEADER=x-real-ip` để giới hạn số lần đăng nhập theo IP. Nếu không đặt, giới hạn được áp dụng theo email; không dùng header IP do trình duyệt tự gửi.

Migration thời hạn Pro thêm `duration_value` và `duration_unit`, rồi chuyển các gói theo tháng hiện có sang đơn vị tháng mà giữ nguyên giá trị. Cột `months` cũ được giữ tạm và cho phép rỗng để các gói ngày/năm có thể lưu mà không tạo giá trị tháng giả. Các thay đổi khác của schema vẫn theo cơ chế bổ sung bảng/cột/index; dữ liệu không tương thích cần xử lý trước khi khởi động lại.

Khi kết nối thành công, trang admin yêu cầu đăng nhập, đọc số liệu từ PostgreSQL và lưu gói Pro/quyền nội dung vào Neon. Tài khoản học viên có đăng ký/đăng nhập bằng email hoặc Google, xác minh email, mã đặt lại mật khẩu và lưu tiến độ vào PostgreSQL. Trang client `/upgrade` hiển thị các gói đang hoạt động, thời hạn, giá sau giảm và trạng thái Pro hiện có của tài khoản. Nút thanh toán bị khóa vì chưa tích hợp nhà cung cấp thanh toán. Chưa có kiểm soát Pro trong ứng dụng học hoặc biên tập/xuất bản bài học.

Trang client `/profile` hiển thị hồ sơ, bài học gần nhất, thành quả tóm tắt, lối tắt đến câu đã lưu và cài đặt. Người đã đăng nhập có thể sửa tên hiển thị và đổi mật khẩu hiện tại; API xác định tài khoản qua phiên đăng nhập. Tiến độ tiếp tục đồng bộ ngầm và thông báo khi đồng bộ lỗi. Khách vẫn thấy tiến độ trên thiết bị và luồng hỏi nhập tiến độ khi đăng nhập được giữ nguyên.

Để tải ảnh đại diện lên Cloudinary, điền `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY` và `CLOUDINARY_API_SECRET` trong `.env` từ Cloudinary Console. Giữ API secret ở máy chủ, không dùng tiền tố `NEXT_PUBLIC_`. Ảnh JPG, PNG hoặc WebP tối đa 2 MB được tải lên qua API của ứng dụng; URL ảnh và public ID được lưu trong PostgreSQL theo tài khoản đăng nhập. Ảnh cũ được xóa sau khi ảnh mới lưu thành công. Nếu thiếu cấu hình, tính năng chọn ảnh sẽ báo lỗi và hồ sơ vẫn hiển thị chữ cái đại diện.

### Tài khoản học viên

Điền các biến `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `MAIL_FROM` và `AUTH_CODE_SECRET` trong `.env` để gửi mã xác minh và mã đặt lại mật khẩu. `AUTH_CODE_SECRET` cần ít nhất 32 ký tự ngẫu nhiên. Mã gồm 6 chữ số, hết hạn sau 10 phút, tối đa 5 lần nhập sai. Email không tồn tại ở luồng quên mật khẩu nhận cùng một thông báo chung; server chỉ gửi mã cho tài khoản có mật khẩu.

Để bật Google Sign-In, tạo OAuth 2.0 Web client trong Google Cloud, thêm origin của website (ví dụ `http://localhost:5173` khi phát triển), rồi đặt cùng một client ID vào `GOOGLE_CLIENT_ID` và `NEXT_PUBLIC_GOOGLE_CLIENT_ID`. Giá trị này là ID công khai; không đưa Google client secret hay SMTP password vào biến `NEXT_PUBLIC_`. Nếu thiếu cấu hình, giao diện vẫn hỗ trợ học thử và đăng nhập email khi dịch vụ email đã sẵn sàng.

Lần đầu học viên đăng nhập, ứng dụng hỏi có đưa tiến độ đã lưu trên thiết bị vào tài khoản không. Sau đó tiến độ được đồng bộ qua API; khi mạng lỗi, bản chưa đồng bộ được giữ riêng trên thiết bị cho tài khoản đó và gửi lại lần mở sau. Khi đăng xuất, dữ liệu khách trên thiết bị được khôi phục. Cookie phiên học viên là HttpOnly và chỉ gửi tới `/api/app`.

`npm run test:e2e` chạy kiểm tra trình duyệt bằng Google Chrome đã cài trên máy: kiểm tra ký tự, âm thanh, bản nháp, câu đã lưu, bố cục mobile và reduced motion. Mobile dùng thanh điều hướng năm mục cố định ở đáy; desktop dùng sidebar. Các kiểm tra còn bao gồm cuộn sidebar/hướng dẫn trên màn hình thấp, thẻ cấp độ A1–C2, danh sách dài và đổi kích thước. Ảnh kiểm tra được ghi vào `docs/evidence/`.

## Chức năng

- Sáu cấp độ A1–C2, 16 bài học, 160 câu mẫu có giải thích cấu trúc riêng.
- Mỗi lần học một câu; điều hướng câu trước, câu sau hoặc nhấn vào thanh tiến độ.
- Màn hình học riêng, có nút thoát, tiến trình và số câu ở trên; vùng nhập ở giữa, cột giải thích bên phải và hàng nút ở dưới. Trên điện thoại, phần giải thích xếp dưới vùng nhập. Nút thoát trở về danh sách bài hoặc trang Đã lưu khi ôn tập.
- Mỗi từ có một ô nhập. Ban đầu chỉ ô đầu tiên mở; gõ đúng từ sẽ tự mở và focus ô kế tiếp. Từ sai hoặc chưa đủ giữ nguyên focus. Space ở ô trống sau khi chuyển được bỏ qua; Backspace ở ô trống quay về ô trước. Có thể dán cả câu để chia từ vào các ô. Khi mở đáp án, từ mẫu hiện đậm trong mỗi ô. Khi đang gõ chỉ hiện chữ nhỏ; gõ đúng rồi chuyển ô thì chỉ hiện chữ lớn. Bấm lại từ đã hoàn thành để sửa bằng chữ nhỏ, không hiển thị hai dòng trùng nhau. Chữ được căn giữa ô theo cả hai chiều; khi hiện đáp án không có dòng “Gõ lại từ”.
- Đối chiếu ký tự khi nhập qua thanh tiến trình dưới từng ô. Bỏ qua hoa thường, khoảng trắng thừa và dấu kết thúc khi xác định hoàn thành. Bài tập đối chiếu với một câu mẫu, không chấm các bản dịch tự do tương đương.
- Thanh xanh dưới từng ô tăng từ trái sang phải theo tỉ lệ ký tự đúng với chuyển động nhẹ. Gõ đúng cả từ sẽ đổi nền, viền và thanh dưới sang cùng màu xanh như khi hiện đáp án. Gõ sai không tăng thanh; xóa ký tự sẽ giảm tiến trình. Khi bấm “Đáp án”, các từ và thanh xanh đầy hiện ngay. Bấm “Ẩn đáp án” cũng trở về trạng thái nhập ngay, không chạy thanh lùi lại; nhập tiếp vẫn có tiến trình mượt.
- “Đáp án” hiển thị câu tiếng Anh và giải thích; phát âm thanh chúc mừng. Viết đúng cả câu cũng phát chúc mừng. Có nút bật/tắt âm thanh chúc mừng ở thanh trên.
- Confetti theo ảnh tham khảo: dải xanh bung từ hai bên cùng các thanh giấy, tam giác và chấm tròn nhiều màu; bay vào giữa, xoay, rơi và tan dần bằng animation thực. Vùng hiệu ứng trong suốt tỉ lệ 4:3, tối đa 800x600px, căn giữa ngang/dọc trong box câu hỏi và tự co theo màn hình. Chạy khi bấm Đáp án hoặc viết đúng cả câu, kể cả lúc tắt âm thanh. Chế độ giảm chuyển động vẫn có dải xanh và mảnh giấy bay rõ, với ít mảnh, quãng bay nhẹ hơn và thời gian 1 giây; chế độ đầy đủ dài 1,25 giây. Toàn bộ hiệu ứng được tăng tốc 2 lần, gồm cả bung, xoay, rơi và tan.
- Nghe bình thường hoặc tốc độ 0.65 qua Speech Synthesis. Giọng đọc phụ thuộc giọng tiếng Anh đã cài trên thiết bị; lỗi phát có thông báo.
- Lưu/bỏ lưu câu, tìm kiếm và luyện lại các câu đã lưu.
- Thống kê câu đúng, bài hoàn thành và ngày học liên tiếp.
- Tự lưu bản nháp, vị trí bài học, tiến độ và câu đã lưu trên trình duyệt khi học thử; tài khoản học viên đồng bộ dữ liệu qua API.
- Bấm Câu trước hoặc Câu tiếp theo sẽ xóa các ký tự đã nhập của câu đang rời đi, kể cả khi viết dở; quay lại sẽ bắt đầu với các ô trống. Áp dụng cả khi ôn câu đã lưu và kết thúc bài. Tiến độ hoàn thành và câu đã lưu vẫn được giữ. Tải lại hoặc mở lại câu hiện tại khi chưa chuyển câu vẫn phục hồi bản nháp.
- Trên mobile, nút chia thành 2 hàng × 3 cột: Trước / Nghe / Nghe chậm và Lưu / Đáp án / Tiếp; không cần kéo ngang. Thanh nút cố định ở đáy màn hình, có khoảng đệm để nội dung cuối trang không bị che và hỗ trợ safe area. Nút cao ít nhất 44px, có nhãn đầy đủ cho trình đọc màn hình. Màn hình lớn dùng một hàng 6 nút. Hỗ trợ bàn phím, focus rõ ràng và reduced motion.

## Nội dung và giới hạn

Nội dung luyện tập tham khảo được nhóm theo cấp độ; đây chưa phải giáo trình hoặc bài thi CEFR được thẩm định. Sửa và thêm bài tại `src/data/lessons.ts`. Đồng bộ giữa thiết bị yêu cầu server và tài khoản học viên đã cấu hình. Phông chữ Be Vietnam Pro được tải từ Google Fonts, có font sans-serif dự phòng. Hình 3D tạo bằng CSS, không cần ảnh hay dịch vụ tạo ảnh.

Quy tắc giao diện: `docs/design-contract.md`. Ảnh và kết quả kiểm tra: `docs/evidence/`.
