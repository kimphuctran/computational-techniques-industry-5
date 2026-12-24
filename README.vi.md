# Computational Techniques for Smart Manufacturing in Industry 5.0: Methods and Applications

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

Đồng chủ biên · Kim Phuc Tran · Zhenglei He  
CRC Press · 2025

[Sách tại CRC Press](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) · [Mở thí nghiệm](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=vi) · [Mô hình Python](lab.py) · [Bài tập](EXERCISES.md) · [BibTeX](book.bib)

## Bạn chấp nhận chậm bao lâu để giãn cách các công việc nặng?

Sáu đơn hàng dùng chung một trạm làm việc. Mỗi lần chuyển nhóm sản phẩm đều mất thời gian. Hãy xét cả 720 lịch và so sánh lịch tốt nhất ứng với từng số cặp công việc nặng liên tiếp.

[![Thí nghiệm với các thông số ban đầu](preview.webp)](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=vi)

Với mức phạt 6, thứ tự được chọn là ADBECF. Tổng thời gian trễ hạn là 4 đơn vị và không có hai công việc nặng nào liền nhau.

Tìm mức phạt nhỏ nhất làm thay đổi thứ tự tối ưu. So sánh thời điểm hoàn thành lịch với tổng thời gian trễ hạn. Hai đại lượng này phản ánh các chi phí khác nhau.

## Tái lập ví dụ

[Tải bài thực hành](https://github.com/kimphuctran/computational-techniques-industry-5/archive/refs/heads/master.zip), giải nén rồi mở cửa sổ dòng lệnh trong thư mục chứa `lab.py`. Dùng Python 3.10 trở lên. Mô hình chỉ sử dụng thư viện chuẩn.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Mở `index.html` để thực hành ngoại tuyến. Chọn **Ghim để so sánh**, di chuyển thanh trượt rồi so sánh các cột mới với vạch đen. Mục **Tái hiện cấu hình này bằng Python** cho biết lệnh tương ứng với thông số đã chọn. Tệp CSV giữ nguyên các kết quả chưa làm tròn.

Để tính lại mọi cấu hình và tạo lại `index.html`, chạy `python tools/build.py` tại thư mục gốc của kho mã. Chương trình đọc [thông tin sách](book.json) rồi chạy `lab.py` cho từng cấu hình.

## Thông tin sách

ISBN bản in 978-1-032-50620-3 · ISBN bản điện tử 978-1-003-39932-2 · [DOI 10.1201/9781003399322](https://doi.org/10.1201/9781003399322)

Tên tác giả hoặc chủ biên ở trên thuộc về cuốn sách. Bài thực hành độc lập này dùng dữ liệu mô phỏng, không trích nội dung hay kết quả nghiên cứu từ các chương sách.

[Tất cả bài thực hành](https://kimphuctran.github.io/book-labs/?lang=vi) · [Sách và kỷ yếu hội nghị](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
