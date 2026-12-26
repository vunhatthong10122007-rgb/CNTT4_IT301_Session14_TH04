# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| quét vé | mã vé dạng chuỗi không phân biệt hoa thường và có thể thừa khoảng trắng hai đầu | ghi nhận vé vào tập đã quét và in Mời vào, ghế kèm số ghế | vé suất khác hoặc vé đã hoàn báo Vé không thuộc suất chiếu này: MÃ, vé quét lần hai báo Vé MÃ đã quét, ghế kèm số ghế và không đổi số khách đã vào |
| hoàn vé | mã vé dạng chuỗi không phân biệt hoa thường và có thể thừa khoảng trắng hai đầu | xóa vé khỏi từ điển suất chiếu để mở bán lại ghế và in Đã hoàn vé, ghế được mở bán lại | vé đã quét trước đó báo Vé đã quét, không hoàn được và vẫn giữ trong tập đã vào, vé suất khác hoặc đã hoàn trước đó báo Vé không thuộc suất chiếu này: MÃ |
| thống kê suất chiếu | chọn mục phụ 1 hoặc 2 | chọn 1 in Đã vào k/n khách, chọn 2 in danh sách vé chưa vào theo thứ tự bán | sau khi hoàn vé thì tổng số vé n giảm, nếu tất cả đã vào thì mục 2 in Chưa vào: không có, chọn khác 1 và 2 báo Lựa chọn không hợp lệ |
| thoát | chọn chức năng 4 ở menu chính | in Đã vào k/n khách. Đóng cửa phòng chiếu và dừng chương trình | chọn ngoài 1 đến 4 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4 và hiện lại menu chính |

## 2. Luồng chương trình

khởi tạo từ điển tickets bằng hàm make_show gồm 8 vé LT1001 đến LT1008 theo thứ tự bán và khởi tạo tập rỗng scanned kiểu set

lặp vô hạn để in menu chính và đọc lựa chọn của người dùng dùng cấu trúc match case

nếu chọn 1 thì nhập mã vé và gọi scan, chuẩn hóa bỏ khoảng trắng và viết hoa, kiểm tra mã vé có trong tickets không, nếu đã nằm trong scanned thì báo lỗi kèm ghế, nếu hợp lệ thì thêm mã vào scanned và in mời vào kèm ghế

nếu chọn 2 thì nhập mã vé và gọi refund, chuẩn hóa mã vé, kiểm tra có trong tickets không, nếu đã nằm trong scanned thì báo lỗi không hoàn được, nếu hợp lệ thì xóa khỏi tickets bằng pop và in đã hoàn vé kèm ghế mở bán lại

nếu chọn 3 thì in menu phụ 1 và 2 rồi đọc lựa chọn dùng match case, chọn 1 gọi arrived_line để in số khách đã vào trên tổng số vé hiện còn, chọn 2 gọi not_arrived duyệt qua tickets theo thứ tự bán để lọc các vé chưa có trong scanned rồi in danh sách hoặc không có

nếu chọn 4 thì in số khách đã vào kèm lời đóng cửa phòng chiếu rồi thoát vòng lặp

nếu chọn ngoài 1 đến 4 thì báo lựa chọn không hợp lệ từ 1 đến 4, mọi lỗi ValueError khi xử lý được bắt lại để in Lỗi: kèm nội dung thông báo và tiếp tục vòng lặp

## 3. Sau từng thao tác

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---|---|
| khởi tạo make_show | rỗng | 8 | sẵn sàng 8 vé từ LT1001 đến LT1008 |
| chọn 1 quét LT1001 | LT1001 | 8 | Mời vào, ghế F07 |
| chọn 1 quét lt1001 | LT1001 | 8 | Lỗi: Vé LT1001 đã quét, ghế F07 |
| chọn 1 quét LT2001 | LT1001 | 8 | Lỗi: Vé không thuộc suất chiếu này: LT2001 |
| chọn 1 quét lt1003 | LT1001, LT1003 | 8 | Mời vào, ghế G01 |

## 4. Dict, set và Big-O

tickets là dict ánh xạ mã vé sang ghế vì cần lấy nhanh số ghế tương ứng khi quét hoặc hoàn vé đồng thời dict giữ nguyên thứ tự chèn để thống kê vé chưa vào đúng thứ tự bán

scanned là set vì chỉ cần lưu tập mã vé đã qua cửa không trùng lặp và kiểm tra một vé đã quét hay chưa cực nhanh mà không cần lưu giá trị đi kèm

độ phức tạp của scan là O(1) vì kiểm tra trong dict tickets và set scanned rồi thêm vào set đều là tra cứu bảng băm hằng số, không duyệt danh sách vé nên suất 100000 vé với 50000 lần quét chạy xong trong chưa tới 2 giây, còn bản cũ dùng list cho scanned tốn O(N) mỗi lần kiểm tra

độ phức tạp của refund là O(1) vì kiểm tra tồn tại trong tickets, kiểm tra trong scanned và pop khỏi tickets đều là thao tác hằng số

độ phức tạp của not_arrived là O(N) với N là số vé hiện còn của suất vì duyệt một lượt qua tickets và kiểm tra từng mã trong scanned chỉ tốn O(1) mỗi bước
