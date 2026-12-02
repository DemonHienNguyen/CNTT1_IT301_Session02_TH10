# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng       | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------------- | ----------------------- | ---------------------------- | --------------------------- |
| Xem top k         | int                     | str                          | str                         |
| cập nhật điểm | str, int                | [str, int]                   | str                         |
| Tra cứu hạng    | str                     | str                          | str                         |
| Đo hiệu năng   | không có              | str                          | không có                  |
| Thoát            | int                     | str                          | Không có                  |

## 2. Phân tích bản cũ

| Hàm      | Việc làm                                                                                                                          | Số bước theo n                     | Big-O  |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- | ------ |
| top_slow  | Tìm người điểm cao nhất sau đó, quét danh sách còn lại, lặp lại n lần,                                               | số bước sẽ là n + (n -1) + ... 1 | O(n^2) |
| rank_slow | gọi top_slow để xếp toàn bộ người chơi trước rồi tìm tên trong kết quả, phần bảng xếp hạng đang vẫn chi phối | O(n)                                  | O(n^2) |

## 3. Thiết kế bản mới; bằng điểm

top_fast: Sắp xếp bản sao theo thang điểm giảm dần rồi lấy K phần tử đầu

rank_fast: Tìm điểm và vị trí đăng ký ủa người cần tra, sau đó mới đếm người có điểm cao hơn với người có bằng điểm nhưng đã đăng ký trước, Độ phức tạp là O(n) không cần sắp xếp

## 4. Big-O và số đo

Phiên bản Python, máy đo:

| n     | Bản cũ (ms)       | Bản mới (ms)       |
| ----- | ------------------- | -------------------- |
| 500   | 20.646699937060475  | 0.10720011778175831  |
| 1.000 | 49.6783999260515    | 0.21199998445808887  |
| 2.000 | 520.0850998517126   | 0.9360001422464848   |

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
| --------------------- | ---------------------- |
| Ngẫu nhiên          | 218.63                 |
| Đã xếp             | 17.18                  |
| Xếp ngược          | 18.22                  |
| Đã xếp, đảo 1%   | 21.77                  |

Tính ổn định và Timsort: các phần tử có khóa bằng nhâu vẫn giữ được thứ tự ban đầu vì sắp xếp trong Python được đảm bảo là ổn định khi mà chỉ khi nhiều bản ghi có cùng khóa, thứ tự ban đầu của chúng vẫn được giữ nguyên, các Tim sort tận dụng được tức là sử dụng giữa merge Sort và insertion Sort vốn được tối ưu để tận dụng bất kỳ trật tự nào đã tồn tại sẵn trong dữ liệu, thuật toán sẽ quét và nhận diện các chuỗi con tăng dần hoặc giảm dần sau đố dùng insertion sort để mở rộng các chuỗi ngắn và dùng merge sort để gộp mảng với nhau lại, Nhờ vậy dữ liệu được sắp xếp và xử lý nahnh hơn nhiều so với dữ liệu hoàn toàn ngẫu nhiên

Nguồn đã đọc:

[1. Python Sorting HOW TO](https://docs.python.org/3/howto/sorting.html) — tính ổn định và cách sắp xếp.
2. [CPython `listsort.txt`](https://github.com/python/cpython/blob/main/Objects/listsort.txt) — chi tiết thiết kế thuật toán Timsort.
