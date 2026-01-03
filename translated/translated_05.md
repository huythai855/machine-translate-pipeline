## Các đầu ra của các mô hình khác

Chẳng hạn như nếu một hệ thống hiện có phân loại cái này là KHẨN CẤP (EMERGENT)

Sau khi bạn đã viết các Hàm Gán Nhãn (LF), bạn có thể áp dụng chúng cho các mẫu mà bạn muốn gán nhãn.

Bởi vì các LF mã hóa các phép phỏng đoán (heuristics), và các phép phỏng đoán thì nhiễu loạn, các nhãn được tạo ra bởi LF cũng nhiễu loạn. Nhiều LF có thể áp dụng cho cùng một ví dụ dữ liệu và chúng có thể đưa ra các nhãn mâu thuẫn. Một hàm có thể nghĩ rằng ghi chú của y tá là KHẨN CẤP (EMERGENT) nhưng một hàm khác lại nghĩ là không. Một phép phỏng đoán có thể chính xác hơn nhiều so với một phép phỏng đoán khác, điều mà bạn có thể không biết vì bạn không có nhãn đúng thực tế (ground truth) để so sánh. Điều quan trọng là phải kết hợp, loại bỏ nhiễu và điều chỉnh lại trọng số của tất cả các LF để

11 Alexander Ratner, Stephen H. Bach, Henry Ehrenberg, Jason Fries, Sen Wu, and Christopher Ré, 'Snorkel: Rapid Training Data Creation with Weak Supervision,' Proceedings of the VLDB Endowment 11, no. 3 (2017): 269-82, https://oreil.ly/vFPjk .

có được một tập hợp các nhãn có khả năng đúng nhất. Hình 4-4 trình bày khái quát cách các LF hoạt động.

Hình 4-4. Tổng quan cấp cao về cách các hàm gán nhãn được kết hợp. Nguồn: Chỉnh sửa từ một hình ảnh của Ratner và cộng sự. 12

![Image](output_content/DMLS_artifacts/image_000033_a1c2eb1d2de0abac67eb42b47a119e1ed4a07ed43019537902d374586e002260.png)

Về lý thuyết, bạn không cần bất kỳ nhãn thủ công nào cho giám sát yếu (weak supervision). Tuy nhiên, để đánh giá mức độ chính xác của các LF của bạn, một số lượng nhỏ nhãn thủ công được khuyến nghị. Các nhãn thủ công này có thể giúp bạn khám phá các mẫu trong dữ liệu để viết các LF tốt hơn.

Giám sát yếu có thể đặc biệt hữu ích khi dữ liệu của bạn có yêu cầu quyền riêng tư nghiêm ngặt. Bạn chỉ cần xem một tập con dữ liệu nhỏ, đã được làm sạch để viết các LF, sau đó chúng có thể được áp dụng cho phần còn lại của dữ liệu mà không cần bất kỳ ai xem xét.

Với các LF, chuyên môn về lĩnh vực có thể được lập phiên bản, tái sử dụng và chia sẻ. Chuyên môn thuộc sở hữu của một nhóm có thể được mã hóa và sử dụng bởi một nhóm khác. Nếu dữ liệu của bạn thay đổi hoặc yêu cầu của bạn thay đổi, bạn chỉ cần áp dụng lại các LF cho các mẫu dữ liệu của mình. Phương pháp sử dụng LF để tạo nhãn cho dữ liệu của bạn cũng được gọi là gán nhãn theo chương trình (programmatic labeling). Bảng 4-3 trình bày một số ưu điểm của gán nhãn theo chương trình so với gán nhãn thủ công.

Bảng 4-3. Ưu điểm của gán nhãn theo chương trình so với gán nhãn thủ công

| Gán nhãn thủ công | Gán nhãn theo chương trình |
|---|---|
| Đắt đỏ : Đặc biệt khi yêu cầu chuyên môn về lĩnh vực | Tiết kiệm chi phí : Chuyên môn có thể được lập phiên bản, chia sẻ và tái sử dụng trong toàn tổ chức |
| Thiếu riêng tư : Cần chuyển dữ liệu cho người chú thích | Quyền riêng tư : Tạo LF bằng cách sử dụng một tập con dữ liệu đã được làm sạch và sau đó áp dụng LF cho dữ liệu khác mà không cần xem xét các mẫu riêng lẻ |
| Chậm : Thời gian yêu cầu tăng tuyến tính với số lượng nhãn cần thiết | Nhanh chóng : Dễ dàng mở rộng từ 1K đến 1M mẫu |
| Không thích nghi : Mọi thay đổi đều yêu cầu gán nhãn lại dữ liệu | Thích nghi : Khi có thay đổi, chỉ cần áp dụng lại LF! |

Dưới đây là một nghiên cứu điển hình để minh họa hiệu quả của giám sát yếu trong thực tế. Trong một nghiên cứu với Stanford Medicine, 13 mô hình được đào tạo với nhãn giám sát yếu do một bác sĩ X-quang duy nhất thu thập sau tám giờ viết các LF đã đạt được hiệu suất tương đương với các mô hình được đào tạo trên dữ liệu thu được thông qua gần một năm gán nhãn thủ công, như thể hiện trong Hình 4-5. Có hai sự thật thú vị về kết quả của thí nghiệm. Thứ nhất, các mô hình tiếp tục cải thiện với nhiều dữ liệu chưa gán nhãn hơn ngay cả khi không có thêm LF. Thứ hai, các LF đã được tái sử dụng giữa các tác vụ. Các nhà nghiên cứu đã có thể tái sử dụng sáu LF giữa tác vụ CXR (X-quang ngực) và tác vụ EXR (X-quang chi). 14

Hình 4-5. So sánh hiệu suất của mô hình được đào tạo trên nhãn giám sát đầy đủ (FS) và một mô hình được đào tạo với nhãn theo chương trình (DP) trên các tác vụ CXR và EXR. Nguồn: Dunnmon và cộng sự. 15

![Image](output_content/DMLS_artifacts/image_000034_a45ab38e147e306ffb65c5bd15c785966681f0e8657e3fed386edfe94ab0574e.png)

Học sinh của tôi thường hỏi rằng nếu các phép phỏng đoán (heuristics) hoạt động tốt như vậy để gán nhãn dữ liệu, tại sao chúng ta cần các mô hình ML? Một lý do là các LF có thể không bao phủ tất cả các mẫu dữ liệu, vì vậy chúng ta có thể đào tạo các mô hình ML trên dữ liệu được gán nhãn theo chương trình bằng LF và sử dụng mô hình đã đào tạo này để tạo dự đoán cho các mẫu không được bất kỳ LF nào bao phủ.

Giám sát yếu là một mô hình đơn giản nhưng mạnh mẽ. Tuy nhiên, nó không hoàn hảo. Trong một số trường hợp, các nhãn thu được bằng giám sát yếu có thể quá nhiễu để hữu ích. Nhưng ngay cả trong những trường hợp này, giám sát yếu có thể là một cách tốt để bạn bắt đầu khi

13 Jared A. Dunnmon, Alexander J. Ratner, Khaled Saab, Matthew P. Lungren, Daniel L. Rubin, and Christopher Ré, 'Cross-Modal Data Programming Enables Rapid Medical Machine Learning,' Patterns 1, no. 2 (2020): 100019, https://oreil.ly/nKt8E .

14 Hai tác vụ trong nghiên cứu này lần lượt sử dụng chỉ 18 và 20 LF. Trong thực tế, tôi đã thấy các nhóm sử dụng hàng trăm LF cho mỗi tác vụ.

15 Dummon et al., 'Cross-Modal Data Programming.'

bạn muốn khám phá hiệu quả của ML mà không muốn đầu tư quá nhiều vào việc gán nhãn thủ công ngay từ đầu.

## Bán giám sát (Semi-supervision)

Nếu giám sát yếu (weak supervision) tận dụng các phép phỏng đoán để thu được nhãn nhiễu, thì bán giám sát (semi-supervision) tận dụng các giả định cấu trúc để tạo ra các nhãn mới dựa trên một tập hợp nhỏ các nhãn ban đầu. Không giống như giám sát yếu, bán giám sát yêu cầu một tập hợp nhãn ban đầu.

Học bán giám sát (semi-supervised learning) là một kỹ thuật đã được sử dụng từ những năm 90, 16 và kể từ đó nhiều phương pháp bán giám sát đã được phát triển. Một đánh giá toàn diện về học bán giám sát nằm ngoài phạm vi cuốn sách này. Chúng tôi sẽ trình bày một tập hợp nhỏ các phương pháp này để độc giả có cái nhìn về cách chúng được sử dụng. Để có một đánh giá toàn diện, tôi khuyên bạn nên đọc 'Semi-Supervised Learning Literature Survey' (Xiaojin Zhu, 2008) và 'A Survey on Semi-Supervised Learning' (Engelen và Hoos, 2018).

Một phương pháp bán giám sát cổ điển là **tự đào tạo (self-training)**. Bạn bắt đầu bằng cách đào tạo một mô hình trên tập dữ liệu đã gán nhãn hiện có của mình và sử dụng mô hình này để đưa ra dự đoán cho các mẫu chưa gán nhãn. Giả sử rằng các dự đoán có điểm xác suất thô cao là đúng, bạn thêm các nhãn được dự đoán với xác suất cao vào tập huấn luyện của mình và đào tạo một mô hình mới trên tập huấn luyện đã mở rộng này. Quá trình này tiếp tục cho đến khi bạn hài lòng với hiệu suất của mô hình.

Một phương pháp bán giám sát khác giả định rằng các mẫu dữ liệu có đặc điểm tương tự sẽ chia sẻ cùng nhãn. Sự tương đồng có thể rõ ràng, chẳng hạn như trong tác vụ phân loại chủ đề của các hashtag Twitter. Bạn có thể bắt đầu bằng cách gán nhãn hashtag '#AI' là Khoa học Máy tính. Giả sử rằng các hashtag xuất hiện trong cùng một tweet hoặc hồ sơ có khả năng cùng chủ đề, dựa trên hồ sơ của MIT CSAIL trong Hình 4-6, bạn cũng có thể gán nhãn các hashtag '#ML' và '#BigData' là Khoa học Máy tính.

Hình 4-6. Bởi vì #ML và #BigData xuất hiện trong cùng hồ sơ Twitter với #AI, chúng ta có thể giả định rằng chúng thuộc cùng chủ đề

![Image](output_content/DMLS_artifacts/image_000035_484f93562086a612127099f04ca4d403151d5e1a1cb9f671c00f3a2eed5b38a9.png)

16 Avrim Blum and Tom Mitchell, 'Combining Labeled and Unlabeled Data with Co-Training,' in Proceedings of the Eleventh Annual Conference on Computational Learning Theory (July 1998): 92-100, https://oreil.ly/T79AE .

Trong hầu hết các trường hợp, sự tương đồng chỉ có thể được khám phá bằng các phương pháp phức tạp hơn. Ví dụ, bạn có thể cần sử dụng một phương pháp phân cụm (clustering) hoặc thuật toán *k*-hàng xóm gần nhất (*k*-nearest neighbors) để khám phá các mẫu thuộc cùng một cụm.

Một phương pháp bán giám sát đã trở nên phổ biến trong những năm gần đây là phương pháp **dựa trên nhiễu loạn (perturbation-based method)**. Nó dựa trên giả định rằng các nhiễu loạn nhỏ đối với một mẫu không nên thay đổi nhãn của nó. Vì vậy, bạn áp dụng các nhiễu loạn nhỏ cho các trường hợp huấn luyện của mình để thu được các trường hợp huấn luyện mới. Các nhiễu loạn có thể được áp dụng trực tiếp cho các mẫu (ví dụ: thêm nhiễu trắng vào hình ảnh) hoặc cho các biểu diễn của chúng (ví dụ: thêm các giá trị ngẫu nhiên nhỏ vào các nhúng của từ). Các mẫu bị nhiễu loạn có cùng nhãn với các mẫu không bị nhiễu loạn. Chúng ta sẽ thảo luận chi tiết hơn về điều này trong phần 'Nhiễu loạn' ở trang 114.

Trong một số trường hợp, các phương pháp bán giám sát đã đạt được hiệu suất của học giám sát hoàn toàn, ngay cả khi một phần đáng kể các nhãn trong một tập dữ liệu nhất định đã bị loại bỏ. 17

Bán giám sát hữu ích nhất khi số lượng nhãn huấn luyện bị hạn chế. Một điều cần xem xét khi thực hiện bán giám sát với dữ liệu hạn chế là bao nhiêu trong số dữ liệu hạn chế này nên được sử dụng để đánh giá nhiều mô hình ứng cử viên và chọn ra mô hình tốt nhất. Nếu bạn sử dụng một lượng nhỏ, mô hình hoạt động tốt nhất trên tập đánh giá nhỏ này có thể là mô hình bị học vẹt (overfit) nhiều nhất vào tập này. Mặt khác, nếu bạn sử dụng một lượng lớn dữ liệu để đánh giá, sự cải thiện hiệu suất đạt được bằng cách chọn mô hình tốt nhất dựa trên tập đánh giá này có thể ít hơn sự cải thiện đạt được bằng cách thêm tập đánh giá vào tập huấn luyện hạn chế. Nhiều công ty khắc phục sự đánh đổi này bằng cách sử dụng một tập đánh giá đủ lớn để chọn mô hình tốt nhất, sau đó tiếp tục đào tạo mô hình dẫn đầu trên tập đánh giá.

## Học chuyển giao (Transfer learning)

Học chuyển giao (transfer learning) đề cập đến nhóm các phương pháp trong đó một mô hình được phát triển cho một tác vụ được tái sử dụng làm điểm khởi đầu cho một mô hình trên một tác vụ thứ hai. Đầu tiên, mô hình cơ sở (base model) được đào tạo cho một tác vụ cơ sở. Tác vụ cơ sở thường là một tác vụ có dữ liệu huấn luyện rẻ và dồi dào. Mô hình ngôn ngữ (language modeling) là một ứng cử viên tuyệt vời vì nó không yêu cầu dữ liệu đã gán nhãn. Các mô hình ngôn ngữ có thể được đào tạo trên bất kỳ khối văn bản nào – sách, bài viết Wikipedia, lịch sử trò chuyện – và tác vụ là: cho trước một chuỗi các mã thông báo (token), 18 dự đoán mã thông báo tiếp theo. Khi được cung cấp chuỗi 'Tôi đã mua cổ phiếu NVIDIA vì tôi tin vào tầm quan trọng của, ' một mô hình ngôn ngữ có thể xuất ra 'phần cứng' hoặc 'GPU' làm mã thông báo tiếp theo.

17 Avital Oliver, Augustus Odena, Colin Raffel, Ekin D. Cubuk, and Ian J. Goodfellow, 'Realistic Evaluation of Deep Semi-Supervised Learning Algorithms,' NeurIPS 2018 Proceedings , https://oreil.ly/dRmPV .

18 Một mã thông báo có thể là một từ, một ký tự hoặc một phần của từ.

Mô hình đã được đào tạo sau đó có thể được sử dụng cho tác vụ mà bạn quan tâm – một tác vụ hạ nguồn (downstream task) – chẳng hạn như phân tích cảm xúc, phát hiện ý định hoặc trả lời câu hỏi. Trong một số trường hợp, chẳng hạn như trong các kịch bản học không mẫu (zero-shot learning), bạn có thể sử dụng trực tiếp mô hình cơ sở cho một tác vụ hạ nguồn. Trong nhiều trường hợp, bạn có thể cần **tinh chỉnh (fine-tune)** mô hình cơ sở. Tinh chỉnh có nghĩa là thực hiện những thay đổi nhỏ đối với mô hình cơ sở, chẳng hạn như tiếp tục đào tạo mô hình cơ sở hoặc một phần của mô hình cơ sở trên dữ liệu từ một tác vụ hạ nguồn cụ thể. 19

Đôi khi, bạn có thể cần sửa đổi đầu vào bằng cách sử dụng một mẫu để nhắc nhở mô hình cơ sở tạo ra các đầu ra mà bạn muốn. 20 Ví dụ, để sử dụng mô hình ngôn ngữ làm mô hình cơ sở cho tác vụ trả lời câu hỏi, bạn có thể muốn sử dụng lời nhắc này:

Q: When was the United States founded?

A: July 4, 1776.

Q: Who wrote the Declaration of Independence?

A: Thomas Jefferson.

Q: What year was Alexander Hamilton born?

A:

Khi bạn nhập lời nhắc này vào một mô hình ngôn ngữ như GPT-3, nó có thể xuất ra năm sinh của Alexander Hamilton.

Học chuyển giao đặc biệt hấp dẫn đối với các tác vụ không có nhiều dữ liệu đã gán nhãn. Ngay cả đối với các tác vụ có nhiều dữ liệu đã gán nhãn, việc sử dụng một mô hình đã được đào tạo trước làm điểm khởi đầu thường có thể tăng hiệu suất đáng kể so với việc đào tạo từ đầu.

Học chuyển giao đã thu hút rất nhiều sự quan tâm trong những năm gần đây vì những lý do chính đáng. Nó đã cho phép nhiều ứng dụng mà trước đây là không thể do thiếu mẫu huấn luyện. Một phần không nhỏ các mô hình ML đang được sản xuất hiện nay là kết quả của học chuyển giao, bao gồm các mô hình phát hiện đối tượng tận dụng các mô hình được đào tạo trước trên ImageNet và các mô hình phân loại văn bản tận dụng các mô hình ngôn ngữ được đào tạo trước như BERT hoặc GPT-3. 21 Học chuyển giao cũng làm giảm rào cản gia nhập vào ML, vì nó giúp giảm chi phí ban đầu cần thiết để gán nhãn dữ liệu xây dựng các ứng dụng ML.

19 Jeremy Howard and Sebastian Ruder, 'Universal Language Model Fine-tuning for Text Classification, ' arXiv , January 18, 2018, https://oreil.ly/DBEbw .

20 Pengfei Liu, Weizhe Yuan, Jinlan Fu, Zhengbao Jiang, Hiroaki Hayashi, and Graham Neubig, 'Pre-train, Prompt, and Predict: A Systematic Survey of Prompting Methods in Natural Language Processing,' arXiv , July 28, 2021, https://oreil.ly/0lBgn .

21 Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova, 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,' arXiv , October 11, 2018, https://oreil.ly/RdIGU ; Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, et al., 'Language Models Are Few-Shot Learners, ' OpenAI, 2020, https://oreil.ly/YVmrr .

Một xu hướng đã xuất hiện trong năm năm qua là (thường) mô hình cơ sở được đào tạo trước càng lớn thì hiệu suất của nó trên các tác vụ hạ nguồn càng tốt. Các mô hình lớn rất tốn kém để đào tạo. Dựa trên cấu hình của GPT-3, ước tính chi phí đào tạo mô hình này lên tới hàng chục triệu USD. Nhiều người đã đưa ra giả thuyết rằng trong tương lai chỉ một số ít công ty sẽ đủ khả năng đào tạo các mô hình tiền đào tạo lớn. Phần còn lại của ngành sẽ sử dụng trực tiếp các mô hình tiền đào tạo này hoặc tinh chỉnh chúng cho các nhu cầu cụ thể của họ.

## Học chủ động (Active learning)

Học chủ động là một phương pháp để cải thiện hiệu quả của việc gán nhãn dữ liệu. Hy vọng ở đây là các mô hình ML có thể đạt được độ chính xác cao hơn với ít nhãn huấn luyện hơn nếu chúng có thể chọn các mẫu dữ liệu để học. Học chủ động đôi khi được gọi là học truy vấn (query learning) – mặc dù thuật ngữ này ngày càng không phổ biến – bởi vì một mô hình (người học chủ động) gửi lại các truy vấn dưới dạng các mẫu chưa gán nhãn để được chú thích bởi những người chú thích (thường là con người).

Thay vì gán nhãn ngẫu nhiên các mẫu dữ liệu, bạn gán nhãn các mẫu hữu ích nhất cho mô hình của mình theo một số chỉ số hoặc phép phỏng đoán. Chỉ số trực tiếp nhất là đo lường sự không chắc chắn – gán nhãn cho các ví dụ mà mô hình của bạn ít chắc chắn nhất, với hy vọng rằng chúng sẽ giúp mô hình của bạn học ranh giới quyết định tốt hơn. Ví dụ, trong trường hợp các bài toán phân loại mà mô hình của bạn xuất ra xác suất thô cho các lớp khác nhau, nó có thể chọn các mẫu dữ liệu có xác suất thấp nhất cho lớp được dự đoán. Hình 4-7 minh họa phương pháp này hoạt động tốt như thế nào trên một ví dụ minh họa.

Hình 4-7. Cách học chủ động dựa trên sự không chắc chắn hoạt động. (a) Một tập dữ liệu minh họa gồm 400 trường hợp, được lấy mẫu đều từ hai lớp Gaussian. (b) Một mô hình được huấn luyện trên 30 mẫu được gán nhãn ngẫu nhiên cho độ chính xác 70%. (c) Một mô hình được huấn luyện trên 30 mẫu được chọn bằng học chủ động cho độ chính xác 90%. Nguồn: Burr Settles 22

![Image](output_content/DMLS_artifacts/image_000036_852000f1a6795061c809114fa0acacd9186c0312aa6a5a4e3892130fb66b015f.png)

22 Burr Settles, Active Learning (Williston, VT: Morgan &amp; Claypool, 2012).

Một phép phỏng đoán phổ biến khác dựa trên sự bất đồng giữa nhiều mô hình ứng cử viên. Phương pháp này được gọi là **truy vấn theo ủy ban (query-by-committee)**, một ví dụ về phương pháp tổ hợp (ensemble method). 23 Bạn cần một ủy ban gồm nhiều mô hình ứng cử viên, thường là cùng một mô hình được đào tạo với các bộ siêu tham số khác nhau hoặc cùng một mô hình được đào tạo trên các lát dữ liệu khác nhau. Mỗi mô hình có thể bỏ một phiếu cho các mẫu nào cần gán nhãn tiếp theo, và nó có thể bỏ phiếu dựa trên mức độ không chắc chắn về dự đoán. Sau đó, bạn gán nhãn cho các mẫu mà ủy ban có sự bất đồng lớn nhất.

Có những phép phỏng đoán khác như chọn các mẫu mà nếu được đào tạo trên chúng, sẽ mang lại cập nhật gradient cao nhất hoặc giảm tổn thất nhiều nhất. Để có một đánh giá toàn diện về các phương pháp học chủ động, hãy xem 'Active Learning Literature Survey' (Settles 2010).

Các mẫu cần được gán nhãn có thể đến từ các chế độ dữ liệu khác nhau. Chúng có thể được tổng hợp, nơi mô hình của bạn tạo ra các mẫu trong vùng không gian đầu vào mà nó ít chắc chắn nhất. 24 Chúng có thể đến từ một phân phối tĩnh (stationary distribution) nơi bạn đã thu thập rất nhiều dữ liệu chưa gán nhãn và mô hình của bạn chọn các mẫu từ tập này để gán nhãn. Chúng có thể đến từ phân phối thế giới thực nơi bạn có một luồng dữ liệu liên tục, như trong môi trường sản xuất, và mô hình của bạn chọn các mẫu từ luồng dữ liệu này để gán nhãn.

Tôi đặc biệt hứng thú với học chủ động khi một hệ thống hoạt động với dữ liệu thời gian thực. Dữ liệu thay đổi liên tục, một hiện tượng chúng ta đã đề cập ngắn gọn trong Chương 1 và sẽ trình bày chi tiết hơn trong Chương 8. Học chủ động trong chế độ dữ liệu này sẽ cho phép mô hình của bạn học hiệu quả hơn theo thời gian thực và thích ứng nhanh hơn với các môi trường thay đổi.

## Mất cân bằng lớp (Class Imbalance)

Mất cân bằng lớp thường đề cập đến một vấn đề trong các tác vụ phân loại khi có sự khác biệt đáng kể về số lượng mẫu trong mỗi lớp của dữ liệu huấn luyện. Ví dụ, trong một tập dữ liệu huấn luyện cho tác vụ phát hiện ung thư phổi từ hình ảnh X-quang, 99,99% các hình ảnh X-quang có thể là phổi bình thường, và chỉ 0,01% có thể chứa tế bào ung thư.

Mất cân bằng lớp cũng có thể xảy ra với các tác vụ hồi quy (regression tasks) khi các nhãn là liên tục. Hãy xem xét tác vụ ước tính hóa đơn chăm sóc sức khỏe. 25 Hóa đơn chăm sóc sức khỏe có độ lệch rất cao – hóa đơn trung vị thấp, nhưng hóa đơn ở phân vị thứ 95 lại rất lớn. Khi dự đoán hóa đơn bệnh viện, việc dự đoán chính xác các hóa đơn ở phân vị thứ 95 có thể quan trọng hơn so với các hóa đơn trung vị. Sự khác biệt 100% trong một hóa đơn 250 đô la là chấp nhận được (thực tế 500 đô la, dự đoán 250 đô la), nhưng sự khác biệt 100% trên một hóa đơn 10 nghìn đô la thì không

23 Chúng ta sẽ đề cập đến các tổ hợp mô hình (ensembles) trong Chương 6.

24 Dana Angluin, 'Queries and Concept Learning,' Machine Learning 2 (1988): 319-42, https://oreil.ly/0uKs4 .

25 Cảm ơn Eugene Yan vì ví dụ tuyệt vời này!

(thực tế 20 nghìn đô la, dự đoán 10 nghìn đô la). Do đó, chúng ta có thể phải huấn luyện mô hình để dự đoán tốt hơn các hóa đơn ở phân vị thứ 95, ngay cả khi điều đó làm giảm các chỉ số tổng thể.

## Thách thức của Mất cân bằng lớp

ML, đặc biệt là học sâu (deep learning), hoạt động tốt trong các tình huống phân phối dữ liệu cân bằng hơn, và thường không tốt khi các lớp bị mất cân bằng nghiêm trọng, như minh họa trong Hình 4-8. Mất cân bằng lớp có thể gây khó khăn cho việc học vì ba lý do sau.

Hình 4-8. ML hoạt động tốt trong các tình huống các lớp cân bằng. Nguồn: Chỉnh sửa từ một hình ảnh của Andrew Ng 26

![Image](output_content/DMLS_artifacts/image_000037_91e4b7d6e991e147b7e08d54367d5d0c6ad218c414c6afe46a13bfd3f0f161a0.png)

Lý do đầu tiên là mất cân bằng lớp thường có nghĩa là không có đủ tín hiệu để mô hình của bạn học cách phát hiện các lớp thiểu số. Trong trường hợp có một số lượng nhỏ các trường hợp trong lớp thiểu số, vấn đề trở thành một bài toán học vài lần (few-shot learning) trong đó mô hình của bạn chỉ được nhìn thấy lớp thiểu số vài lần trước khi phải đưa ra quyết định về nó. Trong trường hợp không có trường hợp nào của các lớp hiếm trong tập huấn luyện của bạn, mô hình của bạn có thể cho rằng các lớp hiếm này không tồn tại.

Lý do thứ hai là mất cân bằng lớp khiến mô hình của bạn dễ bị kẹt trong một giải pháp không tối ưu bằng cách khai thác một phép phỏng đoán đơn giản thay vì học bất cứ điều gì hữu ích về mẫu cơ bản của dữ liệu. Hãy xem xét ví dụ phát hiện ung thư phổi đã nói ở trên. Nếu mô hình của bạn học cách luôn xuất ra lớp đa số, độ chính xác của nó đã là 99,99%. 27 Phép phỏng đoán này có thể rất khó để các thuật toán giảm gradient

26 Andrew Ng, 'Bridging AI's Proof-of-Concept to Production Gap' (HAI Seminar, September 22, 2020), video, 1:02:07, https://oreil.ly/FSFWS .

27 Và đây là lý do tại sao độ chính xác là một chỉ số kém cho các tác vụ có mất cân bằng lớp, như chúng ta sẽ khám phá thêm trong phần 'Xử lý Mất cân bằng lớp' ở trang 105.

đánh bại vì một lượng nhỏ ngẫu nhiên được thêm vào phép phỏng đoán này có thể dẫn đến độ chính xác tồi tệ hơn.

Lý do thứ ba là mất cân bằng lớp dẫn đến chi phí lỗi không đối xứng – chi phí của một dự đoán sai trên một mẫu của lớp hiếm có thể cao hơn nhiều so với một dự đoán sai trên một mẫu của lớp đa số.

Ví dụ, việc phân loại sai trên một hình ảnh X-quang có tế bào ung thư nguy hiểm hơn nhiều so với việc phân loại sai trên một hình ảnh X-quang phổi bình thường. Nếu hàm tổn thất của bạn không được cấu hình để giải quyết sự không đối xứng này, mô hình của bạn sẽ xử lý tất cả các mẫu theo cùng một cách. Kết quả là, bạn có thể nhận được một mô hình hoạt động tốt ngang nhau trên cả lớp đa số và lớp thiểu số, trong khi bạn thích một mô hình hoạt động kém hơn trên lớp đa số nhưng tốt hơn nhiều trên lớp thiểu số.

Khi tôi còn đi học, hầu hết các tập dữ liệu tôi được cung cấp đều có các lớp ít nhiều cân bằng. 28 Thật sốc khi tôi bắt đầu làm việc và nhận ra rằng mất cân bằng lớp là điều bình thường. Trong môi trường thực tế, các sự kiện hiếm khi thường thú vị (hoặc nguy hiểm hơn) so với các sự kiện thông thường, và nhiều tác vụ tập trung vào việc phát hiện các sự kiện hiếm đó.

Ví dụ kinh điển về các tác vụ có mất cân bằng lớp là phát hiện gian lận. Hầu hết các giao dịch thẻ tín dụng không phải là gian lận. Tính đến năm 2018, 6,8 xu trên mỗi 100 đô la chi tiêu của chủ thẻ là gian lận. 29 Một ví dụ khác là dự đoán tỷ lệ bỏ khách hàng (churn prediction). Phần lớn khách hàng của bạn có lẽ không có ý định hủy đăng ký của họ. Nếu có, doanh nghiệp của bạn có nhiều điều phải lo lắng hơn là các thuật toán dự đoán tỷ lệ bỏ khách hàng. Các ví dụ khác bao gồm sàng lọc bệnh tật (hầu hết mọi người, may mắn thay, không mắc bệnh nan y) và sàng lọc hồ sơ (98% người tìm việc bị loại ở vòng sàng lọc hồ sơ ban đầu 30 ).

Một ví dụ ít rõ ràng hơn về một tác vụ có mất cân bằng lớp là phát hiện đối tượng. Các thuật toán phát hiện đối tượng hiện hoạt động bằng cách tạo ra một số lượng lớn các hộp giới hạn (bounding box) trên một hình ảnh sau đó dự đoán hộp nào có khả năng chứa đối tượng nhất. Hầu hết các hộp giới hạn không chứa một đối tượng liên quan.

Ngoài các trường hợp mất cân bằng lớp vốn có trong vấn đề, mất cân bằng lớp cũng có thể do sai lệch trong quá trình lấy mẫu. Hãy xem xét trường hợp khi bạn muốn tạo dữ liệu huấn luyện để phát hiện liệu một email có phải là thư rác hay không. Bạn quyết định sử dụng tất cả các email đã được ẩn danh từ cơ sở dữ liệu email của công ty bạn. Theo Talos Intelligence, tính đến tháng 5 năm 2021, gần 85% tổng số email là thư rác. 31 Nhưng hầu hết thư rác

28 Tôi tưởng tượng rằng sẽ dễ dàng hơn để học lý thuyết ML nếu tôi không phải tìm cách xử lý mất cân bằng lớp.

29 The Nilson Report, 'Payment Card Fraud Losses Reach $27.85 Billion,' PR Newswire, November 21, 2019, https://oreil.ly/NM5zo .

30 'Job Market Expert Explains Why Only 2% of Job Seekers Get Interviewed,' WebWire, January 7, 2014, https://oreil.ly/UpL8S .

31 'Email and Spam Data,' Talos Intelligence, last accessed May 2021, https://oreil.ly/lI5Jr .

đã được lọc ra trước khi chúng đến cơ sở dữ liệu của công ty bạn, vì vậy trong tập dữ liệu của bạn, chỉ một tỷ lệ nhỏ là thư rác.

Một nguyên nhân khác gây mất cân bằng lớp, mặc dù ít phổ biến hơn, là do lỗi gán nhãn. Người chú thích có thể đã đọc sai hướng dẫn hoặc làm theo hướng dẫn sai (nghĩ rằng chỉ có hai lớp, TÍCH CỰC và TIÊU CỰC, trong khi thực tế có ba), hoặc đơn giản là mắc lỗi. Bất cứ khi nào đối mặt với vấn đề mất cân bằng lớp, điều quan trọng là phải kiểm tra dữ liệu của bạn để hiểu nguyên nhân của nó.

## Xử lý Mất cân bằng lớp

Vì sự phổ biến của nó trong các ứng dụng thực tế, mất cân bằng lớp đã được nghiên cứu kỹ lưỡng trong hai thập kỷ qua. 32 Mất cân bằng lớp ảnh hưởng đến các tác vụ khác nhau tùy thuộc vào mức độ mất cân bằng. Một số tác vụ nhạy cảm hơn với mất cân bằng lớp so với các tác vụ khác. Japkowicz chỉ ra rằng sự nhạy cảm với mất cân bằng tăng lên theo độ phức tạp của vấn đề, và các vấn đề không phức tạp, có thể phân tách tuyến tính không bị ảnh hưởng bởi mọi mức độ mất cân bằng lớp. 33 Mất cân bằng lớp trong các bài toán phân loại nhị phân là một vấn đề dễ dàng hơn nhiều so với mất cân bằng lớp trong các bài toán phân loại đa lớp. Ding và cộng sự đã chỉ ra rằng các mạng thần kinh rất sâu – với ý nghĩa 'rất sâu' là hơn 10 lớp vào năm 2017 – hoạt động tốt hơn nhiều trên dữ liệu không cân bằng so với các mạng thần kinh nông hơn. 34

Đã có nhiều kỹ thuật được đề xuất để giảm thiểu ảnh hưởng của mất cân bằng lớp. Tuy nhiên, khi các mạng thần kinh ngày càng lớn hơn và sâu hơn, với khả năng học tập cao hơn, một số người có thể lập luận rằng bạn không nên cố gắng 'sửa' mất cân bằng lớp nếu đó là cách dữ liệu xuất hiện trong thế giới thực. Một mô hình tốt nên học cách mô hình hóa sự mất cân bằng đó. Tuy nhiên, việc phát triển một mô hình đủ tốt cho điều đó có thể là một thách thức, vì vậy chúng ta vẫn phải dựa vào các kỹ thuật huấn luyện đặc biệt.

Trong phần này, chúng ta sẽ đề cập đến ba phương pháp để xử lý mất cân bằng lớp: chọn các chỉ số phù hợp cho vấn đề của bạn; các phương pháp cấp dữ liệu, có nghĩa là thay đổi phân phối dữ liệu để làm cho nó bớt mất cân bằng hơn; và các phương pháp cấp thuật toán, có nghĩa là thay đổi phương pháp học của bạn để làm cho nó mạnh mẽ hơn đối với mất cân bằng lớp.

Những kỹ thuật này có thể cần thiết nhưng chưa đủ. Để có một khảo sát toàn diện, tôi khuyên bạn nên đọc 'Survey on Deep Learning with Class Imbalance' (Johnson và Khoshgoftaar 2019).

## Sử dụng các chỉ số đánh giá phù hợp

Điều quan trọng nhất cần làm khi đối mặt với một tác vụ có mất cân bằng lớp là chọn các chỉ số đánh giá phù hợp. Các chỉ số sai sẽ cung cấp cho bạn những ý tưởng sai lầm về hiệu suất của mô hình và sau đó sẽ không thể giúp bạn phát triển hoặc chọn các mô hình đủ tốt cho tác vụ của mình.

Độ chính xác tổng thể (overall accuracy) và tỷ lệ lỗi (error rate) là các chỉ số được sử dụng thường xuyên nhất để báo cáo hiệu suất của các mô hình ML. Tuy nhiên, đây là những chỉ số không đủ cho các tác vụ có mất cân bằng lớp vì chúng coi tất cả các lớp là như nhau, điều đó có nghĩa là hiệu suất của mô hình trên lớp đa số sẽ chiếm ưu thế trong các chỉ số này. Điều này đặc biệt tệ khi lớp đa số không phải là điều bạn quan tâm.

Hãy xem xét một tác vụ với hai nhãn: UNG THƯ (lớp dương tính) và BÌNH THƯỜNG (lớp âm tính), trong đó 90% dữ liệu đã gán nhãn là BÌNH THƯỜNG. Hãy xem xét hai mô hình, A và B, với các ma trận nhầm lẫn được hiển thị trong Bảng 4-4 và 4-5.

Bảng 4-4. Ma trận nhầm lẫn của Mô hình A; Mô hình A có thể phát hiện 10 trong số 100 trường hợp UNG THƯ

| Mô hình A | UNG THƯ thực tế | BÌNH THƯỜNG thực tế |
|---|---|---|
| Dự đoán UNG THƯ | 10 | 10 |
| Dự đoán BÌNH THƯỜNG | 90 | 890 |

Bảng 4-5. Ma trận nhầm lẫn của Mô hình B; Mô hình B có thể phát hiện 90 trong số 100 trường hợp UNG THƯ

| Mô hình B | UNG THƯ thực tế | BÌNH THƯỜNG thực tế |
|---|---|---|
| Dự đoán UNG THƯ | 90 | 90 |
| Dự đoán BÌNH THƯỜNG | 10 | 810 |

Nếu bạn giống hầu hết mọi người, bạn có lẽ sẽ thích mô hình B đưa ra dự đoán cho bạn vì nó có cơ hội tốt hơn để cho bạn biết liệu bạn có thực sự mắc bệnh ung thư hay không. Tuy nhiên, cả hai đều có độ chính xác như nhau là 0,9.

Các chỉ số giúp bạn hiểu hiệu suất của mô hình đối với các lớp cụ thể sẽ là lựa chọn tốt hơn. Độ chính xác vẫn có thể là một chỉ số tốt nếu bạn sử dụng nó cho từng lớp riêng lẻ. Độ chính xác của mô hình A trên lớp UNG THƯ là 10% và độ chính xác của mô hình B trên lớp UNG THƯ là 90%.

F1, precision (độ chính xác), và recall (độ phủ) là các chỉ số đo lường hiệu suất của mô hình đối với lớp dương tính trong các bài toán phân loại nhị phân, vì chúng dựa vào kết quả dương tính đúng (true positive) – một kết quả mà mô hình dự đoán đúng lớp dương tính. 35

## Precision, Recall và F1

Đối với những độc giả cần ôn lại, điểm precision, recall và F1, đối với các tác vụ nhị phân, được tính toán bằng cách sử dụng số lượng dương tính đúng (true positives), âm tính đúng (true negatives), dương tính sai (false positives) và âm tính sai (false negatives). Các định nghĩa cho các thuật ngữ này được trình bày trong Bảng 4-6.

Bảng 4-6. Định nghĩa về True Positive, False Positive, False Negative và True Negative trong một tác vụ phân loại nhị phân

| | Dự đoán Dương tính | Dự đoán Âm tính |
|---|---|---|
| Nhãn Dương tính | Dương tính đúng (True Positive) (đạt) | Âm tính sai (False Negative) (lỗi loại II, bỏ sót) |
| Nhãn Âm tính | Dương tính sai (False Positive) (lỗi loại I, báo động sai) | Âm tính đúng (True Negative) (loại bỏ đúng) |

Precision = True Positive / (True Positive + False Positive)

Recall = True Positive / (True Positive + False Negative)

F1 = 2 × Precision × Recall / (Precision + Recall)

F1, precision và recall là các chỉ số không đối xứng, nghĩa là giá trị của chúng thay đổi tùy thuộc vào lớp nào được coi là lớp dương tính. Trong trường hợp của chúng ta, nếu chúng ta coi UNG THƯ là lớp dương tính, F1 của mô hình A là 0,17. Tuy nhiên, nếu chúng ta coi BÌNH THƯỜNG là lớp dương tính, F1 của mô hình A là 0,95. Độ chính xác, precision, recall và điểm F1 của mô hình A và mô hình B khi UNG THƯ là lớp dương tính được trình bày trong Bảng 4-7.

Bảng 4-7. Cả hai mô hình đều có độ chính xác như nhau mặc dù một mô hình rõ ràng vượt trội hơn

| | UNG THƯ (1) | BÌNH THƯỜNG (0) | Độ chính xác | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| Mô hình A | 10/100 | 890/900 | 0.9 | 0.5 | 0.1 | 0.17 |
| Mô hình B | 90/100 | 810/900 | 0.9 | 0.5 | 0.9 | 0.64 |

Nhiều bài toán phân loại có thể được mô hình hóa thành bài toán hồi quy. Mô hình của bạn có thể xuất ra một xác suất, và dựa trên xác suất đó, bạn phân loại mẫu. Ví dụ, nếu giá trị lớn hơn 0,5, đó là nhãn dương tính, và nếu nhỏ hơn hoặc

35 Tính đến tháng 7 năm 2021, khi bạn sử dụng `scikit-learn.metrics.f1_score`, `pos_label` được đặt mặc định là 1, nhưng bạn có thể thay đổi nó thành 0 nếu bạn muốn 0 là nhãn dương tính của mình.

bằng 0,5, đó là nhãn âm tính. Điều này có nghĩa là bạn có thể điều chỉnh ngưỡng để tăng tỷ lệ dương tính đúng (còn gọi là **recall**) đồng thời giảm tỷ lệ dương tính sai (còn gọi là xác suất báo động sai), và ngược lại. Chúng ta có thể vẽ tỷ lệ dương tính đúng so với tỷ lệ dương tính sai cho các ngưỡng khác nhau. Biểu đồ này được gọi là **đường cong ROC (receiver operating characteristics)**. Khi mô hình của bạn hoàn hảo, recall là 1,0, và đường cong chỉ là một đường thẳng ở phía trên. Đường cong này cho bạn thấy hiệu suất của mô hình thay đổi như thế nào tùy thuộc vào ngưỡng, và giúp bạn chọn ngưỡng hoạt động tốt nhất cho mình. Càng gần đường hoàn hảo, hiệu suất của mô hình càng tốt.

Diện tích dưới đường cong (AUC) đo diện tích dưới đường cong ROC. Vì càng gần đường hoàn hảo thì càng tốt, nên diện tích này càng lớn thì càng tốt, như thể hiện trong Hình 4-9.

Hình 4-9. Đường cong ROC

![Image](output_content/DMLS_artifacts/image_000038_bf0de2a1a244c3c205dce8cbe46f359c16962ecbae292bffa24b53b1111300fa.png)

Giống như F1 và recall, đường cong ROC chỉ tập trung vào lớp dương tính và không cho thấy mô hình của bạn hoạt động tốt như thế nào trên lớp âm tính. Davis và Goadrich đề xuất rằng chúng ta nên vẽ biểu đồ precision so với recall, trong cái mà họ gọi là **Đường cong Precision-Recall**. Họ lập luận rằng đường cong này cung cấp một bức tranh thông tin hơn về hiệu suất của thuật toán trên các tác vụ có mất cân bằng lớp nghiêm trọng. 36

## Các phương pháp cấp dữ liệu: Lấy mẫu lại (Resampling)

Các phương pháp cấp dữ liệu sửa đổi phân phối dữ liệu huấn luyện để giảm mức độ mất cân bằng nhằm giúp mô hình học dễ dàng hơn. Một nhóm kỹ thuật phổ biến là lấy mẫu lại (resampling). Lấy mẫu lại bao gồm **oversampling** (thêm nhiều trường hợp hơn từ các lớp thiểu số) và **undersampling** (loại bỏ các trường hợp của các lớp đa số). Cách đơn giản nhất để undersample là ngẫu nhiên loại bỏ các trường hợp từ lớp đa số, trong khi cách đơn giản nhất để oversample là ngẫu nhiên tạo bản sao của lớp thiểu số cho đến khi bạn có một tỷ lệ mà bạn hài lòng. Hình 4-10 cho thấy một hình ảnh trực quan về oversampling và undersampling.

Hình 4-10. Minh họa cách undersampling và oversampling hoạt động. Nguồn: Chỉnh sửa từ một hình ảnh của Rafael Alencar 37

![Image](output_content/DMLS_artifacts/image_000039_603364148569c9c16e657a31039631905dc49ee6400569074587e96b43e58a43.png)

Một phương pháp phổ biến để undersampling dữ liệu chiều thấp được phát triển từ năm 1976 là **liên kết Tomek (Tomek links)**. 38 Với kỹ thuật này, bạn tìm các cặp mẫu từ các lớp đối lập nằm gần nhau và loại bỏ mẫu của lớp đa số trong mỗi cặp.

Mặc dù điều này làm cho ranh giới quyết định rõ ràng hơn và có thể giúp các mô hình học ranh giới tốt hơn, nhưng nó có thể làm cho mô hình kém mạnh mẽ hơn vì mô hình không được học từ những chi tiết tinh tế của ranh giới quyết định thực sự.

Một phương pháp phổ biến để oversampling dữ liệu chiều thấp là **SMOTE (kỹ thuật oversampling tổng hợp thiểu số - synthetic minority oversampling technique)**. 39 Nó tổng hợp các mẫu mới của lớp thiểu số

36 Jesse Davis và Mark Goadrich, 'The Relationship Between Precision-Recall and ROC Curves,' Proceedings of the 23rd International Conference on Machine Learning, 2006, https://oreil.ly/s40F3 .

37 Rafael Alencar, 'Resampling Strategies for Imbalanced Datasets, ' Kaggle, https://oreil.ly/p8Whs .

38 Ivan Tomek, ' An Experiment with the Edited Nearest-Neighbor Rule,' IEEE Transactions on Systems, Man, and Cybernetics (Tháng 6 năm 1976): 448-52, https://oreil.ly/JCxHZ .

39 N.V. Chawla, K.W. Bowyer, L.O. Hall, và W .P . Kegelmeyer, 'SMOTE: Synthetic Minority Over-sampling Technique, Journal of Artificial Intelligence Research 16 (2002): 341-78, https://oreil.ly/f6y46 .

thông qua việc lấy mẫu các tổ hợp lồi (convex combinations) của các điểm dữ liệu hiện có trong lớp thiểu số. 40

Cả SMOTE và liên kết Tomek đều chỉ được chứng minh hiệu quả trong dữ liệu chiều thấp. Nhiều kỹ thuật lấy mẫu lại phức tạp, như Near-Miss và lựa chọn một phía (one-sided selection), 41 yêu cầu tính toán khoảng cách giữa các trường hợp hoặc giữa các trường hợp và ranh giới quyết định, điều này có thể tốn kém hoặc không khả thi đối với dữ liệu chiều cao hoặc trong không gian đặc trưng chiều cao, chẳng hạn như trường hợp với các mạng thần kinh lớn.

Khi bạn lấy mẫu lại dữ liệu huấn luyện của mình, đừng bao giờ đánh giá mô hình của bạn trên dữ liệu đã lấy mẫu lại, vì điều đó sẽ khiến mô hình của bạn học vẹt (overfit) vào phân phối đã lấy mẫu lại đó.

Undersampling có nguy cơ mất dữ liệu quan trọng do loại bỏ dữ liệu. Oversampling có nguy cơ học vẹt trên dữ liệu huấn luyện, đặc biệt nếu các bản sao được thêm vào của lớp thiểu số là bản sao của dữ liệu hiện có. Nhiều kỹ thuật lấy mẫu tinh vi đã được phát triển để giảm thiểu những rủi ro này.

Một kỹ thuật như vậy là **học hai pha (two-phase learning)**. 42 Đầu tiên bạn huấn luyện mô hình của mình trên dữ liệu đã lấy mẫu lại. Dữ liệu đã lấy mẫu lại này có thể đạt được bằng cách ngẫu nhiên undersampling các lớp lớn cho đến khi mỗi lớp chỉ có N trường hợp. Sau đó, bạn tinh chỉnh mô hình của mình trên dữ liệu gốc.

Một kỹ thuật khác là lấy mẫu động (dynamic sampling): oversample các lớp có hiệu suất thấp và undersample các lớp có hiệu suất cao trong quá trình huấn luyện. Được giới thiệu bởi Pouyanfar và cộng sự, 43 phương pháp này nhằm mục đích cho mô hình thấy ít hơn những gì nó đã học và nhiều hơn những gì nó chưa học.

## Các phương pháp cấp thuật toán

Nếu các phương pháp cấp dữ liệu giảm nhẹ thách thức mất cân bằng lớp bằng cách thay đổi phân phối dữ liệu huấn luyện của bạn, thì các phương pháp cấp thuật toán giữ nguyên phân phối dữ liệu huấn luyện nhưng thay đổi thuật toán để làm cho nó mạnh mẽ hơn đối với mất cân bằng lớp.

Bởi vì hàm tổn thất (hoặc hàm chi phí) hướng dẫn quá trình học, nhiều phương pháp cấp thuật toán liên quan đến việc điều chỉnh hàm tổn thất. Ý tưởng chính là nếu có hai trường hợp, *x*1 và *x*2, và tổn thất do đưa ra dự đoán sai trên *x*1 cao hơn *x*2, mô hình sẽ ưu tiên đưa ra dự đoán đúng trên *x*1 hơn là đưa ra dự đoán đúng trên *x*2. Bằng cách gán trọng số cao hơn cho các trường hợp huấn luyện mà chúng ta quan tâm, chúng ta có thể làm cho mô hình tập trung hơn vào việc học các trường hợp này.

Gọi *L*x; θ là tổn thất do trường hợp *x* gây ra cho mô hình với tập tham số θ. Tổn thất của mô hình thường được định nghĩa là tổn thất trung bình do tất cả các trường hợp gây ra. N biểu thị tổng số mẫu huấn luyện.

<!-- formula-not-decoded -->

Hàm tổn thất này đánh giá tổn thất do tất cả các trường hợp gây ra là như nhau, mặc dù các dự đoán sai trên một số trường hợp có thể tốn kém hơn nhiều so với các dự đoán sai trên các trường hợp khác. Có nhiều cách để sửa đổi hàm chi phí này. Trong phần này, chúng ta sẽ tập trung vào ba cách, bắt đầu với học nhạy cảm chi phí.

**Học nhạy cảm chi phí (Cost-sensitive learning).** Năm 2001, dựa trên nhận định rằng việc phân loại sai các lớp khác nhau sẽ phát sinh các chi phí khác nhau, Elkan đã đề xuất học nhạy cảm chi phí, trong đó hàm tổn thất cá nhân được sửa đổi để tính đến chi phí khác nhau này. 44 Phương pháp này bắt đầu bằng cách sử dụng ma trận chi phí để chỉ định Cij: chi phí nếu lớp *i* được phân loại là lớp *j*. Nếu *i* = *j*, đó là phân loại đúng và chi phí thường là 0. Nếu không, đó là một phân loại sai. Nếu việc phân loại ví dụ DƯƠNG TÍNH thành ÂM TÍNH tốn kém gấp đôi so với trường hợp ngược lại, bạn có thể đặt C10 cao gấp đôi C01.

Ví dụ, nếu bạn có hai lớp, DƯƠNG TÍNH và ÂM TÍNH, ma trận chi phí có thể trông giống như trong Bảng 4-8.

Bảng 4-8. Ví dụ về ma trận chi phí

| | ÂM TÍNH thực tế | DƯƠNG TÍNH thực tế |
|---|---|---|
| Dự đoán ÂM TÍNH | C (0, 0)= C00 | C (1, 0)= C10 |
| Dự đoán DƯƠNG TÍNH | C (0, 1)= C01 | C (1, 1)= C11 |

Tổn thất gây ra bởi trường hợp *x* của lớp *i* sẽ trở thành giá trị trung bình có trọng số của tất cả các phân loại có thể có của trường hợp *x*.

<!-- formula-not-decoded -->

Vấn đề với hàm tổn thất này là bạn phải định nghĩa ma trận chi phí theo cách thủ công, ma trận này khác nhau đối với các tác vụ khác nhau ở các quy mô khác nhau.

**Tổn thất cân bằng lớp (Class-balanced loss).** Điều gì có thể xảy ra với một mô hình được đào tạo trên một tập dữ liệu không cân bằng là nó sẽ thiên vị các lớp đa số và đưa ra dự đoán sai trên các lớp thiểu số. Điều gì sẽ xảy ra nếu chúng ta trừng phạt mô hình vì đưa ra dự đoán sai trên các lớp thiểu số để sửa lỗi sai lệch này?

Ở dạng cơ bản nhất, chúng ta có thể làm cho trọng số của mỗi lớp tỷ lệ nghịch với số lượng mẫu trong lớp đó, để các lớp hiếm hơn có trọng số cao hơn. Trong phương trình sau, N biểu thị tổng số mẫu huấn luyện:

<!-- formula-not-decoded -->

Tổn thất gây ra bởi trường hợp *x* của lớp *i* sẽ trở thành như sau, với Loss(*x*, *j*) là tổn thất khi *x* được phân loại là lớp *j*. Nó có thể là cross entropy hoặc bất kỳ hàm tổn thất nào khác.

<!-- formula-not-decoded -->

Một phiên bản tinh vi hơn của tổn thất này có thể tính đến sự trùng lặp giữa các mẫu hiện có, chẳng hạn như tổn thất cân bằng lớp dựa trên số lượng mẫu hiệu quả. 45

**Tổn thất tiêu điểm (Focal loss).** Trong dữ liệu của chúng ta, một số ví dụ dễ phân loại hơn những ví dụ khác, và mô hình của chúng ta có thể học cách phân loại chúng một cách nhanh chóng. Chúng ta muốn khuyến khích mô hình của mình tập trung vào việc học các mẫu mà nó vẫn còn khó khăn trong việc phân loại. Điều gì sẽ xảy ra nếu chúng ta điều chỉnh tổn thất sao cho nếu một mẫu có xác suất đúng thấp hơn, nó sẽ có trọng số cao hơn? Đây chính xác là điều mà focal loss thực hiện. 46 Phương trình cho focal loss và hiệu suất của nó so với cross entropy loss được trình bày trong Hình 4-11.

40 'Convex' here approximately means 'linear.'

41 Jianping Zhang and Inderjeet Mani, 'kNN Approach to Unbalanced Data Distributions: A Case Study involving Information Extraction' (Workshop on Learning from Imbalanced Datasets II, ICML, Washington, DC, 2003), https://oreil.ly/qnpra ; Miroslav Kubat and Stan Matwin, ' Addressing the Curse of Imbalanced Training Sets: One-Sided Selection, ' 2000, https://oreil.ly/8pheJ .

42 Hansang Lee, Minseok Park, and Junmo Kim, 'Plankton Classification on Imbalanced Large Scale Database via Convolutional Neural Networks with Transfer Learning,' 2016 IEEE International Conference on Image Processing (ICIP) , 2016, https://oreil.ly/YiA8p .

43 Samira Pouyanfar, Yudong Tao, Anup Mohan, Haiman Tian, Ahmed S. Kaseb, Kent Gauen, Ryan Dailey, et al., 'Dynamic Sampling in Convolutional Neural Networks for Imbalanced Data Classification, ' 2018 IEEE Conference on Multimedia Information Processing and Retrieval (MIPR) , 2018, https://oreil.ly/D3Ak5 .

44 Charles Elkan, 'The Foundations of Cost-Sensitive Learning,' in Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence (IJCAI-01), vol. 17 (2001): 973-78, https://oreil.ly/V0oX3 .

45 Yin Cui, Menglin Jia, Tsung-Yi Lin, Yang Song, and Serge Belongie, 'Class-Balanced Loss Based on Effective Number of Samples,' Proceedings of the Conference on Computer Vision and Pattern , 2019, https://oreil.ly/jCzGH .

46 Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and Piotr Dollár, 'Focal Loss for Dense Object Detection, ' arXiv , August 7, 2017, https://oreil.ly/Km2dF .

Trong thực tế, các tổ hợp mô hình đã được chứng minh là hữu ích trong vấn đề mất cân bằng lớp. 47 Tuy nhiên, chúng tôi không đưa tổ hợp mô hình vào phần này vì mất cân bằng lớp thường không phải là lý do tại sao các tổ hợp mô hình được sử dụng. Các kỹ thuật tổ hợp mô hình sẽ được đề cập trong Chương 6.

Hình 4-11. Mô hình được huấn luyện bằng focal loss (FL) cho thấy giá trị tổn thất giảm so với mô hình được huấn luyện bằng cross entropy loss (CE). Nguồn: Chỉnh sửa từ một hình ảnh của Lin et al.

![Image](output_content/DMLS_artifacts/image_000040_d70b61b475efe1fa42fb6d4ec5d80d535908b40787f04be27ec5aea4f77355bf.png)

## Tăng cường dữ liệu (Data Augmentation)

Tăng cường dữ liệu là một nhóm các kỹ thuật được sử dụng để tăng lượng dữ liệu huấn luyện. Theo truyền thống, các kỹ thuật này được sử dụng cho các tác vụ có dữ liệu huấn luyện hạn chế, chẳng hạn như trong hình ảnh y tế. Tuy nhiên, trong vài năm qua, chúng đã được chứng minh là hữu ích ngay cả khi chúng ta có nhiều dữ liệu – dữ liệu được tăng cường có thể làm cho các mô hình của chúng ta mạnh mẽ hơn đối với nhiễu và thậm chí cả các cuộc tấn công đối kháng.

Tăng cường dữ liệu đã trở thành một bước tiêu chuẩn trong nhiều tác vụ thị giác máy tính và đang dần được áp dụng trong các tác vụ xử lý ngôn ngữ tự nhiên (NLP). Các kỹ thuật phụ thuộc nhiều vào định dạng dữ liệu, vì thao tác hình ảnh khác với thao tác văn bản. Trong phần này, chúng ta sẽ đề cập đến ba loại tăng cường dữ liệu chính: các biến đổi đơn giản bảo toàn nhãn; nhiễu loạn (perturbation), là một thuật ngữ để chỉ việc 'thêm

47 Mikel Galar, Alberto Fernandez, Edurne Barrenechea, Humberto Bustince, and Francisco Herrera, ' A Review on Ensembles for the Class Imbalance Problem: Bagging-, Boosting-, and Hybrid-Based Approaches,' IEEE Transactions on Systems, Man, and Cybernetics, Part C (Applications and Reviews) 42, no. 4 (July 2012): 463-84, https://oreil.ly/1ND4g .

nhiễu'; và tổng hợp dữ liệu. Trong mỗi loại, chúng ta sẽ xem xét các ví dụ cho cả thị giác máy tính và NLP.

## Các biến đổi đơn giản bảo toàn nhãn

Trong thị giác máy tính, kỹ thuật tăng cường dữ liệu đơn giản nhất là ngẫu nhiên sửa đổi một hình ảnh trong khi vẫn giữ nguyên nhãn của nó. Bạn có thể sửa đổi hình ảnh bằng cách cắt, lật, xoay, đảo ngược (ngang hoặc dọc), xóa một phần hình ảnh, và nhiều hơn nữa. Điều này có lý vì một hình ảnh chó bị xoay vẫn là một con chó. Các framework ML phổ biến như PyTorch, TensorFlow và Keras đều hỗ trợ tăng cường hình ảnh. Theo Krizhevsky et al. trong bài báo AlexNet huyền thoại của họ, 'Các hình ảnh đã được biến đổi được tạo ra trong mã Python trên CPU trong khi GPU đang huấn luyện trên lô hình ảnh trước đó. Vì vậy, các sơ đồ tăng cường dữ liệu này, trên thực tế, không tốn kém về mặt tính toán.' 48

Trong NLP, bạn có thể ngẫu nhiên thay thế một từ bằng một từ tương tự, giả sử rằng việc thay thế này sẽ không làm thay đổi ý nghĩa hoặc cảm xúc của câu, như thể hiện trong Bảng 4-9. Các từ tương tự có thể được tìm thấy bằng cách sử dụng từ điển từ đồng nghĩa hoặc bằng cách tìm các từ có phần nhúng (embeddings) gần nhau trong không gian nhúng từ.

Bảng 4-9. Ba câu được tạo ra từ một câu gốc

| Câu gốc | Tôi rất vui được gặp bạn. |
|---|---|
| Các câu được tạo ra | Tôi rất vui được gặp bạn. Tôi rất vui được gặp các bạn. Tôi rất rất vui được gặp bạn. |

Loại tăng cường dữ liệu này là một cách nhanh chóng để tăng gấp đôi hoặc gấp ba dữ liệu huấn luyện của bạn.

## Nhiễu loạn (Perturbation)

Nhiễu loạn cũng là một thao tác bảo toàn nhãn, nhưng vì đôi khi nó được sử dụng để đánh lừa các mô hình đưa ra dự đoán sai, tôi nghĩ rằng nó xứng đáng có một phần riêng.

Các mạng thần kinh, nói chung, nhạy cảm với nhiễu. Trong trường hợp thị giác máy tính, điều này có nghĩa là việc thêm một lượng nhỏ nhiễu vào một hình ảnh có thể khiến một mạng thần kinh phân loại sai nó. Su và cộng sự đã chỉ ra rằng 67,97% các hình ảnh tự nhiên trong tập dữ liệu thử nghiệm Kaggle CIFAR-10 và 16,04% các hình ảnh thử nghiệm ImageNet có thể bị phân loại sai chỉ bằng cách thay đổi một pixel (xem Hình 4-12). 49

Hình 4-12. Thay đổi một pixel có thể khiến mạng thần kinh đưa ra dự đoán sai. Ba mô hình được sử dụng là AllConv, NiN và VGG. Các nhãn gốc được tạo bởi các mô hình đó nằm phía trên các nhãn được tạo sau khi một pixel đã được thay đổi. Nguồn: Su và cộng sự. 50

![Image](output_content/DMLS_artifacts/image_000041_e6a6e20feb6e910499ce07d35ecfc7b1e4bd2a1c2e55c158ab0be9eca2e39082.png)

50 Su và cộng sự, 'One Pixel Attack.'

Sử dụng dữ liệu đánh lừa để lừa mạng thần kinh đưa ra dự đoán sai được gọi là **tấn công đối kháng (adversarial attacks)**. Thêm nhiễu vào các mẫu là một kỹ thuật phổ biến để tạo ra các mẫu đối kháng. Thành công của các cuộc tấn công đối kháng đặc biệt bị phóng đại khi độ phân giải của hình ảnh tăng lên.

Thêm các mẫu nhiễu vào dữ liệu huấn luyện có thể giúp các mô hình nhận ra các điểm yếu trong ranh giới quyết định đã học của chúng và cải thiện hiệu suất. 51 Các mẫu nhiễu có thể được tạo ra bằng cách thêm nhiễu ngẫu nhiên hoặc bằng một chiến lược tìm kiếm. Moosavi-Dezfooli và cộng sự đã đề xuất một thuật toán, được gọi là DeepFool, tìm ra lượng nhiễu nhỏ nhất có thể cần thiết để gây ra lỗi phân loại với độ tin cậy cao. 52 Loại tăng cường này được gọi là **tăng cường đối kháng (adversarial augmentation)**. 53

Tăng cường đối kháng ít phổ biến hơn trong NLP (một hình ảnh con gấu với các pixel được thêm ngẫu nhiên vẫn trông giống một con gấu, nhưng việc thêm các ký tự ngẫu nhiên vào một câu ngẫu nhiên có thể sẽ khiến nó trở nên vô nghĩa), nhưng nhiễu loạn đã được sử dụng để làm cho các mô hình mạnh mẽ hơn. Một trong những ví dụ đáng chú ý nhất là BERT, trong đó mô hình chọn ngẫu nhiên 15% tất cả các mã thông báo trong mỗi chuỗi và chọn thay thế 10% các mã thông báo đã chọn bằng các từ ngẫu nhiên. Ví dụ, cho câu 'My dog is hairy,' và mô hình ngẫu nhiên thay thế 'hairy' bằng 'apple,' câu trở thành 'My dog is apple.' Như vậy, 1,5% tất cả các mã thông báo có thể dẫn đến ý nghĩa vô lý. Các nghiên cứu loại bỏ của họ cho thấy một tỷ lệ nhỏ thay thế ngẫu nhiên mang lại một sự tăng hiệu suất nhỏ cho mô hình của họ. 54

Trong Chương 6, chúng ta sẽ xem xét cách sử dụng nhiễu loạn không chỉ như một cách để cải thiện hiệu suất của mô hình, mà còn như một cách để đánh giá hiệu suất của nó.

## Tổng hợp dữ liệu (Data Synthesis)

Vì việc thu thập dữ liệu tốn kém và chậm, với nhiều lo ngại tiềm ẩn về quyền riêng tư, sẽ là một giấc mơ nếu chúng ta có thể bỏ qua hoàn toàn và huấn luyện các mô hình của mình bằng dữ liệu tổng hợp. Mặc dù chúng ta vẫn còn xa mới có thể tổng hợp tất cả dữ liệu huấn luyện, nhưng có thể tổng hợp một số dữ liệu huấn luyện để tăng hiệu suất của mô hình.

Trong NLP, các mẫu (templates) có thể là một cách rẻ tiền để khởi động mô hình của bạn. Một nhóm mà tôi đã làm việc cùng đã sử dụng các mẫu để khởi tạo dữ liệu huấn luyện cho AI hội thoại (chatbot) của họ. Một mẫu có thể trông như sau: 'Tìm cho tôi một nhà hàng [LOẠI ẨM THỰC] trong vòng [SỐ] dặm từ [VỊ TRÍ]' (xem Bảng 4-10). Với danh sách tất cả các loại ẩm thực có thể, các con số hợp lý (bạn có lẽ sẽ không bao giờ muốn tìm kiếm nhà hàng xa hơn 1.000 dặm), và các vị trí (nhà, văn phòng, địa danh, địa chỉ chính xác) cho mỗi thành phố, bạn có thể tạo ra hàng nghìn truy vấn huấn luyện từ một mẫu.

Bảng 4-10. Ba câu được tạo ra từ một mẫu

| Mẫu | Tìm cho tôi một nhà hàng [LOẠI ẨM THỰC] trong vòng [SỐ] dặm từ [VỊ TRÍ]. |
|---|---|
| Các truy vấn được tạo ra | Tìm cho tôi một nhà hàng Việt Nam trong vòng 2 dặm từ văn phòng của tôi. Tìm cho tôi một nhà hàng Thái trong vòng 5 dặm từ nhà tôi. Tìm cho tôi một nhà hàng Mexico trong vòng 3 dặm từ trụ sở Google. |

Trong thị giác máy tính, một cách trực tiếp để tổng hợp dữ liệu mới là kết hợp các ví dụ hiện có với các nhãn rời rạc để tạo ra các nhãn liên tục. Hãy xem xét một tác vụ phân loại hình ảnh với hai nhãn có thể: CHÓ (mã hóa là 0) và MÈO (mã hóa là 1). Từ ví dụ *x*1 của nhãn CHÓ và ví dụ *x*2 của nhãn MÈO, bạn có thể tạo ra *x'* như sau:

<!-- formula-not-decoded -->

Nhãn của *x'* là sự kết hợp của nhãn của *x*1 và *x*2: γ × 0 + 1 γ × 1. Phương pháp này được gọi là **mixup**. Các tác giả đã chỉ ra rằng mixup cải thiện khả năng tổng quát hóa của mô hình, giảm việc ghi nhớ các nhãn bị sai, tăng tính mạnh mẽ của chúng đối với các ví dụ đối kháng và ổn định quá trình huấn luyện mạng tạo sinh đối kháng (generative adversarial networks). 55

Sử dụng mạng thần kinh để tổng hợp dữ liệu huấn luyện là một phương pháp thú vị đang được nghiên cứu tích cực nhưng chưa phổ biến trong sản xuất. Sandfort và cộng sự đã chỉ ra rằng bằng cách thêm hình ảnh được tạo ra bằng CycleGAN vào dữ liệu huấn luyện ban đầu của họ, họ đã có thể cải thiện đáng kể hiệu suất mô hình của mình trên các tác vụ phân đoạn hình ảnh cắt lớp vi tính (CT). 56

Nếu bạn quan tâm đến việc tìm hiểu thêm về tăng cường dữ liệu cho thị giác máy tính, 'A Survey on Image Data Augmentation for Deep Learning' (Shorten và Khoshgoftaar 2019) là một tài liệu đánh giá toàn diện.

## Tóm tắt

Dữ liệu huấn luyện vẫn là nền tảng của các thuật toán ML hiện đại. Dù thuật toán của bạn có thông minh đến đâu, nếu dữ liệu huấn luyện của bạn kém chất lượng, thuật toán của bạn sẽ không thể hoạt động tốt. Việc đầu tư thời gian và công sức để lựa chọn và tạo ra dữ liệu huấn luyện có ý nghĩa để thuật toán của bạn học được là rất đáng giá.

Trong chương này, chúng ta đã thảo luận về nhiều bước để tạo dữ liệu huấn luyện. Đầu tiên, chúng ta đã đề cập đến các phương pháp lấy mẫu khác nhau, cả lấy mẫu phi xác suất và lấy mẫu ngẫu nhiên, có thể giúp chúng ta lấy mẫu dữ liệu phù hợp cho vấn đề của mình.

Hầu hết các thuật toán ML được sử dụng hiện nay là các thuật toán ML có giám sát, vì vậy việc thu thập nhãn là một phần không thể thiếu trong việc tạo dữ liệu huấn luyện. Nhiều tác vụ, chẳng hạn như ước tính thời gian giao hàng hoặc hệ thống khuyến nghị, có các nhãn tự nhiên. Các nhãn tự nhiên thường bị chậm trễ, và thời gian từ khi một dự đoán được đưa ra cho đến khi phản hồi về nó được cung cấp là độ dài của vòng lặp phản hồi. Các tác vụ có nhãn tự nhiên khá phổ biến trong ngành, điều này có thể có nghĩa là các công ty thích bắt đầu với các tác vụ có nhãn tự nhiên hơn là các tác vụ không có nhãn tự nhiên.

Đối với các tác vụ không có nhãn tự nhiên, các công ty có xu hướng dựa vào người chú thích để chú thích dữ liệu của họ. Tuy nhiên, việc gán nhãn thủ công đi kèm với nhiều nhược điểm. Ví dụ, nhãn thủ công có thể đắt và chậm. Để khắc phục việc thiếu nhãn thủ công, chúng ta đã thảo luận về các lựa chọn thay thế bao gồm giám sát yếu, bán giám sát, học chuyển giao và học chủ động.

Các thuật toán ML hoạt động tốt trong các tình huống phân phối dữ liệu cân bằng hơn, và không tốt lắm khi các lớp bị mất cân bằng nghiêm trọng. Thật không may, các vấn đề về mất cân bằng lớp là điều bình thường trong thế giới thực. Trong phần tiếp theo, chúng ta đã thảo luận lý do tại sao mất cân bằng lớp gây khó khăn cho các thuật toán ML trong việc học. Chúng ta cũng đã thảo luận về các kỹ thuật khác nhau để xử lý mất cân bằng lớp, từ việc chọn các chỉ số phù hợp đến lấy mẫu lại dữ liệu đến sửa đổi hàm tổn thất để khuyến khích mô hình chú ý đến các mẫu nhất định.

Chúng ta đã kết thúc chương bằng một cuộc thảo luận về các kỹ thuật tăng cường dữ liệu có thể được sử dụng để cải thiện hiệu suất và khả năng tổng quát hóa của mô hình cho cả tác vụ thị giác máy tính và NLP.

Khi bạn có dữ liệu huấn luyện, bạn sẽ muốn trích xuất các đặc trưng từ đó để huấn luyện các mô hình ML của mình, điều này sẽ được đề cập trong chương tiếp theo.

## CHƯƠNG 5 Kỹ thuật đặc trưng (Feature Engineering)

Năm 2014, bài báo 'Practical Lessons from Predicting Clicks on Ads at Facebook' đã khẳng định rằng việc có các đặc trưng phù hợp là điều quan trọng nhất trong việc phát triển các mô hình ML của họ. Kể từ đó, nhiều công ty mà tôi đã làm việc cùng đã khám phá ra hết lần này đến lần khác rằng một khi họ có một mô hình khả thi, việc có các đặc trưng phù hợp thường mang lại cho họ sự tăng cường hiệu suất lớn nhất so với các kỹ thuật thuật toán thông minh như tinh chỉnh siêu tham số (hyperparameter tuning). Các kiến trúc mô hình tiên tiến nhất vẫn có thể hoạt động kém nếu chúng không sử dụng một bộ đặc trưng tốt.

Do tầm quan trọng của nó, một phần lớn công việc của nhiều kỹ sư ML và nhà khoa học dữ liệu là tìm ra các đặc trưng hữu ích mới. Trong chương này, chúng ta sẽ xem xét các kỹ thuật phổ biến và những cân nhắc quan trọng liên quan đến kỹ thuật đặc trưng. Chúng ta sẽ dành một phần để đi sâu vào chi tiết về một vấn đề tinh vi nhưng tai hại đã làm hỏng nhiều hệ thống ML trong sản xuất: rò rỉ dữ liệu (data leakage) và cách phát hiện và tránh nó.

Chúng ta sẽ kết thúc chương bằng cách thảo luận về cách thiết kế các đặc trưng tốt, có tính đến cả tầm quan trọng của đặc trưng và khả năng tổng quát hóa của đặc trưng. Khi nói về kỹ thuật đặc trưng, một số người có thể nghĩ đến kho đặc trưng (feature stores). Vì kho đặc trưng gần với cơ sở hạ tầng để hỗ trợ nhiều ứng dụng ML, chúng ta sẽ đề cập đến kho đặc trưng trong Chương 10.

## Đặc trưng học được so với Đặc trưng được thiết kế

Khi tôi đề cập đến chủ đề này trong lớp, học sinh của tôi thường hỏi: 'Tại sao chúng ta phải lo lắng về kỹ thuật đặc trưng? Học sâu không phải đã hứa với chúng ta rằng chúng ta không cần phải thiết kế đặc trưng nữa sao?'

Họ đúng. Lời hứa của học sâu là chúng ta sẽ không phải tự tay tạo đặc trưng. Vì lý do này, học sâu đôi khi được gọi là học đặc trưng (feature learning). 1 Nhiều đặc trưng có thể được tự động học và trích xuất bởi các thuật toán. Tuy nhiên, chúng ta vẫn còn rất xa để đạt đến điểm mà tất cả các đặc trưng có thể được tự động hóa. Điều này chưa kể rằng, tại thời điểm viết bài này, phần lớn các ứng dụng ML trong sản xuất không phải là học sâu. Hãy cùng xem qua một ví dụ để hiểu những đặc trưng nào có thể được tự động trích xuất và những đặc trưng nào vẫn cần được tự tay tạo.

Hãy tưởng tượng bạn muốn xây dựng một bộ phân loại phân tích cảm xúc để phân loại xem một bình luận có phải là thư rác hay không. Trước học sâu, khi được cung cấp một đoạn văn bản, bạn sẽ phải tự tay áp dụng các kỹ thuật xử lý văn bản cổ điển như lemmatization (chuẩn hóa từ gốc), mở rộng từ viết tắt, loại bỏ dấu câu và chuyển tất cả thành chữ thường. Sau đó, bạn có thể muốn chia văn bản của mình thành các n-gram với các giá trị n tùy chọn.

Đối với những người chưa quen, **n-gram** là một chuỗi liền kề gồm *n* mục từ một mẫu văn bản nhất định. Các mục có thể là âm vị, âm tiết, chữ cái hoặc từ. Ví dụ, với bài đăng 'I like food,' các 1-gram cấp từ của nó là ['I', 'like', 'food'] và các 2-gram cấp từ của nó là ['I like', 'like food']. Tập hợp các đặc trưng n-gram của câu này, nếu chúng ta muốn *n* là 1 và 2, là: ['I', 'like', 'food', 'I like', 'like food'].

Hình 5-1 cho thấy một ví dụ về các kỹ thuật xử lý văn bản cổ điển bạn có thể sử dụng để tự tay tạo các đặc trưng n-gram cho văn bản của mình.

1 Loris Nanni, Stefano Ghidoni, and Sheryl Brahnam, 'Handcrafted vs. Non-handcrafted Features for Computer Vision Classification, ' Pattern Recognition 71 (November 2017): 158-72, https://oreil.ly/CGfYQ ; Wikipedia, s.v. 'Feature learning,' https://oreil.ly/fJmwN.

Hình 5-1. Một ví dụ về các kỹ thuật bạn có thể sử dụng để tạo thủ công các đặc trưng n-gram cho văn bản của mình

![Image](output_content/DMLS_artifacts/image_000042_47241d15407593b412c355133254335c40db9f71ecd177314f3a9e57dd31155d.png)

Khi bạn đã tạo các n-gram cho dữ liệu huấn luyện của mình, bạn có thể tạo một từ vựng ánh xạ mỗi n-gram đến một chỉ mục. Sau đó, bạn có thể chuyển đổi mỗi bài đăng thành một vector dựa trên các chỉ mục n-gram của nó. Ví dụ, nếu chúng ta có một từ vựng gồm bảy n-gram như trong Bảng 5-1, mỗi bài đăng có thể là một vector gồm bảy phần tử. Mỗi phần tử tương ứng với số lần n-gram ở chỉ mục đó xuất hiện trong bài đăng. 'I like food' sẽ được mã hóa thành vector [1, 1, 0, 1, 1, 0, 1]. Vector này sau đó có thể được sử dụng làm đầu vào cho một mô hình ML.

Bảng 5-1. Ví dụ về từ vựng 1-gram và 2-gram