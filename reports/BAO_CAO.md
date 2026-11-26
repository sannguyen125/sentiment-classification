::: {custom-style="CoverSchool"}
HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG

KHOA CÔNG NGHỆ THÔNG TIN I
:::

::: {custom-style="CoverLine"}
——————o0o——————
:::

::: {custom-style="CoverLogo"}
![](template/ptit_logo.png){width=4.2cm}
:::

::: {custom-style="CoverReport"}
BÁO CÁO BÀI TẬP LỚN
:::

::: {custom-style="CoverTitle"}
PHÂN LOẠI CẢM XÚC BÌNH LUẬN SẢN PHẨM TRÊN ĐIỆN MÁY XANH
:::

+----------------------------+----------------------------------------------+
| Môn học:                   | **Phân tích và khai phá dữ liệu văn bản**    |
+----------------------------+----------------------------------------------+
| Giảng viên hướng dẫn:      | **TS. Nguyễn Thị Mai Trang**                 |
+----------------------------+----------------------------------------------+
| Sinh viên thực hiện:       | **Nguyễn Danh Thái - B23DCKH105**            |
+----------------------------+----------------------------------------------+
|                            | **Nguyễn Văn Ngọc San - B23DCKH097**         |
+----------------------------+----------------------------------------------+
|                            | **Nguyễn Duy Tuấn Anh - B23DCKH003**         |
+----------------------------+----------------------------------------------+
|                            | **Vũ Đình Hồng - B23DCKH049**                |
+----------------------------+----------------------------------------------+

::: {custom-style="CoverDate"}
Hà Nội, 11/2026
:::

::: {custom-style="FrontTitle"}
BẢNG PHÂN CHIA CÔNG VIỆC
:::

+-----------+-----------------------------------+-----------------------------+--------------------------------------+---------------+
| STT       | Họ tên                            | Mã sinh viên                | Công việc                            | Mức độ        |
|           |                                   |                             |                                      | đóng góp      |
+===========+===================================+=============================+======================================+===============+
| 1         | Nguyễn Danh Thái                  | B23DCKH105                  | Thu thập dữ liệu                     | 25%           |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Tìm hiểu và tinh chỉnh mô hình       |               |
|           |                                   |                             | PhoBERT                              |               |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Chạy nhiều hạt giống, đo độ dao động |               |
+-----------+-----------------------------------+-----------------------------+--------------------------------------+---------------+
| 2         | Nguyễn Văn Ngọc San               | B23DCKH097                  | Làm sạch dữ liệu                     | 25%           |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Chia tập dữ liệu                     |               |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Đánh giá các mô hình                 |               |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Tổng hợp và viết báo cáo             |               |
+-----------+-----------------------------------+-----------------------------+--------------------------------------+---------------+
| 3         | Nguyễn Duy Tuấn Anh               | B23DCKH003                  | Tiền xử lý văn bản tiếng Việt        | 25%           |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Trích chọn đặc trưng BoW, TF-IDF,    |               |
|           |                                   |                             | Word2Vec                             |               |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Khám phá dữ liệu                     |               |
+-----------+-----------------------------------+-----------------------------+--------------------------------------+---------------+
| 4         | Vũ Đình Hồng                      | B23DCKH049                  | Huấn luyện Naive Bayes và SVM        | 25%           |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Xây dựng hướng dẫn gán nhãn, tổ chức |               |
|           |                                   |                             | gán nhãn                             |               |
|           |                                   |                             |                                      |               |
|           |                                   |                             | Gán nhãn độc lập 100 bình luận       |               |
+-----------+-----------------------------------+-----------------------------+--------------------------------------+---------------+

# 1. Giới thiệu về bài toán

## 1.1 Bối cảnh

Khi mua hàng trên mạng, hầu như ai cũng đọc bình luận của những người mua trước rồi mới quyết định. Với cửa hàng, bình luận cũng là nơi dễ thấy nhất sản phẩm nào hay bị lỗi, khâu giao hàng hay lắp đặt nào đang bị phàn nàn. Tuy nhiên một sản phẩm bán chạy có thể có vài trăm bình luận, cả website thì lên tới hàng nghìn, không ai đọc hết được. Nếu máy tự phân loại được bình luận nào khen, bình luận nào chê thì việc tổng hợp sẽ nhanh hơn nhiều.

Nhóm em chọn dữ liệu từ Điện Máy Xanh (dienmayxanh.com), một chuỗi bán lẻ điện máy lớn ở Việt Nam. Bình luận ở đây chủ yếu nói về máy lạnh, tủ lạnh, máy giặt, nồi cơm điện và các đồ gia dụng khác. Mỗi bình luận có kèm số sao từ 1 đến 5. Số sao có thể dùng làm nhãn, nhưng khi đọc dữ liệu nhóm em thấy nhiều bình luận có số sao không khớp với nội dung, nên nhãn của bài toán được gán theo nội dung người mua viết.

## 1.2 Phát biểu bài toán

Đầu vào là một bình luận tiếng Việt về một sản phẩm trên dienmayxanh.com. Đầu ra là một trong ba nhãn:

- Tích cực (Positive): người viết hài lòng với sản phẩm hoặc với dịch vụ đi kèm như giao hàng, lắp đặt, bảo hành.
- Tiêu cực (Negative): người viết chê, báo lỗi hoặc phàn nàn.
- Trung tính (Neutral): người viết không thể hiện rõ là khen hay chê (ví dụ hỏi thông tin, mới mua chưa dùng), hoặc khen và chê ngang nhau.

Đây là bài toán phân loại văn bản có giám sát với ba lớp, mỗi bình luận chỉ nhận một nhãn.

## 1.3 Khó khăn của bài toán

Khó khăn đầu tiên là cách viết của người mua. Bình luận thường được gõ vội trên điện thoại nên có nhiều từ viết tắt và teencode như "ko", "đc", "sp", nhiều câu không dấu, sai chính tả hoặc chỉ có vài chữ. Thứ hai, tiếng Việt viết cách theo từng âm tiết trong khi nhiều từ có hai, ba âm tiết như "máy giặt", "bảo hành", nên phải tách từ trước khi xử lý. Thứ ba, người mua hay vừa khen vừa chê trong cùng một bình luận, ví dụ "máy giặt chạy êm nhưng vắt không khô". Mô hình phải biết ý nào là chính và phải hiểu được từ phủ định.

Ngoài ra còn có khó khăn về dữ liệu. Số sao không phải lúc nào cũng đúng với nội dung, có nhiều bình luận 3 sao thực ra là chê, thậm chí có bình luận 5 sao nhưng lại báo lỗi. Bình luận trên website phần lớn là 4–5 sao nên lớp Tích cực nhiều hơn hẳn, còn lớp Trung tính rất ít.

## 1.4 Mục tiêu, phạm vi và bố cục báo cáo

Trong bài tập lớn này nhóm em làm đủ các bước của một bài toán phân loại văn bản: tự thu thập dữ liệu, làm sạch và gán nhãn, tiền xử lý tiếng Việt, trích chọn đặc trưng, huấn luyện và đánh giá mô hình. Nhóm em so sánh ba cách trích chọn đặc trưng là túi từ (BoW), TF-IDF và Word2Vec, mỗi cách kết hợp với hai thuật toán Naive Bayes (NB) và SVM, tổng cộng là sáu mô hình. Nhóm em cũng thử thêm PhoBERT, một mô hình đã được huấn luyện sẵn cho tiếng Việt, để xem sáu mô hình trên còn cách bao xa. Các mô hình được đánh giá bằng Accuracy, Precision, Recall, F1 và ma trận nhầm lẫn. Chỉ số dùng để so sánh là macro-F1 vì dữ liệu bị lệch lớp.

Về phạm vi, bài làm chỉ dùng bình luận trên dienmayxanh.com và gán một nhãn cho cả bình luận, không tách riêng từng khía cạnh như chất lượng, giá hay giao hàng.

Báo cáo gồm ba phần. Phần 1 giới thiệu bài toán. Phần 2 trình bày cơ sở lý thuyết của các kỹ thuật được dùng. Phần 3 trình bày thực nghiệm, từ thu thập dữ liệu đến kết quả, phân tích lỗi và kết luận.

# 2. Cơ sở lý thuyết

## 2.1 Quy trình phân loại văn bản

Phân loại văn bản là việc gán cho mỗi văn bản một nhãn trong tập nhãn cho trước, dựa vào nội dung của văn bản đó. Quy trình thường có bốn bước:

1. Tiền xử lý: làm sạch và chuẩn hóa văn bản.
2. Trích chọn đặc trưng: chuyển văn bản thành véc-tơ số.
3. Xây dựng mô hình: huấn luyện thuật toán phân loại trên các véc-tơ đó.
4. Đánh giá: kiểm tra mô hình trên dữ liệu chưa dùng khi huấn luyện.

Một điểm cần chú ý là từ điển của túi từ, trọng số IDF hay mô hình Word2Vec đều phải học trên tập huấn luyện, sau đó mới áp dụng cho các tập còn lại. Nếu học trên cả tập kiểm tra thì mô hình đã được nhìn trước dữ liệu kiểm tra và kết quả sẽ cao hơn thực tế.

## 2.2 Tiền xử lý văn bản tiếng Việt

Bước làm sạch bỏ thẻ HTML, địa chỉ web, email, biểu tượng cảm xúc, ký tự lạ và khoảng trắng thừa, rồi chuyển văn bản về chữ thường. Với tiếng Việt còn phải chuẩn hóa thêm ba chỗ. Thứ nhất là bảng mã. Một chữ có dấu có thể được lưu ở dạng dựng sẵn hoặc dạng tổ hợp trong Unicode, nhìn thì giống nhau nhưng máy tính coi là hai chuỗi khác nhau, nên phải đưa về cùng một dạng (NFC). Thứ hai là vị trí dấu thanh, vì có hai kiểu gõ như "hoà" và "hòa", "thuỷ" và "thủy". Thứ ba là các ký tự lặp để nhấn mạnh như "tốtttt", được rút về "tốt".

Chỉnh sửa từ (word correction) là đưa các cách viết không chuẩn về dạng chuẩn. Trong bình luận thì chủ yếu là từ viết tắt và teencode, ví dụ "ko" thành "không", "đc" thành "được". Cách đơn giản nhất là dùng một từ điển ánh xạ tự soạn. Những từ viết tắt có nhiều nghĩa thì không nên đưa vào từ điển, vì sửa sai còn tệ hơn để nguyên.

Tách từ (tokenization) là chia văn bản thành các đơn vị có nghĩa gọi là token. Trong tiếng Việt, khoảng trắng chỉ ngăn cách các âm tiết chứ không ngăn cách các từ. Nếu tách theo khoảng trắng thì "máy giặt" thành "máy" và "giặt", mất nghĩa của từ ghép. Có hai hướng tách từ. Hướng dựa trên từ điển, ví dụ thuật toán khớp dài nhất, duyệt câu từ trái sang phải và chọn từ dài nhất có trong từ điển. Hướng dựa trên học máy thì mô hình học ranh giới từ từ một kho văn bản đã được tách sẵn. Underthesea và VnCoreNLP đi theo hướng thứ hai. Sau khi tách, các âm tiết của một từ được nối bằng dấu gạch dưới, ví dụ "máy_giặt".

Từ dừng (stop words) là những từ xuất hiện rất nhiều nhưng ít giúp phân biệt các văn bản, như "là", "và", "của", "thì". Bỏ từ dừng giúp giảm số chiều và giảm nhiễu. Tuy nhiên danh sách từ dừng phải chọn theo bài toán. Trong phân tích cảm xúc, các từ phủ định ("không", "chưa"), từ chỉ mức độ ("rất", "quá", "hơi") và từ tương phản ("nhưng", "tuy") thường nằm trong các danh sách từ dừng có sẵn, nhưng chính chúng lại quyết định ý khen chê. Ví dụ nếu bỏ "không" thì "không lạnh" thành "lạnh", nghĩa bị đảo ngược. Vì vậy các từ này phải được giữ lại.

Lấy từ gốc (stemming, lemmatization) cần cho các ngôn ngữ có biến đổi hình thái như tiếng Anh, ví dụ "running", "ran" được đưa về "run". Tiếng Việt là ngôn ngữ đơn lập, từ không đổi dạng, nên không cần bước này.

## 2.3 Trích chọn đặc trưng

### 2.3.1 Túi từ và n-gram

Mô hình túi từ (Bag of Words, BoW) lập một từ điển $V$ gồm các từ có trong tập huấn luyện. Mỗi văn bản được biểu diễn bằng một véc-tơ $|V|$ chiều, phần tử thứ $j$ là số lần từ thứ $j$ xuất hiện trong văn bản. Cách này đơn giản nhưng có hai nhược điểm là không quan tâm đến thứ tự từ và véc-tơ rất thưa, hầu hết các phần tử bằng 0.

Để giữ lại một phần thứ tự từ, có thể dùng thêm n-gram, tức là cụm $n$ từ đứng liền nhau. Với bigram ($n = 2$), các cụm như "không lạnh", "tốt nhưng" trở thành những đặc trưng riêng. Khi dùng n-gram thì từ điển lớn lên rất nhanh, nên thường đặt ngưỡng min_df để bỏ các n-gram chỉ xuất hiện trong quá ít văn bản.

### 2.3.2 TF-IDF và độ tương tự cosine

TF-IDF đo mức độ quan trọng của từ $t$ đối với văn bản $d$ trong một tập gồm $N$ văn bản. Ý tưởng là một từ quan trọng với văn bản nếu nó xuất hiện nhiều trong văn bản đó nhưng ít xuất hiện ở các văn bản khác.

$$\text{tfidf}(t,d) = \text{tf}(t,d) \times \text{idf}(t), \qquad \text{idf}(t) = \ln\frac{1 + N}{1 + \text{df}(t)} + 1$$

Trong đó $\text{df}(t)$ là số văn bản có chứa $t$. Cộng 1 ở tử và mẫu để tránh chia cho 0. Số 1 cộng bên ngoài để từ xuất hiện trong mọi văn bản vẫn có trọng số khác 0. Thành phần tf đơn giản nhất là số lần xuất hiện $f_{t,d}$. Nhóm em dùng dạng logarit $\text{tf}(t,d) = 1 + \ln f_{t,d}$ để một từ bị lặp nhiều lần không lấn át các từ khác. Cuối cùng mỗi véc-tơ văn bản được chuẩn hóa về độ dài 1 (chuẩn L2).

Độ tương tự cosine đo góc giữa hai véc-tơ:

$$\cos(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\lVert \mathbf{a} \rVert \, \lVert \mathbf{b} \rVert}$$

Với véc-tơ TF-IDF đã chuẩn hóa, cosine chính là tích vô hướng, có giá trị từ 0 (hai văn bản không có từ nào chung) đến 1 (hai văn bản giống hệt nhau). Nhóm em dùng độ đo này để tìm các bình luận gần trùng nhau khi làm sạch dữ liệu.

### 2.3.3 Word2Vec Skip-gram

Véc-tơ từ (word embeddings) biểu diễn mỗi từ bằng một véc-tơ số thực vài trăm chiều, sao cho các từ có nghĩa gần nhau thì véc-tơ cũng gần nhau. Word2Vec học các véc-tơ này từ ngữ cảnh của từ và có hai kiến trúc. CBOW dự đoán từ ở giữa dựa vào các từ xung quanh. Skip-gram làm ngược lại, dự đoán các từ xung quanh dựa vào từ ở giữa. Với chuỗi từ $w_1, \dots, w_T$ và cửa sổ $c$, Skip-gram cực đại hóa:

$$\frac{1}{T}\sum_{t=1}^{T}\;\sum_{-c \le j \le c,\, j \ne 0} \log p(w_{t+j} \mid w_t), \qquad p(w_O \mid w_I) = \frac{\exp(\mathbf{u}_{w_O}^{\top}\mathbf{v}_{w_I})}{\sum_{w \in V}\exp(\mathbf{u}_{w}^{\top}\mathbf{v}_{w_I})}$$

Trong đó $\mathbf{v}_w$ và $\mathbf{u}_w$ là véc-tơ đầu vào và véc-tơ đầu ra của từ $w$. Mẫu số phải tính trên cả từ điển nên rất chậm. Thực tế người ta dùng kỹ thuật lấy mẫu âm (negative sampling), mỗi lần chỉ phân biệt cặp từ thật với vài cặp từ ghép ngẫu nhiên. Sau khi huấn luyện, $\mathbf{v}_w$ được dùng làm véc-tơ của từ $w$. Đây là véc-tơ tĩnh, nghĩa là một từ chỉ có một véc-tơ dù đứng trong câu nào.

### 2.3.4 Véc-tơ câu trung bình có trọng số TF-IDF

Word2Vec cho véc-tơ của từng từ, trong khi thuật toán phân loại cần một véc-tơ cho cả bình luận. Cách nhóm em dùng là lấy trung bình véc-tơ của các từ trong bình luận, có trọng số là TF-IDF để từ quan trọng đóng góp nhiều hơn từ phổ biến:

$$\mathbf{s}(D) = \frac{\sum_{w \in D} \text{tfidf}(w, D)\, \mathbf{v}_w}{\sum_{w \in D} \text{tfidf}(w, D)}$$

Từ nào không có trong từ điển của Word2Vec thì bỏ qua. Nếu cả bình luận không còn từ nào thì véc-tơ câu là véc-tơ 0.

## 2.4 Thuật toán phân loại

### 2.4.1 Naive Bayes

Naive Bayes (Bayes đơn giản) dựa trên định lý Bayes, kèm theo giả thiết "ngây thơ" là các đặc trưng $x_1, \dots, x_n$ độc lập với nhau khi đã biết lớp $c$:

$$P(c \mid d) = \frac{P(d \mid c)\, P(c)}{P(d)}, \qquad \hat{y} = \arg\max_{c} \; P(c) \prod_{i=1}^{n} P(x_i \mid c)$$

$P(c)$ là xác suất tiên nghiệm của lớp $c$, $P(c \mid d)$ là xác suất hậu nghiệm. $P(d)$ giống nhau với mọi lớp nên không cần tính khi so sánh. Khi cài đặt, người ta lấy logarit để đổi tích thành tổng, tránh việc nhân nhiều số rất nhỏ với nhau làm kết quả bị tràn về 0.

Multinomial Naive Bayes thường được dùng cho văn bản. Xác suất của từ $t$ trong lớp $c$ được ước lượng có làm mịn:

$$P(t \mid c) = \frac{N_{c,t} + \alpha}{N_c + \alpha\,|V|}$$

Trong đó $N_{c,t}$ là tổng giá trị đặc trưng của từ $t$ trong các văn bản thuộc lớp $c$ (là số đếm nếu dùng BoW, là trọng số nếu dùng TF-IDF) và $N_c = \sum_t N_{c,t}$. Khi $\alpha = 1$ ta có làm mịn Laplace. Nếu không làm mịn thì chỉ cần một từ chưa từng gặp trong lớp $c$ là cả tích bằng 0. Xác suất tiên nghiệm $P(c)$ có thể lấy theo tỷ lệ các lớp trong tập huấn luyện hoặc cho các lớp bằng nhau. Cách thứ hai giúp mô hình đỡ thiên về lớp đông.

Véc-tơ Word2Vec có giá trị liên tục và có thể âm nên không dùng được Multinomial Naive Bayes. Khi đó dùng Gaussian Naive Bayes, giả sử mỗi chiều $x_i$ của lớp $c$ tuân theo phân phối chuẩn với trung bình $\mu_{c,i}$ và phương sai $\sigma^2_{c,i}$ tính từ tập huấn luyện:

$$P(x_i \mid c) = \frac{1}{\sqrt{2\pi\sigma^2_{c,i}}} \exp\!\left(-\frac{(x_i - \mu_{c,i})^2}{2\sigma^2_{c,i}}\right)$$

### 2.4.2 Máy hỗ trợ véc-tơ (SVM)

Xét trường hợp hai lớp. SVM tìm một siêu phẳng $\mathbf{w}^{\top}\mathbf{x} + b = 0$ chia hai lớp sao cho lề là lớn nhất. Lề là khoảng cách từ siêu phẳng đến điểm gần nhất của mỗi lớp, các điểm nằm sát lề được gọi là véc-tơ hỗ trợ. Với nhãn $y_i \in \{-1, +1\}$, lề có độ rộng $2 / \lVert \mathbf{w} \rVert$. Dữ liệu thực tế hiếm khi tách được hoàn toàn, nên SVM lề mềm cho phép một số điểm vi phạm lề thông qua biến bù $\xi_i \ge 0$:

$$\min_{\mathbf{w}, b, \xi} \; \frac{1}{2}\lVert \mathbf{w} \rVert^2 + C \sum_{i} \xi_i \quad \text{với} \quad y_i(\mathbf{w}^{\top}\mathbf{x}_i + b) \ge 1 - \xi_i$$

Tham số $C$ điều chỉnh mức phạt. $C$ lớn thì phạt lỗi nặng, lề hẹp và dễ bị quá khớp. $C$ nhỏ thì lề rộng hơn và chấp nhận một số điểm sai. Khi dữ liệu lệch lớp, có thể đặt $C$ riêng cho từng lớp, tỉ lệ nghịch với số mẫu của lớp, để lỗi trên lớp ít mẫu bị phạt nặng hơn.

Văn bản biểu diễn bằng BoW hay TF-IDF có số chiều rất lớn và thường tách được khá tốt bằng một siêu phẳng, nên chỉ cần SVM tuyến tính. Với dữ liệu không tách được tuyến tính, SVM dùng hàm nhân để đưa dữ liệu lên không gian nhiều chiều hơn. Hàm nhân hay dùng là RBF:

$$K(\mathbf{x}, \mathbf{x}') = \exp\!\left(-\gamma \lVert \mathbf{x} - \mathbf{x}' \rVert^2\right)$$

SVM gốc chỉ phân loại hai lớp. Để dùng cho nhiều lớp có hai cách. Cách một-chống-phần-còn-lại (one-vs-rest) huấn luyện $K$ bộ phân loại, mỗi bộ tách một lớp với tất cả các lớp còn lại, rồi chọn lớp có điểm cao nhất. LinearSVC của scikit-learn dùng cách này. Cách một-chống-một (one-vs-one) huấn luyện $K(K-1)/2$ bộ phân loại cho từng cặp lớp rồi bỏ phiếu. SVC với hàm nhân RBF dùng cách này. Bài toán của nhóm em có ba lớp nên cả hai cách đều cần ba bộ phân loại.

## 2.5 PhoBERT

PhoBERT là mô hình ngôn ngữ cho tiếng Việt, xây dựng trên kiến trúc Transformer. Nhờ cơ chế tự chú ý (self-attention), véc-tơ của mỗi từ được tính dựa trên tất cả các từ khác trong câu. Vì vậy cùng một từ nhưng ở hai câu khác nhau sẽ có véc-tơ khác nhau. Đây là điểm khác so với BoW, TF-IDF và Word2Vec.

Giống như BERT, PhoBERT được tiền huấn luyện trên một lượng lớn văn bản chưa gán nhãn bằng nhiệm vụ che từ: che ngẫu nhiên một số từ trong câu và bắt mô hình đoán lại. Qua nhiệm vụ này mô hình học được kiến thức chung về ngôn ngữ. PhoBERT dùng cách huấn luyện của RoBERTa. Bản phobert-base-v2 mà nhóm em dùng được tiền huấn luyện trên 20GB văn bản Wikipedia và báo điện tử cùng 120GB văn bản web tiếng Việt. PhoBERT làm việc ở mức từ nên văn bản đầu vào phải được tách từ trước bằng RDRSegmenter của VnCoreNLP.

Để dùng cho bài toán phân loại, người ta thêm một lớp phân loại lên trên biểu diễn của token đầu câu, rồi huấn luyện tiếp toàn bộ mô hình trên dữ liệu có nhãn trong vài epoch với tốc độ học nhỏ. Bước này gọi là tinh chỉnh (fine-tune).

## 2.6 Đánh giá mô hình

Dữ liệu có nhãn được chia thành ba tập không trùng nhau. Tập huấn luyện dùng để học tham số. Tập kiểm định dùng để chọn siêu tham số và so sánh các cấu hình. Tập kiểm tra chỉ dùng một lần sau cùng để báo cáo kết quả.

Ma trận nhầm lẫn của bài toán $K$ lớp là một bảng $K \times K$, ô $(i, j)$ là số mẫu có nhãn thật là lớp $i$ và được dự đoán là lớp $j$. Với mỗi lớp $k$, gọi $TP_k$ là số mẫu lớp $k$ được đoán đúng, $FP_k$ là số mẫu lớp khác bị đoán nhầm thành $k$, $FN_k$ là số mẫu lớp $k$ bị đoán thành lớp khác. Các chỉ số được tính như sau:

$$\text{Precision}_k = \frac{TP_k}{TP_k + FP_k}, \qquad \text{Recall}_k = \frac{TP_k}{TP_k + FN_k}, \qquad F1_k = \frac{2\,\text{Precision}_k\,\text{Recall}_k}{\text{Precision}_k + \text{Recall}_k}$$

$$\text{Accuracy} = \frac{1}{n}\sum_{k=1}^{K} TP_k, \qquad \text{macro-F1} = \frac{1}{K}\sum_{k=1}^{K} F1_k$$

Trong đó $n$ là tổng số mẫu. Precision cho biết trong các mẫu được đoán là lớp $k$ thì bao nhiêu phần là đúng. Recall cho biết mô hình tìm ra được bao nhiêu phần số mẫu của lớp $k$. F1 là trung bình điều hòa của Precision và Recall.

Khi dữ liệu lệch lớp thì Accuracy dễ gây hiểu nhầm. Một mô hình lúc nào cũng đoán lớp đông nhất vẫn có Accuracy bằng tỷ lệ của lớp đó, dù nó không nhận ra được mẫu nào của các lớp khác. Macro-F1 lấy trung bình cộng F1 của các lớp, nên lớp ít mẫu như Trung tính cũng được tính ngang với lớp đông. Do đó nhóm em dùng macro-F1 làm chỉ số chính, kể cả khi chọn siêu tham số.

# 3. Thực nghiệm và kết quả

## 3.1 Môi trường và công cụ

Toàn bộ bài làm được viết bằng Python. Các thư viện chính gồm:

- Playwright: điều khiển trình duyệt để thu thập dữ liệu.
- pandas: xử lý dữ liệu dạng bảng.
- Underthesea: tách từ cho các mô hình dùng BoW, TF-IDF và Word2Vec.
- scikit-learn: BoW, TF-IDF, Naive Bayes, SVM và các chỉ số đánh giá.
- gensim: huấn luyện Word2Vec.
- VnCoreNLP (RDRSegmenter), PyTorch và transformers: tinh chỉnh PhoBERT.
- matplotlib: vẽ biểu đồ.

Các mô hình Naive Bayes và SVM chạy trên CPU. PhoBERT được tinh chỉnh trên GPU NVIDIA GeForce RTX 3060 của laptop. Những bước có yếu tố ngẫu nhiên đều đặt hạt giống (seed) là 42 để chạy lại vẫn ra cùng kết quả. Riêng PhoBERT nhóm em chạy thêm hai hạt giống khác để xem kết quả dao động nhiều hay ít.

## 3.2 Thu thập dữ liệu

Nhóm em không tìm được bộ dữ liệu công khai nào ghi rõ là lấy từ Điện Máy Xanh nên tự thu thập. Trước khi thu thập, nhóm em kiểm tra tệp robots.txt của website. Tệp này cho phép truy cập trang sản phẩm và trang đánh giá, còn các đường dẫn và ngành hàng bị chặn thì nhóm em bỏ qua. Danh sách sản phẩm được lấy từ sơ đồ trang (sitemap). Sau khi bỏ các ngành hàng bị chặn còn 14.841 trang sản phẩm thuộc 195 ngành hàng.

Trang đánh giá của Điện Máy Xanh tải bình luận bằng JavaScript, nên nhóm em dùng Playwright để mở trang như một trình duyệt thật, bấm vào bộ lọc số sao và bấm chuyển trang giống như người dùng. Chương trình chỉ chạy một luồng, giữa hai lần tải trang thì nghỉ ngẫu nhiên 2–4 giây, và lưu lại các trang đã tải để không phải tải lại. Nhóm em không lưu họ tên, số điện thoại hay ảnh đại diện của người bình luận. Nếu trong nội dung bình luận có số điện thoại thì số đó được che đi ngay lúc thu thập.

Bình luận 4–5 sao chiếm phần lớn và rất ít sản phẩm có điểm trung bình thấp, nên nếu lấy ngẫu nhiên thì sẽ có rất ít bình luận chê. Vì vậy nhóm em chủ động chọn sản phẩm và giới hạn số bình luận theo từng mức sao. Trong mỗi ngành hàng, nhóm em lấy xen kẽ sản phẩm bán chạy nhất và sản phẩm có điểm đánh giá thấp nhất. Với mỗi sản phẩm, nhóm em lấy toàn bộ bình luận 1–3 sao, tối đa 60 bình luận 4 sao và 100 bình luận 5 sao, tổng không quá 300 bình luận. Kết quả thu được 9.481 bình luận của 72 sản phẩm (45 sản phẩm bán chạy, 27 sản phẩm điểm thấp) thuộc 19 ngành hàng (Hình 3.1). Do cách lấy này, tỷ lệ các mức sao trong dữ liệu của nhóm em không giống tỷ lệ thật trên website.

![Hình 3.1. Số bình luận theo ngành hàng sau khi làm sạch](../results/figures/report_categories.png){width=11cm}

## 3.3 Làm sạch và gán nhãn

### 3.3.1 Làm sạch dữ liệu

Dữ liệu thô được lọc lần lượt qua các bước trong Bảng 3.1. Bước loại nhiều nhất là bỏ các bình luận dưới 3 từ như "tốt", "ok", vì chúng quá ngắn. Tiếp theo nhóm em bỏ các bình luận trùng nhau hoàn toàn. Với các bình luận gần trùng, nhóm em biểu diễn mỗi bình luận bằng véc-tơ TF-IDF, cặp nào có độ tương tự cosine lớn hơn 0,9 thì chỉ giữ lại một bình luận. Trong số các cặp gần trùng có 75 cặp mà hai bình luận có số sao khác nhau. Đây là dấu hiệu đầu tiên cho thấy số sao không ổn định so với nội dung. Việc bỏ trùng được làm trên toàn bộ dữ liệu trước khi tách tập kiểm tra, nên không có bình luận nào ở tập kiểm tra gần trùng với bình luận ở tập huấn luyện.

: Bảng 3.1. Các bước làm sạch dữ liệu

| Bước | Số bình luận bị loại | Số bình luận còn lại |
|--------------------------------------------------------|---------------------:|---------------------:|
| Dữ liệu thô | | 9.481 |
| Bỏ bình luận rỗng | 17 | 9.464 |
| Bỏ bình luận dưới 3 từ | 1.976 | 7.488 |
| Bỏ bình luận không phải tiếng Việt | 3 | 7.485 |
| Bỏ phản hồi của nhân viên cửa hàng | 0 | 7.485 |
| Bỏ bình luận trùng y hệt | 690 | 6.795 |
| Bỏ bình luận gần trùng (cosine > 0,9) | 255 | 6.540 |

Sau khi làm sạch còn 6.540 bình luận, trung vị là 13 từ một bình luận. Trong đó có 1.057 bình luận 1 sao, 612 bình luận 2 sao, 1.068 bình luận 3 sao, 1.306 bình luận 4 sao và 2.497 bình luận 5 sao.

### 3.3.2 Gán nhãn

Cách gán nhãn nhanh nhất là theo số sao: 1–2 sao là Tiêu cực, 3 sao là Trung tính, 4–5 sao là Tích cực. Tuy nhiên số sao nhiều khi không khớp với nội dung, nên ngay từ đầu nhóm em xác định tập kiểm tra phải được gán nhãn theo nội dung bình luận.

Tập kiểm tra gồm 500 bình luận, lấy ngẫu nhiên theo từng mức sao: 100 bình luận 1 sao, 70 bình luận 2 sao, 150 bình luận 3 sao, 80 bình luận 4 sao và 100 bình luận 5 sao. Mỗi sản phẩm lấy không quá 15 bình luận, tổng cộng có 71 sản phẩm. Nhóm em cố ý lấy nhiều bình luận sao thấp để lớp Tiêu cực và Trung tính có đủ mẫu khi đánh giá.

Để việc gán nhãn được thống nhất, nhóm em viết một bản hướng dẫn gán nhãn gồm định nghĩa ba nhãn, 9 quy tắc cho các trường hợp khó và 10 ví dụ lấy ngoài tập kiểm tra. Một số quy tắc chính:

- Vừa khen vừa chê thì gán theo ý nặng hơn, nếu hai bên ngang nhau thì là Trung tính.
- Hỏi thông tin là Trung tính, nhưng hỏi vì đang gặp sự cố thì là Tiêu cực.
- Câu mỉa mai thì gán theo nghĩa thật.

Việc gán nhãn được thực hiện bằng một mô hình ngôn ngữ lớn, làm theo đúng bản hướng dẫn này. Mô hình chỉ được đưa nội dung bình luận, không được biết số sao. Mỗi lần mô hình xử lý 50 bình luận, với mỗi bình luận ghi lại nhãn, lý do và mức độ chắc chắn (cao hoặc thấp). Ở tập kiểm tra có 191 bình luận cần xem lại, là những bình luận mà nhãn của mô hình khác với nhãn theo số sao hoặc mô hình ghi là chưa chắc chắn. Trong số này nhóm em đọc kỹ từng câu 2 trường hợp và đều giữ nguyên nhãn. 189 trường hợp còn lại nhóm em chấp nhận nhãn của mô hình, không duyệt từng câu.

Để kiểm tra nhãn của mô hình có tin được không, một thành viên trong nhóm tự gán nhãn 100 bình luận của tập kiểm tra mà không xem nhãn của mô hình. Kết quả hai bên giống nhau ở 88 bình luận (88%), hệ số kappa của Cohen là 0,798. Hệ số này đo mức độ giống nhau giữa hai bên gán nhãn sau khi đã trừ đi phần giống nhau do ngẫu nhiên, bằng 1 nghĩa là hai bên gán giống nhau hoàn toàn.

So sánh hai cách gán nhãn trên tập kiểm tra, có 31,2% bình luận mà nhãn theo số sao khác nhãn theo nội dung. Ở mức 1 sao, 2 sao và 5 sao tỷ lệ lệch thấp (lần lượt là 0,0%, 2,9% và 4,0%), nhưng ở 4 sao là 31,3% và ở 3 sao lên tới 83,3%. Trong 150 bình luận 3 sao có đến 112 bình luận là Tiêu cực, chỉ có 25 bình luận Trung tính và 13 bình luận Tích cực. Nghĩa là người mua chấm 3 sao phần lớn là để chê.

Lúc đầu nhóm em vẫn dùng nhãn theo số sao cho tập huấn luyện và tập kiểm định. Khi đó các mô hình cho kết quả trên tập kiểm tra thấp hơn hẳn trên tập kiểm định (Bảng 3.7). Vì vậy nhóm em quyết định gán lại nhãn theo nội dung cho cả hai tập này, vẫn bằng mô hình ngôn ngữ và bản hướng dẫn như trên. Hai tập có 6.024 bình luận và nhóm em không duyệt lại các nhãn này. Trong đó có 886 bình luận mô hình ghi là chưa chắc chắn. Kết quả ở Hình 3.2 cũng giống như ở tập kiểm tra: có 20,9% bình luận bị đổi nhãn, mức 3 sao lệch 81,7% (74% là Tiêu cực), mức 4 sao lệch 29,4%.

![Hình 3.2. Nhãn theo nội dung ở từng mức sao (tập huấn luyện và tập kiểm định)](../results/figures/report_label_by_star.png){width=12.5cm}

Bảng 3.2 là phân bố nhãn của ba tập (cách chia tập được trình bày ở mục 3.5). Lớp Trung tính chỉ chiếm 7,2–9,4% ở cả ba tập, ít hơn nhiều so với 15,2% nếu gán theo số sao. Tập kiểm tra có tỷ lệ Tiêu cực cao hơn hai tập kia vì được lấy nhiều bình luận sao thấp.

: Bảng 3.2. Phân bố nhãn theo nội dung của ba tập dữ liệu

| Tập dữ liệu | Số bình luận | Tiêu cực | Trung tính | Tích cực |
|------------------------------------|-------------:|----------------:|---------------:|----------------:|
| Tập huấn luyện | 5.120 | 2.024 (39,5%) | 400 (7,8%) | 2.696 (52,7%) |
| Tập kiểm định | 904 | 343 (37,9%) | 65 (7,2%) | 496 (54,9%) |
| Tập kiểm tra | 500 | 289 (57,8%) | 47 (9,4%) | 164 (32,8%) |
| Huấn luyện và kiểm định, nếu gán theo số sao | 6.024 | 24,9% | 15,2% | 59,9% |

## 3.4 Tiền xử lý

Văn bản dùng cho BoW, TF-IDF và Word2Vec được xử lý qua sáu bước:

1. Làm sạch: bỏ thẻ HTML, địa chỉ web, email, biểu tượng cảm xúc, ký tự lạ; tách dấu câu viết dính vào chữ.
2. Chuẩn hóa: đưa về Unicode NFC, thống nhất vị trí dấu thanh, rút gọn ký tự lặp.
3. Chuyển về chữ thường.
4. Chỉnh sửa từ bằng từ điển viết tắt và teencode do nhóm em tự soạn, gồm 65 mục, ví dụ "ko", "k" thành "không"; "đc", "dc" thành "được"; "sp" thành "sản phẩm"; "mn" thành "mọi người". Từ "kh" không được đưa vào từ điển vì có thể là "không" hoặc "khách hàng".
5. Tách từ bằng Underthesea.
6. Bỏ dấu câu, số, ký tự đứng một mình và từ dừng. Danh sách từ dừng do nhóm em soạn gồm 111 từ. Bên cạnh đó có một danh sách 39 từ luôn được giữ lại, chủ yếu là từ phủ định, từ chỉ mức độ và từ tương phản như "không", "chưa", "rất", "quá", "hơi", "nhưng", "tuy", "bị", "được".

Văn bản dùng cho PhoBERT chỉ qua các bước làm sạch, chuẩn hóa, chỉnh sửa từ và tách từ. Nhóm em giữ nguyên chữ hoa, dấu câu và từ dừng vì PhoBERT được tiền huấn luyện trên văn bản tự nhiên. Tất cả các bước trên xử lý từng bình luận riêng lẻ, không học gì từ dữ liệu, nên dùng chung cho cả ba tập mà không lo rò rỉ dữ liệu.

Trên 6.540 bình luận, từ điển viết tắt đã sửa 3.745 lượt trong 2.057 bình luận. Sau khi tách từ, 23,5% token là từ có nhiều âm tiết. Bước bỏ từ dừng loại 22,5% số token, độ dài trung bình của bình luận giảm từ 19,1 xuống 14,8 token. Bảng 3.3 là hai ví dụ. Có thể thấy "ko", "đc", "mn" đã được sửa, các từ "không" vẫn được giữ, còn "như", "để", "và", "nha" bị bỏ.

: Bảng 3.3. Ví dụ văn bản trước và sau tiền xử lý

| Bình luận gốc | Sau tiền xử lý |
|--------------------------------------------------|--------------------------------------------------|
| Ko đc như kỳ vọng, ko nhớ để hút bụi và lau hết nhà. Còn luẩn quẩn, lơ ngơ. | không được kỳ_vọng không nhớ hút bụi lau hết nhà còn luẩn_quẩn lơ_ngơ |
| Dùng ổn lắm nha mn. Lọc bụi vải tốt, quần áo lúc nào cũng thơm tho. Nhân viên giao hàng thân thiện, nhiệt tình. | dùng ổn lắm mọi người lọc bụi vải tốt quần_áo lúc_nào cũng thơm_tho nhân_viên giao hàng thân_thiện nhiệt_tình |

Để xem việc giữ lại từ phủ định và từ chỉ mức độ có hợp lý không, nhóm em tìm các n-gram đặc trưng của từng lớp trên tập huấn luyện, tức là những n-gram có TF-IDF trung bình trong lớp đó cao hơn hẳn hai lớp còn lại (Hình 3.3). Lớp Tiêu cực nổi lên các từ về sự cố và bảo hành như "bảo_hành", "bị", "kêu", "lỗi", "tệ". Lớp Trung tính có "tạm", "tạm ổn", "bình_thường" và cụm "tốt nhưng". Lớp Tích cực có "tốt", "ok", "rất tốt", "chạy êm". Các từ "không", "chưa", "nhưng", "rất", "quá", "bị" đều xuất hiện trong hình. Nếu bỏ chúng theo các danh sách từ dừng thông thường thì sẽ mất nhiều thông tin.

![Hình 3.3. Mười hai n-gram đặc trưng nhất của mỗi lớp trên tập huấn luyện](../results/figures/report_top_terms.png){width=15cm}

## 3.5 Trích chọn đặc trưng và huấn luyện

Sau khi tách 500 bình luận làm tập kiểm tra, còn lại 6.040 bình luận. Nhóm em chia ngẫu nhiên số này thành tập huấn luyện (85%) và tập kiểm định (15%), giữ tỷ lệ các mức sao ở hai tập như nhau. Sau đó nhóm em phát hiện có 16 bình luận (14 ở tập huấn luyện, 2 ở tập kiểm định) mà sau tiền xử lý giống hệt một câu trong tập kiểm tra, thường là câu ngắn như "hài lòng sản phẩm". Các bình luận này bị loại để không trùng với tập kiểm tra. Cuối cùng tập huấn luyện có 5.120 bình luận và tập kiểm định có 904 bình luận.

Cả ba cách trích chọn đặc trưng đều chỉ học trên tập huấn luyện:

- BoW: đếm từ đơn, hoặc từ đơn và bigram.
- TF-IDF: dùng từ đơn và bigram, tf dạng logarit, idf có làm mịn, chuẩn hóa L2.
- Word2Vec: Skip-gram 200 chiều, cửa sổ 5 từ, bỏ các từ xuất hiện dưới 2 lần, huấn luyện 20 vòng. Véc-tơ câu là trung bình có trọng số TF-IDF của các véc-tơ từ, ở bước này dùng TF-IDF từ đơn với tf thô.

Về thuật toán, với BoW và TF-IDF nhóm em dùng Multinomial Naive Bayes và SVM tuyến tính (LinearSVC). Với véc-tơ Word2Vec nhóm em dùng Gaussian Naive Bayes và SVM hàm nhân RBF, trước khi đưa vào SVM thì véc-tơ được chuẩn hóa về trung bình 0, phương sai 1. Để xử lý lệch lớp, SVM được đặt trọng số lớp tỉ lệ nghịch với số mẫu, còn Naive Bayes thì thử cả hai cách lấy xác suất tiên nghiệm. Mỗi mô hình được thử với một số giá trị siêu tham số, huấn luyện trên tập huấn luyện và chọn giá trị cho macro-F1 cao nhất trên tập kiểm định (Bảng 3.4). Để có mốc so sánh, nhóm em thêm một mô hình đơn giản lúc nào cũng đoán lớp đông nhất của tập huấn luyện (Tích cực).

: Bảng 3.4. Các giá trị siêu tham số được thử và giá trị được chọn theo macro-F1 trên tập kiểm định

| Mô hình | Các giá trị thử | Được chọn |
|----------------|--------------------------------------------------|----------------------------------|
| BoW + NB | n-gram (1,1) hoặc (1,2); min_df ∈ {1, 2}; α ∈ {0,1; 0,3; 0,5; 1,0}; tiên nghiệm theo dữ liệu hoặc bằng nhau | (1,2); min_df = 2; α = 1,0; tiên nghiệm bằng nhau |
| BoW + SVM | n-gram và min_df như trên; C ∈ {0,003; 0,01; 0,03; 0,1; 0,3; 1,0} | (1,2); min_df = 2; C = 0,01 |
| TF-IDF + NB | n-gram (1,2); min_df ∈ {1, 2, 3, 5}; α và tiên nghiệm như BoW + NB | min_df = 2; α = 0,1; tiên nghiệm bằng nhau |
| TF-IDF + SVM | min_df như trên; C như BoW + SVM | min_df = 5; C = 0,1 |
| Word2Vec + NB | hệ số làm mịn phương sai ∈ {10⁻⁹; 10⁻⁶; 10⁻³}; tiên nghiệm như trên | 10⁻⁹; tiên nghiệm theo dữ liệu |
| Word2Vec + SVM | C ∈ {0,1; 0,3; 1; 3; 10}; γ tự động theo phương sai dữ liệu | C = 0,3 |

Với PhoBERT, nhóm em tinh chỉnh mô hình vinai/phobert-base-v2. Văn bản được tách từ lại bằng RDRSegmenter và cắt ở 128 token (chỉ có 1,5% bình luận của tập huấn luyện dài hơn mức này). Mô hình được huấn luyện 4 epoch, kích thước lô 16, tốc độ học $2 \cdot 10^{-5}$, bộ tối ưu AdamW với suy giảm trọng số 0,01. Tốc độ học tăng dần trong 10% số bước đầu rồi giảm tuyến tính. Hàm mất mát là cross-entropy có trọng số lớp $w_k = n / (K \cdot n_k)$, trong đó $n$ là số bình luận của tập huấn luyện, $K = 3$ và $n_k$ là số bình luận của lớp $k$. Trọng số tính ra là 0,843 cho Tiêu cực, 4,267 cho Trung tính và 0,633 cho Tích cực.

Sau mỗi epoch nhóm em tính macro-F1 trên tập kiểm định. Giá trị cao nhất là 0,875 ở epoch 2 nên nhóm em giữ lại mô hình của epoch này. Khi chạy lại với hai hạt giống khác, macro-F1 kiểm định tốt nhất là 0,869 và 0,898. Trung bình ba lần chạy là 0,881, độ lệch chuẩn 0,015.

## 3.6 Kết quả

### 3.6.1 Kết quả chung

Bảng 3.5 là kết quả của các mô hình trên tập kiểm tra, cột cuối là macro-F1 trên tập kiểm định. Precision và Recall trong bảng là giá trị trung bình của ba lớp (macro). Hình 3.4 vẽ macro-F1 của các mô hình trên hai tập. Mô hình luôn đoán Tích cực chỉ đạt Accuracy 0,328 và macro-F1 0,165. Tất cả các mô hình còn lại đều cao hơn mốc này rất nhiều.

: Bảng 3.5. Kết quả trên tập kiểm tra (500 bình luận)

| Mô hình | Accuracy | Precision | Recall | Macro-F1 | F1 Trung tính | Macro-F1 kiểm định |
|----------------------|--------------:|--------------:|-----------:|------------:|-------------:|---------------:|
| Luôn đoán lớp đông nhất | 0,328 | 0,109 | 0,333 | 0,165 | 0,000 | 0,236 |
| BoW + NB | 0,852 | 0,752 | 0,703 | 0,711 | 0,366 | 0,756 |
| BoW + SVM | 0,862 | 0,772 | 0,756 | 0,760 | 0,500 | 0,786 |
| TF-IDF + NB | 0,878 | 0,788 | 0,815 | 0,799 | 0,571 | 0,776 |
| TF-IDF + SVM | 0,890 | 0,843 | 0,783 | 0,804 | 0,590 | 0,791 |
| Word2Vec + NB | 0,720 | 0,634 | 0,646 | 0,623 | 0,301 | 0,665 |
| Word2Vec + SVM | 0,812 | 0,709 | 0,748 | 0,718 | 0,425 | 0,735 |
| PhoBERT | 0,948 | 0,883 | 0,932 | 0,902 | 0,771 | 0,875 |

![Hình 3.4. Macro-F1 của các mô hình trên tập kiểm định và tập kiểm tra](../results/figures/report_macro_f1.png){width=12.5cm}

### 3.6.2 So sánh các phương pháp trích chọn đặc trưng và các thuật toán

Bảng 3.6 xếp lại macro-F1 trên tập kiểm tra của sáu mô hình theo đặc trưng và thuật toán để dễ so sánh.

: Bảng 3.6. Macro-F1 trên tập kiểm tra theo đặc trưng và thuật toán

| Đặc trưng | Naive Bayes | SVM |
|----------------------|--------------------:|--------------------:|
| BoW | 0,711 | 0,760 |
| TF-IDF | 0,799 | 0,804 |
| Word2Vec | 0,623 | 0,718 |

Về đặc trưng, TF-IDF cho kết quả tốt nhất với cả hai thuật toán (0,799 với NB và 0,804 với SVM). TF-IDF hơn BoW vì nó giảm trọng số của những từ có mặt ở rất nhiều bình luận như "máy", "mua", "dùng", và tf dạng logarit làm giảm ảnh hưởng của từ bị lặp. Word2Vec cho kết quả thấp nhất (0,623 và 0,718). Nhóm em nghĩ có hai lý do. Một là Word2Vec chỉ được huấn luyện trên 5.120 bình luận ngắn, quá ít để học được véc-tơ từ tốt. Hai là khi lấy trung bình, véc-tơ của "không" bị trộn chung với véc-tơ của "lạnh" nên mất ý phủ định, trong khi phủ định lại rất quan trọng với bài toán này.

Về thuật toán, SVM tốt hơn NB khi dùng BoW (0,760 so với 0,711) và tốt hơn nhiều khi dùng Word2Vec (0,718 so với 0,623). Với Word2Vec, các chiều của véc-tơ phụ thuộc lẫn nhau, trái với giả thiết độc lập của Naive Bayes, nên theo nhóm em đây là lý do Gaussian NB cho kết quả kém. Riêng với TF-IDF thì hai thuật toán gần như bằng nhau, chỉ chênh 0,005. Khi chấm lại trên 100 bình luận do thành viên gán nhãn (mục 3.6.5), TF-IDF + NB (0,770) còn cao hơn TF-IDF + SVM (0,705). Do đó nhóm em chỉ kết luận TF-IDF là cách trích chọn đặc trưng tốt nhất trong ba cách, còn giữa NB và SVM trên TF-IDF thì chưa nói được thuật toán nào hơn. Ở các phần sau, nhóm em lấy TF-IDF + SVM để so sánh với PhoBERT vì mô hình này có macro-F1 kiểm định cao nhất trong sáu mô hình (0,791).

PhoBERT đạt macro-F1 0,902 và Accuracy 0,948, cao hơn TF-IDF + SVM khoảng 0,1. Chênh lệch lớn nhất nằm ở lớp Trung tính, là lớp khó nhất với mọi mô hình: F1 của PhoBERT là 0,771 còn của TF-IDF + SVM là 0,590. Hình 3.5 là ma trận nhầm lẫn của hai mô hình. TF-IDF + SVM chỉ đoán đúng 23 trong 47 bình luận Trung tính (Recall 0,489), 15 bình luận bị đoán thành Tiêu cực và 9 bình luận thành Tích cực. PhoBERT đoán đúng 42 bình luận (Recall 0,894). Tuy nhiên PhoBERT lại đoán nhầm 11 bình luận Tiêu cực và 9 bình luận Tích cực thành Trung tính, nên Precision của lớp này chỉ đạt 0,677. Với hai lớp Tiêu cực và Tích cực, cả hai mô hình đều đúng trên 90%.

![Hình 3.5. Ma trận nhầm lẫn trên tập kiểm tra (số bình luận và tỷ lệ theo hàng)](../results/figures/report_confusion.png){width=15cm}

Có một điểm nhóm em để ý là với TF-IDF và PhoBERT, macro-F1 trên tập kiểm tra lại cao hơn trên tập kiểm định một chút. Hai tập này có tỷ lệ nhãn khác nhau (Tiêu cực chiếm 57,8% ở tập kiểm tra nhưng chỉ 37,9% ở tập kiểm định), và tập kiểm tra chỉ có 47 bình luận Trung tính nên F1 của lớp này dễ thay đổi. Vì vậy không nên so sánh trực tiếp hai con số này. Tập kiểm tra cũng không có bình luận nào trùng với tập huấn luyện (mục 3.3.1 và 3.5), nên đây không phải do rò rỉ dữ liệu.

### 3.6.3 Có và không bỏ từ dừng

Nhóm em thử thêm mô hình TF-IDF + SVM trên văn bản không bỏ từ dừng, siêu tham số cũng được chọn lại trên tập kiểm định. Macro-F1 kiểm định gần như không đổi: 0,793 khi không bỏ và 0,791 khi bỏ từ dừng. Điều này cũng dễ hiểu vì danh sách từ dừng của nhóm em đã giữ lại các từ mang ý khen chê, phần bị bỏ chủ yếu là đại từ và hư từ. Trên tập kiểm tra, mô hình không bỏ từ dừng đạt 0,812. Con số này chỉ để tham khảo vì nhóm em không dùng tập kiểm tra để chọn mô hình.

### 3.6.4 Nhãn theo số sao và nhãn theo nội dung

Bảng 3.7 so sánh kết quả khi huấn luyện bằng hai loại nhãn. Trong cả hai trường hợp, tập kiểm tra đều dùng nhãn theo nội dung. Khi huấn luyện bằng nhãn theo số sao, macro-F1 giảm mạnh từ tập kiểm định (lúc này cũng chấm bằng nhãn theo số sao) sang tập kiểm tra, ví dụ PhoBERT giảm từ 0,781 xuống 0,632. Khi chuyển sang nhãn theo nội dung thì không còn hiện tượng này, và macro-F1 trên tập kiểm tra của ba mô hình tăng thêm từ 0,17 đến 0,27. Giữa hai lần chạy nhóm em có sửa từ điển viết tắt và loại 16 bình luận trùng với tập kiểm tra, nên mức tăng này có thể không hoàn toàn do đổi nhãn.

: Bảng 3.7. Macro-F1 khi huấn luyện bằng nhãn theo số sao và nhãn theo nội dung

| Mô hình | Theo số sao: kiểm định | Theo số sao: kiểm tra | Theo nội dung: kiểm định | Theo nội dung: kiểm tra |
|----------------------|------------------:|------------------:|------------------:|------------------:|
| TF-IDF + NB | 0,738 | 0,633 | 0,776 | 0,799 |
| TF-IDF + SVM | 0,723 | 0,626 | 0,791 | 0,804 |
| PhoBERT | 0,781 | 0,632 | 0,875 | 0,902 |

### 3.6.5 Chấm lại bằng nhãn do thành viên gán

Nhãn của tập kiểm tra do mô hình ngôn ngữ gán, nên nhóm em muốn biết kết quả có thay đổi không nếu chấm bằng nhãn của người. Nhóm em lấy 100 bình luận mà một thành viên đã tự gán nhãn (mục 3.3.2) rồi tính lại Accuracy và macro-F1 của các mô hình theo nhãn này (Bảng 3.8). Dòng cuối của bảng là nhãn của tập kiểm tra so với nhãn của thành viên, dùng làm mốc.

: Bảng 3.8. Kết quả khi chấm bằng nhãn của thành viên trên 100 bình luận

| Mô hình | Macro-F1 trên tập kiểm tra | Accuracy theo nhãn thành viên | Macro-F1 theo nhãn thành viên |
|--------------------------------|------------------:|------------------:|------------------:|
| BoW + NB | 0,711 | 0,800 | 0,642 |
| BoW + SVM | 0,760 | 0,760 | 0,631 |
| TF-IDF + NB | 0,799 | 0,860 | 0,770 |
| TF-IDF + SVM | 0,804 | 0,800 | 0,705 |
| Word2Vec + NB | 0,623 | 0,710 | 0,644 |
| Word2Vec + SVM | 0,718 | 0,750 | 0,655 |
| PhoBERT | 0,902 | 0,890 | 0,850 |
| Nhãn tập kiểm tra so với nhãn thành viên (mốc) | | 0,880 | 0,818 |

PhoBERT vẫn đứng đầu với macro-F1 0,850, cao hơn cả mốc 0,818. Các mô hình còn lại hầu hết có macro-F1 thấp hơn so với khi chấm trên cả tập kiểm tra, ví dụ TF-IDF + SVM giảm từ 0,804 xuống 0,705. Thứ tự giữa các mô hình NB và SVM cũng thay đổi, TF-IDF + NB (0,770) vượt lên trên TF-IDF + SVM. Có thể các mô hình đã phần nào học theo cách gán nhãn của mô hình ngôn ngữ, nên khi chấm bằng nhãn của người thì điểm thấp hơn. Tuy nhiên ở đây chỉ có 100 bình luận, nên nhóm em chỉ coi đây là kết quả tham khảo thêm, không dùng để xếp hạng các mô hình.

## 3.7 Phân tích lỗi

### 3.7.1 Thống kê các bình luận đoán sai

Trên 500 bình luận của tập kiểm tra, TF-IDF + SVM đoán sai 55 bình luận còn PhoBERT đoán sai 26 bình luận. Có 12 bình luận cả hai mô hình cùng sai, 43 bình luận chỉ TF-IDF + SVM sai và 14 bình luận chỉ PhoBERT sai. Bảng 3.9 thống kê số bình luận đoán sai theo số sao.

: Bảng 3.9. Số bình luận đoán sai theo số sao trên tập kiểm tra

| Số sao | Số bình luận | TF-IDF + SVM đoán sai | PhoBERT đoán sai |
|----------------|------------------:|------------------:|------------------:|
| 1 sao | 100 | 1 | 0 |
| 2 sao | 70 | 5 | 1 |
| 3 sao | 150 | 28 | 16 |
| 4 sao | 80 | 16 | 5 |
| 5 sao | 100 | 5 | 4 |
| Tổng | 500 | 55 | 26 |

Cả hai mô hình sai nhiều nhất ở 3 sao và 4 sao. Đây là hai mức sao mà người mua hay vừa khen vừa chê, cũng là hai mức có số sao lệch với nội dung nhiều nhất (mục 3.3.2). Ở 1 sao và 5 sao, bình luận thường chê hẳn hoặc khen hẳn nên mô hình ít sai.

Hai mô hình cũng sai theo kiểu khác nhau. Theo ma trận nhầm lẫn ở Hình 3.5, TF-IDF + SVM sai nhiều nhất ở lớp Trung tính (24 trong 47 bình luận). Ngoài ra mô hình này còn đoán 14 bình luận Tiêu cực thành Tích cực và 9 bình luận Tích cực thành Tiêu cực, tức là đoán ngược hẳn ý của người viết. PhoBERT gần như không đoán ngược như vậy (chỉ 1 bình luận). Lỗi của PhoBERT chủ yếu là đoán thành Trung tính: 20 trong 26 lỗi là bình luận Tiêu cực hoặc Tích cực bị đoán là Trung tính.

### 3.7.2 Các nhóm lỗi

Để hiểu rõ hơn vì sao mô hình đoán sai, nhóm em lấy ngẫu nhiên 15 bình luận đoán sai của mỗi mô hình, tổng cộng 30 bình luận, trong đó có 6 bình luận cả hai mô hình cùng sai. Các bình luận này được chia thành các nhóm theo nguyên nhân gây lỗi (Bảng 3.10). Bảng 3.11 liệt kê đầy đủ 30 bình luận, kèm nhãn đúng và dự đoán của hai mô hình.

: Bảng 3.10. Số bình luận đoán sai theo nhóm lỗi (30 bình luận được chọn)

| Nhóm lỗi | TF-IDF + SVM | PhoBERT | Tổng |
|----------------------------------------------------|-------------:|-------------:|-------------:|
| Khen chê lẫn lộn | 7 | 7 | 14 |
| Phủ định | 4 | 0 | 4 |
| Câu cụt, viết tắt | 1 | 2 | 3 |
| Chê bị đoán là Tích cực | 2 | 1 | 3 |
| Chê bị đoán là Trung tính | 0 | 1 | 1 |
| Câu hỏi thông tin | 1 | 0 | 1 |
| Câu hỏi vì gặp sự cố | 0 | 1 | 1 |
| Mới dùng, chưa đánh giá | 0 | 1 | 1 |
| Phàn nàn dịch vụ | 0 | 1 | 1 |
| Nhãn chưa rõ ràng | 0 | 1 | 1 |
| Tổng | 15 | 15 | 30 |

: Bảng 3.11. Danh sách 30 bình luận đoán sai được phân tích

| TT | Bình luận | Nhãn đúng | TF-IDF + SVM | PhoBERT | Nhóm lỗi |
|------|-----------------------------------------|-----------|-----------|--------------|---------------|
| 1 | Mình sấy dc vài lần thấy sấy ok. Muốn sấy khô dc quần áo thì phải giặt và vắt hết nước từ trước, sau đó cho vào máy, chọn chế độ sấy tăng một chút là khô rang. Chế độ sấy nhanh không khô lắm. Tạm ổn so với giá tiền | Tích cực | Trung tính | Trung tính | Khen chê lẫn lộn |
| 2 | Máy lọc này chỉ đc mức cơ bản phòng 15m2 đốt nhang mù mịt mới báo đỏ, vs mức giá rẻ z chỉ đc như này thôi ai kỹ tính muốn hiệu quả cao vs nhạy khử mùi tốt thì tham khảo những dòng máy mắc, mình thì ở trọ cơ bản lọc vậy củng tạm ổn | Trung tính | Tích cực | Trung tính | Khen chê lẫn lộn |
| 3 | Máy dùng cho nhà rộng ít đồ đạc thì được, cũng thích vẻ ngoài, dễ sử dụng, nhà mà ít người đi lại thì máy dọn mới sạch, hoạt động cũng không êm lắm | Trung tính | Tích cực | Trung tính | Khen chê lẫn lộn |
| 4 | Dùng tốt có điều hơi yếu một chút | Tích cực | Trung tính | Tích cực | Khen chê lẫn lộn |
| 5 | Máy giặt khá lâu mới hoàn thành, lực giặt không mạnh lắm. Với giá tiền thì cũng khá ổn rồi. | Trung tính | Tích cực | Trung tính | Khen chê lẫn lộn |
| 6 | Cảm nhận đầu tiên là máy hoạt động rất lâu báo 48p kết quả xong đồ là 1h40pGiặt đồ sạch. Lúc giặt kêu vừa tạm chấp nhận đc. Vắt khá êm. Hơi tiếc ko có vắt cực khô như máy nhà đang sd.... | Trung tính | Tiêu cực | Trung tính | Khen chê lẫn lộn |
| 7 | Sử dụng ổn, tuy nhiên vẫn có mùi nhựa khi nướng đồ ăn | Trung tính | Tích cực | Trung tính | Khen chê lẫn lộn |
| 8 | Tủ vận hành êm làm lạnh nhanh nhưng 2 bên hong tủ tỏ nhiệt rất nóng chạm vào muốn phỏng tay | Tiêu cực | Tích cực | Trung tính | Khen chê lẫn lộn |
| 9 | Mọi thứ khá ổn trừ cái nồi bên trong, chống dính cực kỳ tệ | Tiêu cực | Tiêu cực | Trung tính | Khen chê lẫn lộn |
| 10 | Có giao hàng tận nơi, Đa dạng thanh toán Hàng mới 100% Nv nhiệt tình. Nv tổng đài chat tổng, ko nhiệt tình lắm | Tích cực | Tích cực | Trung tính | Khen chê lẫn lộn |
| 11 | Hút bụi mịn ok lắm Lau sàn cũng tạm Mau hết pin | Trung tính | Trung tính | Tích cực | Khen chê lẫn lộn |
| 12 | Để sấy 3 tiếng nhưng vẫn có đồ bị ẩm, ko khô hoàn toàn. Máy không ồn, chạy êm. | Tiêu cực | Tiêu cực | Trung tính | Khen chê lẫn lộn |
| 13 | Nhân viên bán hàng tư vấn không nhiệt tình, không tư vấn về sản phẩm, sản phẩm sài tạm ổn, mua được giá khuyến mãi. | Trung tính | Trung tính | Tiêu cực | Khen chê lẫn lộn |
| 14 | tivi tốt nhưng âm thanh chưa được hay so với tivi samsung, chấm được 4 sao | Tích cực | Trung tính | Trung tính | Khen chê lẫn lộn |
| 15 | Quạt chạy êm, không ồn. Mở số 3 to nhất cũng chỉ hơi ù ù thôi. Văn phòng có dán phim kính chống nóng nên lúc mở điều hòa còn khỏi cần bật quạt vì quá mát. | Tích cực | Tiêu cực | Tích cực | Phủ định |
| 16 | Nồi cơm nấu ít hơi lắm, cho nên cơm ăn ko ngon | Tiêu cực | Tích cực | Tiêu cực | Phủ định |
| 17 | cơm chín nhưng chưa ngon | Tiêu cực | Tích cực | Tiêu cực | Phủ định |
| 18 | Mình thấy ok mà. Mình mua từ đầu năm. Cấp đông mềm rất tiện. Còn điện thì mk cũng k biết là có tk điện ko nữa | Tích cực | Tiêu cực | Tích cực | Phủ định |
| 19 | Ba số điều chung 1 lượng gió | Tiêu cực | Tích cực | Trung tính | Câu cụt, viết tắt |
| 20 | Như máy điều hòa | Tích cực | Tiêu cực | Trung tính | Câu cụt, viết tắt |
| 21 | kh ok 5sao ổn | Tích cực | Tích cực | Trung tính | Câu cụt, viết tắt |
| 22 | Khi máy hoạt động âm thanh rất to cứ như máy sấy tóc vậy | Tiêu cực | Tích cực | Tiêu cực | Chê bị đoán là Tích cực |
| 23 | Sản phẩm khi dùng có nước đọng trên thành tủ. Đóng băng 4 mặt bên trong tủ | Tiêu cực | Tích cực | Tiêu cực | Chê bị đoán là Tích cực |
| 24 | Bếp nấu ok mà sau ko chuyển qua chế độ rán được Bếp hạ lửa giảm nóng rất nhanh | Tiêu cực | Tiêu cực | Tích cực | Chê bị đoán là Tích cực |
| 25 | Truoc mua con cubgx ariston. Mà domgf khac. Thấy ok lắm Con nay Máy bơm yếu. Làm nóng ơt mức trung.bình | Tiêu cực | Tiêu cực | Trung tính | Chê bị đoán là Trung tính |
| 26 | Bề mặt muốn vệ sinh sạch sẽ dễ dàng thì làm ntn ạ? | Trung tính | Tích cực | Trung tính | Câu hỏi thông tin |
| 27 | Có cách nào để chỉnh nhiệt độ ngăn đông mềm k ạ. Vì tôi ktra thấy nhiệt độ ngăn đông mềm cũng như ngăn mát. K có gì khác nhau. | Tiêu cực | Tiêu cực | Trung tính | Câu hỏi vì gặp sự cố |
| 28 | cũng mới xài đc vài lần nên chưa biết hết về sp bền hay k | Trung tính | Trung tính | Tích cực | Mới dùng, chưa đánh giá |
| 29 | Hôm trước vừa gắn xong chạy cũng ok nhưng sao ĐMX lắp máy lạnh không có hút chân không vậy Thiếu bước hút chân không rồi | Tiêu cực | Tiêu cực | Trung tính | Phàn nàn dịch vụ |
| 30 | Mới đầu làm lạnh chưa nhanh | Tiêu cực | Tích cực | Trung tính | Nhãn chưa rõ ràng |

Khen chê lẫn lộn là nhóm lớn nhất, chiếm 14 trong 30 bình luận (số 1 đến 14 trong Bảng 3.11). Với TF-IDF + SVM, 4 trong 7 lỗi là bình luận Trung tính bị đoán thành Tích cực, ví dụ câu số 7 "Sử dụng ổn, tuy nhiên vẫn có mùi nhựa khi nướng đồ ăn". Mô hình này tính điểm theo từng từ và cụm hai từ. Theo nhóm em, từ khen quen thuộc như "ổn" đã kéo cả câu về Tích cực, còn phần chê phía sau lại được viết bằng những từ ít gặp hơn. Với PhoBERT, 5 trong 7 lỗi là đoán thành Trung tính. Ví dụ câu số 9 "Mọi thứ khá ổn trừ cái nồi bên trong, chống dính cực kỳ tệ" có nhãn Tiêu cực vì lời chê cụ thể và nặng hơn lời khen chung chung, nhưng PhoBERT đoán Trung tính. Ranh giới giữa "khen chê ngang nhau" và "nghiêng về một bên" rất khó xác định. Có những câu gán nhãn nào cũng có lý, như câu số 13 có thể là Trung tính hoặc Tiêu cực, câu số 30 có thể là Tiêu cực hoặc Trung tính.

Lỗi phủ định chỉ gặp ở TF-IDF + SVM (số 15 đến 18). Ở câu số 16 "Nồi cơm nấu ít hơi lắm, cho nên cơm ăn ko ngon", sau khi "ko" được sửa thành "không" thì bước tách từ lại ghép "ăn không" thành một từ là "ăn_không". Từ này rất hiếm nên không có trong từ điển của mô hình. Vì vậy ý phủ định bị mất, chỉ còn từ "ngon" kéo mô hình về Tích cực. Câu số 17 "cơm chín nhưng chưa ngon" cũng bị đoán Tích cực vì từ "ngon". Ngược lại, câu số 15 là câu khen nhưng có các cụm "không ồn", "hơi ù ù", "chống nóng" nên bị đoán thành Tiêu cực. PhoBERT đoán đúng cả bốn câu này.

Nhóm tiếp theo là các câu chê nhưng không dùng từ chê quen thuộc (số 22 đến 25). Câu số 22 "Khi máy hoạt động âm thanh rất to cứ như máy sấy tóc vậy" chê bằng cách so sánh. Sau tiền xử lý câu này chỉ còn "máy hoạt_động âm_thanh rất to máy_sấy tóc", không có từ chê nào, còn từ "rất" trong tập huấn luyện lại thường đi với lời khen, nên TF-IDF + SVM đoán Tích cực. Câu số 23 mô tả tủ bị đọng nước và đóng băng, cũng không có từ chê trực tiếp. Với PhoBERT, câu số 24 mở đầu bằng "Bếp nấu ok" rồi mới báo lỗi nên bị đoán thành Tích cực.

Với nhóm câu cụt và viết tắt (số 19 đến 21), mô hình không có đủ thông tin để đoán. Câu số 20 "Như máy điều hòa" là câu khen quạt mát, nhưng sau tiền xử lý chỉ còn "máy hòa". Nguyên nhân là "điều hòa" không được tách thành một từ, trong khi "như" và "điều" đều nằm trong danh sách từ dừng nên bị bỏ. Đây là một lỗi của bước tiền xử lý mà đến khi phân tích lỗi nhóm em mới phát hiện. Câu số 21 "kh ok 5sao ổn" có từ viết tắt "kh" mà nhóm em không đưa vào từ điển (mục 3.4). PhoBERT đoán câu này là Trung tính, còn TF-IDF + SVM dựa vào "ok", "ổn" nên đoán đúng là Tích cực.

Các nhóm còn lại mỗi nhóm chỉ có một bình luận. Câu số 26 chỉ hỏi cách vệ sinh nhưng có các từ "sạch sẽ", "dễ dàng" nên TF-IDF + SVM đoán Tích cực. Câu số 27 hỏi vì ngăn đông mềm không lạnh hơn ngăn mát, theo hướng dẫn là Tiêu cực, nhưng PhoBERT coi như một câu hỏi thông thường và đoán Trung tính. Ở câu số 29, khách phàn nàn thợ lắp máy lạnh thiếu bước hút chân không, nhưng câu mở đầu bằng "chạy cũng ok" nên PhoBERT đoán Trung tính.

### 3.7.3 Thử với một câu vừa khen vừa chê

Nhóm em thử thêm câu "máy giặt chạy êm nhưng vắt không khô" đã nêu ở mục 1.3, là câu vừa khen vừa chê và có từ phủ định. TF-IDF + SVM đoán Tích cực. Lý do là "êm", "chạy êm" là những từ khen mạnh, từ "khô" trong tập huấn luyện cũng thường đi với lời khen, nên một chữ "không" không đủ kéo lại. PhoBERT đoán Tiêu cực với xác suất 0,62. Đây là nhãn đúng theo hướng dẫn vì lỗi vắt không khô mới là ý chính. Tuy nhiên khi bỏ chữ "giặt" đi thì PhoBERT lại đoán Trung tính với xác suất 0,68. Như vậy với câu khen chê lẫn lộn, dự đoán của PhoBERT cũng chưa thật ổn định.

Qua phần phân tích lỗi, nhóm em thấy TF-IDF + SVM yếu ở những câu có phủ định và những câu chê không dùng từ chê quen thuộc, vì mô hình chỉ nhìn từng từ chứ không hiểu cả câu. PhoBERT hiểu câu tốt hơn nhưng hay đoán Trung tính khi gặp câu vừa khen vừa chê. Một số lỗi đến từ bước tiền xử lý, như tách từ thành "ăn_không" hay bỏ nhầm chữ "điều" trong "điều hòa", và có thể sửa được.

## 3.8 Kết luận và hướng phát triển

Trong bài tập lớn này nhóm em đã làm đủ các bước của bài toán phân loại cảm xúc bình luận Điện Máy Xanh: thu thập 9.481 bình luận, làm sạch còn 6.540 bình luận, gán nhãn theo nội dung, tiền xử lý tiếng Việt, huấn luyện và so sánh sáu mô hình dùng Naive Bayes, SVM cùng với PhoBERT. Các kết quả chính như sau:

- Trong ba cách trích chọn đặc trưng, TF-IDF cho kết quả tốt nhất, macro-F1 trên tập kiểm tra khoảng 0,80 với cả Naive Bayes và SVM. Word2Vec huấn luyện trên dữ liệu nhỏ cho kết quả thấp nhất.
- PhoBERT đạt macro-F1 0,902, cao hơn mô hình TF-IDF + SVM khoảng 0,1, rõ nhất ở lớp Trung tính.
- Số sao không phải là nhãn tốt. Riêng ở mức 3 sao, hơn 80% bình luận có nội dung không phải Trung tính.

Về hướng phát triển, nhóm em thấy có thể làm tiếp các việc sau:

- Thu thập thêm dữ liệu, nhất là bình luận Trung tính. Hiện tại dữ liệu mới có khoảng 6.500 bình luận và tập kiểm tra chỉ có 47 bình luận Trung tính, nên kết quả của lớp này chưa ổn định.
- Tự gán nhãn kiểm tra thêm. Phần lớn nhãn hiện nay do mô hình ngôn ngữ gán, nhóm em mới tự gán để đối chiếu được 100 bình luận.
- Sửa bước tiền xử lý theo các lỗi đã thấy ở mục 3.7, ví dụ ghép từ phủ định với từ đứng sau thành một token ("không ngon" thành "không_ngon") và bổ sung các từ ghép hay gặp như "điều hòa" cho bước tách từ.
- Mở rộng bài toán sang phân tích cảm xúc theo từng khía cạnh (sản phẩm, giao hàng, lắp đặt, giá), hoặc dùng mô hình chủ đề như LDA, NMF trên các bình luận Tiêu cực để tìm những loại lỗi khách hàng hay phàn nàn.

# Tài liệu tham khảo

::: {custom-style="Bibliography"}
[1] Nguyễn Thị Mai Trang, *Bài giảng Phân tích và khai phá dữ liệu văn bản*. Khoa Công nghệ thông tin 1, Học viện Công nghệ Bưu chính Viễn thông.

[2] C. D. Manning, P. Raghavan, and H. Schütze, *Introduction to Information Retrieval*. Cambridge University Press, 2008.

[3] B. Liu, *Sentiment Analysis and Opinion Mining*. Morgan & Claypool, 2012.

[4] T. Mikolov, K. Chen, G. Corrado, and J. Dean, "Efficient estimation of word representations in vector space," arXiv:1301.3781, 2013.

[5] T. Mikolov, I. Sutskever, K. Chen, G. Corrado, and J. Dean, "Distributed representations of words and phrases and their compositionality," in *Advances in Neural Information Processing Systems 26*, 2013, pp. 3111–3119.

[6] A. McCallum and K. Nigam, "A comparison of event models for naive Bayes text classification," in *AAAI-98 Workshop on Learning for Text Categorization*, 1998, pp. 41–48.

[7] C. Cortes and V. Vapnik, "Support-vector networks," *Machine Learning*, vol. 20, no. 3, pp. 273–297, 1995.

[8] T. Joachims, "Text categorization with support vector machines: Learning with many relevant features," in *Proc. ECML-98*, LNCS 1398, Springer, 1998, pp. 137–142.

[9] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, "BERT: Pre-training of deep bidirectional transformers for language understanding," in *Proc. NAACL-HLT 2019*, 2019, pp. 4171–4186.

[10] D. Q. Nguyen and A. T. Nguyen, "PhoBERT: Pre-trained language models for Vietnamese," in *Findings of the Association for Computational Linguistics: EMNLP 2020*, 2020, pp. 1037–1042.

[11] T. Vu, D. Q. Nguyen, D. Q. Nguyen, M. Dras, and M. Johnson, "VnCoreNLP: A Vietnamese natural language processing toolkit," in *Proc. NAACL-HLT 2018: Demonstrations*, 2018, pp. 56–60.

[12] Underthesea: Vietnamese NLP toolkit. [Online]. Available: https://github.com/undertheseanlp/underthesea (truy cập 04/11/2026)

[13] F. Pedregosa *et al.*, "Scikit-learn: Machine learning in Python," *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[14] R. Řehůřek and P. Sojka, "Software framework for topic modelling with large corpora," in *Proc. LREC 2010 Workshop on New Challenges for NLP Frameworks*, 2010, pp. 45–50.

[15] J. Cohen, "A coefficient of agreement for nominal scales," *Educational and Psychological Measurement*, vol. 20, no. 1, pp. 37–46, 1960.
:::
