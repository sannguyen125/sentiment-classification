# BTL: Phân loại cảm xúc bình luận Điện Máy Xanh

Môn **Phân tích và khai phá dữ liệu văn bản** (PTIT). Phân loại bình luận sản phẩm trên dienmayxanh.com thành 3 nhãn **Tích cực / Trung tính / Tiêu cực**, so sánh Naive Bayes, SVM (BoW, TF-IDF, Word2Vec) với PhoBERT.

Báo cáo: [`reports/BAO_CAO_v1.5_sua.docx`](reports/BAO_CAO_v1.5_sua.docx).

## Cấu trúc thư mục
```
btl-dmx/
├── README.md, requirements.txt
├── reports/     BAO_CAO_v1.5_sua.docx (báo cáo), figures/ (6 hình dùng trong báo cáo)
├── colab/       6 notebook chạy toàn bộ quy trình trên Google Colab
├── src/         mã nguồn: crawl/, clean_label, gold_llm, preprocess, split, pool_llm,
│                features, train_classic, evaluate, data_checks, predict
├── resources/   từ điển viết tắt (teencode.txt), từ dừng, từ luôn giữ
└── models/      mô hình đã huấn luyện (không đưa lên GitHub)
```

## Chạy thử (demo)
```bash
pip install -r requirements.txt
python -m src.predict "máy giặt chạy êm nhưng vắt không khô"
```
Cần thư mục `models/` (TF-IDF + SVM và PhoBERT đã tinh chỉnh). Không có `models/phobert_best` thì chỉ in dự đoán của TF-IDF + SVM.

## Chạy lại toàn bộ quy trình
Dùng 6 notebook trong `colab/` theo thứ tự 01 → 06: thu thập, làm sạch và gán nhãn, tiền xử lý và chia tập, trích chọn đặc trưng và huấn luyện NB/SVM, tinh chỉnh PhoBERT (cần GPU), đánh giá và vẽ biểu đồ. Notebook đọc dữ liệu từ thư mục `BTL_DMX` trên Google Drive của nhóm (file `du_lieu.zip`, không đưa lên GitHub vì chứa dữ liệu thu thập gốc).

Dữ liệu đã xử lý, nhãn và các file kết quả (csv, json) đã được gỡ khỏi repo cho gọn; bản đầy đủ vẫn còn trong lịch sử git, commit `98cd73b`.

## Dữ liệu cá nhân
Không lưu tên, số điện thoại, ảnh đại diện của người bình luận. Mỗi bình luận được định danh bằng mã băm.
