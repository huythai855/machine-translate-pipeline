Bởi vì hiệu suất của một kiến trúc mô hình phụ thuộc rất nhiều vào ngữ cảnh mà nó được đánh giá – ví dụ: tác vụ, dữ liệu huấn luyện, dữ liệu kiểm thử, siêu tham số, v.v. – nên rất khó để khẳng định rằng một kiến trúc mô hình tốt hơn kiến trúc khác. Khẳng định đó có thể đúng trong một ngữ cảnh, nhưng khó có thể đúng với tất cả các ngữ cảnh có thể.

Đánh giá hiệu suất tốt ở hiện tại so với hiệu suất tốt trong tương lai. Mô hình tốt nhất hiện tại không phải lúc nào cũng có nghĩa là mô hình tốt nhất sau hai tháng nữa. Ví dụ, một mô hình dựa trên cây có thể hoạt động tốt hơn bây giờ vì bạn chưa có nhiều dữ liệu, nhưng hai tháng nữa, bạn có thể tăng gấp đôi lượng dữ liệu huấn luyện của mình, và mạng nơ-ron của bạn có thể hoạt động tốt hơn nhiều. 1

Một cách đơn giản để ước tính hiệu suất của mô hình có thể thay đổi như thế nào với nhiều dữ liệu hơn là sử dụng các đường cong học tập. Một đường cong học tập của mô hình là biểu đồ về hiệu suất của nó – ví dụ: lỗi huấn luyện, độ chính xác huấn luyện, độ chính xác kiểm định – so với số lượng mẫu huấn luyện mà nó sử dụng, như được hiển thị trong Hình 6-1. Đường cong học tập sẽ không giúp bạn ước tính chính xác mức độ cải thiện hiệu suất mà bạn có thể đạt được từ việc có thêm dữ liệu huấn luyện, nhưng nó có thể cho bạn biết liệu bạn có thể mong đợi bất kỳ sự cải thiện hiệu suất nào từ việc có thêm dữ liệu huấn luyện hay không.

1 Andrew Ng có một bài giảng tuyệt vời, trong đó ông giải thích rằng nếu một thuật toán học máy gặp phải độ chệch cao (high bias), việc có thêm dữ liệu huấn luyện tự nó sẽ không giúp ích nhiều. Trong khi đó, nếu một thuật toán học máy gặp phải phương sai cao (high variance), việc có thêm dữ liệu huấn luyện có khả năng sẽ giúp ích.

Hình 6-1. Các đường cong học tập của mô hình naive Bayes và mô hình SVM. Nguồn: scikit-learn

![Image](output_content/DMLS_artifacts/image_000052_45aa2fad5c8e5727e6eaacc04958764b21c039b3b31d3d2a42816b0fa0cd714d.png)

Một tình huống tôi từng gặp là khi một nhóm đánh giá một mạng nơ-ron đơn giản so với một mô hình lọc cộng tác để đưa ra khuyến nghị. Khi đánh giá cả hai mô hình ngoại tuyến, mô hình lọc cộng tác đã vượt trội. Tuy nhiên, mạng nơ-ron đơn giản có thể tự cập nhật với mỗi ví dụ đến, trong khi lọc cộng tác phải xem xét tất cả dữ liệu để cập nhật ma trận cơ bản của nó. Nhóm quyết định triển khai cả mô hình lọc cộng tác và mạng nơ-ron đơn giản. Họ sử dụng mô hình lọc cộng tác để đưa ra dự đoán cho người dùng, và liên tục huấn luyện mạng nơ-ron đơn giản trong môi trường sản phẩm với dữ liệu mới đến. Sau hai tuần, mạng nơ-ron đơn giản đã có thể vượt trội hơn mô hình lọc cộng tác.

Khi đánh giá các mô hình, bạn có thể muốn tính đến tiềm năng cải tiến của chúng trong tương lai gần, và mức độ dễ/khó để đạt được những cải tiến đó.

Đánh giá các đánh đổi. Có nhiều đánh đổi bạn phải thực hiện khi lựa chọn mô hình. Hiểu được điều gì quan trọng hơn trong hiệu suất của hệ thống ML của bạn sẽ giúp bạn chọn mô hình phù hợp nhất.

Một ví dụ kinh điển về đánh đổi là sự đánh đổi giữa dương tính giả và âm tính giả. Giảm số lượng dương tính giả có thể làm tăng số lượng âm tính giả, và ngược lại. Trong một tác vụ mà dương tính giả nguy hiểm hơn âm tính giả, chẳng hạn như mở khóa bằng vân tay (người trái phép không nên được phân loại là người được phép và được cấp quyền truy cập), bạn có thể ưu tiên một mô hình tạo ra ít dương tính giả hơn. Tương tự, trong một tác vụ mà âm tính giả nguy hiểm hơn dương tính giả, chẳng hạn như sàng lọc COVID-19 (bệnh nhân mắc COVID-19 không nên được phân loại là không mắc COVID-19), bạn có thể ưu tiên một mô hình tạo ra ít âm tính giả hơn.

Một ví dụ khác về đánh đổi là yêu cầu về tính toán và độ chính xác – một mô hình phức tạp hơn có thể mang lại độ chính xác cao hơn nhưng có thể yêu cầu một máy mạnh hơn, chẳng hạn như GPU thay vì CPU, để tạo ra các dự đoán với độ trễ suy luận chấp nhận được. Nhiều người cũng quan tâm đến sự đánh đổi giữa khả năng diễn giải và hiệu suất. Một mô hình phức tạp hơn có thể mang lại hiệu suất tốt hơn, nhưng kết quả của nó ít có khả năng diễn giải hơn.

Hiểu các giả định của mô hình của bạn. Nhà thống kê George Box đã nói vào năm 1976 rằng 'tất cả các mô hình đều sai, nhưng một số hữu ích.' Thế giới thực phức tạp đến mức không thể kiểm soát được, và các mô hình chỉ có thể xấp xỉ bằng cách sử dụng các giả định. Mỗi mô hình đều đi kèm với các giả định riêng của nó. Hiểu được mô hình đưa ra những giả định nào và liệu dữ liệu của chúng ta có thỏa mãn những giả định đó hay không có thể giúp bạn đánh giá mô hình nào hoạt động tốt nhất cho trường hợp sử dụng của bạn.

Sau đây là một số giả định phổ biến. Đây không phải là một danh sách đầy đủ, mà chỉ là một minh họa:

**Giả định dự đoán**

Mỗi mô hình nhằm dự đoán đầu ra **Y** từ đầu vào **X** đều đưa ra giả định rằng có thể dự đoán **Y** dựa trên **X**.

**IID**

Mạng nơ-ron giả định rằng các ví dụ là độc lập và phân bố giống hệt nhau (independent and identically distributed), có nghĩa là tất cả các ví dụ được rút ra độc lập từ cùng một phân phối chung.

**Tính trơn tru (Smoothness)**

Mọi phương pháp học máy có giám sát đều giả định rằng có một tập hợp các hàm có thể biến đổi đầu vào thành đầu ra sao cho các đầu vào tương tự được biến đổi thành các đầu ra tương tự. Nếu một đầu vào **X** tạo ra đầu ra **Y**, thì một đầu vào gần **X** sẽ tạo ra đầu ra tỷ lệ gần với **Y**.

**Tính khả thi (Tractability)**

Gọi **X** là đầu vào và **Z** là biểu diễn tiềm ẩn của **X**. Mọi mô hình sinh đều đưa ra giả định rằng có thể tính toán xác suất **P(Z|X)**.

**Ranh giới**

Một bộ phân loại tuyến tính giả định rằng các ranh giới quyết định là tuyến tính.

**Độc lập có điều kiện**

Một bộ phân loại naive Bayes giả định rằng các giá trị thuộc tính độc lập với nhau khi biết lớp.

**Phân bố chuẩn**

Nhiều phương pháp thống kê giả định rằng dữ liệu được phân bố chuẩn.

## Các mô hình tổ hợp (Ensembles)

Khi xem xét một giải pháp ML cho vấn đề của bạn, bạn có thể muốn bắt đầu với một hệ thống chỉ chứa một mô hình (quá trình chọn một mô hình cho vấn đề của bạn đã được thảo luận trước đó trong chương). Sau khi phát triển một mô hình duy nhất, bạn có thể nghĩ về cách tiếp tục cải thiện hiệu suất của nó. Một phương pháp đã liên tục mang lại sự tăng cường hiệu suất là sử dụng một tổ hợp gồm nhiều mô hình thay vì chỉ một mô hình riêng lẻ để đưa ra dự đoán. Mỗi mô hình trong tổ hợp được gọi là một **bộ học cơ sở (base learner)**. Ví dụ, đối với tác vụ dự đoán xem một email là THƯ RÁC hay KHÔNG PHẢI THƯ RÁC, bạn có thể có ba mô hình khác nhau. Dự đoán cuối cùng cho mỗi email là kết quả bỏ phiếu đa số của cả ba mô hình. Vì vậy, nếu ít nhất hai bộ học cơ sở đưa ra THƯ RÁC, email sẽ được phân loại là THƯ RÁC.

Hai mươi trong số 22 giải pháp chiến thắng trong các cuộc thi Kaggle vào năm 2021, tính đến tháng 8 năm 2021, sử dụng các mô hình tổ hợp. 2 Tính đến tháng 1 năm 2022, 20 giải pháp hàng đầu trên SQuAD 2.0, Bộ dữ liệu Trả lời Câu hỏi của Stanford, là các mô hình tổ hợp, như được hiển thị trong Hình 6-2.

Các phương pháp tổ hợp ít được ưa chuộng trong môi trường sản phẩm vì các mô hình tổ hợp phức tạp hơn khi triển khai và khó bảo trì hơn. Tuy nhiên, chúng vẫn phổ biến cho các tác vụ mà một sự tăng cường hiệu suất nhỏ có thể dẫn đến lợi ích tài chính khổng lồ, chẳng hạn như dự đoán tỷ lệ nhấp chuột cho quảng cáo.

2 Tôi đã xem xét các giải pháp chiến thắng được liệt kê trên trang web 'Kaggle Solutions' của Farid Rashidi. Một giải pháp đã sử dụng 33 mô hình (Giba, 'Giải pháp đạt giải nhất - Gilberto Titericz và Stanislav Semenov,' Kaggle, https://oreil.ly/z5od8).

Hình 6-2. Tính đến tháng 1 năm 2022, 20 giải pháp hàng đầu trên SQuAD 2.0 đều là các mô hình tổ hợp

![Image](output_content/DMLS_artifacts/image_000053_4fa263f370da1577a09ac780888d1d328361a76761cc8bdf3020901ccf64b37.png)

Chúng ta sẽ xem xét một ví dụ để bạn hiểu lý do tại sao phương pháp tổ hợp hoạt động hiệu quả. Hãy tưởng tượng bạn có ba bộ phân loại thư rác, mỗi bộ có độ chính xác 70%. Giả sử rằng mỗi bộ phân loại có xác suất dự đoán đúng như nhau cho mỗi email, và ba bộ phân loại này không tương quan, chúng ta sẽ chỉ ra rằng bằng cách lấy bỏ phiếu đa số của ba bộ phân loại này, chúng ta có thể đạt được độ chính xác 78.4%.

Đối với mỗi email, mỗi bộ phân loại có 70% cơ hội đúng. Mô hình tổ hợp sẽ đúng nếu ít nhất hai bộ phân loại đúng. Bảng 6-1 cho thấy xác suất của các kết quả có thể có khác nhau của mô hình tổ hợp đối với một email. Mô hình tổ hợp này sẽ có độ chính xác 0.343 + 0.441 = 0.784, hay 78.4%.

Bảng 6-1. Các kết quả có thể có của mô hình tổ hợp lấy bỏ phiếu đa số từ ba bộ phân loại

| Đầu ra của ba mô hình     | Xác suất                     | Đầu ra của mô hình tổ hợp |
|---------------------------|------------------------------|---------------------|
| Cả ba đều đúng            | 0.7 * 0.7 * 0.7 =0.343       | Đúng                |
| Chỉ hai đúng              | (0.7 * 0.7 * 0.3) * 3 =0.441 | Đúng                |
| Chỉ một đúng              | (0.3 * 0.3 * 0.7) * 3 =0.189 | Sai                 |
| Không có cái nào đúng     | 0.3 * 0.3 * 0.3 =0.027       | Sai                 |

Tính toán này chỉ đúng nếu các bộ phân loại trong một mô hình tổ hợp không tương quan. Nếu tất cả các bộ phân loại tương quan hoàn hảo – cả ba đều đưa ra cùng một dự đoán cho mọi email – mô hình tổ hợp sẽ có độ chính xác tương tự như mỗi bộ phân loại riêng lẻ. Khi tạo một mô hình tổ hợp, mức độ tương quan giữa các bộ học cơ sở càng thấp thì mô hình tổ hợp sẽ càng tốt. Do đó, việc chọn các loại mô hình rất khác nhau cho một mô hình tổ hợp là phổ biến. Ví dụ, bạn có thể tạo một mô hình tổ hợp bao gồm một mô hình transformer, một mạng nơ-ron hồi quy, và một cây tăng cường gradient.

Có ba cách để tạo một mô hình tổ hợp: bagging, boosting và stacking. Ngoài việc giúp tăng cường hiệu suất, theo một số bài báo khảo sát, các phương pháp tổ hợp như boosting và bagging, cùng với resampling, đã cho thấy khả năng giúp ích với các bộ dữ liệu mất cân bằng. 3 Chúng ta sẽ xem xét từng phương pháp trong ba phương pháp này, bắt đầu với bagging.

3 Mikel Galar, Alberto Fernandez, Edurne Barrenechea, Humberto Bustince, và Francisco Herrera, 'A Review on Ensembles for the Class Imbalance Problem: Bagging-, Boosting-, and Hybrid-Based Approaches,' IEEE Transactions on Systems, Man, and Cybernetics, Part C (Applications and Reviews) 42, no. 4 (tháng 7 năm 2012): 463–84, https://oreil.ly/ZBlgE; G. Rekha, Amit Kumar Tyagi, và V. Krishna Reddy, 'Solving Class Imbalance Problem Using Bagging, Boosting Techniques, With and Without Using Noise Filtering Method,' International Journal of Hybrid Intelligent Systems 15, no. 2 (tháng 1 năm 2019): 67–76, https://oreil.ly/hchzU.

## Bagging

Bagging, viết tắt từ **bootstrap aggregating**, được thiết kế để cải thiện cả sự ổn định huấn luyện và độ chính xác của các thuật toán ML. 4 Nó làm giảm phương sai và giúp tránh hiện tượng quá khớp.

Với một bộ dữ liệu, thay vì huấn luyện một bộ phân loại trên toàn bộ bộ dữ liệu, bạn lấy mẫu có thay thế để tạo ra các bộ dữ liệu khác nhau, được gọi là **bootstraps**, và huấn luyện một mô hình phân loại hoặc hồi quy trên mỗi bộ **bootstrap** này. Việc lấy mẫu có thay thế đảm bảo rằng mỗi **bootstrap** được tạo ra độc lập với các bộ **bootstrap** khác. Hình 6-3 minh họa về bagging.

4 Độ ổn định huấn luyện ở đây có nghĩa là ít biến động hơn trong lỗi huấn luyện.

Hình 6-3. Minh họa Bagging. Nguồn: Chuyển thể từ ảnh của Sirakorn

![Image](output_content/DMLS_artifacts/image_000054_8230a2d3f0b161dd29fc10bb5cac9a39d275c3c826aa4df1035052bcce23192d.png)

Nếu vấn đề là phân loại, dự đoán cuối cùng được quyết định bởi bỏ phiếu đa số của tất cả các mô hình. Ví dụ, nếu 10 bộ phân loại bỏ phiếu THƯ RÁC và 6 mô hình bỏ phiếu KHÔNG PHẢI THƯ RÁC, dự đoán cuối cùng là THƯ RÁC.

Nếu vấn đề là hồi quy, dự đoán cuối cùng là trung bình cộng của dự đoán từ tất cả các mô hình.

Bagging thường cải thiện các phương pháp không ổn định, chẳng hạn như mạng nơ-ron, cây phân loại và hồi quy, và lựa chọn tập con trong hồi quy tuyến tính. Tuy nhiên, nó có thể làm giảm nhẹ hiệu suất của các phương pháp ổn định như k-nearest neighbors. 5

5 Leo Breiman, 'Bagging Predictors,' Machine Learning 24 (1996): 123–40, https://oreil.ly/adzJu.

Rừng ngẫu nhiên (random forest) là một ví dụ về bagging. Một rừng ngẫu nhiên là một tập hợp các cây quyết định được xây dựng bằng cả bagging và tính ngẫu nhiên của đặc trưng, trong đó mỗi cây chỉ có thể chọn từ một tập con ngẫu nhiên các đặc trưng để sử dụng.

## Boosting

Boosting là một họ thuật toán tổ hợp lặp lại nhằm chuyển đổi các bộ học yếu thành các bộ học mạnh. Mỗi bộ học trong tổ hợp này được huấn luyện trên cùng một tập hợp mẫu, nhưng các mẫu được gán trọng số khác nhau giữa các lần lặp. Kết quả là, các bộ học yếu trong tương lai tập trung hơn vào các ví dụ mà các bộ học yếu trước đó đã phân loại sai. Hình 6-4 minh họa boosting, bao gồm các bước sau.

Hình 6-4. Minh họa Boosting. Nguồn: Chuyển thể từ ảnh của Sirakorn

![Image](output_content/DMLS_artifacts/image_000055_c1a37437aaa6d8b0b7e80e8c3aec3ad13ddb424b3e795dedbff1418d49cd2154.png)

1. Bạn bắt đầu bằng cách huấn luyện bộ phân loại yếu đầu tiên trên bộ dữ liệu gốc.
2. Các mẫu được điều chỉnh trọng số dựa trên mức độ phân loại tốt của bộ phân loại đầu tiên, ví dụ: các mẫu bị phân loại sai được gán trọng số cao hơn.
3. Huấn luyện bộ phân loại thứ hai trên bộ dữ liệu đã được điều chỉnh trọng số này. Mô hình tổ hợp của bạn giờ đây bao gồm bộ phân loại thứ nhất và thứ hai.
4. Các mẫu được gán trọng số dựa trên mức độ phân loại tốt của mô hình tổ hợp.
5. Huấn luyện bộ phân loại thứ ba trên bộ dữ liệu đã được điều chỉnh trọng số này. Thêm bộ phân loại thứ ba vào mô hình tổ hợp.
6. Lặp lại cho đến khi cần thiết.
7. Hình thành bộ phân loại mạnh cuối cùng như một sự kết hợp có trọng số của các bộ phân loại hiện có – các bộ phân loại có lỗi huấn luyện nhỏ hơn sẽ có trọng số cao hơn.

Một ví dụ về thuật toán boosting là máy tăng cường gradient (gradient boosting machine - GBM), tạo ra một mô hình dự đoán thường từ các cây quyết định yếu. Nó xây dựng mô hình theo từng giai đoạn như các phương pháp boosting khác, và tổng quát hóa chúng bằng cách cho phép tối ưu hóa một hàm mất mát khả vi tùy ý.

XGBoost, một biến thể của GBM, từng là thuật toán được nhiều đội chiến thắng trong các cuộc thi ML lựa chọn. 6 Nó đã được sử dụng trong nhiều tác vụ khác nhau từ phân loại, xếp hạng, cho đến khám phá hạt Higgs. 7 Tuy nhiên, nhiều đội đã lựa chọn LightGBM, một framework tăng cường gradient phân tán cho phép học song song, thường cho phép huấn luyện nhanh hơn trên các bộ dữ liệu lớn.

6 'Machine Learning Challenge Winning Solutions,' https://oreil.ly/YjS8d.

7 Tianqi Chen và Tong He, 'Higgs Boson Discovery with Boosted Trees,' Proceedings of Machine Learning Research 42 (2015): 69–80, https://oreil.ly/ysBYO.

## Stacking

Stacking có nghĩa là bạn huấn luyện các bộ học cơ sở từ dữ liệu huấn luyện sau đó tạo một **meta-learner** kết hợp các đầu ra của các bộ học cơ sở để đưa ra dự đoán cuối cùng, như được hiển thị trong Hình 6-5. **Meta-learner** có thể đơn giản như một heuristic: bạn lấy bỏ phiếu đa số (đối với các tác vụ phân loại) hoặc bỏ phiếu trung bình (đối với các tác vụ hồi quy) từ tất cả các bộ học cơ sở. Nó có thể là một mô hình khác, chẳng hạn như mô hình hồi quy logistic hoặc mô hình hồi quy tuyến tính.

Hình 6-5. Minh họa một mô hình tổ hợp xếp chồng (stacked ensemble) từ ba bộ học cơ sở

![Image](output_content/DMLS_artifacts/image_000056_97aebaae6868cab4077c0005516fd58eb278ba6506a1a9b9bed60d0e48c11f58.png)

Để có thêm lời khuyên tuyệt vời về cách tạo một mô hình tổ hợp, hãy tham khảo hướng dẫn về mô hình tổ hợp tuyệt vời của một trong những đội huyền thoại của Kaggle, MLWave.

6 'Machine Learning Challenge Winning Solutions,' https://oreil.ly/YjS8d.

7 Tianqi Chen và Tong He, 'Higgs Boson Discovery with Boosted Trees,' Proceedings of Machine Learning Research 42 (2015): 69–80, https://oreil.ly/ysBYO.

## Theo dõi và Quản lý phiên bản Thí nghiệm (Experiment Tracking and Versioning)

Trong quá trình phát triển mô hình, bạn thường phải thử nghiệm nhiều kiến trúc và nhiều mô hình khác nhau để chọn ra cái tốt nhất cho vấn đề của mình. Một số mô hình có thể trông tương tự nhau và chỉ khác biệt ở một siêu tham số – chẳng hạn như một mô hình sử dụng tốc độ học 0.003 và một mô hình khác sử dụng tốc độ học 0.002 – nhưng hiệu suất của chúng lại khác biệt đáng kể. Điều quan trọng là phải theo dõi tất cả các định nghĩa cần thiết để tạo lại một thí nghiệm và các **artifact** liên quan của nó. Một **artifact** là một tệp được tạo ra trong quá trình thí nghiệm – ví dụ về các **artifact** có thể là các tệp hiển thị đường cong mất mát, biểu đồ mất mát đánh giá, nhật ký hoặc kết quả trung gian của một mô hình trong suốt quá trình huấn luyện. Điều này cho phép bạn so sánh các thí nghiệm khác nhau và chọn ra thí nghiệm phù hợp nhất với nhu cầu của mình. So sánh các thí nghiệm khác nhau cũng có thể giúp bạn hiểu cách những thay đổi nhỏ ảnh hưởng đến hiệu suất của mô hình, từ đó giúp bạn hiểu rõ hơn về cách mô hình của mình hoạt động.

Quá trình theo dõi tiến độ và kết quả của một thí nghiệm được gọi là **theo dõi thí nghiệm (experiment tracking)**. Quá trình ghi lại tất cả các chi tiết của một thí nghiệm nhằm mục đích có thể tạo lại nó sau này hoặc so sánh nó với các thí nghiệm khác được gọi là **quản lý phiên bản (versioning)**. Hai khái niệm này đi đôi với nhau. Nhiều công cụ ban đầu được thiết kế để theo dõi thí nghiệm, chẳng hạn như MLflow và Weights &amp; Biases, đã phát triển để tích hợp quản lý phiên bản. Nhiều công cụ ban đầu được thiết kế để quản lý phiên bản, chẳng hạn như DVC, cũng đã tích hợp theo dõi thí nghiệm.

## Theo dõi thí nghiệm (Experiment tracking)

Một phần lớn trong việc huấn luyện một mô hình ML là việc "giám sát" các quy trình học tập. Nhiều vấn đề có thể phát sinh trong quá trình huấn luyện, bao gồm lỗi không giảm, quá khớp, dưới khớp, giá trị trọng số dao động, nơ-ron chết, và hết bộ nhớ. Điều quan trọng là phải theo dõi những gì đang diễn ra trong quá trình huấn luyện không chỉ để phát hiện và giải quyết các vấn đề này mà còn để đánh giá xem mô hình của bạn có đang học được điều gì hữu ích hay không.

Khi tôi mới bắt đầu tìm hiểu về ML, tất cả những gì tôi được bảo là theo dõi lỗi và tốc độ. Tua nhanh vài năm, và mọi người đang theo dõi rất nhiều thứ đến nỗi bảng theo dõi thí nghiệm của họ trông vừa đẹp vừa đáng sợ cùng một lúc. Sau đây chỉ là một danh sách ngắn những điều bạn có thể muốn cân nhắc theo dõi cho mỗi thí nghiệm trong quá trình huấn luyện của nó:

- Đường cong mất mát tương ứng với tập huấn luyện và mỗi tập đánh giá.
- Các chỉ số hiệu suất mô hình mà bạn quan tâm trên tất cả các tập không phải kiểm thử, chẳng hạn như độ chính xác, F1, perplexity.
- Nhật ký của mẫu, dự đoán và nhãn thực tế tương ứng. Điều này rất hữu ích cho các phân tích ngẫu nhiên và kiểm tra hợp lý.
- Tốc độ của mô hình của bạn, được đánh giá bằng số bước mỗi giây hoặc, nếu dữ liệu của bạn là văn bản, số token được xử lý mỗi giây.
- Các chỉ số hiệu suất hệ thống như mức sử dụng bộ nhớ và mức độ sử dụng CPU/GPU. Chúng quan trọng để xác định các nút thắt cổ chai và tránh lãng phí tài nguyên hệ thống.
- Các giá trị theo thời gian của bất kỳ tham số và siêu tham số nào mà sự thay đổi của chúng có thể ảnh hưởng đến hiệu suất của mô hình, chẳng hạn như tốc độ học nếu bạn sử dụng lịch trình tốc độ học; chuẩn gradient (cả toàn cục và trên mỗi lớp), đặc biệt nếu bạn đang cắt chuẩn gradient; và chuẩn trọng số, đặc biệt nếu bạn đang thực hiện suy giảm trọng số.

Về lý thuyết, việc theo dõi mọi thứ bạn có thể không phải là một ý tồi. Hầu hết thời gian, bạn có thể không cần xem xét hầu hết chúng. Nhưng khi có điều gì đó xảy ra, một hoặc nhiều trong số chúng có thể cung cấp cho bạn manh mối để hiểu và/hoặc gỡ lỗi mô hình của bạn. Nói chung, theo dõi mang lại cho bạn khả năng quan sát (observability) về trạng thái của mô hình. 8 Tuy nhiên, trên thực tế, do những hạn chế của các công cụ hiện nay, việc theo dõi quá nhiều thứ có thể gây choáng ngợp, và việc theo dõi những thứ ít quan trọng hơn có thể làm bạn mất tập trung vào những gì thực sự quan trọng.

8 Chúng ta sẽ đề cập đến khả năng quan sát trong Chương 8.

Theo dõi thí nghiệm cho phép so sánh giữa các thí nghiệm. Bằng cách quan sát cách một thay đổi nhất định trong một thành phần ảnh hưởng đến hiệu suất của mô hình, bạn sẽ hiểu rõ hơn về chức năng của thành phần đó.

Một cách đơn giản để theo dõi các thí nghiệm của bạn là tự động tạo bản sao của tất cả các tệp mã cần thiết cho một thí nghiệm và ghi nhật ký tất cả các đầu ra cùng với dấu thời gian của chúng. 9 Tuy nhiên, việc sử dụng các công cụ theo dõi thí nghiệm của bên thứ ba có thể cung cấp cho bạn các bảng điều khiển đẹp mắt và cho phép bạn chia sẻ các thí nghiệm của mình với đồng nghiệp.

9 Tôi vẫn đang chờ đợi một công cụ theo dõi thí nghiệm tích hợp với các commit của Git và DVC.

## Quản lý phiên bản (Versioning)

Hãy tưởng tượng tình huống này. Bạn và nhóm của mình đã dành vài tuần qua để tinh chỉnh mô hình, và một trong các lần chạy cuối cùng đã cho thấy kết quả đầy hứa hẹn. Bạn muốn sử dụng nó cho các thử nghiệm mở rộng hơn, vì vậy bạn đã cố gắng tái tạo nó bằng cách sử dụng bộ siêu tham số bạn đã ghi lại ở đâu đó, nhưng rồi phát hiện ra rằng kết quả không hoàn toàn giống nhau. Bạn nhớ rằng mình đã thực hiện một số thay đổi đối với mã giữa lần chạy đó và lần chạy tiếp theo, vì vậy bạn đã cố gắng hết sức để hoàn tác các thay đổi từ trí nhớ vì bản thân bạn trong quá khứ đã quyết định rằng thay đổi đó quá nhỏ để được commit. Nhưng bạn vẫn không thể tái tạo kết quả đầy hứa hẹn đó vì có quá nhiều cách có thể để thực hiện các thay đổi.

Vấn đề này có thể đã được tránh nếu bạn quản lý phiên bản các thí nghiệm ML của mình. Hệ thống ML bao gồm một phần mã, một phần dữ liệu, vì vậy bạn cần quản lý phiên bản không chỉ mã mà cả dữ liệu của mình nữa. Quản lý phiên bản mã đã trở thành một tiêu chuẩn trong ngành. Tuy nhiên, tại thời điểm này, quản lý phiên bản dữ liệu giống như việc dùng chỉ nha khoa. Mọi người đều đồng ý đó là một việc tốt nên làm, nhưng rất ít người làm.

Có một vài lý do khiến việc quản lý phiên bản dữ liệu trở nên thách thức. Một lý do là vì dữ liệu thường lớn hơn nhiều so với mã, chúng ta không thể sử dụng cùng một chiến lược mà mọi người thường dùng để quản lý phiên bản mã để quản lý phiên bản dữ liệu.

Ví dụ, quản lý phiên bản mã được thực hiện bằng cách theo dõi tất cả các thay đổi được thực hiện đối với một codebase. Một thay đổi được gọi là **diff**, viết tắt của **difference**. Mỗi thay đổi được đo bằng cách so sánh từng dòng. Một dòng mã thường đủ ngắn để việc so sánh từng dòng có ý nghĩa. Tuy nhiên, một dòng dữ liệu của bạn, đặc biệt nếu nó được lưu trữ ở định dạng nhị phân, có thể dài vô hạn. Việc nói rằng dòng 1.000.000 ký tự này khác với dòng 1.000.000 ký tự kia sẽ không hữu ích lắm.

Các công cụ quản lý phiên bản mã cho phép người dùng quay trở lại phiên bản trước của codebase bằng cách giữ các bản sao của tất cả các tệp cũ. Tuy nhiên, một bộ dữ liệu được sử dụng có thể quá lớn đến mức việc sao chép nó nhiều lần có thể không khả thi.

Các công cụ quản lý phiên bản mã cho phép nhiều người làm việc trên cùng một codebase cùng một lúc bằng cách sao chép codebase vào máy cục bộ của mỗi người. Tuy nhiên, một bộ dữ liệu có thể không vừa với một máy cục bộ.

Thứ hai, vẫn còn sự nhầm lẫn về việc chính xác điều gì cấu thành một **diff** khi chúng ta quản lý phiên bản dữ liệu. Liệu **diff** có nghĩa là thay đổi trong nội dung của bất kỳ tệp nào trong kho dữ liệu của bạn, chỉ khi một tệp bị xóa hoặc thêm, hay khi mã kiểm tra (checksum) của toàn bộ kho lưu trữ đã thay đổi?

Tính đến năm 2021, các công cụ quản lý phiên bản dữ liệu như DVC chỉ ghi nhận một **diff** nếu mã kiểm tra của toàn bộ thư mục đã thay đổi và nếu một tệp bị xóa hoặc thêm.

Một sự nhầm lẫn khác là cách giải quyết các xung đột hợp nhất: nếu nhà phát triển 1 sử dụng phiên bản dữ liệu X để huấn luyện mô hình A và nhà phát triển 2 sử dụng phiên bản dữ liệu Y để huấn luyện mô hình B, thì việc hợp nhất các phiên bản dữ liệu X và Y để tạo ra Z là không có ý nghĩa, vì không có mô hình nào tương ứng với Z.

Thứ ba, nếu bạn sử dụng dữ liệu người dùng để huấn luyện mô hình, các quy định như Quy định chung về bảo vệ dữ liệu (GDPR) có thể làm cho việc quản lý phiên bản dữ liệu này trở nên phức tạp. Ví dụ, các quy định có thể bắt buộc bạn xóa dữ liệu người dùng nếu được yêu cầu, khiến việc khôi phục các phiên bản cũ hơn của dữ liệu trở nên bất khả thi về mặt pháp lý.

Việc theo dõi và quản lý phiên bản thí nghiệm một cách tích cực giúp ích cho khả năng tái tạo, nhưng nó không đảm bảo khả năng tái tạo. Các framework và phần cứng bạn sử dụng có thể gây ra tính phi xác định cho kết quả thí nghiệm của bạn, 10 khiến việc sao chép kết quả của một thí nghiệm trở nên bất khả thi nếu không biết mọi thứ về môi trường mà thí nghiệm của bạn chạy trong đó.

10 Các ví dụ đáng chú ý bao gồm các hoạt động nguyên tử trong CUDA, nơi các thứ tự hoạt động phi xác định dẫn đến các lỗi làm tròn số thập phân khác nhau giữa các lần chạy.

Cách chúng ta phải chạy rất nhiều thí nghiệm hiện nay để tìm ra mô hình tốt nhất có thể là kết quả của việc chúng ta coi ML như một hộp đen. Bởi vì chúng ta không thể dự đoán cấu hình nào sẽ hoạt động tốt nhất, chúng ta phải thử nghiệm với nhiều cấu hình. Tuy nhiên, tôi hy vọng rằng khi lĩnh vực này phát triển, chúng ta sẽ hiểu rõ hơn về các mô hình khác nhau và có thể suy luận về mô hình nào sẽ hoạt động tốt nhất thay vì chạy hàng trăm hoặc hàng nghìn thí nghiệm.

## Gỡ lỗi mô hình ML (Debugging ML Models)

Gỡ lỗi là một phần vốn có trong việc phát triển bất kỳ phần mềm nào. Các mô hình ML cũng không ngoại lệ. Gỡ lỗi chưa bao giờ là thú vị, và gỡ lỗi các mô hình ML có thể đặc biệt gây khó chịu vì ba lý do sau.

Đầu tiên, các mô hình ML thất bại một cách âm thầm, một chủ đề chúng ta sẽ đi sâu vào Chương 8. Mã biên dịch. Lỗi giảm như mong muốn. Các hàm chính xác được gọi. Các dự đoán được đưa ra, nhưng các dự đoán lại sai. Các nhà phát triển không nhận thấy lỗi. Và tệ hơn, người dùng cũng không nhận thấy và sử dụng các dự đoán như thể ứng dụng đang hoạt động bình thường.

Thứ hai, ngay cả khi bạn nghĩ rằng mình đã tìm thấy lỗi, việc xác nhận xem lỗi đã được sửa hay chưa có thể chậm một cách bực bội. Khi gỡ lỗi một chương trình phần mềm truyền thống, bạn có thể thực hiện các thay đổi đối với mã lỗi và xem kết quả ngay lập tức. Tuy nhiên, khi thực hiện các thay đổi đối với một mô hình ML, bạn có thể phải huấn luyện lại mô hình và đợi cho đến khi nó hội tụ để xem lỗi đã được sửa hay chưa, điều này có thể mất hàng giờ. Trong một số trường hợp, bạn thậm chí không thể chắc chắn liệu lỗi đã được sửa hay chưa cho đến khi mô hình được triển khai cho người dùng.

Thứ ba, gỡ lỗi các mô hình ML rất khó vì sự phức tạp đa chức năng của chúng. Có nhiều thành phần trong một hệ thống ML: dữ liệu, nhãn, đặc trưng, thuật toán ML, mã, cơ sở hạ tầng, v.v. Các thành phần khác nhau này có thể do các nhóm khác nhau sở hữu. Ví dụ, dữ liệu được quản lý bởi kỹ sư dữ liệu, nhãn bởi chuyên gia lĩnh vực, thuật toán ML bởi nhà khoa học dữ liệu, và cơ sở hạ tầng bởi kỹ sư ML hoặc nhóm nền tảng ML. Khi một lỗi xảy ra, nó có thể do bất kỳ thành phần nào trong số này hoặc sự kết hợp của chúng, khiến việc biết nên tìm ở đâu hoặc ai nên điều tra trở nên khó khăn.

Dưới đây là một số điều có thể khiến mô hình ML thất bại:

## Ràng buộc lý thuyết

Như đã thảo luận trước đây, mỗi mô hình đi kèm với các giả định riêng về dữ liệu và các đặc trưng mà nó sử dụng. Một mô hình có thể thất bại vì dữ liệu mà nó học được không phù hợp với các giả định của nó. Ví dụ, bạn sử dụng một mô hình tuyến tính cho dữ liệu có ranh giới quyết định không tuyến tính.

## Triển khai mô hình kém

Mô hình có thể phù hợp với dữ liệu, nhưng lỗi nằm ở việc triển khai mô hình. Ví dụ, nếu bạn sử dụng PyTorch, bạn có thể đã quên dừng cập nhật gradient trong quá trình đánh giá khi bạn nên làm vậy. Một mô hình càng có nhiều thành phần, càng có nhiều thứ có thể sai, và càng khó để tìm ra điều gì sai. Tuy nhiên, với việc các mô hình ngày càng được thương mại hóa và ngày càng nhiều công ty sử dụng các mô hình có sẵn, đây đang trở thành một vấn đề ít hơn.

## Lựa chọn siêu tham số kém

Với cùng một mô hình, một bộ siêu tham số có thể mang lại kết quả hiện đại nhưng một bộ siêu tham số khác có thể khiến mô hình không bao giờ hội tụ. Mô hình phù hợp tuyệt vời với dữ liệu của bạn và việc triển khai của nó là đúng, nhưng một bộ siêu tham số kém có thể khiến mô hình của bạn trở nên vô dụng.

**Vấn đề dữ liệu**

Có nhiều điều có thể sai trong việc thu thập và tiền xử lý dữ liệu có thể khiến mô hình của bạn hoạt động kém, chẳng hạn như các mẫu dữ liệu và nhãn bị ghép sai, nhãn nhiễu, các đặc trưng được chuẩn hóa bằng cách sử dụng số liệu thống kê lỗi thời, và nhiều hơn nữa.

## Lựa chọn đặc trưng kém

Có thể có nhiều đặc trưng khả thi để mô hình của bạn học từ đó. Quá nhiều đặc trưng có thể khiến mô hình của bạn quá khớp với dữ liệu huấn luyện hoặc gây rò rỉ dữ liệu. Quá ít đặc trưng có thể thiếu sức mạnh dự đoán để cho phép mô hình của bạn đưa ra các dự đoán tốt.

Gỡ lỗi nên mang tính phòng ngừa và chữa trị. Bạn nên có những thực hành tốt để giảm thiểu cơ hội lỗi phát sinh cũng như một quy trình để phát hiện, định vị và sửa chữa lỗi. Việc có kỷ luật để tuân thủ cả các thực hành tốt nhất và quy trình gỡ lỗi là rất quan trọng trong việc phát triển, triển khai và vận hành các mô hình ML.

Thật không may, hiện vẫn chưa có một phương pháp khoa học nào để gỡ lỗi trong ML. Tuy nhiên, đã có một số kỹ thuật gỡ lỗi đã được thử và chứng minh bởi các kỹ sư và nhà nghiên cứu ML có kinh nghiệm. Dưới đây là ba trong số đó. Độc giả quan tâm muốn tìm hiểu thêm có thể xem bài đăng tuyệt vời của Andrej Karpathy 'A Recipe for Training Neural Networks'.

**Bắt đầu đơn giản và dần dần thêm các thành phần**

Bắt đầu với mô hình đơn giản nhất và sau đó từ từ thêm các thành phần để xem liệu nó có giúp ích hay làm giảm hiệu suất. Ví dụ, nếu bạn muốn xây dựng một mạng nơ-ron hồi quy (RNN), hãy bắt đầu chỉ với một tầng tế bào RNN trước khi xếp chồng nhiều tầng lại với nhau hoặc thêm nhiều chính quy hóa hơn. Nếu bạn muốn sử dụng một mô hình giống BERT (Devlin et al. 2018), sử dụng cả hàm mất mát mô hình ngôn ngữ che mặt (MLM) và hàm mất mát dự đoán câu tiếp theo (NSP), bạn có thể muốn chỉ sử dụng hàm mất mát MLM trước khi thêm hàm mất mát NSP.

Hiện tại, nhiều người bắt đầu bằng cách sao chép một triển khai mã nguồn mở của một mô hình hiện đại và cắm dữ liệu của riêng họ vào. Trong trường hợp nó hoạt động, thì thật tuyệt vời. Nhưng nếu không, rất khó để gỡ lỗi hệ thống vì vấn đề có thể do bất kỳ thành phần nào trong số nhiều thành phần của mô hình gây ra.

**Quá khớp một batch duy nhất**

Sau khi bạn đã có một triển khai đơn giản của mô hình, hãy thử quá khớp một lượng nhỏ dữ liệu huấn luyện và chạy đánh giá trên cùng dữ liệu đó để đảm bảo rằng nó đạt được mức mất mát nhỏ nhất có thể. Nếu đó là cho nhận dạng hình ảnh, hãy quá khớp trên 10 hình ảnh và xem liệu bạn có thể đạt độ chính xác 100% hay không, hoặc nếu đó là cho dịch máy, hãy quá khớp trên 100 cặp câu và xem liệu bạn có thể đạt điểm BLEU gần 100 hay không. Nếu nó không thể quá khớp một lượng nhỏ dữ liệu, có thể có điều gì đó sai với việc triển khai của bạn.

**Đặt một seed ngẫu nhiên**

Có rất nhiều yếu tố góp phần vào tính ngẫu nhiên của mô hình của bạn: khởi tạo trọng số, dropout, xáo trộn dữ liệu, v.v. Tính ngẫu nhiên làm cho việc so sánh kết quả giữa các thí nghiệm khác nhau trở nên khó khăn – bạn không biết liệu sự thay đổi về hiệu suất là do thay đổi trong mô hình hay do một seed ngẫu nhiên khác. Đặt một seed ngẫu nhiên đảm bảo tính nhất quán giữa các lần chạy khác nhau. Nó cũng cho phép bạn tái tạo lỗi và cho phép người khác tái tạo kết quả của bạn.

## Huấn luyện phân tán (Distributed Training)

Khi các mô hình ngày càng lớn và tốn nhiều tài nguyên hơn, các công ty quan tâm nhiều hơn đến việc huấn luyện ở quy mô lớn. 11 Chuyên môn về khả năng mở rộng rất khó để có được vì nó đòi hỏi phải có quyền truy cập thường xuyên vào các tài nguyên tính toán khổng lồ. Khả năng mở rộng là một chủ đề xứng đáng với một loạt sách. Phần này đề cập đến một số vấn đề đáng chú ý để làm nổi bật những thách thức của việc thực hiện ML ở quy mô lớn và cung cấp một khung sườn giúp bạn lập kế hoạch tài nguyên cho dự án của mình một cách phù hợp.

11 Đối với các sản phẩm phục vụ số lượng lớn người dùng, bạn cũng phải quan tâm đến khả năng mở rộng trong việc phục vụ mô hình, điều này nằm ngoài phạm vi của một dự án ML nên không được đề cập trong sách này.

Việc huấn luyện một mô hình bằng cách sử dụng dữ liệu không vừa với bộ nhớ là điều phổ biến. Điều này đặc biệt phổ biến khi xử lý dữ liệu y tế như quét CT hoặc chuỗi bộ gen. Nó cũng có thể xảy ra với dữ liệu văn bản nếu bạn làm việc cho các nhóm huấn luyện các mô hình ngôn ngữ lớn (ví dụ: OpenAI, Google, NVIDIA, Cohere).

Khi dữ liệu của bạn không vừa với bộ nhớ, các thuật toán tiền xử lý (ví dụ: tập trung về 0, chuẩn hóa, làm trắng), xáo trộn và phân lô dữ liệu của bạn sẽ cần chạy **out of core** và song song. 12 Khi một mẫu dữ liệu của bạn lớn, ví dụ: một máy có thể xử lý vài mẫu cùng lúc, bạn có thể chỉ làm việc được với kích thước batch nhỏ, điều này dẫn đến sự không ổn định cho tối ưu hóa dựa trên gradient descent.

12 Theo Wikipedia, 'Các thuật toán out-of-core là các thuật toán được thiết kế để xử lý dữ liệu quá lớn để vừa với bộ nhớ chính của máy tính cùng một lúc' (s.v. 'Thuật toán bộ nhớ ngoài,' https://oreil.ly/apv5m).

Trong một số trường hợp, một mẫu dữ liệu quá lớn đến mức không thể vừa với bộ nhớ và bạn sẽ phải sử dụng thứ gì đó như **gradient checkpointing**, một kỹ thuật tận dụng sự đánh đổi giữa mức sử dụng bộ nhớ và tính toán để hệ thống của bạn thực hiện nhiều tính toán hơn với ít bộ nhớ hơn. Theo các tác giả của gói mã nguồn mở gradientcheckpointing, 'Đối với các mô hình feed-forward, chúng tôi đã có thể đưa các mô hình lớn hơn hơn 10 lần vào GPU của mình, chỉ với mức tăng 20% thời gian tính toán.' 13 Ngay cả khi một mẫu vừa với bộ nhớ, việc sử dụng checkpointing có thể cho phép bạn đưa nhiều mẫu hơn vào một batch, điều này có thể giúp bạn huấn luyện mô hình nhanh hơn.

13 Tim Salimans, Yaroslav Bulatov, và các cộng tác viên, kho lưu trữ gradient-checkpointing, 2017, https://oreil.ly/GTUgC.

## Song song dữ liệu (Data parallelism)

Hiện nay, việc huấn luyện các mô hình ML trên nhiều máy đã trở thành chuẩn mực. Phương pháp song song hóa phổ biến nhất được hỗ trợ bởi các framework ML hiện đại là song song dữ liệu (data parallelism): bạn chia dữ liệu của mình trên nhiều máy, huấn luyện mô hình của bạn trên tất cả chúng, và tích lũy gradient. Điều này dẫn đến một vài vấn đề.

Một vấn đề thách thức là làm thế nào để tích lũy gradient từ các máy khác nhau một cách chính xác và hiệu quả. Vì mỗi máy tạo ra gradient riêng của mình, nếu mô hình của bạn đợi tất cả chúng hoàn thành một lần chạy – **gradient descent ngẫu nhiên đồng bộ (synchronous stochastic gradient descent - SGD)** – những tác nhân chậm trễ (**stragglers**) sẽ làm toàn bộ hệ thống chậm lại, lãng phí thời gian và tài nguyên. 14 Vấn đề tác nhân chậm trễ gia tăng theo số lượng máy, vì càng nhiều worker thì càng có khả năng ít nhất một worker sẽ chạy chậm bất thường trong một lần lặp nhất định. Tuy nhiên, đã có nhiều thuật toán giải quyết hiệu quả vấn đề này. 15

14 Dipankar Das, Sasikanth Avancha, Dheevatsa Mudigere, Karthikeyan Vaidynathan, Srinivas Sridharan, Dhiraj Kalamkar, Bharat Kaul, và Pradeep Dubey, 'Distributed Deep Learning Using Synchronous Stochastic Gradient Descent,' arXiv, ngày 22 tháng 2 năm 2016, https://oreil.ly/ma8Y6.

15 Jianmin Chen, Xinghao Pan, Rajat Monga, Samy Bengio, và Rafal Jozefowicz, 'Revisiting Distributed Synchronous SGD,' ICLR 2017, https://oreil.ly/dzVZ5; Matei Zaharia, Andy Konwinski, Anthony D. Joseph, Randy Katz, và Ion Stoica, 'Improving MapReduce Performance in Heterogeneous Environments,' 8th USENIX Symposium on Operating Systems Design and Implementation, https://oreil.ly/FWswd; Aaron Harlap, Henggang Cui, Wei Dai, Jinliang Wei, Gregory R. Ganger, Phillip B. Gibbons, Garth A. Gibson, và Eric P. Xing, 'Addressing the Straggler Problem for Iterative Convergent Parallel ML' (SoCC '16, Santa Clara, CA, ngày 5-7 tháng 10 năm 2016), https://oreil.ly/wZgOO.

Nếu mô hình của bạn cập nhật trọng số bằng cách sử dụng gradient từ mỗi máy riêng biệt – **SGD bất đồng bộ (asynchronous SGD)** – thì vấn đề lỗi thời gradient có thể trở thành một vấn đề bởi vì các gradient từ một máy đã làm cho các trọng số thay đổi trước khi các gradient từ một máy khác đến. 16

16 Jeffrey Dean, Greg Corrado, Rajat Monga, Kai Chen, Matthieu Devin, Mark Mao, Marc'aurelio Ranzato, et al., 'Large Scale Distributed Deep Networks,' NIPS 2012, https://oreil.ly/EWPun.

Sự khác biệt giữa SGD đồng bộ và SGD bất đồng bộ được minh họa trong Hình 6-6.

Hình 6-6. SGD đồng bộ so với SGD bất đồng bộ cho song song dữ liệu. Nguồn: Chuyển thể từ ảnh của Jim Dowling 17

![Image](output_content/DMLS_artifacts/image_000057_359c159e41f82646a969f5b3726bc98e1589c968c43686b049eb0f9c84af4446.png)

17 Jim Dowling, 'Distributed TensorFlow,' O'Reilly Media, ngày 19 tháng 12 năm 2017, https://oreil.ly/VYlOP.

Về lý thuyết, SGD bất đồng bộ hội tụ nhưng yêu cầu nhiều bước hơn SGD đồng bộ. Tuy nhiên, trên thực tế, khi số lượng trọng số lớn, các bản cập nhật gradient có xu hướng thưa thớt, nghĩa là hầu hết các bản cập nhật gradient chỉ sửa đổi một phần nhỏ các tham số, và ít có khả năng hai bản cập nhật gradient từ các máy khác nhau sẽ sửa đổi cùng một trọng số. Khi các bản cập nhật gradient thưa thớt, lỗi thời gradient trở thành ít vấn đề hơn và mô hình hội tụ tương tự cho cả SGD đồng bộ và bất đồng bộ. 18

18 Feng Niu, Benjamin Recht, Christopher Ré, và Stephen J. Wright, 'Hogwild!: A Lock-Free Approach to Parallelizing Stochastic Gradient Descent,' 2011, https://oreil.ly/sAEbv.

Một vấn đề khác là việc phân tán mô hình của bạn trên nhiều máy có thể khiến kích thước batch của bạn trở nên rất lớn. Nếu một máy xử lý một batch có kích thước 1.000, thì 1.000 máy sẽ xử lý một batch có kích thước 1 triệu (GPT-3 175B của OpenAI sử dụng kích thước batch 3.2 triệu vào năm 2020). 19 Để đơn giản hóa quá mức tính toán, nếu huấn luyện một epoch trên một máy mất 1 triệu bước, thì huấn luyện trên 1.000 máy có thể chỉ mất 1.000 bước. Một cách tiếp cận trực quan là tăng tốc độ học để tính đến việc học nhiều hơn ở mỗi bước, nhưng chúng ta cũng không thể làm cho tốc độ học quá lớn vì nó sẽ dẫn đến hội tụ không ổn định. Trên thực tế, việc tăng kích thước batch vượt quá một điểm nhất định sẽ mang lại lợi ích giảm dần. 20

19 Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, et al., 'Language Models Are Few-Shot Learners,' arXiv, ngày 28 tháng 5 năm 2020, https://oreil.ly/qjg2S.

20 Sam McCandlish, Jared Kaplan, Dario Amodei, và OpenAI Dota Team, 'An Empirical Model of Large-Batch Training,' arXiv, ngày 14 tháng 12 năm 2018, https://oreil.ly/mcjbV; Christopher J. Shallue, Jaehoon Lee, Joseph Antognini, Jascha Sohl-Dickstein, Roy Frostig, và George E. Dahl, 'Measuring the Effects of Data Parallelism on Neural Network Training,' Journal of Machine Learning Research 20 (2019): 1–49, https://oreil.ly/YAEOM.

Cuối cùng nhưng không kém phần quan trọng, với cùng một thiết lập mô hình, **worker** chính đôi khi sử dụng nhiều tài nguyên hơn đáng kể so với các **worker** khác. Nếu vậy, để tận dụng tối đa tất cả các máy, bạn cần tìm cách cân bằng khối lượng công việc giữa chúng. Cách dễ nhất, nhưng không phải hiệu quả nhất, là sử dụng kích thước batch nhỏ hơn trên **worker** chính và kích thước batch lớn hơn trên các **worker** khác.

## Song song mô hình (Model parallelism)

Với song song dữ liệu, mỗi **worker** có bản sao riêng của toàn bộ mô hình và thực hiện tất cả các tính toán cần thiết cho bản sao mô hình của nó. Song song mô hình (model parallelism) là khi các thành phần khác nhau của mô hình được huấn luyện trên các máy khác nhau, như được hiển thị trong Hình 6-7. Ví dụ, máy 0 xử lý tính toán cho hai lớp đầu tiên trong khi máy 1 xử lý hai lớp tiếp theo, hoặc một số máy có thể xử lý forward pass trong khi một số máy khác xử lý backward pass.

Hình 6-7. Song song dữ liệu và song song mô hình. Nguồn: Chuyển thể từ ảnh của Jure Leskovec 21

![Image](output_content/DMLS_artifacts/image_000058_22a24afbd93e23cfb5ee1b0724d3b6c56e5a73e689d2290e1bb2fa55bb2b40eb.png)

21 Jure Leskovec, khóa học Mining Massive Datasets, Stanford, bài giảng 13, 2020, https://oreil.ly/gZcja.

Song song mô hình có thể gây hiểu lầm vì trong một số trường hợp, tính song song không có nghĩa là các phần khác nhau của mô hình trên các máy khác nhau được thực thi song song. Ví dụ, nếu mô hình của bạn là một ma trận khổng lồ và ma trận đó được chia thành hai nửa trên hai máy, thì hai nửa này có thể được thực thi song song. Tuy nhiên, nếu mô hình của bạn là một mạng nơ-ron và bạn đặt lớp đầu tiên trên máy 1 và lớp thứ hai trên máy 2, và lớp 2 cần đầu ra từ lớp 1 để thực thi, thì máy 2 phải đợi máy 1 hoàn thành trước để chạy.

**Song song đường ống (Pipeline parallelism)** là một kỹ thuật thông minh để làm cho các thành phần khác nhau của một mô hình trên các máy khác nhau chạy song song hơn. Có nhiều biến thể của kỹ thuật này, nhưng ý tưởng chính là chia nhỏ quá trình tính toán của mỗi máy thành nhiều phần. Khi máy 1 hoàn thành phần tính toán đầu tiên, nó chuyển kết quả sang máy 2, sau đó tiếp tục sang phần thứ hai, v.v. Máy 2 giờ đây có thể thực hiện tính toán của mình trên phần đầu tiên trong khi máy 1 thực hiện tính toán của mình trên phần thứ hai.

Để cụ thể hóa điều này, hãy xem xét bạn có bốn máy khác nhau và các lớp thứ nhất, thứ hai, thứ ba và thứ tư lần lượt nằm trên máy 1, 2, 3 và 4. Với song song đường ống, mỗi mini-batch được chia thành bốn micro-batch. Máy 1 tính toán lớp đầu tiên trên micro-batch đầu tiên, sau đó máy 2 tính toán lớp thứ hai trên kết quả của máy 1 trong khi máy 1 tính toán lớp đầu tiên trên micro-batch thứ hai, và cứ thế tiếp tục. Hình 6-8 cho thấy song song đường ống trông như thế nào trên bốn máy; mỗi máy chạy cả forward pass và backward pass cho một thành phần của mạng nơ-ron.

Hình 6-8. Song song đường ống cho một mạng nơ-ron trên bốn máy; mỗi máy chạy cả forward pass (F) và backward pass (B) cho một thành phần của mạng nơ-ron. Nguồn: Chuyển thể từ ảnh của Huang et al. 22

![Image](output_content/DMLS_artifacts/image_000059_54d25fbb6b720fc1c234824473a00c198c25f67fd5ad36256a46965b02f3d1ce.png)

22 Yanping Huang, Youlong Cheng, Ankur Bapna, Orhan Firat, Mia Xu Chen, Dehao Chen, HyoukJoong Lee, et al., 'GPipe: Easy Scaling with Micro-Batch Pipeline Parallelism,' arXiv, ngày 25 tháng 7 năm 2019, https://oreil.ly/wehkx.

Song song mô hình và song song dữ liệu không loại trừ lẫn nhau. Nhiều công ty sử dụng cả hai phương pháp để tận dụng tốt hơn phần cứng của họ, mặc dù việc thiết lập để sử dụng cả hai phương pháp có thể đòi hỏi nỗ lực kỹ thuật đáng kể.

## AutoML

Có một câu đùa rằng một nhà nghiên cứu ML giỏi là người sẽ tự động hóa bản thân mình ra khỏi công việc, thiết kế một thuật toán AI đủ thông minh để tự thiết kế. Điều đó thật hài hước cho đến Hội nghị TensorFlow Dev Summit 2018, nơi Jeff Dean lên sân khấu và tuyên bố rằng Google có ý định thay thế chuyên môn ML bằng sức mạnh tính toán gấp 100 lần, giới thiệu AutoML trước sự phấn khích và kinh hoàng của cộng đồng. Thay vì trả tiền cho một nhóm 100 nhà nghiên cứu/kỹ sư ML để tinh chỉnh các mô hình khác nhau và cuối cùng chọn một mô hình không tối ưu, tại sao không sử dụng số tiền đó vào tính toán để tìm kiếm mô hình tối ưu? Một ảnh chụp màn hình từ bản ghi sự kiện được hiển thị trong Hình 6-9.

Hình 6-9. Jeff Dean công bố AutoML của Google tại TensorFlow Dev Summit 2018

![Image](output_content/DMLS_artifacts/image_000060_9e66f8980c8ca6fa7202e33ae25ade8a56119e06b40347ed65ddcb13b56706da.png)

## AutoML mềm: Tinh chỉnh siêu tham số (Hyperparameter tuning)

AutoML đề cập đến việc tự động hóa quá trình tìm kiếm các thuật toán ML để giải quyết các vấn đề trong thế giới thực. Một dạng nhẹ, và là dạng phổ biến nhất, của AutoML trong sản xuất là **tinh chỉnh siêu tham số (hyperparameter tuning)**. Một siêu tham số là một tham số do người dùng cung cấp có giá trị được sử dụng để kiểm soát quá trình học, ví dụ: tốc độ học, kích thước batch, số lớp ẩn, số đơn vị ẩn, xác suất dropout, **β1** và **β2** trong bộ tối ưu hóa Adam, v.v. Ngay cả lượng tử hóa – ví dụ: liệu có sử dụng 32 bit, 16 bit hay 8 bit để biểu diễn một số hoặc một hỗn hợp các biểu diễn này – cũng có thể được coi là một siêu tham số cần tinh chỉnh. 23

23 Chúng ta sẽ đề cập đến lượng tử hóa trong Chương 7.

Với các bộ siêu tham số khác nhau, cùng một mô hình có thể mang lại hiệu suất khác biệt đáng kể trên cùng một bộ dữ liệu. Melis et al. đã chỉ ra trong bài báo năm 2018 của họ 'On the State of the Art of Evaluation in Neural Language Models' rằng các mô hình yếu hơn với siêu tham số được tinh chỉnh tốt có thể vượt trội hơn các mô hình mạnh hơn, phức tạp hơn. Mục tiêu của tinh chỉnh siêu tham số là tìm ra bộ siêu tham số tối ưu cho một mô hình nhất định trong không gian tìm kiếm – hiệu suất của mỗi bộ được đánh giá trên một tập kiểm định.

Mặc dù biết tầm quan trọng của nó, nhiều người vẫn bỏ qua các phương pháp tiếp cận có hệ thống để tinh chỉnh siêu tham số, thay vào đó là một cách tiếp cận thủ công, dựa trên cảm tính. Phổ biến nhất có lẽ là **graduate student descent (GSD)**, một kỹ thuật trong đó một sinh viên sau đại học mày mò với các siêu tham số cho đến khi mô hình hoạt động. 24

24 GSD là một kỹ thuật được ghi chép tốt. Xem 'How Do People Come Up With All These Crazy Deep Learning Architectures?,' Reddit, https://oreil.ly/5vEsH; 'Debate About Science at Organizations like Google Brain/ FAIR/DeepMind,' Reddit, https://oreil.ly/2K77r; 'Grad Student Descent,' Science Dryad, ngày 25 tháng 1 năm 2014, https://oreil.ly/dIR9r; và Guy Zyskind (@GuyZys), 'Grad Student Descent: the preferred #nonlinear #optimization technique #machinelearning,' Twitter, ngày 27 tháng 4 năm 2015, https://oreil.ly/SW1or.

Tuy nhiên, ngày càng nhiều người áp dụng tinh chỉnh siêu tham số như một phần của quy trình chuẩn của họ. Các framework ML phổ biến hoặc đi kèm với các tiện ích tích hợp sẵn hoặc có các tiện ích của bên thứ ba để tinh chỉnh siêu tham số – ví dụ: scikit-learn với auto-sklearn, 25 TensorFlow với Keras Tuner, và Ray với Tune. Các phương pháp phổ biến để tinh chỉnh siêu tham số bao gồm tìm kiếm ngẫu nhiên, 26 tìm kiếm lưới và tối ưu hóa Bayes. 27 Cuốn sách AutoML: Methods, Systems, Challenges của nhóm AutoML tại Đại học Freiburg dành chương đầu tiên (mà bạn có thể đọc trực tuyến miễn phí) cho tối ưu hóa siêu tham số.

25 auto-sklearn 2.0 cũng cung cấp khả năng lựa chọn mô hình cơ bản.

26 Nhóm của chúng tôi tại NVIDIA đã phát triển Milano, một công cụ độc lập với framework để tinh chỉnh siêu tham số tự động bằng cách sử dụng tìm kiếm ngẫu nhiên.

27 Một thực hành phổ biến mà tôi đã quan sát là bắt đầu với tìm kiếm ngẫu nhiên từ thô đến tinh (coarse-to-fine), sau đó thử nghiệm với tìm kiếm Bayes hoặc tìm kiếm lưới khi không gian tìm kiếm đã được giảm đáng kể.

Khi tinh chỉnh siêu tham số, hãy nhớ rằng hiệu suất của mô hình có thể nhạy cảm hơn với sự thay đổi của một siêu tham số này hơn siêu tham số khác, và do đó các siêu tham số nhạy cảm nên được tinh chỉnh cẩn thận hơn.

![Image](output_content/DMLS_artifacts/image_000061_ab7bb69a332cc858c04f0aeeb9fe39b76af07ad29f116626e7fa2e56bc9074b0.png)

Điều cực kỳ quan trọng là không bao giờ sử dụng tập kiểm thử của bạn để tinh chỉnh siêu tham số. Chọn bộ siêu tham số tốt nhất cho một mô hình dựa trên hiệu suất của nó trên tập kiểm định, sau đó báo cáo hiệu suất cuối cùng của mô hình trên tập kiểm thử. Nếu bạn sử dụng tập kiểm thử của bạn để tinh chỉnh siêu tham số, bạn có nguy cơ làm mô hình của mình quá khớp với tập kiểm thử.

## AutoML cứng: Tìm kiếm kiến trúc và bộ tối ưu hóa học được

Một số nhóm đưa việc tinh chỉnh siêu tham số lên một tầm cao mới: điều gì sẽ xảy ra nếu chúng ta coi các thành phần khác của một mô hình hoặc toàn bộ mô hình là siêu tham số. Kích thước của một lớp tích chập hoặc có hay không có một lớp bỏ qua có thể được coi là một siêu tham số. Thay vì tự tay đặt một lớp pooling sau một lớp tích chập hoặc ReLu (đơn vị tuyến tính được sửa đổi) sau tuyến tính, bạn cung cấp cho thuật toán của mình các khối xây dựng này và để nó tự tìm ra cách kết hợp chúng. Lĩnh vực nghiên cứu này được gọi là tìm kiếm kiến trúc, hoặc tìm kiếm kiến trúc mạng nơ-ron (NAS) đối với mạng nơ-ron, vì nó tìm kiếm kiến trúc mô hình tối ưu.

Một thiết lập NAS bao gồm ba thành phần:

**Không gian tìm kiếm**

Xác định các kiến trúc mô hình khả thi – tức là các khối xây dựng để lựa chọn và các ràng buộc về cách chúng có thể được kết hợp.

## Chiến lược ước tính hiệu suất

Để đánh giá hiệu suất của một kiến trúc ứng cử viên mà không cần phải huấn luyện từng kiến trúc ứng cử viên từ đầu cho đến khi hội tụ. Khi chúng ta có một số lượng lớn kiến trúc ứng cử viên, chẳng hạn 1.000, việc huấn luyện tất cả chúng cho đến khi hội tụ có thể tốn kém.

**Chiến lược tìm kiếm**

Để khám phá không gian tìm kiếm. Một cách tiếp cận đơn giản là tìm kiếm ngẫu nhiên – chọn ngẫu nhiên từ tất cả các cấu hình có thể – điều này không phổ biến vì nó cực kỳ tốn kém ngay cả đối với NAS. Các cách tiếp cận phổ biến bao gồm học tăng cường (thưởng cho các lựa chọn cải thiện ước tính hiệu suất) và tiến hóa (thêm các đột biến vào một kiến trúc, chọn những kiến trúc hoạt động tốt nhất, thêm đột biến vào chúng, v.v.). 28

28 Barret Zoph và Quoc V. Le, 'Neural Architecture Search with Reinforcement Learning,' arXiv, ngày 5 tháng 11 năm 2016, https://oreil.ly/FhsuQ; Esteban Real, Alok Aggarwal, Yanping Huang, và Quoc V. Le, 'Regularized Evolution for Image Classifier Architecture Search,' AAAI 2019, https://oreil.ly/FWYjn.

Đối với NAS, không gian tìm kiếm là rời rạc – kiến trúc cuối cùng chỉ sử dụng một trong các tùy chọn có sẵn cho mỗi lớp/thao tác, 29 và bạn phải cung cấp tập hợp các khối xây dựng. Các khối xây dựng phổ biến là các phép tích chập khác nhau với kích thước khác nhau, tuyến tính, các hàm kích hoạt khác nhau, pooling, identity, zero, v.v. Tập hợp các khối xây dựng thay đổi dựa trên kiến trúc cơ sở, ví dụ: mạng nơ-ron tích chập hoặc transformers.

29 Bạn có thể làm cho không gian tìm kiếm liên tục để cho phép khả năng phân biệt, nhưng kiến trúc kết quả phải được chuyển đổi thành kiến trúc rời rạc. Xem 'DARTS: Differentiable Architecture Search' (Liu et al. 2018).

Trong một quy trình huấn luyện ML điển hình, bạn có một mô hình và sau đó là một quy trình học, một thuật toán giúp mô hình của bạn tìm ra tập hợp các tham số nhằm tối thiểu hóa một hàm mục tiêu nhất định cho một tập dữ liệu nhất định. Quy trình học phổ biến nhất cho mạng nơ-ron ngày nay là **gradient descent**, tận dụng một bộ tối ưu hóa để chỉ định cách cập nhật trọng số của mô hình khi có các cập nhật gradient. 30 Các bộ tối ưu hóa phổ biến, như bạn có thể đã biết, là Adam, Momentum, SGD, v.v. Về lý thuyết, bạn có thể bao gồm các bộ tối ưu hóa như các khối xây dựng trong NAS và tìm kiếm bộ nào hoạt động tốt nhất. Trên thực tế, điều này khó thực hiện, vì các bộ tối ưu hóa nhạy cảm với việc cài đặt các siêu tham số của chúng, và các siêu tham số mặc định thường không hoạt động tốt trên các kiến trúc khác nhau.

30 Chúng ta sẽ đề cập chi tiết hơn về các quy trình học và bộ tối ưu hóa trong phần 'Basic ML Reviews' trong kho lưu trữ GitHub của sách.

Điều này dẫn đến một hướng nghiên cứu thú vị: điều gì sẽ xảy ra nếu chúng ta thay thế các hàm chỉ định quy tắc cập nhật bằng một mạng nơ-ron? Mức độ cập nhật trọng số của mô hình sẽ được tính toán bởi mạng nơ-ron này. Cách tiếp cận này tạo ra các **bộ tối ưu hóa học được (learned optimizers)**, trái ngược với các bộ tối ưu hóa được thiết kế thủ công.

Vì các bộ tối ưu hóa học được là mạng nơ-ron, chúng cần được huấn luyện. Bạn có thể huấn luyện bộ tối ưu hóa học được của mình trên cùng bộ dữ liệu mà bạn đang huấn luyện phần còn lại của mạng nơ-ron của mình, nhưng điều này yêu cầu bạn phải huấn luyện một bộ tối ưu hóa mỗi khi bạn có một tác vụ.

Một cách tiếp cận khác là huấn luyện một bộ tối ưu hóa học được một lần trên một tập hợp các tác vụ hiện có – sử dụng tổng hợp lỗi trên các tác vụ đó làm hàm mất mát và các bộ tối ưu hóa được thiết kế sẵn làm quy tắc học – và sử dụng nó cho mọi tác vụ mới sau đó. Ví dụ, Metz et al. đã xây dựng một tập hợp hàng nghìn tác vụ để huấn luyện các bộ tối ưu hóa học được. Bộ tối ưu hóa học được của họ đã có thể tổng quát hóa cho cả các bộ dữ liệu và miền mới cũng như các kiến trúc mới. 31 Và vẻ đẹp của cách tiếp cận này là bộ tối ưu hóa học được sau đó có thể được sử dụng để huấn luyện một bộ tối ưu hóa học được tốt hơn, một thuật toán tự cải thiện chính nó.

31 Luke Metz, Niru Maheswaranathan, C. Daniel Freeman, Ben Poole, và Jascha Sohl-Dickstein, 'Tasks, Stability, Architecture, and Compute: Training More Effective Learned Optimizers, and Using Them to Train Themselves,' arXiv, ngày 23 tháng 9 năm 2020, https://oreil.ly/IH7eT.

Dù là tìm kiếm kiến trúc hay học siêu cấp các quy tắc học, chi phí huấn luyện ban đầu đủ đắt đỏ đến nỗi chỉ một số ít công ty trên thế giới có thể đủ khả năng theo đuổi chúng. Tuy nhiên, điều quan trọng là những người quan tâm đến ML trong sản xuất phải nhận thức được sự tiến bộ trong AutoML vì hai lý do. Thứ nhất, các kiến trúc và bộ tối ưu hóa học được tạo ra có thể cho phép các thuật toán ML hoạt động sẵn sàng trên nhiều tác vụ thực tế, tiết kiệm thời gian và chi phí sản xuất, cả trong quá trình huấn luyện và suy luận. Ví dụ, EfficientNets, một họ mô hình do nhóm AutoML của Google tạo ra, vượt qua độ chính xác hiện đại với hiệu suất tốt hơn tới 10 lần. 32 Thứ hai, chúng có thể giải quyết nhiều tác vụ trong thế giới thực trước đây là bất khả thi với các kiến trúc và bộ tối ưu hóa hiện có.

32 Mingxing Tan và Quoc V. Le, 'EfficientNet: Improving Accuracy and Efficiency through AutoML and Model Scaling,' Google AI Blog, ngày 29 tháng 5 năm 2019, https://oreil.ly/gonEn.

## Bốn giai đoạn phát triển mô hình ML

Trước khi chúng ta chuyển sang huấn luyện mô hình, hãy cùng xem xét bốn giai đoạn phát triển mô hình ML. Khi bạn đã quyết định khám phá ML, chiến lược của bạn phụ thuộc vào giai đoạn áp dụng ML mà bạn đang ở. Có bốn giai đoạn áp dụng ML. Các giải pháp từ một giai đoạn có thể được sử dụng làm đường cơ sở để đánh giá các giải pháp từ giai đoạn tiếp theo:

## Giai đoạn 1. Trước khi học máy

Nếu đây là lần đầu tiên bạn thử thực hiện loại dự đoán này từ loại dữ liệu này, hãy bắt đầu với các giải pháp không phải ML. Cách tiếp cận đầu tiên của bạn đối với vấn đề có thể là các heuristic đơn giản nhất. Ví dụ, để dự đoán chữ cái mà người dùng sẽ gõ tiếp theo trong tiếng Anh, bạn có thể hiển thị ba chữ cái tiếng Anh phổ biến nhất là 'e,' 't,' và 'a,' điều này có thể giúp độ chính xác của bạn đạt 30%.

Bảng tin Facebook được giới thiệu vào năm 2006 mà không có bất kỳ thuật toán thông minh nào – các bài đăng được hiển thị theo thứ tự thời gian, như được hiển thị trong Hình 6-10. 33 Mãi đến năm 2011, Facebook mới bắt đầu hiển thị các bản cập nhật tin tức mà bạn quan tâm nhất ở đầu bảng tin.

Hình 6-10. Bảng tin Facebook khoảng năm 2006. Nguồn: Iveta Ryšavá 34

![Image](output_content/DMLS_artifacts/image_000062_ab0209dbe731f3a0202aa25b49992131e68b0510a6eb2b20d85fe46b2dc8efd1.png)

33 Samantha Murphy, 'The Evolution of Facebook News Feed,' Mashable, ngày 12 tháng 3 năm 2013, https://oreil.ly/1HMXh.

34 Iveta Ryšavá, 'What Mark Zuckerberg's News Feed Looked Like in 2006,' Newsfeed.org, ngày 14 tháng 1 năm 2016, https://oreil.ly/XZT6Q.

Theo Martin Zinkevich trong tác phẩm 'Rules of Machine Learning: Best Practices for ML Engineering' tuyệt vời của ông: 'Nếu bạn nghĩ rằng học máy sẽ mang lại cho bạn một sự tăng cường 100%, thì một heuristic sẽ giúp bạn đạt được 50% chặng đường.' 35 Bạn thậm chí có thể thấy rằng các giải pháp không phải ML hoạt động tốt và bạn chưa cần ML.

35 Martin Zinkevich, 'Rules of Machine Learning: Best Practices for ML Engineering,' Google, 2019, https://oreil.ly/YtEsN.

- Giai đoạn 2. Các mô hình học máy đơn giản nhất

Đối với mô hình ML đầu tiên của bạn, bạn muốn bắt đầu với một thuật toán đơn giản, một cái gì đó cung cấp cho bạn cái nhìn sâu sắc về cách hoạt động của nó để cho phép bạn xác nhận tính hữu ích của việc định hình vấn đề và dữ liệu của bạn. Hồi quy logistic, cây tăng cường gradient, k-nearest neighbors có thể rất tuyệt vời cho điều đó. Chúng cũng dễ triển khai và vận hành hơn, cho phép bạn nhanh chóng xây dựng một framework từ kỹ thuật dữ liệu đến phát triển và triển khai mà bạn có thể thử nghiệm và đạt được sự tự tin.

- Giai đoạn 3. Tối ưu hóa các mô hình đơn giản
Khi bạn đã có framework ML của mình, bạn có thể tập trung vào việc tối ưu hóa các mô hình ML đơn giản với các hàm mục tiêu khác nhau, tìm kiếm siêu tham số, kỹ thuật đặc trưng, nhiều dữ liệu hơn và các mô hình tổ hợp.

- Giai đoạn 4. Các mô hình phức tạp

Khi bạn đã đạt đến giới hạn của các mô hình đơn giản và trường hợp sử dụng của bạn yêu cầu cải thiện mô hình đáng kể, hãy thử nghiệm với các mô hình phức tạp hơn.

Bạn cũng sẽ muốn thử nghiệm để tìm ra tốc độ suy giảm của mô hình trong môi trường sản phẩm (ví dụ: tần suất cần phải huấn luyện lại) để bạn có thể xây dựng cơ sở hạ tầng hỗ trợ yêu cầu huấn luyện lại này. 36

36 Chúng ta sẽ đi sâu về tần suất cập nhật mô hình trong Chương 9.

## Đánh giá ngoại tuyến mô hình (Model Offline Evaluation)

Một câu hỏi phổ biến nhưng khá khó mà tôi thường gặp khi giúp các công ty với chiến lược ML của họ là: 'Làm thế nào để tôi biết các mô hình ML của chúng tôi có tốt không?' Trong một trường hợp, một công ty đã triển khai ML để phát hiện xâm nhập vào 100 máy bay không người lái giám sát, nhưng họ không có cách nào để đo lường bao nhiêu vụ xâm nhập mà hệ thống của họ đã không phát hiện được, và họ không thể quyết định liệu một thuật toán ML này có tốt hơn thuật toán ML kia cho nhu cầu của họ hay không.

Việc thiếu hiểu biết rõ ràng về cách đánh giá hệ thống ML của bạn không nhất thiết là lý do khiến dự án ML của bạn thất bại, nhưng nó có thể khiến việc tìm ra giải pháp tốt nhất cho nhu cầu của bạn trở nên bất khả thi, và khiến việc thuyết phục các nhà quản lý của bạn áp dụng ML trở nên khó khăn hơn. Bạn có thể muốn hợp tác với đội kinh doanh để phát triển các chỉ số đánh giá mô hình phù hợp hơn với hoạt động kinh doanh của công ty bạn. 37

37 Xem phần 'Business and ML Objectives' trên trang 26.

Lý tưởng nhất, các phương pháp đánh giá nên giống nhau trong cả quá trình phát triển và sản xuất. Nhưng trong nhiều trường hợp, lý tưởng đó là bất khả thi vì trong quá trình phát triển, bạn có nhãn thực tế, nhưng trong sản xuất, bạn thì không.

Đối với một số tác vụ nhất định, có thể suy luận hoặc ước tính nhãn trong môi trường sản phẩm dựa trên phản hồi của người dùng, như đã đề cập trong phần 'Natural Labels' trên trang 91. Ví dụ, đối với tác vụ khuyến nghị, có thể suy luận xem một khuyến nghị có tốt hay không bằng việc người dùng có nhấp vào nó hay không. Tuy nhiên, có nhiều thiên lệch liên quan đến điều này.

Đối với các tác vụ khác, bạn có thể không thể đánh giá trực tiếp hiệu suất của mô hình trong môi trường sản phẩm và có thể phải dựa vào việc giám sát rộng rãi để phát hiện các thay đổi và lỗi trong hiệu suất hệ thống ML của bạn. Chúng ta sẽ đề cập đến giám sát trong Chương 8.

Sau khi mô hình của bạn được triển khai, bạn sẽ cần tiếp tục giám sát và kiểm thử mô hình trong môi trường sản phẩm. Trong phần này, chúng ta sẽ thảo luận về các phương pháp để đánh giá hiệu suất của mô hình trước khi nó được triển khai. Chúng ta sẽ bắt đầu với các đường cơ sở mà chúng ta sẽ đánh giá các mô hình của mình. Sau đó, chúng ta sẽ đề cập đến một số phương pháp phổ biến để đánh giá mô hình của bạn ngoài các chỉ số độ chính xác tổng thể.

## Đường cơ sở (Baselines)

Có người từng nói với tôi rằng mô hình sinh mới của cô ấy đạt điểm FID 10.3 trên ImageNet. 38 Tôi không biết con số này có ý nghĩa gì hay liệu mô hình của cô ấy có hữu ích cho vấn đề của tôi hay không.

38 Fréchet inception distance, một chỉ số phổ biến để đo chất lượng của hình ảnh tổng hợp. Giá trị càng nhỏ, chất lượng càng cao.

Một lần khác, tôi đã giúp một công ty triển khai một mô hình phân loại mà trong đó lớp tích cực xuất hiện 90% thời gian. Một kỹ sư ML trong nhóm nói với tôi, đầy phấn khích, rằng mô hình ban đầu của họ đạt điểm F1 là 0.90. Tôi hỏi anh ấy so với ngẫu nhiên thì thế nào. Anh ấy không biết. Hóa ra, vì đối với tác vụ của anh ấy, lớp TÍCH CỰC chiếm 90% nhãn, nếu mô hình của anh ấy ngẫu nhiên xuất ra lớp tích cực 90% thời gian, điểm F1 của nó cũng sẽ khoảng 0.90. 39 Mô hình của anh ấy có thể cũng đang đưa ra các dự đoán ngẫu nhiên. 40

39 Trong trường hợp này, độ chính xác sẽ vào khoảng 0.80.

40 Xem lại phần 'Using the right evaluation metrics' trên trang 106 để tìm hiểu lại về tính bất đối xứng của F1.

Các chỉ số đánh giá, tự bản thân chúng, có ý nghĩa rất ít. Khi đánh giá mô hình của bạn, điều cần thiết là phải biết đường cơ sở mà bạn đang đánh giá nó dựa vào. Các đường cơ sở chính xác nên thay đổi từ trường hợp sử dụng này sang trường hợp sử dụng khác, nhưng đây là năm đường cơ sở có thể hữu ích trên các trường hợp sử dụng:

**Đường cơ sở ngẫu nhiên**

Nếu mô hình của chúng ta chỉ dự đoán ngẫu nhiên, hiệu suất mong đợi là bao nhiêu? Các dự đoán được tạo ra ngẫu nhiên theo một phân phối cụ thể, có thể là phân phối đều hoặc phân phối nhãn của tác vụ.

Ví dụ, hãy xem xét tác vụ có hai nhãn, TIÊU CỰC (NEGATIVE) xuất hiện 90% thời gian và TÍCH CỰC (POSITIVE) xuất hiện 10% thời gian. Bảng 6-2 cho thấy điểm F1 và độ chính xác của các mô hình đường cơ sở thực hiện dự đoán ngẫu nhiên. Tuy nhiên, như một bài tập để xem việc có trực giác về các giá trị này khó khăn như thế nào đối với hầu hết mọi người, hãy thử tính toán các con số thô này trong đầu trước khi xem bảng.

Bảng 6-2. Điểm F1 và độ chính xác của một mô hình đường cơ sở dự đoán ngẫu nhiên

| Phân phối ngẫu nhiên      | Ý nghĩa                                                           |    F1 | Độ chính xác |
|---------------------------|-------------------------------------------------------------------|-------|------------|
| Ngẫu nhiên đều            | Dự đoán mỗi nhãn với xác suất bằng nhau (50%)                     | 0.167 |       0.5  |
| Phân phối nhãn của tác vụ | Dự đoán TIÊU CỰC 90% thời gian, và TÍCH CỰC 10% thời gian          | 0.1   |       0.82 |

**Heuristic đơn giản**

Hãy quên ML đi. Nếu bạn chỉ đưa ra dự đoán dựa trên các heuristic đơn giản, bạn sẽ mong đợi hiệu suất như thế nào? Ví dụ, nếu bạn muốn xây dựng một hệ thống xếp hạng các mục trên bảng tin của người dùng với mục tiêu khiến người dùng đó dành nhiều thời gian hơn trên bảng tin, người dùng sẽ dành bao nhiêu thời gian nếu bạn chỉ xếp hạng tất cả các mục theo thứ tự thời gian đảo ngược, hiển thị mục mới nhất trước?

**Đường cơ sở quy tắc không (Zero rule baseline)**

Đường cơ sở quy tắc không là một trường hợp đặc biệt của đường cơ sở heuristic đơn giản khi mô hình đường cơ sở của bạn luôn dự đoán lớp phổ biến nhất.

Ví dụ, đối với tác vụ khuyến nghị ứng dụng mà người dùng có nhiều khả năng sử dụng tiếp theo trên điện thoại của họ, mô hình đơn giản nhất sẽ là khuyến nghị ứng dụng họ sử dụng thường xuyên nhất. Nếu heuristic đơn giản này có thể dự đoán ứng dụng tiếp theo chính xác 70% thời gian, thì bất kỳ mô hình nào bạn xây dựng đều phải vượt trội hơn nó một cách đáng kể để biện minh cho sự phức tạp gia tăng.