32 Tính đến tháng 10 năm 2020, tính năng huấn luyện nhận biết lượng tử hóa của TensorFlow thực tế không huấn luyện các mô hình với trọng số ở các bit thấp hơn, mà thu thập số liệu thống kê để sử dụng cho lượng tử hóa sau huấn luyện.

33 Chip Huyen, Igor Gitman, Oleksii Kuchaiev, Boris Ginsburg, Vitaly Lavrukhin, Jason Li, Vahid Noroozi, và Ravi Gadde, 'Huấn luyện độ chính xác hỗn hợp cho NLP và nhận dạng giọng nói với OpenSeq2Seq,' NVIDIA Devblogs , ngày 9 tháng 10 năm 2018, https://oreil.ly/WDT1l . Đó là bài đăng của tôi!

34 Shibo Wang và Pankaj Kanwar, 'BFloat16: Bí mật đằng sau hiệu suất cao trên Cloud TPU,' Google Cloud Blog , ngày 23 tháng 8 năm 2019, https://oreil.ly/ZG5p0 .

35 Itay Hubara, Matthieu Courbariaux, Daniel Soudry, Ran El-Yaniv, và Yoshua Bengio, 'Mạng thần kinh lượng tử hóa: Huấn luyện mạng thần kinh với trọng số và kích hoạt độ chính xác thấp,' Journal of Machine Learning Research 18 (2018): 1-30; Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang, Andrew Howard, Hartwig Adam, và Dmitry Kalenichenko, 'Lượng tử hóa và huấn luyện mạng thần kinh để suy luận chỉ bằng số nguyên hiệu quả,' arXiv , ngày 15 tháng 12 năm 2017, https://oreil.ly/sUuMT .

## Nghiên cứu điển hình

Để hiểu rõ hơn về cách tối ưu hóa các mô hình trong sản xuất, hãy xem xét một nghiên cứu điển hình thú vị từ Roblox về cách họ mở rộng quy mô BERT để phục vụ hơn 1 tỷ yêu cầu mỗi ngày trên CPU. 36 Đối với nhiều dịch vụ NLP của họ, họ cần xử lý hơn 25.000 suy luận mỗi giây với độ trễ dưới 20 ms, như minh họa trong Hình 7-10. Họ bắt đầu với một mô hình BERT lớn với đầu vào có hình dạng cố định, sau đó thay thế BERT bằng DistilBERT và đầu vào có hình dạng cố định bằng đầu vào có hình dạng động, và cuối cùng là lượng tử hóa nó.

Hình 7-10. Cải thiện độ trễ bằng các phương pháp nén mô hình khác nhau. Nguồn: Phỏng theo hình ảnh của Le và Kaehler

![Image](output_content/DMLS_artifacts/image_000076_8b690c3b662132795800734d42d580f81b8ab384edaa8b28349c542728590a0b.png)

Cú hích hiệu suất lớn nhất mà họ có được đến từ lượng tử hóa. Chuyển đổi số thực 32-bit sang số nguyên 8-bit giảm độ trễ 7 lần và tăng thông lượng 8 lần.

Kết quả ở đây có vẻ rất hứa hẹn để cải thiện độ trễ; tuy nhiên, chúng nên được xem xét một cách thận trọng vì không có đề cập nào về những thay đổi trong chất lượng đầu ra sau mỗi lần cải thiện hiệu suất.

36 Quoc Le và Kip Kaehler, 'Cách chúng tôi mở rộng Bert để phục vụ hơn 1 tỷ yêu cầu mỗi ngày trên CPU,' Roblox, ngày 27 tháng 5 năm 2020, https://oreil.ly/U01Uj .

## ML trên Đám mây và trên Thiết bị biên

Một quyết định khác mà bạn sẽ muốn xem xét là nơi tính toán của mô hình của bạn sẽ diễn ra: trên đám mây hay trên thiết bị biên. Trên đám mây có nghĩa là một phần lớn tính toán được thực hiện trên đám mây, dù là đám mây công cộng hay đám mây riêng tư. Trên thiết bị biên có nghĩa là một phần lớn tính toán được thực hiện trên các thiết bị tiêu dùng – chẳng hạn như trình duyệt, điện thoại, máy tính xách tay, đồng hồ thông minh, ô tô, camera an ninh, robot, thiết bị nhúng, FPGA (mảng cổng lập trình được tại hiện trường), và ASIC (mạch tích hợp dành riêng cho ứng dụng) – còn được gọi là thiết bị biên.

Cách dễ nhất là đóng gói mô hình của bạn và triển khai nó thông qua một dịch vụ đám mây được quản lý như AWS hoặc GCP, và đây là cách nhiều công ty triển khai khi họ bắt đầu với ML. Các dịch vụ đám mây đã làm rất tốt để giúp các công ty dễ dàng đưa các mô hình ML vào sản xuất.

Tuy nhiên, có nhiều nhược điểm khi triển khai trên đám mây. Đầu tiên là chi phí. Các mô hình ML có thể tốn nhiều tài nguyên tính toán, và tài nguyên tính toán thì đắt đỏ. Ngay cả từ năm 2018, các công ty lớn như Pinterest, Infor và Intuit đã chi hàng trăm triệu đô la cho hóa đơn đám mây mỗi năm. 37 Con số đó đối với các công ty nhỏ và vừa có thể nằm trong khoảng từ 50 nghìn đến 2 triệu đô la mỗi năm. 38 Một sai lầm trong việc quản lý dịch vụ đám mây có thể khiến các công ty khởi nghiệp phá sản. 39

Khi hóa đơn đám mây của họ tăng lên, ngày càng nhiều công ty tìm cách đẩy các phép tính của họ ra các thiết bị biên. Càng nhiều phép tính được thực hiện trên thiết bị biên, càng ít yêu cầu trên đám mây, và họ sẽ phải trả ít tiền hơn cho máy chủ.

Ngoài việc giúp kiểm soát chi phí, có nhiều đặc tính làm cho điện toán biên trở nên hấp dẫn. Đầu tiên là nó cho phép các ứng dụng của bạn chạy ở những nơi mà điện toán đám mây không thể. Khi các mô hình của bạn nằm trên đám mây công cộng, chúng dựa vào kết nối internet ổn định để gửi dữ liệu lên đám mây và nhận lại. Điện toán biên cho phép các mô hình của bạn hoạt động trong các tình huống không có kết nối internet hoặc kết nối không đáng tin cậy, chẳng hạn như ở các vùng nông thôn hoặc các quốc gia đang phát triển. Tôi đã làm việc với một số công ty và tổ chức có chính sách nghiêm ngặt không internet, điều này có nghĩa là bất kỳ ứng dụng nào chúng tôi muốn bán cho họ đều không được dựa vào kết nối internet.

37 Amir Efrati và Kevin McLaughlin, 'Khi việc sử dụng AWS tăng vọt, các công ty bất ngờ với hóa đơn đám mây,' The Information , ngày 25 tháng 2 năm 2019, https://oreil.ly/H9ans ; Mats Bauer, 'Netflix trả Amazon Web Services bao nhiêu mỗi tháng?' Quora, 2020, https://oreil.ly/HtrBk .

38 'Báo cáo chi phí đám mây năm 2021,' Anodot, https://oreil.ly/5ZIJK .

39 'Đốt 72 nghìn đô la khi thử nghiệm Firebase và Cloud Run và suýt phá sản,' Hacker News, ngày 10 tháng 12 năm 2020, https://oreil.ly/vsHHC ; 'Cách đốt nhiều tiền nhất chỉ với một cú nhấp chuột trong Azure,' Hacker News, ngày 29 tháng 3 năm 2020, https://oreil.ly/QvCiI . Chúng ta sẽ thảo luận chi tiết hơn về cách các công ty đối phó với hóa đơn đám mây cao trong phần 'Đám mây công cộng so với Trung tâm dữ liệu riêng tư' ở trang 300.

Thứ hai, khi các mô hình của bạn đã có trên thiết bị của người tiêu dùng, bạn có thể ít lo lắng hơn về độ trễ mạng. Yêu cầu truyền dữ liệu qua mạng (gửi dữ liệu đến mô hình trên đám mây để tạo dự đoán rồi gửi lại dự đoán cho người dùng) có thể khiến một số trường hợp sử dụng trở nên bất khả thi. Trong nhiều trường hợp, độ trễ mạng là một nút thắt cổ chai lớn hơn độ trễ suy luận. Ví dụ, bạn có thể giảm độ trễ suy luận của ResNet-50 từ 30 ms xuống 20 ms, nhưng độ trễ mạng có thể lên đến vài giây, tùy thuộc vào vị trí của bạn và các dịch vụ bạn đang cố gắng sử dụng.

Đặt các mô hình của bạn trên thiết bị biên cũng hấp dẫn khi xử lý dữ liệu người dùng nhạy cảm. ML trên đám mây có nghĩa là hệ thống của bạn có thể phải gửi dữ liệu người dùng qua mạng, khiến nó dễ bị chặn. Điện toán đám mây cũng thường có nghĩa là lưu trữ dữ liệu của nhiều người dùng cùng một chỗ, điều này có nghĩa là một sự cố rò rỉ có thể ảnh hưởng đến nhiều người. "Gần 80% các công ty đã trải qua một vụ rò rỉ dữ liệu đám mây trong 18 tháng qua," theo tạp chí Security. 40

Điện toán biên giúp dễ dàng tuân thủ các quy định, như GDPR, về cách dữ liệu người dùng có thể được chuyển hoặc lưu trữ. Mặc dù điện toán biên có thể giảm bớt các mối lo ngại về quyền riêng tư, nhưng nó không loại bỏ hoàn toàn chúng. Trong một số trường hợp, điện toán biên có thể khiến kẻ tấn công dễ dàng đánh cắp dữ liệu người dùng hơn, chẳng hạn như họ chỉ cần mang thiết bị đi cùng.

Để chuyển tính toán sang thiết bị biên, các thiết bị biên phải đủ mạnh để xử lý tính toán, có đủ bộ nhớ để lưu trữ các mô hình ML và tải chúng vào bộ nhớ, cũng như có đủ pin hoặc được kết nối với nguồn năng lượng để cung cấp năng lượng cho ứng dụng trong một khoảng thời gian hợp lý. Chạy một mô hình BERT đầy đủ trên điện thoại của bạn, nếu điện thoại của bạn có khả năng chạy BERT, là một cách rất nhanh để làm hết pin của nó.

Vì nhiều lợi ích mà điện toán biên mang lại so với điện toán đám mây, các công ty đang chạy đua để phát triển các thiết bị biên được tối ưu hóa cho các trường hợp sử dụng ML khác nhau. Các công ty đã thành lập bao gồm Google, Apple và Tesla đều đã công bố kế hoạch sản xuất chip riêng của họ. Trong khi đó, các công ty khởi nghiệp phần cứng ML đã huy động hàng tỷ đô la để phát triển các chip AI tốt hơn. 41 Dự kiến đến năm 2025, số lượng thiết bị biên đang hoạt động trên toàn thế giới sẽ vượt quá 30 tỷ. 42

Với rất nhiều sản phẩm phần cứng mới để chạy các mô hình ML, một câu hỏi đặt ra: làm thế nào để chúng ta làm cho mô hình của mình chạy trên phần cứng tùy ý một cách hiệu quả? Trong phần tiếp theo, chúng ta sẽ thảo luận về cách biên dịch và tối ưu hóa một mô hình để chạy nó trên một

40 'Gần 80% các công ty đã trải qua một vụ rò rỉ dữ liệu đám mây trong 18 tháng qua,' Security , ngày 5 tháng 6 năm 2020, https://oreil.ly/gA1am .

41 Xem trang #53, Bài giảng 8 của CS 329S: Triển khai - Dịch vụ dự đoán, 2022, https://oreil.ly/cXTou .

42 'Kết nối thiết bị IoT (Internet of Things) và không IoT đang hoạt động trên toàn thế giới từ năm 2010 đến 2025,' Statista, https://oreil.ly/BChLN.

phụ trợ phần cứng. Trong quá trình này, chúng ta sẽ giới thiệu các khái niệm quan trọng mà bạn có thể gặp phải khi xử lý các mô hình trên thiết bị biên, bao gồm các biểu diễn trung gian (IRs) và trình biên dịch.

## Biên dịch và tối ưu hóa mô hình cho thiết bị biên

Để một mô hình được xây dựng bằng một framework nhất định, chẳng hạn như TensorFlow hoặc PyTorch, có thể chạy trên một phụ trợ phần cứng, thì framework đó phải được nhà cung cấp phần cứng hỗ trợ. Ví dụ, mặc dù TPU đã được phát hành công khai vào tháng 2 năm 2018, nhưng phải đến tháng 9 năm 2020 thì PyTorch mới được hỗ trợ trên TPU. Trước đó, nếu bạn muốn sử dụng TPU, bạn sẽ phải sử dụng một framework mà TPU hỗ trợ.

Việc cung cấp hỗ trợ cho một framework trên một phụ trợ phần cứng tốn thời gian và đòi hỏi nhiều kỹ thuật. Ánh xạ từ khối lượng công việc ML sang một phụ trợ phần cứng yêu cầu hiểu và tận dụng thiết kế của phần cứng đó, và các phụ trợ phần cứng khác nhau có bố cục bộ nhớ và các nguyên thủy tính toán khác nhau, như minh họa trong Hình 7-11.

Hình 7-11. Các nguyên thủy tính toán và bố cục bộ nhớ khác nhau cho CPU, GPU và TPU. Nguồn: Phỏng theo hình ảnh của Chen et al. 43

![Image](output_content/DMLS_artifacts/image_000077_e0e9907dc6bf834f9455e55cf1df0bc0d10597401d0ce7271f2924c8a41afd9f.png)

43 Tianqi Chen, Thierry Moreau, Ziheng Jiang, Lianmin Zheng, Eddie Yan, Meghan Cowan, Haichen Shen, và nhiều người khác, 'TVM: Một trình biên dịch tối ưu hóa từ đầu đến cuối tự động cho học sâu,' arXiv , ngày 12 tháng 2 năm 2018, https://oreil.ly/vGnkW .

Ví dụ, nguyên thủy tính toán của CPU từng là một số (vô hướng) và nguyên thủy tính toán của GPU từng là một vector một chiều, trong khi nguyên thủy tính toán của TPU là một vector hai chiều (tensor). 44 Thực hiện một toán tử tích chập sẽ rất khác biệt với các vector một chiều so với các vector hai chiều. Tương tự, bạn sẽ cần tính đến các bố cục L1, L2 và L3 cũng như kích thước bộ đệm khác nhau để sử dụng chúng một cách hiệu quả.

Do thách thức này, các nhà phát triển framework có xu hướng tập trung vào việc cung cấp hỗ trợ cho một số ít phần cứng cấp máy chủ, và các nhà cung cấp phần cứng có xu hướng cung cấp các thư viện kernel riêng của họ cho một phạm vi framework hẹp. Triển khai các mô hình ML sang phần cứng mới đòi hỏi nỗ lực thủ công đáng kể.

Thay vì nhắm mục tiêu các trình biên dịch và thư viện mới cho mọi phụ trợ phần cứng mới, điều gì sẽ xảy ra nếu chúng ta tạo ra một trung gian để kết nối các framework và nền tảng? Các nhà phát triển framework sẽ không còn phải hỗ trợ mọi loại phần cứng; họ sẽ chỉ cần dịch mã framework của mình sang trung gian này. Các nhà cung cấp phần cứng sau đó có thể hỗ trợ một trung gian thay vì nhiều framework.

Loại "trung gian" này được gọi là biểu diễn trung gian (IR). IRs nằm ở cốt lõi cách thức hoạt động của trình biên dịch. Từ mã gốc của một mô hình, trình biên dịch tạo ra một loạt các IRs cấp cao và cấp thấp trước khi tạo mã gốc cho một phụ trợ phần cứng để nó có thể chạy trên phụ trợ phần cứng đó, như minh họa trong Hình 7-12.

Hình 7-12. Một loạt các IRs cấp cao và cấp thấp giữa mã mô hình gốc và mã máy có thể chạy trên một phụ trợ phần cứng nhất định

![Image](output_content/DMLS_artifacts/image_000078_87ebf2eee56d285188f6270f2d4004229ea210730278c0bec2e7b5a8d8a055c2.png)

44 Ngày nay, nhiều CPU có các lệnh vector và một số GPU có tensor cores, là hai chiều.

Quá trình này còn được gọi là *hạ cấp* (lowering), theo nghĩa bạn "hạ cấp" mã framework cấp cao của mình thành mã cấp thấp tương thích với phần cứng. Đó không phải là dịch thuật vì không có ánh xạ một-một giữa chúng.

Các IR cấp cao thường là biểu đồ tính toán của các mô hình ML của bạn. Biểu đồ tính toán là một biểu đồ mô tả thứ tự thực hiện các phép tính của bạn. Độc giả quan tâm có thể đọc về biểu đồ tính toán trong PyTorch và TensorFlow.

## Tối ưu hóa mô hình

Sau khi bạn đã 'hạ cấp' mã để chạy các mô hình của mình trên phần cứng đã chọn, một vấn đề bạn có thể gặp phải là hiệu suất. Mã máy được tạo ra có thể chạy trên phụ trợ phần cứng, nhưng nó có thể không chạy được hiệu quả. Mã được tạo có thể không tận dụng được tính cục bộ của dữ liệu và bộ nhớ đệm của phần cứng, hoặc nó có thể không tận dụng các tính năng nâng cao như các phép toán vector hoặc song song có thể tăng tốc mã.

Một quy trình làm việc ML điển hình bao gồm nhiều framework và thư viện. Ví dụ, bạn có thể sử dụng pandas/dask/ray để trích xuất các đặc trưng từ dữ liệu của mình. Bạn có thể sử dụng NumPy để thực hiện vector hóa. Bạn có thể sử dụng một mô hình được huấn luyện trước như Hugging Face's Transformers để tạo các đặc trưng, sau đó thực hiện dự đoán bằng cách sử dụng một tập hợp các mô hình được xây dựng bằng nhiều framework khác nhau như sklearn, TensorFlow hoặc LightGBM.

Mặc dù các hàm riêng lẻ trong các framework này có thể được tối ưu hóa, nhưng ít hoặc không có sự tối ưu hóa nào trên toàn bộ các framework. Một cách di chuyển dữ liệu ngây thơ qua các hàm này để tính toán có thể gây ra sự chậm lại gấp nhiều lần trong toàn bộ quy trình làm việc. Một nghiên cứu của các nhà nghiên cứu tại phòng thí nghiệm Stanford DAWN đã phát hiện ra rằng các quy trình làm việc ML điển hình sử dụng NumPy, pandas và TensorFlow chạy chậm hơn 23 lần trong một luồng so với mã được tối ưu hóa thủ công. 45

Trong nhiều công ty, điều thường xảy ra là các nhà khoa học dữ liệu và kỹ sư ML phát triển các mô hình có vẻ hoạt động tốt trong quá trình phát triển. Tuy nhiên, khi các mô hình này được triển khai, chúng lại quá chậm, vì vậy các công ty của họ thuê các kỹ sư tối ưu hóa để tối ưu hóa các mô hình của họ cho phần cứng mà các mô hình đó chạy. Sau đây là một ví dụ về mô tả công việc của các kỹ sư tối ưu hóa tại Mythic:

45 Shoumik Palkar, James Thomas, Deepak Narayanan, Pratiksha Thaker, Rahul Palamuttam, Parimajan Negi, Anil Shanbhag, và nhiều người khác, 'Đánh giá tối ưu hóa đầu cuối cho các ứng dụng phân tích dữ liệu trong Weld,' Proceedings of the VLDB Endowment 11, số 9 (2018): 1002-15, https://oreil.ly/ErUIo .

Tầm nhìn này được tập hợp lại trong nhóm Kỹ thuật AI, nơi chuyên môn của chúng tôi được sử dụng để phát triển các thuật toán và mô hình AI được tối ưu hóa cho phần cứng của chúng tôi, cũng như cung cấp hướng dẫn cho các nhóm phần cứng và trình biên dịch của Mythic.

Nhóm Kỹ thuật AI tác động đáng kể đến Mythic bằng cách:

- Phát triển các công cụ huấn luyện lại AI để lượng tử hóa và tăng cường khả năng chịu lỗi
- Nghiên cứu các tính năng mới cho trình biên dịch của chúng tôi tận dụng khả năng thích ứng của mạng thần kinh
- Phát triển các mạng thần kinh mới được tối ưu hóa cho các sản phẩm phần cứng của chúng tôi
- Giao tiếp với khách hàng nội bộ và bên ngoài để đáp ứng nhu cầu phát triển của họ

Các kỹ sư tối ưu hóa rất khó tìm và tốn kém để thuê vì họ cần có chuyên môn cả về ML và kiến trúc phần cứng. Các trình biên dịch tối ưu hóa (trình biên dịch cũng tối ưu hóa mã của bạn) là một giải pháp thay thế, vì chúng có thể tự động hóa quá trình tối ưu hóa mô hình. Trong quá trình hạ cấp mã mô hình ML thành mã máy, trình biên dịch có thể xem xét biểu đồ tính toán của mô hình ML của bạn và các toán tử mà nó bao gồm – tích chập, vòng lặp, entropy chéo – và tìm cách tăng tốc nó.

Có hai cách để tối ưu hóa mô hình ML của bạn: cục bộ và toàn cục. Cục bộ là khi bạn tối ưu hóa một toán tử hoặc một tập hợp các toán tử của mô hình. Toàn cục là khi bạn tối ưu hóa toàn bộ biểu đồ tính toán từ đầu đến cuối.

Có những kỹ thuật tối ưu hóa cục bộ tiêu chuẩn được biết đến để tăng tốc mô hình của bạn, hầu hết chúng làm cho mọi thứ chạy song song hoặc giảm truy cập bộ nhớ trên chip. Dưới đây là bốn kỹ thuật phổ biến:

## Vector hóa

Với một vòng lặp hoặc một vòng lặp lồng nhau, thay vì thực thi từng mục một, hãy thực thi nhiều phần tử liền kề trong bộ nhớ cùng lúc để giảm độ trễ do I/O dữ liệu.

## Song song hóa

Với một mảng đầu vào (hoặc mảng n-chiều), chia nó thành các khối công việc độc lập khác nhau và thực hiện thao tác trên từng khối riêng lẻ.

Gạch lát vòng lặp (Loop tiling) 46

Thay đổi thứ tự truy cập dữ liệu trong một vòng lặp để tận dụng bố cục bộ nhớ và bộ đệm của phần cứng. Loại tối ưu hóa này phụ thuộc vào phần cứng. Một mô hình truy cập tốt trên CPU không phải là mô hình truy cập tốt trên GPU.

Hợp nhất toán tử (Operator fusion)

Hợp nhất nhiều toán tử thành một để tránh truy cập bộ nhớ dư thừa. Ví dụ, hai thao tác trên cùng một mảng yêu cầu hai vòng lặp trên mảng đó. Trong trường hợp hợp nhất, chỉ có một vòng lặp. Hình 7-13 cho thấy một ví dụ về hợp nhất toán tử.

Hình 7-13. Một ví dụ về hợp nhất toán tử. Nguồn: Phỏng theo hình ảnh của Matthias Boehm 47

![Image](output_content/DMLS_artifacts/image_000079_a91760121af879eddb41ab83ab3d36eee4304b76c630e56335a0eb7801b306c1.png)

Để đạt được tốc độ tăng đáng kể hơn, bạn cần tận dụng các cấu trúc cấp cao hơn của biểu đồ tính toán của mình. Ví dụ, một mạng thần kinh tích chập với biểu đồ tính toán có thể được hợp nhất theo chiều dọc hoặc chiều ngang để giảm truy cập bộ nhớ và tăng tốc mô hình, như minh họa trong Hình 7-14.

46 Để hình dung hữu ích về gạch lát vòng lặp, hãy xem trang 33 từ bài thuyết trình của Colfax Research 'Truy cập vào bộ đệm và bộ nhớ', buổi 10 trong chuỗi Hội thảo thực hành Lập trình và Tối ưu hóa cho Kiến trúc Intel của họ. Toàn bộ chuỗi có sẵn tại https://oreil.ly/hT1g4 .

47 Matthias Boehm, 'Kiến trúc hệ thống ML 04 Hợp nhất toán tử và thích ứng thời gian chạy,' Đại học Công nghệ Graz, ngày 5 tháng 4 năm 2019, https://oreil.ly/py43J .

Hình 7-14. Hợp nhất dọc và ngang của biểu đồ tính toán của một mạng thần kinh tích chập. Nguồn: Phỏng theo hình ảnh của nhóm TensorRT 48

![Image](output_content/DMLS_artifacts/image_000080_57b689e94e945c288cb9aefe2e33582b734a8ec1679bb358e42d8b8214fea6fe.png)

48 Shashank Prasanna, Prethvi Kashinkunti, và Fausto Milletari, 'TensorRT 3: Suy luận TensorFlow nhanh hơn và hỗ trợ Volta,' NVIDIA Developer, ngày 4 tháng 12 năm 2017, https://oreil.ly/d9h98 . CBR là viết tắt của 'convolution, bias, và ReLU'.

## Sử dụng ML để tối ưu hóa các mô hình ML

Như đã gợi ý trong phần trước với việc hợp nhất dọc và ngang cho một mạng thần kinh tích chập, có nhiều cách khả thi để thực thi một biểu đồ tính toán nhất định. Ví dụ, với ba toán tử A, B và C, bạn có thể hợp nhất A với B, hợp nhất B với C, hoặc hợp nhất A, B và C tất cả lại với nhau.

Theo truyền thống, các nhà cung cấp framework và phần cứng thuê các kỹ sư tối ưu hóa, những người dựa trên kinh nghiệm của mình, đưa ra các phương pháp heuristic về cách thực thi tốt nhất biểu đồ tính toán của một mô hình. Ví dụ, NVIDIA có thể có một kỹ sư hoặc một nhóm kỹ sư chỉ tập trung vào việc làm thế nào để ResNet-50 chạy thật nhanh trên máy chủ DGX A100 của họ. 49

Có một vài nhược điểm đối với các phương pháp heuristic được thiết kế thủ công. Thứ nhất, chúng không tối ưu. Không có gì đảm bảo rằng các phương pháp heuristic mà một kỹ sư đưa ra là giải pháp tốt nhất có thể. Thứ hai, chúng không thích ứng. Lặp lại quá trình trên một framework mới hoặc một kiến trúc phần cứng mới đòi hỏi một lượng công sức rất lớn.

Điều này trở nên phức tạp bởi thực tế rằng việc tối ưu hóa mô hình phụ thuộc vào các toán tử cấu thành biểu đồ tính toán của nó. Tối ưu hóa một mạng thần kinh tích chập khác với tối ưu hóa một mạng thần kinh hồi quy, và khác với tối ưu hóa một transformer. Các nhà cung cấp phần cứng như NVIDIA và Google tập trung vào việc tối ưu hóa các mô hình phổ biến như ResNet-50 và BERT cho phần cứng của họ. Nhưng nếu bạn, với tư cách là một nhà nghiên cứu ML, đưa ra một kiến trúc mô hình mới thì sao? Bạn có thể cần phải tự tối ưu hóa nó để chứng minh rằng nó nhanh trước khi nó được các nhà cung cấp phần cứng áp dụng và tối ưu hóa.

Nếu bạn không có ý tưởng về các heuristic tốt, một giải pháp khả thi là thử tất cả các cách có thể để thực thi một biểu đồ tính toán, ghi lại thời gian chúng cần để chạy, sau đó chọn cách tốt nhất. Tuy nhiên, với số lượng đường dẫn khả thi theo tổ hợp, việc khám phá tất cả chúng sẽ là không thể. May mắn thay, việc ước tính các giải pháp cho các bài toán không thể giải quyết được là điều mà ML giỏi. Điều gì sẽ xảy ra nếu chúng ta sử dụng ML để thu hẹp không gian tìm kiếm để không phải khám phá quá nhiều đường dẫn, và dự đoán một đường dẫn sẽ mất bao lâu để chúng ta không phải đợi toàn bộ biểu đồ tính toán hoàn thành việc thực thi?

Việc ước tính thời gian chạy của một đường dẫn qua biểu đồ tính toán hóa ra là khó khăn, vì nó yêu cầu đưa ra nhiều giả định về biểu đồ đó. Tập trung vào một phần nhỏ của biểu đồ sẽ dễ dàng hơn nhiều.

49 Đây cũng là lý do tại sao bạn không nên quá chú trọng vào kết quả benchmark, chẳng hạn như kết quả của MLPerf. Một mô hình phổ biến chạy rất nhanh trên một loại phần cứng không có nghĩa là một mô hình tùy ý sẽ chạy rất nhanh trên phần cứng đó. Có thể đơn giản là mô hình này đã được tối ưu hóa quá mức.

Nếu bạn sử dụng PyTorch trên GPU, bạn có thể đã thấy `torch.backends.cudnn.benchmark=True`. Khi giá trị này được đặt thành `True`, tính năng tự động điều chỉnh cuDNN sẽ được bật. cuDNN autotune tìm kiếm trong một tập hợp các tùy chọn đã xác định trước để thực thi một toán tử tích chập và sau đó chọn cách nhanh nhất. cuDNN autotune, mặc dù hiệu quả, nhưng chỉ hoạt động với các toán tử tích chập. Một giải pháp tổng quát hơn nhiều là autoTVM, một phần của bộ biên dịch mã nguồn mở TVM. autoTVM hoạt động với các biểu đồ con thay vì chỉ một toán tử, vì vậy không gian tìm kiếm mà nó hoạt động phức tạp hơn nhiều. Cách autoTVM hoạt động khá phức tạp, nhưng nói một cách đơn giản:

1.  Đầu tiên, nó chia biểu đồ tính toán của bạn thành các biểu đồ con.
2.  Nó dự đoán kích thước của mỗi biểu đồ con.
3.  Nó phân bổ thời gian để tìm kiếm đường dẫn tốt nhất có thể cho mỗi biểu đồ con.
4.  Nó ghép các cách tốt nhất có thể để chạy từng biểu đồ con lại với nhau để thực thi toàn bộ biểu đồ.

autoTVM đo thời gian thực tế cần để chạy mỗi đường dẫn nó đi qua, điều này cung cấp dữ liệu thực tế để huấn luyện một mô hình chi phí để dự đoán thời gian một đường dẫn trong tương lai sẽ mất. Ưu điểm của phương pháp này là vì mô hình được huấn luyện bằng dữ liệu được tạo ra trong thời gian chạy, nó có thể thích ứng với bất kỳ loại phần cứng nào nó chạy trên đó. Nhược điểm là mất nhiều thời gian hơn để mô hình chi phí bắt đầu cải thiện. Hình 7-15 cho thấy mức tăng hiệu suất mà autoTVM mang lại so với cuDNN cho mô hình ResNet-50 trên NVIDIA TITAN X.

Mặc dù kết quả của các trình biên dịch được hỗ trợ bởi ML rất ấn tượng, nhưng chúng đi kèm với một nhược điểm: chúng có thể chậm. Bạn phải đi qua tất cả các đường dẫn có thể và tìm ra những đường dẫn được tối ưu hóa nhất. Quá trình này có thể mất hàng giờ, thậm chí hàng ngày đối với các mô hình ML phức tạp. Tuy nhiên, đây là một thao tác một lần, và kết quả tìm kiếm tối ưu hóa của bạn có thể được lưu vào bộ đệm và sử dụng để cả tối ưu hóa các mô hình hiện có và cung cấp điểm khởi đầu cho các phiên điều chỉnh trong tương lai. Bạn tối ưu hóa mô hình của mình một lần cho một phụ trợ phần cứng rồi chạy nó trên nhiều thiết bị cùng loại phần cứng đó. Kiểu tối ưu hóa này lý tưởng khi bạn có một mô hình sẵn sàng cho sản xuất và phần cứng mục tiêu để chạy suy luận.

Hình 7-15. Tốc độ tăng được autoTVM đạt được so với cuDNN cho ResNet-50 trên NVIDIA TITAN X. Cần ~70 lần thử để autoTVM vượt trội hơn cuDNN. Nguồn: Chen et al. 50

![Image](output_content/DMLS_artifacts/image_000081_817f9f4409505cef9e3d397245eeffcd225566b5909ef0fc82e06d186d9e3570.png)

## ML trong trình duyệt

Chúng ta đã nói về cách các trình biên dịch có thể giúp chúng ta tạo mã gốc máy để chạy các mô hình trên các phụ trợ phần cứng nhất định. Tuy nhiên, có thể tạo mã có thể chạy trên bất kỳ phụ trợ phần cứng nào chỉ bằng cách chạy mã đó trong trình duyệt. Nếu bạn có thể chạy mô hình của mình trong trình duyệt, bạn có thể chạy mô hình của mình trên bất kỳ thiết bị nào hỗ trợ trình duyệt: MacBook, Chromebook, iPhone, điện thoại Android, v.v. Bạn sẽ không cần quan tâm các thiết bị đó sử dụng chip nào. Nếu Apple quyết định chuyển từ chip Intel sang chip ARM, đó không phải là vấn đề của bạn.

Khi nói về trình duyệt, nhiều người nghĩ đến JavaScript. Có các công cụ có thể giúp bạn biên dịch các mô hình của mình sang JavaScript, chẳng hạn như TensorFlow.js, Synaptic và brain.js. Tuy nhiên, JavaScript chậm, và khả năng của nó như một ngôn ngữ lập trình bị hạn chế đối với các logic phức tạp như trích xuất các đặc trưng từ dữ liệu.

Một cách tiếp cận hứa hẹn hơn là WebAssembly (WASM). WASM là một tiêu chuẩn mở cho phép bạn chạy các chương trình thực thi trong trình duyệt. Sau khi bạn đã xây dựng các mô hình của mình trong scikit-learn, PyTorch, TensorFlow hoặc bất kỳ framework nào bạn đã sử dụng, thay vì biên dịch các mô hình của bạn để chạy trên phần cứng cụ thể, bạn có thể biên dịch mô hình của mình sang WASM. Bạn sẽ nhận được một tệp thực thi mà bạn có thể sử dụng với JavaScript.

WASM là một trong những xu hướng công nghệ thú vị nhất mà tôi từng thấy trong vài năm qua. Nó có hiệu suất cao, dễ sử dụng và có một hệ sinh thái đang phát triển nhanh chóng. 51 Tính đến tháng 9 năm 2021, nó được hỗ trợ bởi 93% thiết bị trên toàn thế giới. 52

Nhược điểm chính của WASM là vì WASM chạy trong trình duyệt, nên nó chậm. Mặc dù WASM đã nhanh hơn JavaScript rất nhiều, nhưng nó vẫn chậm so với việc chạy mã gốc trên các thiết bị (như ứng dụng iOS hoặc Android). Một nghiên cứu của Jangda et al. cho thấy các ứng dụng được biên dịch sang WASM chạy chậm hơn các ứng dụng gốc trung bình từ 45% (trên Firefox) đến 55% (trên Chrome). 53

## Tóm tắt

Xin chúc mừng, bạn đã hoàn thành có lẽ là một trong những chương kỹ thuật nhất trong cuốn sách này! Chương này mang tính kỹ thuật vì triển khai mô hình ML là một thách thức về kỹ thuật, không phải thách thức về ML.

Chúng ta đã thảo luận về các cách khác nhau để triển khai một mô hình, so sánh dự đoán trực tuyến với dự đoán theo lô, và ML trên thiết bị biên với ML trên đám mây. Mỗi cách đều có những thách thức riêng. Dự đoán trực tuyến làm cho mô hình của bạn phản ứng nhanh hơn với những thay đổi về sở thích của người dùng, nhưng bạn phải lo lắng về độ trễ suy luận. Dự đoán theo lô là một giải pháp thay thế khi các mô hình của bạn mất quá nhiều thời gian để tạo ra dự đoán, nhưng nó làm cho mô hình của bạn kém linh hoạt hơn.

Tương tự, việc thực hiện suy luận trên đám mây dễ thiết lập, nhưng trở nên không thực tế với độ trễ mạng và chi phí đám mây. Việc thực hiện suy luận trên thiết bị biên yêu cầu có các thiết bị biên với đủ sức mạnh tính toán, bộ nhớ và pin.

Tuy nhiên, tôi tin rằng hầu hết các thách thức này là do giới hạn của phần cứng mà các mô hình ML chạy trên đó. Khi phần cứng trở nên mạnh hơn và được tối ưu hóa cho ML, tôi tin rằng các hệ thống ML sẽ chuyển sang thực hiện dự đoán trực tuyến trên thiết bị, như minh họa trong Hình 7-16.

51 Wasmer, https://oreil.ly/dTRxr ; Awesome Wasm, https://oreil.ly/hlIFb .

52 Tôi có thể sử dụng \_\_\_\_\_?, https://oreil.ly/slI05 .

53 Abhinav Jangda, Bobby Powers, Emery D. Berger, và Arjun Guha, 'Không nhanh lắm: Phân tích hiệu suất của WebAssembly so với mã gốc,' USENIX, https://oreil.ly/uVzrX .

Hình 7-16. Khi phần cứng trở nên mạnh hơn, các mô hình ML sẽ chuyển sang dự đoán trực tuyến và trên thiết bị biên

![Image](output_content/DMLS_artifacts/image_000082_2ae10d6bb4aa66caf37e7e17b4c27d870bfcbf828ddf84ca7ab278e151ef9e6b.png)

Tôi từng nghĩ rằng một dự án ML đã hoàn thành sau khi mô hình được triển khai, và tôi hy vọng rằng tôi đã làm rõ trong chương này rằng tôi đã nhầm nghiêm trọng. Chuyển mô hình từ môi trường phát triển sang môi trường sản xuất tạo ra một loạt vấn đề hoàn toàn mới. Đầu tiên là làm thế nào để giữ mô hình đó trong sản xuất. Trong chương tiếp theo, chúng ta sẽ thảo luận về cách các mô hình của chúng ta có thể gặp lỗi trong sản xuất, và cách liên tục giám sát các mô hình để phát hiện sự cố và giải quyết chúng nhanh nhất có thể.

## CHƯƠNG 8

## Thay đổi phân phối dữ liệu và Giám sát

Hãy bắt đầu chương này bằng một câu chuyện mà một giám đốc điều hành đã kể cho tôi mà nhiều độc giả có thể cảm thấy quen thuộc. Khoảng hai năm trước, công ty của ông đã thuê một công ty tư vấn để phát triển một mô hình ML giúp họ dự đoán số lượng từng mặt hàng tạp hóa mà họ sẽ cần trong tuần tới, để họ có thể bổ sung hàng hóa phù hợp. Công ty tư vấn mất sáu tháng để phát triển mô hình. Khi công ty tư vấn bàn giao mô hình, công ty của ông đã triển khai nó và rất hài lòng với hiệu suất của nó. Cuối cùng họ có thể khoe với các nhà đầu tư rằng họ là một công ty được hỗ trợ bởi AI.

Tuy nhiên, một năm sau, số liệu của họ giảm xuống. Nhu cầu đối với một số mặt hàng liên tục bị ước tính quá cao, khiến các mặt hàng thừa hết hạn. Đồng thời, nhu cầu đối với một số mặt hàng liên tục bị ước tính quá thấp, dẫn đến mất doanh số. 1 Ban đầu, nhóm kiểm kê của ông đã thay đổi thủ công các dự đoán của mô hình để điều chỉnh các mẫu mà họ nhận thấy, nhưng cuối cùng, các dự đoán của mô hình đã trở nên quá tệ đến nỗi họ không thể sử dụng nó nữa. Họ có ba lựa chọn: trả cho công ty tư vấn đó một số tiền cắt cổ để cập nhật mô hình, trả cho một công ty tư vấn khác số tiền thậm chí còn lớn hơn vì công ty này sẽ cần thời gian để nắm bắt, hoặc thuê một nhóm nội bộ để duy trì mô hình từ đó về sau.

1 Đây dường như là một mô hình khá phổ biến trong dự đoán hàng tồn kho. Eugene Yan đã viết về một câu chuyện tương tự để minh họa vấn đề vòng lặp phản hồi thoái hóa trong bài viết của mình '6 Thách thức ít được biết đến sau khi triển khai Học máy' (2021).

Công ty của ông đã học được một bài học quan trọng một cách khó khăn mà phần còn lại của ngành cũng đang khám phá: triển khai một mô hình không phải là kết thúc của quá trình. Hiệu suất của một mô hình giảm dần theo thời gian trong quá trình sản xuất. Một khi mô hình đã được triển khai, chúng ta vẫn phải liên tục giám sát hiệu suất của nó để phát hiện các vấn đề cũng như triển khai các bản cập nhật để khắc phục những vấn đề này.

Trong chương này và chương tiếp theo, chúng ta sẽ đề cập đến các chủ đề cần thiết để giúp bạn duy trì một mô hình trong sản xuất. Chúng ta sẽ bắt đầu bằng cách trình bày các lý do tại sao các mô hình ML hoạt động tuyệt vời trong quá trình phát triển lại thất bại trong sản xuất. Sau đó, chúng ta sẽ đi sâu vào một vấn đề đặc biệt phổ biến và khó giải quyết ảnh hưởng đến hầu hết các mô hình ML trong sản xuất: thay đổi phân phối dữ liệu. Điều này xảy ra khi phân phối dữ liệu trong sản xuất khác và phân kỳ so với phân phối dữ liệu mà mô hình đã tiếp xúc trong quá trình huấn luyện. Chúng ta sẽ tiếp tục với cách giám sát các thay đổi phân phối. Trong chương tiếp theo, chúng ta sẽ trình bày cách liên tục cập nhật các mô hình của bạn trong sản xuất để thích ứng với các thay đổi trong phân phối dữ liệu.

## Các nguyên nhân gây ra lỗi hệ thống ML

Trước khi chúng ta xác định nguyên nhân gây ra lỗi hệ thống ML, hãy cùng thảo luận ngắn gọn về lỗi hệ thống ML là gì. Lỗi xảy ra khi một hoặc nhiều kỳ vọng của hệ thống bị vi phạm. Trong phần mềm truyền thống, chúng ta chủ yếu quan tâm đến các kỳ vọng vận hành của hệ thống: liệu hệ thống có thực thi logic của nó trong các chỉ số vận hành mong đợi hay không, ví dụ: độ trễ và thông lượng.

Đối với một hệ thống ML, chúng ta quan tâm đến cả các chỉ số vận hành và các chỉ số hiệu suất ML của nó. Ví dụ, hãy xem xét một hệ thống dịch máy Anh-Pháp. Kỳ vọng vận hành của nó có thể là, với một câu tiếng Anh, hệ thống sẽ trả về bản dịch tiếng Pháp trong vòng một giây. Kỳ vọng hiệu suất ML của nó là bản dịch trả về là một bản dịch chính xác của câu tiếng Anh gốc 99% thời gian.

Nếu bạn nhập một câu tiếng Anh vào hệ thống và không nhận được bản dịch, kỳ vọng đầu tiên bị vi phạm, vì vậy đây là một lỗi hệ thống.

Nếu bạn nhận được một bản dịch không chính xác, đó không nhất thiết là một lỗi hệ thống vì kỳ vọng về độ chính xác cho phép một số sai số. Tuy nhiên, nếu bạn tiếp tục nhập các câu tiếng Anh khác nhau vào hệ thống và liên tục nhận được các bản dịch sai, kỳ vọng thứ hai bị vi phạm, điều này khiến nó trở thành một lỗi hệ thống.

Các vi phạm kỳ vọng vận hành dễ phát hiện hơn, vì chúng thường đi kèm với một sự cố vận hành như hết thời gian chờ, lỗi 404 trên trang web, lỗi hết bộ nhớ hoặc lỗi phân đoạn. Tuy nhiên, các vi phạm kỳ vọng hiệu suất ML khó phát hiện hơn vì việc này yêu cầu đo lường và giám sát hiệu suất của các mô hình ML trong sản xuất. Trong ví dụ trước về hệ thống dịch máy Anh-Pháp, việc phát hiện xem các bản dịch trả về có chính xác 99% thời gian hay không là khó khăn nếu chúng ta không biết bản dịch chính xác phải là gì. Có vô số ví dụ về các bản dịch sai một cách đau đớn của Google Dịch đang được người dùng sử dụng vì họ không biết rằng đó là các bản dịch sai. Vì lý do này, chúng ta nói rằng các hệ thống ML thường lỗi âm thầm.

Để phát hiện và khắc phục hiệu quả các lỗi hệ thống ML trong sản xuất, việc hiểu tại sao một mô hình, sau khi chứng tỏ hoạt động tốt trong quá trình phát triển, lại thất bại trong sản xuất là rất hữu ích. Chúng ta sẽ xem xét hai loại lỗi: lỗi hệ thống phần mềm và lỗi cụ thể của ML.

## Lỗi hệ thống phần mềm

Lỗi hệ thống phần mềm là những lỗi có thể xảy ra với các hệ thống không phải ML. Dưới đây là một số ví dụ về lỗi hệ thống phần mềm:

Lỗi phụ thuộc

Một gói phần mềm hoặc một cơ sở mã mà hệ thống của bạn phụ thuộc vào bị hỏng, dẫn đến hệ thống của bạn bị hỏng. Chế độ lỗi này phổ biến khi phụ thuộc được bên thứ ba duy trì, và đặc biệt phổ biến nếu bên thứ ba duy trì phụ thuộc đó không còn tồn tại. 2

Lỗi triển khai

Các lỗi gây ra bởi lỗi triển khai, chẳng hạn như khi bạn vô tình triển khai các tệp nhị phân của một phiên bản cũ hơn của mô hình thay vì phiên bản hiện tại, hoặc khi hệ thống của bạn không có quyền đọc hoặc ghi các tệp nhất định.

2 Đây là một trong những lý do tại sao nhiều công ty ngần ngại sử dụng sản phẩm của các công ty khởi nghiệp, và tại sao nhiều công ty thích sử dụng phần mềm mã nguồn mở. Khi một sản phẩm bạn sử dụng không còn được nhà sáng tạo duy trì, nếu sản phẩm đó là mã nguồn mở, ít nhất bạn sẽ có thể truy cập mã nguồn và tự duy trì nó.

Lỗi phần cứng

Khi phần cứng bạn sử dụng để triển khai mô hình của mình, chẳng hạn như CPU hoặc GPU, không hoạt động như mong đợi. Ví dụ, CPU bạn sử dụng có thể quá nóng và hỏng. 3

Thời gian ngừng hoạt động hoặc sự cố

Nếu một thành phần của hệ thống của bạn chạy từ một máy chủ nào đó, chẳng hạn như AWS hoặc một dịch vụ được lưu trữ, và máy chủ đó bị ngừng hoạt động, hệ thống của bạn cũng sẽ bị ngừng hoạt động.

Chỉ vì một số lỗi không đặc trưng cho ML không có nghĩa là chúng không quan trọng đối với các kỹ sư ML để hiểu. Năm 2020, Daniel Papasian và Todd Underwood, hai kỹ sư ML tại Google, đã xem xét 96 trường hợp mà một pipeline ML lớn tại Google bị hỏng. Họ đã xem xét dữ liệu trong hơn 15 năm trước đó để xác định nguyên nhân và phát hiện ra rằng 60 trong số 96 lỗi này xảy ra do các nguyên nhân không liên quan trực tiếp đến ML. 4 Hầu hết các vấn đề liên quan đến hệ thống phân tán, ví dụ: nơi trình lập lịch luồng công việc hoặc bộ điều phối mắc lỗi, hoặc liên quan đến pipeline dữ liệu, ví dụ: nơi dữ liệu từ nhiều nguồn được nối không chính xác hoặc các cấu trúc dữ liệu sai đang được sử dụng.

Giải quyết các lỗi hệ thống phần mềm đòi hỏi kỹ năng kỹ thuật phần mềm truyền thống, không phải kỹ năng ML, và việc giải quyết chúng nằm ngoài phạm vi của cuốn sách này. Bởi vì tầm quan trọng của các kỹ năng kỹ thuật phần mềm truyền thống trong việc triển khai các hệ thống ML, kỹ thuật ML chủ yếu là kỹ thuật, không phải ML. 5 Đối với độc giả quan tâm đến việc tìm hiểu cách làm cho các hệ thống ML đáng tin cậy từ góc độ kỹ thuật phần mềm, tôi đặc biệt khuyên dùng cuốn sách Reliable Machine Learning , do O'Reilly xuất bản với Todd Underwood là một trong các tác giả.

Một lý do cho sự phổ biến của các lỗi hệ thống phần mềm là vì việc áp dụng ML trong ngành vẫn còn non trẻ, các công cụ xung quanh sản xuất ML còn hạn chế và các phương pháp hay nhất chưa được phát triển hoặc tiêu chuẩn hóa tốt. Tuy nhiên, khi các công cụ và phương pháp hay nhất cho sản xuất ML trưởng thành, có lý do để tin rằng tỷ lệ các lỗi hệ thống phần mềm sẽ giảm và tỷ lệ các lỗi đặc trưng cho ML sẽ tăng lên.

3 Tia vũ trụ có thể gây hỏng phần cứng của bạn (Wikipedia, s.v. 'Soft error,' https://oreil.ly/4cvNg ).

4 Daniel Papasian và Todd Underwood, 'Cách ML bị hỏng: Một thập kỷ ngừng hoạt động của một đường ống ML lớn,' Google, ngày 17 tháng 7 năm 2020, video, 19:06, https://oreil.ly/WGabN . Một lỗi không phải ML vẫn có thể gián tiếp do ML. Ví dụ, một máy chủ có thể bị hỏng đối với các hệ thống không phải ML, nhưng vì các hệ thống ML có xu hướng yêu cầu nhiều sức mạnh tính toán hơn, nó có thể khiến máy chủ này bị hỏng thường xuyên hơn.

5 Đỉnh cao sự nghiệp của tôi: Elon Musk đã đồng ý với tôi.

## Lỗi đặc trưng của ML

Các lỗi đặc trưng của ML là những lỗi chỉ xảy ra với các hệ thống ML. Các ví dụ bao gồm các vấn đề về thu thập và xử lý dữ liệu, siêu tham số kém, thay đổi trong pipeline huấn luyện không được sao chép chính xác trong pipeline suy luận và ngược lại, dịch chuyển phân phối dữ liệu làm giảm hiệu suất của mô hình theo thời gian, các trường hợp biên, và các vòng lặp phản hồi thoái hóa.

Trong chương này, chúng ta sẽ tập trung vào việc giải quyết các lỗi đặc trưng của ML. Mặc dù chúng chiếm một phần nhỏ trong các lỗi, nhưng chúng có thể nguy hiểm hơn các lỗi không phải ML vì chúng khó phát hiện và sửa chữa, và chúng có thể ngăn chặn hoàn toàn việc sử dụng hệ thống ML. Chúng ta đã đề cập chi tiết về các vấn đề dữ liệu trong Chương 4, điều chỉnh siêu tham số trong Chương 6, và nguy hiểm của việc có hai pipeline riêng biệt cho huấn luyện và suy luận trong Chương 7. Trong chương này, chúng ta sẽ thảo luận ba vấn đề mới nhưng rất phổ biến phát sinh sau khi mô hình đã được triển khai: dữ liệu sản xuất khác với dữ liệu huấn luyện, các trường hợp biên và các vòng lặp phản hồi thoái hóa.

## Dữ liệu sản xuất khác với dữ liệu huấn luyện

Khi chúng ta nói rằng một mô hình ML học từ dữ liệu huấn luyện, điều đó có nghĩa là mô hình học phân phối cơ bản của dữ liệu huấn luyện với mục tiêu tận dụng phân phối đã học này để tạo ra các dự đoán chính xác cho dữ liệu chưa từng thấy – dữ liệu mà nó không thấy trong quá trình huấn luyện. Chúng ta sẽ đi sâu vào ý nghĩa toán học của điều này trong phần 'Thay đổi phân phối dữ liệu' ở trang 237. Khi mô hình có thể tạo ra các dự đoán chính xác cho dữ liệu chưa từng thấy, chúng ta nói rằng mô hình này 'khái quát hóa cho dữ liệu chưa từng thấy'. 6 Dữ liệu thử nghiệm mà chúng ta sử dụng để đánh giá một mô hình trong quá trình phát triển được cho là đại diện cho dữ liệu chưa từng thấy, và hiệu suất của mô hình trên dữ liệu thử nghiệm được cho là cung cấp cho chúng ta ý tưởng về mức độ khái quát hóa của mô hình.

Một trong những điều đầu tiên tôi học trong các khóa học ML là điều cần thiết là dữ liệu huấn luyện và dữ liệu chưa từng thấy phải đến từ một phân phối tương tự. Giả định là dữ liệu chưa từng thấy đến từ một phân phối tĩnh giống như phân phối dữ liệu huấn luyện. Nếu dữ liệu chưa từng thấy đến từ một phân phối khác, mô hình có thể không khái quát hóa tốt. 7

6 Ngày xưa khi các hội nghị học thuật trực tiếp vẫn còn, tôi thường nghe các nhà nghiên cứu tranh luận về việc mô hình của ai có thể khái quát hóa tốt hơn. "Mô hình của tôi khái quát hóa tốt hơn mô hình của bạn" là câu khoe khoang tối thượng.

7 Masashi Sugiyama và Motoaki Kawanabe, Machine Learning in Non-stationary Environments: Introduction to Covariate Shift Adaptation (Cambridge, MA: MIT Press, 2012).

Giả định này không chính xác trong hầu hết các trường hợp vì hai lý do. Thứ nhất, phân phối cơ bản của dữ liệu thế giới thực không thể giống với phân phối cơ bản của dữ liệu huấn luyện. Việc tuyển chọn một tập dữ liệu huấn luyện có thể đại diện chính xác dữ liệu mà một mô hình sẽ gặp trong sản xuất hóa ra rất khó khăn. 8 Dữ liệu thế giới thực đa diện và, trong nhiều trường hợp, gần như vô hạn, trong khi dữ liệu huấn luyện là hữu hạn và bị giới hạn bởi thời gian, tính toán và nguồn nhân lực có sẵn trong quá trình tạo và xử lý tập dữ liệu. Có nhiều sai lệch lựa chọn và lấy mẫu khác nhau, như đã thảo luận trong Chương 4, có thể xảy ra và làm cho dữ liệu thế giới thực khác biệt so với dữ liệu huấn luyện. Sự khác biệt có thể nhỏ như dữ liệu thế giới thực sử dụng một loại mã hóa biểu tượng cảm xúc khác. Loại khác biệt này dẫn đến một chế độ lỗi phổ biến được gọi là *lệch huấn luyện-phục vụ* (train-serving skew): một mô hình hoạt động tuyệt vời trong quá trình phát triển nhưng hoạt động kém khi được triển khai.

Thứ hai, thế giới thực không *tĩnh*. Mọi thứ thay đổi. Phân phối dữ liệu dịch chuyển. Năm 2019, khi mọi người tìm kiếm Vũ Hán, họ có thể muốn tìm thông tin du lịch, nhưng kể từ COVID-19, khi mọi người tìm kiếm Vũ Hán, họ có thể muốn biết về nơi COVID-19 bắt nguồn. Một chế độ lỗi phổ biến khác là một mô hình hoạt động tuyệt vời khi mới được triển khai, nhưng hiệu suất của nó giảm dần theo thời gian khi phân phối dữ liệu thay đổi. Chế độ lỗi này cần được liên tục giám sát và phát hiện miễn là mô hình còn trong sản xuất.

Khi tôi dùng COVID-19 làm ví dụ gây ra sự dịch chuyển dữ liệu, một số người có ấn tượng rằng sự dịch chuyển dữ liệu chỉ xảy ra do các sự kiện bất thường, ngụ ý rằng chúng không xảy ra thường xuyên. Sự dịch chuyển dữ liệu xảy ra liên tục, đột ngột, dần dần hoặc theo mùa. Chúng có thể xảy ra đột ngột do một sự kiện cụ thể, chẳng hạn như khi các đối thủ cạnh tranh hiện tại thay đổi chính sách giá và bạn phải cập nhật dự đoán giá của mình để phản ứng, hoặc khi bạn ra mắt sản phẩm của mình ở một khu vực mới, hoặc khi một người nổi tiếng nhắc đến sản phẩm của bạn, gây ra sự tăng vọt số lượng người dùng mới, v.v. Chúng có thể xảy ra dần dần vì các chuẩn mực xã hội, văn hóa, ngôn ngữ, xu hướng, ngành công nghiệp, v.v. chỉ thay đổi theo thời gian. Chúng cũng có thể xảy ra do các biến thể theo mùa, chẳng hạn như mọi người có thể có xu hướng yêu cầu đi xe chung vào mùa đông khi trời lạnh và có tuyết hơn là vào mùa xuân.

Do sự phức tạp của các hệ thống ML và các thực hành kém trong việc triển khai chúng, một tỷ lệ lớn những gì có thể trông giống như dịch chuyển dữ liệu trên bảng điều khiển giám sát thực chất là do lỗi nội bộ, 9 chẳng hạn như lỗi trong pipeline dữ liệu, các giá trị bị thiếu được nhập không chính xác, sự không nhất quán giữa các đặc trưng được trích xuất trong quá trình huấn luyện và suy luận, các đặc trưng được chuẩn hóa bằng cách sử dụng thống kê từ tập con dữ liệu sai,

8 John Mcquaid, 'Giới hạn tăng trưởng: Liệu sự thèm khát dữ liệu vô độ của AI có thể được thuần hóa?' Undark , ngày 18 tháng 10 năm 2021, https://oreil.ly/LSjVD .

9 Giám đốc công nghệ (CTO) của một công ty dịch vụ giám sát nói với tôi rằng, theo ước tính của ông, 80% các sự dịch chuyển được dịch vụ của ông ghi nhận là do lỗi con người.

phiên bản mô hình sai, hoặc lỗi trong giao diện ứng dụng buộc người dùng phải thay đổi hành vi của họ.

Vì đây là một chế độ lỗi ảnh hưởng đến hầu hết các mô hình ML, chúng ta sẽ đề cập chi tiết đến vấn đề này trong phần 'Thay đổi phân phối dữ liệu' ở trang 237.

## Trường hợp biên

Hãy tưởng tượng có một chiếc ô tô tự lái có thể đưa bạn đi an toàn 99,99% thời gian, nhưng 0,01% thời gian còn lại, nó có thể gặp một tai nạn thảm khốc khiến bạn bị thương vĩnh viễn hoặc thậm chí tử vong. 10 Bạn có sử dụng chiếc xe đó không?

Nếu bạn có ý định nói không, bạn không đơn độc. Một mô hình ML hoạt động tốt trong hầu hết các trường hợp nhưng lại thất bại trong một số ít trường hợp có thể không sử dụng được nếu những thất bại này gây ra hậu quả thảm khốc. Vì lý do này, các công ty ô tô tự lái lớn đang tập trung vào việc làm cho hệ thống của họ hoạt động trong các trường hợp biên. 11

Các trường hợp biên là các mẫu dữ liệu cực đoan đến mức chúng khiến mô hình mắc phải những lỗi thảm khốc. Mặc dù các trường hợp biên thường đề cập đến các mẫu dữ liệu được rút ra từ cùng một phân phối, nhưng nếu có sự gia tăng đột ngột về số lượng mẫu dữ liệu mà mô hình của bạn hoạt động không tốt, đó có thể là dấu hiệu cho thấy phân phối dữ liệu cơ bản đã dịch chuyển.

Xe tự hành thường được sử dụng để minh họa cách các trường hợp biên có thể ngăn chặn việc triển khai hệ thống ML. Nhưng điều này cũng đúng với bất kỳ ứng dụng quan trọng về an toàn nào như chẩn đoán y tế, kiểm soát giao thông, khám phá điện tử, 12 v.v. Nó cũng có thể đúng với các ứng dụng không quan trọng về an toàn. Hãy tưởng tượng một chatbot dịch vụ khách hàng đưa ra các phản hồi hợp lý cho hầu hết các yêu cầu, nhưng đôi khi, nó lại đưa ra nội dung phân biệt chủng tộc hoặc giới tính một cách thái quá. Chatbot này sẽ là một rủi ro thương hiệu đối với bất kỳ công ty nào muốn sử dụng nó, do đó khiến nó không thể sử dụng được.

10 Điều này có nghĩa là xe tự lái an toàn hơn một chút so với một tài xế người bình thường. Tính đến năm 2019, tỷ lệ tử vong liên quan đến giao thông trên 100.000 tài xế có bằng lái là 15,8, hay 0,0158% ('Tỷ lệ tử vong trên 100.000 tài xế có bằng lái ở Hoa Kỳ từ năm 1990 đến 2019,' Statista, 2021, https://oreil.ly/w3wYh ).

11 Rodney Brooks, 'Các trường hợp biên cho xe tự lái,' Robots, AI, and Other Stuff , ngày 17 tháng 6 năm 2017, https://oreil.ly/Nyp4F ; Lance Eliot, 'Liệu những trường hợp biên hoặc góc cạnh vô tận có phải là số phận đuôi dài của ô tô tự lái AI,' Forbes , ngày 13 tháng 7 năm 2021, https://oreil.ly/L2Sbp ; Kevin McAllister, 'Ô tô tự lái sẽ được định hình bởi dữ liệu mô phỏng, vị trí,' Protocol , ngày 25 tháng 3 năm 2021, https://oreil.ly/tu8hs .

12 khám phá điện tử (e-discovery), hay electronic discovery, đề cập đến việc khám phá trong các thủ tục pháp lý, chẳng hạn như kiện tụng, điều tra của chính phủ hoặc yêu cầu Đạo luật Tự do Thông tin, nơi thông tin được tìm kiếm ở định dạng điện tử.

## Các trường hợp biên và điểm ngoại lai

Bạn có thể tự hỏi về sự khác biệt giữa điểm ngoại lai và trường hợp biên. Định nghĩa về điều gì tạo nên một trường hợp biên thay đổi tùy theo lĩnh vực. Trong ML, vì việc áp dụng nó vào sản xuất gần đây, các trường hợp biên vẫn đang được khám phá, điều này khiến định nghĩa của chúng còn gây tranh cãi.

Trong cuốn sách này, điểm ngoại lai (outliers) đề cập đến dữ liệu: một ví dụ khác biệt đáng kể so với các ví dụ khác. Trường hợp biên (edge cases) đề cập đến hiệu suất: một ví dụ mà mô hình hoạt động kém hơn đáng kể so với các ví dụ khác. Một điểm ngoại lai có thể khiến mô hình hoạt động kém bất thường, điều này khiến nó trở thành một trường hợp biên. Tuy nhiên, không phải tất cả các điểm ngoại lai đều là trường hợp biên. Ví dụ, một người đi bộ qua đường cao tốc là một điểm ngoại lai, nhưng đó không phải là một trường hợp biên nếu xe tự lái của bạn có thể phát hiện chính xác người đó và đưa ra phản ứng chuyển động phù hợp.

Trong quá trình phát triển mô hình, các điểm ngoại lai có thể ảnh hưởng tiêu cực đến hiệu suất của mô hình, như minh họa trong Hình 8-1. Trong nhiều trường hợp, việc loại bỏ các điểm ngoại lai có thể có lợi vì nó giúp mô hình của bạn học được các ranh giới quyết định tốt hơn và khái quát hóa tốt hơn cho dữ liệu chưa từng thấy. Tuy nhiên, trong quá trình suy luận, bạn thường không có tùy chọn để loại bỏ hoặc bỏ qua các truy vấn khác biệt đáng kể so với các truy vấn khác. Bạn có thể chọn chuyển đổi nó – ví dụ, khi bạn nhập 'mechin learnin' vào Google Search, Google có thể hỏi bạn có ý 'machine learning' không. Nhưng rất có thể bạn sẽ muốn phát triển một mô hình để nó có thể hoạt động tốt ngay cả với các đầu vào không mong muốn.

Hình 8-1. Hình ảnh bên trái cho thấy ranh giới quyết định khi không có điểm ngoại lai. Hình ảnh bên phải cho thấy ranh giới quyết định khi có một điểm ngoại lai, rất khác so với ranh giới quyết định trong trường hợp đầu tiên, và có lẽ kém chính xác hơn.

![Image](output_content/DMLS_artifacts/image_000083_cf295e6094b72099163c8f90d822d7ade82801df2f4a1a90474b59bf2db01e1d.png)

## Các vòng lặp phản hồi thoái hóa

Trong phần 'Nhãn tự nhiên' ở trang 91, chúng ta đã thảo luận về vòng lặp phản hồi như là thời gian từ khi một dự đoán được hiển thị cho đến khi phản hồi về dự đoán đó được cung cấp. Phản hồi có thể được sử dụng để trích xuất các nhãn tự nhiên để đánh giá hiệu suất của mô hình và huấn luyện các lần lặp tiếp theo của mô hình.

Một vòng lặp phản hồi thoái hóa có thể xảy ra khi chính các dự đoán ảnh hưởng đến phản hồi, mà đến lượt nó, lại ảnh hưởng đến lần lặp tiếp theo của mô hình. Cụ thể hơn, một vòng lặp phản hồi thoái hóa được tạo ra khi đầu ra của một hệ thống được sử dụng để tạo ra các đầu vào trong tương lai của hệ thống, mà đến lượt nó, lại ảnh hưởng đến đầu ra trong tương lai của hệ thống. Trong ML, các dự đoán của một hệ thống có thể ảnh hưởng đến cách người dùng tương tác với hệ thống, và vì sự tương tác của người dùng với hệ thống đôi khi được sử dụng làm dữ liệu huấn luyện cho cùng một hệ thống, các vòng lặp phản hồi thoái hóa có thể xảy ra và gây ra những hậu quả không mong muốn. Các vòng lặp phản hồi thoái hóa đặc biệt phổ biến trong các tác vụ có nhãn tự nhiên từ người dùng, chẳng hạn như hệ thống đề xuất và dự đoán tỷ lệ nhấp chuột quảng cáo.

Để cụ thể hóa điều này, hãy tưởng tượng bạn xây dựng một hệ thống để đề xuất cho người dùng những bài hát mà họ có thể thích. Các bài hát được hệ thống xếp hạng cao sẽ được hiển thị đầu tiên cho người dùng. Vì chúng được hiển thị đầu tiên, người dùng nhấp vào chúng nhiều hơn, điều này làm cho hệ thống tự tin hơn rằng những đề xuất này là tốt. Ban đầu, thứ hạng của hai bài hát, A và B, có thể chỉ khác biệt rất ít, nhưng vì A ban đầu được xếp hạng cao hơn một chút, nó xuất hiện cao hơn trong danh sách đề xuất, khiến người dùng nhấp vào A nhiều hơn, điều này làm cho hệ thống xếp hạng A thậm chí còn cao hơn. Sau một thời gian, thứ hạng của A trở nên cao hơn nhiều so với B. 13 Các vòng lặp phản hồi thoái hóa là một lý do tại sao các bộ phim, sách hoặc bài hát nổi tiếng ngày càng trở nên phổ biến hơn, điều này khiến các mặt hàng mới khó lọt vào danh sách phổ biến. Loại kịch bản này cực kỳ phổ biến trong sản xuất, và nó được nghiên cứu rất nhiều. Nó được gọi bằng nhiều tên khác nhau, bao gồm 'thiên vị phơi nhiễm', 'thiên vị phổ biến', 'bong bóng lọc' và đôi khi là 'phòng vọng'.

Đây là một ví dụ khác để làm rõ sự nguy hiểm của vòng lặp phản hồi thoái hóa. Hãy tưởng tượng xây dựng một mô hình sàng lọc hồ sơ để dự đoán liệu một người có hồ sơ nhất định có đủ điều kiện cho công việc hay không. Mô hình nhận thấy rằng tính năng X dự đoán chính xác liệu một người có đủ điều kiện hay không, vì vậy nó đề xuất các hồ sơ có tính năng X. Bạn có thể thay thế X bằng các tính năng như 'học Stanford', 'làm việc tại Google' hoặc 'nhận dạng là nam giới'. Nhà tuyển dụng chỉ phỏng vấn những người có hồ sơ được mô hình đề xuất, có nghĩa là họ chỉ phỏng vấn các ứng viên có tính năng X, có nghĩa là công ty chỉ tuyển dụng các ứng viên có tính năng X. Điều này, đến lượt nó, làm cho mô hình đặt trọng số lớn hơn nữa vào tính năng X. 14 Có khả năng hiển thị cách mô hình của bạn đưa ra

13 Ray Jiang, Silvia Chiappa, Tor Lattimore, András György, và Pushmeet Kohli, 'Vòng lặp phản hồi thoái hóa trong hệ thống đề xuất,' arXiv , ngày 27 tháng 2 năm 2019, https://oreil.ly/b9G7o .

14 Điều này liên quan đến 'thiên vị người sống sót'.

các dự đoán - chẳng hạn như đo lường tầm quan trọng của từng tính năng đối với mô hình, như đã thảo luận trong Chương 5 - có thể giúp phát hiện sự thiên vị đối với tính năng X trong trường hợp này.

Nếu không được chú ý, các vòng lặp phản hồi thoái hóa có thể khiến mô hình của bạn hoạt động kém tối ưu nhất. Tệ nhất, chúng có thể duy trì và khuếch đại các sai lệch nhúng trong dữ liệu, chẳng hạn như thiên vị chống lại các ứng viên không có tính năng X.

Phát hiện vòng lặp phản hồi thoái hóa. Nếu các vòng lặp phản hồi thoái hóa tệ như vậy, làm sao chúng ta biết một vòng lặp phản hồi trong hệ thống có phải là thoái hóa không? Khi một hệ thống ngoại tuyến, các vòng lặp phản hồi thoái hóa rất khó phát hiện. Các vòng lặp thoái hóa là kết quả của phản hồi từ người dùng, và một hệ thống sẽ không có người dùng cho đến khi nó trực tuyến (tức là được triển khai cho người dùng).

Đối với tác vụ hệ thống đề xuất, có thể phát hiện các vòng lặp phản hồi thoái hóa bằng cách đo lường độ đa dạng phổ biến của đầu ra hệ thống ngay cả khi hệ thống ngoại tuyến. Mức độ phổ biến của một mục có thể được đo dựa trên số lần nó đã được tương tác (ví dụ: được xem, được thích, được mua, v.v.) trong quá khứ. Mức độ phổ biến của tất cả các mục có thể sẽ tuân theo phân phối đuôi dài: một số ít mục được tương tác rất nhiều, trong khi hầu hết các mục hiếm khi được tương tác. Các chỉ số khác nhau như *độ đa dạng tổng hợp* (aggregate diversity) và *phạm vi trung bình của các mục đuôi dài* (average coverage of long-tail items) được đề xuất bởi Brynjolfsson et al. (2011), Fleder và Hosanagar (2009), và Abdollahpouri et al. (2019) có thể giúp bạn đo lường độ đa dạng của đầu ra hệ thống đề xuất. 15 Điểm thấp có nghĩa là đầu ra của hệ thống của bạn đồng nhất, điều này có thể do thiên vị phổ biến.

Năm 2021, Chia et al. tiến thêm một bước nữa và đề xuất đo lường tỷ lệ thành công (hit rate) so với mức độ phổ biến. Họ chia các mục thành các nhóm dựa trên mức độ phổ biến của chúng – ví dụ: nhóm 1 bao gồm các mục đã được tương tác dưới 100 lần, nhóm 2 bao gồm các mục đã được tương tác hơn 100 lần nhưng dưới 1.000 lần, v.v. Sau đó, họ đo lường độ chính xác dự đoán của một hệ thống đề xuất cho mỗi nhóm này. Nếu một hệ thống đề xuất tốt hơn nhiều trong việc đề xuất các mục phổ biến so với việc đề xuất các mục ít phổ biến hơn, nó có thể bị thiên vị phổ biến. 16 Một khi hệ thống của bạn đi vào sản xuất và bạn nhận thấy các dự đoán của nó trở nên đồng nhất hơn theo thời gian, nó có thể đang bị các vòng lặp phản hồi thoái hóa.

15 Erik Brynjolfsson, Yu (Jeffrey) Hu, và Duncan Simester, 'Tạm biệt Nguyên lý Pareto, xin chào Long Tail: Ảnh hưởng của chi phí tìm kiếm đến sự tập trung của doanh số sản phẩm,' Management Science 57, số 8 (2011): 1373-86, https://oreil.ly/tGhHi ; Daniel Fleder và Kartik Hosanagar, 'Sự trỗi dậy hay suy tàn tiếp theo của Văn hóa bom tấn: Tác động của hệ thống đề xuất đến sự đa dạng doanh số,' Management Science 55, số 5 (2009), https://oreil.ly/Zwkh8 ; Himan Abdollahpouri, Robin Burke, và Bamshad Mobasher, 'Quản lý thiên vị phổ biến trong hệ thống đề xuất với việc sắp xếp lại cá nhân hóa,' arXiv , ngày 22 tháng 1 năm 2019, https://oreil.ly/jgYLr .

16 Patrick John Chia, Jacopo Tagliabue, Federico Bianchi, Chloe He, và Brian Ko, 'Ngoài NDCG: Thử nghiệm hành vi của hệ thống đề xuất với RecList,' arXiv , ngày 18 tháng 11 năm 2021, https://oreil.ly/7GfHk .

Khắc phục vòng lặp phản hồi thoái hóa. Vì các vòng lặp phản hồi thoái hóa là một vấn đề phổ biến, có nhiều phương pháp được đề xuất để khắc phục chúng. Trong chương này, chúng ta sẽ thảo luận về hai phương pháp. Phương pháp đầu tiên là sử dụng ngẫu nhiên hóa, và phương pháp thứ hai là sử dụng các đặc trưng vị trí.

Chúng ta đã thảo luận rằng các vòng lặp phản hồi thoái hóa có thể khiến đầu ra của hệ thống trở nên đồng nhất hơn theo thời gian. Việc đưa yếu tố ngẫu nhiên vào các dự đoán có thể làm giảm tính đồng nhất của chúng. Trong trường hợp hệ thống đề xuất, thay vì chỉ hiển thị cho người dùng những mục mà hệ thống xếp hạng cao cho họ, chúng ta hiển thị cho người dùng các mục ngẫu nhiên và sử dụng phản hồi của họ để xác định chất lượng thực sự của các mục này. Đây là cách tiếp cận mà TikTok áp dụng. Mỗi video mới được gán ngẫu nhiên một nhóm lưu lượng truy cập ban đầu (có thể lên đến hàng trăm lượt hiển thị). Nhóm lưu lượng truy cập này được sử dụng để đánh giá chất lượng không thiên vị của mỗi video để xác định xem nó có nên được chuyển sang một nhóm lưu lượng truy cập lớn hơn hay được đánh dấu là không liên quan. 17

Ngẫu nhiên hóa đã được chứng minh là cải thiện sự đa dạng, nhưng phải trả giá bằng trải nghiệm người dùng. 18 Hiển thị cho người dùng những mục hoàn toàn ngẫu nhiên có thể khiến người dùng mất hứng thú với sản phẩm của chúng ta. Một chiến lược khám phá thông minh, chẳng hạn như những chiến lược được thảo luận trong phần 'Băng cướp ngữ cảnh như một chiến lược khám phá' ở trang 289, có thể giúp tăng sự đa dạng của các mục với mức giảm độ chính xác dự đoán chấp nhận được. Schnabel et al. sử dụng một lượng nhỏ ngẫu nhiên hóa và các kỹ thuật suy luận nhân quả để ước tính giá trị không thiên vị của mỗi bài hát. 19 Họ đã có thể chứng minh rằng thuật toán này có thể điều chỉnh một hệ thống đề xuất để đưa ra các đề xuất công bằng cho những người sáng tạo.

Chúng ta cũng đã thảo luận rằng các vòng lặp phản hồi thoái hóa được gây ra bởi phản hồi của người dùng về các dự đoán, và phản hồi của người dùng về một dự đoán bị thiên vị dựa trên vị trí mà nó được hiển thị. Hãy xem xét ví dụ hệ thống đề xuất trước đó, trong đó mỗi lần bạn đề xuất năm bài hát cho người dùng. Bạn nhận ra rằng bài hát được đề xuất hàng đầu có nhiều khả năng được nhấp vào hơn so với bốn bài hát còn lại. Bạn không chắc liệu mô hình của mình đặc biệt giỏi trong việc chọn bài hát hàng đầu, hay liệu người dùng nhấp vào bất kỳ bài hát nào miễn là nó được đề xuất ở vị trí hàng đầu.

17 Catherine Wang, 'Tại sao TikTok khiến người dùng của nó bị ám ảnh? Thuật toán AI đã khiến bạn nghiện,' Towards Data Science , ngày 7 tháng 6 năm 2020, https://oreil.ly/J7nJ9 .

18 Gediminas Adomavicius và YoungOk Kwon, 'Cải thiện đa dạng đề xuất tổng hợp bằng cách sử dụng các kỹ thuật dựa trên xếp hạng,' IEEE Transactions on Knowledge and Data Engineering 24, số 5 (tháng 5 năm 2012): 896-911, https://oreil.ly/0JjUV .

19 Tobias Schnabel, Adith Swaminathan, Ashudeep Singh, Navin Chandak, và Thorsten Joachims, 'Đề xuất như các biện pháp điều trị: Học tập và đánh giá không thiên vị,' arXiv , ngày 17 tháng 2 năm 2016, https://oreil.ly/oDPSK .

Nếu vị trí mà một dự đoán được hiển thị ảnh hưởng đến phản hồi của nó theo bất kỳ cách nào, bạn có thể muốn mã hóa thông tin vị trí bằng cách sử dụng *các đặc trưng vị trí*. Các đặc trưng vị trí có thể là số (ví dụ: các vị trí là 1, 2, 3,...) hoặc Boolean (ví dụ: liệu một dự đoán có được hiển thị ở vị trí đầu tiên hay không). Lưu ý rằng 'các đặc trưng vị trí' khác với 'nhúng vị trí' được đề cập trong Chương 5.

Đây là một ví dụ ngây thơ để cho thấy cách sử dụng các đặc trưng vị trí. Trong quá trình huấn luyện, bạn thêm 'liệu một bài hát có được đề xuất đầu tiên hay không' làm đặc trưng vào dữ liệu huấn luyện của mình, như minh họa trong Bảng 8-1. Đặc trưng này cho phép mô hình của bạn học được mức độ ảnh hưởng của việc trở thành một đề xuất hàng đầu đến khả năng một bài hát được nhấp vào.

Bảng 8-1. Thêm các đặc trưng vị trí vào dữ liệu huấn luyện để giảm thiểu vòng lặp phản hồi thoái hóa

| ID | Bài hát    | Thể loại | Năm  | Nghệ sĩ         | Người dùng | Vị trí thứ 1 | Nhấp chuột |
|----|-----------|---------|------|-----------------|------------|--------------|-----------|
| 1  | Shallow   | Pop     | 2020 | Lady Gaga       | listenr32  | False        | No        |
| 2  | Good Vibe | Funk    | 2019 | Funk Overlord   | listenr32  | False        | No        |
| 3  | Beat It   | Rock    | 1989 | Michael Jackson | fancypants | False        | No        |
| 4  | In Bloom  | Rock    | 1991 | Nirvana         | fancypants | True         | Yes       |
| 5  | Shallow   | Pop     | 2020 | Lady Gaga       | listenr32  | True         | Yes       |

Trong quá trình suy luận, bạn muốn dự đoán liệu người dùng có nhấp vào một bài hát hay không bất kể bài hát đó được đề xuất ở đâu, vì vậy bạn có thể muốn đặt đặc trưng Vị trí thứ 1 thành False. Sau đó, bạn xem xét các dự đoán của mô hình cho các bài hát khác nhau cho mỗi người dùng và có thể chọn thứ tự hiển thị từng bài hát.

Đây là một ví dụ ngây thơ vì chỉ làm điều này có thể không đủ để chống lại các vòng lặp phản hồi thoái hóa. Một cách tiếp cận tinh vi hơn sẽ là sử dụng hai mô hình khác nhau. Mô hình thứ nhất dự đoán xác suất người dùng sẽ thấy và xem xét một đề xuất có tính đến vị trí mà đề xuất đó sẽ được hiển thị. Mô hình thứ hai sau đó dự đoán xác suất người dùng sẽ nhấp vào mục đó với điều kiện họ đã thấy và xem xét nó. Mô hình thứ hai không quan tâm đến vị trí.

## Thay đổi phân phối dữ liệu

Trong phần trước, chúng ta đã thảo luận về các nguyên nhân phổ biến gây ra lỗi hệ thống ML. Trong phần này, chúng ta sẽ tập trung vào một nguyên nhân đặc biệt khó giải quyết: sự thay đổi phân phối dữ liệu, hay gọi tắt là dịch chuyển dữ liệu. Dịch chuyển phân phối dữ liệu đề cập đến hiện tượng trong học có giám sát khi dữ liệu mà một mô hình hoạt động cùng thay đổi theo thời gian, điều này khiến các dự đoán của mô hình này trở nên kém chính xác hơn theo thời gian. Phân phối của dữ liệu mà mô hình được huấn luyện được gọi là *phân phối nguồn* (source distribution). Phân phối của dữ liệu mà mô hình thực hiện suy luận được gọi là *phân phối đích* (target distribution).

Mặc dù các cuộc thảo luận về dịch chuyển phân phối dữ liệu chỉ trở nên phổ biến trong những năm gần đây với việc áp dụng ML ngày càng tăng trong ngành, nhưng sự dịch chuyển phân phối dữ liệu trong các hệ thống học từ dữ liệu đã được nghiên cứu từ năm 1986. 20 Cũng có một cuốn sách về dịch chuyển phân phối tập dữ liệu, *Dataset Shift in Machine Learning* của Quiñonero-Candela et al., được MIT Press xuất bản năm 2008.

## Các loại dịch chuyển phân phối dữ liệu

Trong khi *dịch chuyển phân phối dữ liệu* (data distribution shift) thường được sử dụng thay thế cho *trôi dạt khái niệm* (concept drift) và *dịch chuyển hiệp biến* (covariate shift) và đôi khi *dịch chuyển nhãn* (label shift), đây là ba kiểu phụ riêng biệt của dịch chuyển dữ liệu. Lưu ý rằng cuộc thảo luận này về các loại dịch chuyển dữ liệu khác nhau nặng về toán học và chủ yếu hữu ích từ góc độ nghiên cứu: để phát triển các thuật toán hiệu quả nhằm phát hiện và giải quyết dịch chuyển dữ liệu đòi hỏi phải hiểu rõ nguyên nhân của các dịch chuyển đó. Trong sản xuất, khi gặp phải một dịch chuyển phân phối, các nhà khoa học dữ liệu thường không dừng lại để tự hỏi đó là loại dịch chuyển nào. Họ chủ yếu quan tâm đến những gì họ có thể làm để xử lý dịch chuyển này. Nếu bạn thấy cuộc thảo luận này khó hiểu, hãy thoải mái bỏ qua và chuyển đến phần 'Dịch chuyển phân phối dữ liệu chung' ở trang 241.

Để hiểu ý nghĩa của trôi dạt khái niệm, dịch chuyển hiệp biến và dịch chuyển nhãn, trước tiên chúng ta cần định nghĩa một vài ký hiệu toán học. Gọi đầu vào của một mô hình là X và đầu ra của nó là Y. Chúng ta biết rằng trong học có giám sát, dữ liệu huấn luyện có thể được xem là một tập hợp các mẫu từ phân phối chung P(X, Y), và sau đó ML thường mô hình hóa P(Y|X). Phân phối chung P(X, Y) này có thể được phân tách theo hai cách:

- P(X, Y) = P(Y|X)P(X)
- P(X, Y) = P(X|Y)P(Y)

20 Jeffrey C. Schlimmer và Richard H. Granger, Jr., 'Học tăng dần từ dữ liệu nhiễu,' Machine Learning 1 (1986): 317-54, https://oreil.ly/FxFQi .

P(Y|X) biểu thị xác suất có điều kiện của một đầu ra khi biết một đầu vào – ví dụ, xác suất một email là thư rác khi biết nội dung của email đó. P(X) biểu thị mật độ xác suất của đầu vào. P(Y) biểu thị mật độ xác suất của đầu ra. Dịch chuyển nhãn, dịch chuyển hiệp biến và trôi dạt khái niệm được định nghĩa như sau:

Dịch chuyển hiệp biến

Khi P(X) thay đổi nhưng P(Y|X) vẫn giữ nguyên. Điều này đề cập đến phân tách đầu tiên của phân phối chung.

Dịch chuyển nhãn

Khi P(Y) thay đổi nhưng P(X|Y) vẫn giữ nguyên. Điều này đề cập đến phân tách thứ hai của phân phối chung.

Trôi dạt khái niệm

Khi P(Y|X) thay đổi nhưng P(X) vẫn giữ nguyên. Điều này đề cập đến phân tách đầu tiên của phân phối chung. 21

Nếu bạn thấy điều này khó hiểu, đừng hoảng sợ. Chúng ta sẽ đi qua các ví dụ trong phần sau để minh họa sự khác biệt của chúng.

## Dịch chuyển hiệp biến

Dịch chuyển hiệp biến là một trong những dạng dịch chuyển phân phối dữ liệu được nghiên cứu rộng rãi nhất. 22 Trong thống kê, một hiệp biến là một biến độc lập có thể ảnh hưởng đến kết quả của một thử nghiệm thống kê nhất định nhưng không phải là mối quan tâm trực tiếp. Giả sử bạn đang thực hiện một thí nghiệm để xác định cách các vị trí ảnh hưởng đến giá nhà. Biến giá nhà là mối quan tâm trực tiếp của bạn, nhưng bạn biết rằng diện tích sàn ảnh hưởng đến giá, vì vậy diện tích sàn là một hiệp biến. Trong ML có giám sát, nhãn là biến quan tâm trực tiếp, và các đặc trưng đầu vào là các biến hiệp biến.

Về mặt toán học, dịch chuyển hiệp biến là khi P(X) thay đổi, nhưng P(Y|X) vẫn giữ nguyên, điều đó có nghĩa là phân phối của đầu vào thay đổi, nhưng xác suất có điều kiện của một đầu ra khi biết một đầu vào vẫn giữ nguyên.

Để làm rõ điều này, hãy xem xét nhiệm vụ phát hiện ung thư vú. Bạn biết rằng nguy cơ ung thư vú cao hơn ở phụ nữ trên 40 tuổi, 23 vì vậy bạn có một biến 'tuổi' làm đầu vào. Bạn có thể có nhiều phụ nữ trên 40 tuổi hơn trong dữ liệu huấn luyện so với dữ liệu suy luận của mình, vì vậy các phân phối đầu vào khác nhau đối với dữ liệu huấn luyện và suy luận của bạn. Tuy nhiên, đối với một ví dụ có tuổi nhất định, chẳng hạn như trên 40,

21 Bạn có thể tự hỏi điều gì sẽ xảy ra trong trường hợp P(X|Y) thay đổi nhưng P(Y) vẫn giữ nguyên, như trong phân tách thứ hai. Tôi chưa bao giờ gặp bất kỳ nghiên cứu nào trong cài đặt này. Tôi đã hỏi một vài nhà nghiên cứu chuyên về dịch chuyển dữ liệu về điều đó, và họ cũng nói với tôi rằng cài đặt đó sẽ quá khó để nghiên cứu.

22 Wouter M. Kouw và Marco Loog, 'Giới thiệu về thích ứng miền và học chuyển giao,' arXiv , ngày 31 tháng 12 năm 2018, https://oreil.ly/VKSVP .

23 'Nguy cơ ung thư vú ở phụ nữ Mỹ,' Viện Ung thư Quốc gia, https://oreil.ly/BFP3U .

xác suất ví dụ này mắc ung thư vú là không đổi. Vì vậy P(Y|X), hay xác suất mắc ung thư vú khi trên 40 tuổi, là như nhau.

Trong quá trình phát triển mô hình, dịch chuyển hiệp biến có thể xảy ra do sai lệch trong quá trình lựa chọn dữ liệu, có thể là do khó khăn trong việc thu thập ví dụ cho một số lớp nhất định. Ví dụ, giả sử rằng để nghiên cứu ung thư vú, bạn lấy dữ liệu từ một phòng khám nơi phụ nữ đến xét nghiệm ung thư vú. Vì những người trên 40 tuổi được bác sĩ khuyến khích đi khám, dữ liệu của bạn bị chi phối bởi phụ nữ trên 40 tuổi. Vì lý do này, dịch chuyển hiệp biến có liên quan chặt chẽ đến vấn đề thiên vị lựa chọn mẫu. 24

Dịch chuyển hiệp biến cũng có thể xảy ra do quá trình học của mô hình, đặc biệt là thông qua học chủ động. Trong Chương 4, chúng ta đã định nghĩa học chủ động như sau: thay vì chọn ngẫu nhiên các mẫu để huấn luyện mô hình, chúng ta sử dụng các mẫu hữu ích nhất cho mô hình đó theo một số phương pháp heuristic. Điều này có nghĩa là phân phối đầu vào huấn luyện bị thay đổi bởi quá trình học để khác với phân phối đầu vào thế giới thực, và dịch chuyển hiệp biến là một sản phẩm phụ. 25

Trong sản xuất, dịch chuyển hiệp biến thường xảy ra do những thay đổi lớn trong môi trường hoặc trong cách ứng dụng của bạn được sử dụng. Hãy tưởng tượng bạn có một mô hình để dự đoán khả năng một người dùng miễn phí sẽ chuyển đổi thành người dùng trả phí. Mức thu nhập của người dùng là một đặc trưng. Bộ phận marketing của công ty bạn gần đây đã triển khai một chiến dịch thu hút người dùng từ một nhóm nhân khẩu học giàu có hơn nhóm nhân khẩu học hiện tại của bạn. Phân phối đầu vào vào mô hình của bạn đã thay đổi, nhưng xác suất một người dùng với một mức thu nhập nhất định sẽ chuyển đổi vẫn giữ nguyên.

Nếu bạn biết trước cách phân phối đầu vào thế giới thực sẽ khác với phân phối đầu vào huấn luyện của bạn, bạn có thể tận dụng các kỹ thuật như trọng số quan trọng (importance weighting) để huấn luyện mô hình của bạn hoạt động cho dữ liệu thế giới thực. Trọng số quan trọng bao gồm hai bước: ước tính tỷ lệ mật độ giữa phân phối đầu vào thế giới thực và phân phối đầu vào huấn luyện, sau đó gán trọng số cho dữ liệu huấn luyện theo tỷ lệ này và huấn luyện một mô hình ML trên dữ liệu được gán trọng số này. 26

24 Arthur Gretton, Alex Smola, Jiayuan Huang, Marcel Schmittfull, Karsten Borgwardt, và Bernard Schölkopf, 'Dịch chuyển hiệp biến bằng phương pháp khớp trung bình kernel,' Journal of Machine Learning Research (2009), https://oreil.ly/s49MI .

25 Sugiyama và Kawanabe, Machine Learning in Non-stationary Environments .

26 Tongtong Fang, Nan Lu, Gang Niu, và Masashi Sugiyama, 'Suy nghĩ lại về trọng số quan trọng cho học sâu dưới sự dịch chuyển phân phối,' Kỷ yếu NeurIPS 2020, https://oreil.ly/GzJ1r ; Gretton et al., 'Dịch chuyển hiệp biến bằng phương pháp khớp trung bình kernel.'

Tuy nhiên, vì chúng ta không biết trước phân phối sẽ thay đổi như thế nào trong thế giới thực, nên rất khó để huấn luyện trước các mô hình của bạn để chúng mạnh mẽ với các phân phối mới, không xác định. Đã có nghiên cứu cố gắng giúp các mô hình học các biểu diễn của các biến tiềm ẩn bất biến trên các phân phối dữ liệu, 27 nhưng tôi không biết về việc chúng được áp dụng trong ngành.

## Dịch chuyển nhãn

Dịch chuyển nhãn (Label shift), còn được gọi là dịch chuyển ưu tiên (prior shift), dịch chuyển xác suất ưu tiên (prior probability shift), hoặc dịch chuyển mục tiêu (target shift), là khi P(Y) thay đổi nhưng P(X|Y) vẫn giữ nguyên. Bạn có thể nghĩ đây là trường hợp phân phối đầu ra thay đổi nhưng, *đối với một đầu ra nhất định*, phân phối đầu vào vẫn giữ nguyên.

Hãy nhớ rằng dịch chuyển hiệp biến (covariate shift) là khi phân phối đầu vào thay đổi. Khi phân phối đầu vào thay đổi, phân phối đầu ra cũng thay đổi, dẫn đến cả dịch chuyển hiệp biến và dịch chuyển nhãn xảy ra cùng một lúc. Hãy xem xét ví dụ ung thư vú trước đó về dịch chuyển hiệp biến. Bởi vì có nhiều phụ nữ trên 40 tuổi trong dữ liệu huấn luyện của chúng ta hơn trong dữ liệu suy luận của chúng ta, tỷ lệ nhãn POSITIVE cao hơn trong quá trình huấn luyện. Tuy nhiên, nếu bạn chọn ngẫu nhiên một người A mắc ung thư vú từ dữ liệu huấn luyện của bạn và một người B mắc ung thư vú từ dữ liệu thử nghiệm của bạn, A và B có cùng xác suất trên 40 tuổi. Điều này có nghĩa là P(X|Y), hay xác suất trên 40 tuổi khi mắc ung thư vú, là như nhau. Vì vậy đây cũng là một trường hợp dịch chuyển nhãn.

Tuy nhiên, không phải tất cả các dịch chuyển hiệp biến đều dẫn đến dịch chuyển nhãn. Đây là một điểm tinh tế, vì vậy chúng ta sẽ xem xét một ví dụ khác. Hãy tưởng tượng bây giờ có một loại thuốc phòng ngừa mà mọi phụ nữ đều dùng để giúp giảm nguy cơ mắc ung thư vú. Xác suất P(Y|X) giảm đối với phụ nữ ở mọi lứa tuổi, vì vậy đây không còn là trường hợp dịch chuyển hiệp biến. Tuy nhiên, đối với một người mắc ung thư vú, phân phối tuổi vẫn giữ nguyên, vì vậy đây vẫn là trường hợp dịch chuyển nhãn.

Vì dịch chuyển nhãn có liên quan chặt chẽ đến dịch chuyển hiệp biến, các phương pháp phát hiện và điều chỉnh mô hình theo dịch chuyển nhãn tương tự như các phương pháp thích ứng với dịch chuyển hiệp biến. Chúng ta sẽ thảo luận chi tiết hơn về chúng sau trong chương này.

27 Han Zhao, Remi Tachet Des Combes, Kun Zhang, và Geoffrey Gordon, 'Về việc học các biểu diễn bất biến cho thích ứng miền,' Proceedings of Machine Learning Research 97 (2019): 7523-32, https://oreil.ly/ZxYWD .

## Trôi dạt khái niệm

Trôi dạt khái niệm, còn được gọi là dịch chuyển hậu nghiệm (posterior shift), là khi phân phối đầu vào vẫn giữ nguyên nhưng phân phối có điều kiện của đầu ra khi biết một đầu vào thay đổi. Bạn có thể nghĩ đây là 'đầu vào giống nhau, đầu ra khác nhau'. Hãy tưởng tượng bạn phụ trách một mô hình dự đoán giá của một ngôi nhà dựa trên các đặc điểm của nó. Trước COVID-19, một căn hộ ba phòng ngủ ở San Francisco có thể có giá 2.000.000 đô la. Tuy nhiên, vào đầu COVID-19, nhiều người đã rời San Francisco, vì vậy căn hộ tương tự sẽ chỉ có giá 1.500.000 đô la. Vì vậy, mặc dù phân phối các đặc điểm của nhà vẫn giữ nguyên, phân phối có điều kiện của giá nhà khi biết các đặc điểm của nó đã thay đổi.

Trong nhiều trường hợp, trôi dạt khái niệm có tính chu kỳ hoặc theo mùa. Ví dụ, giá đi xe chung sẽ dao động vào các ngày trong tuần so với cuối tuần, và giá vé máy bay tăng trong mùa lễ. Các công ty có thể có các mô hình khác nhau để xử lý các trôi dạt chu kỳ và theo mùa. Ví dụ, họ có thể có một mô hình để dự đoán giá đi xe chung vào các ngày trong tuần và một mô hình khác cho cuối tuần.

## Thay đổi phân phối dữ liệu chung

Có những loại thay đổi khác trong thế giới thực mà, mặc dù không được nghiên cứu kỹ trong nghiên cứu, vẫn có thể làm giảm hiệu suất của mô hình của bạn.

Một trong số đó là *thay đổi đặc trưng* (feature change), chẳng hạn như khi các đặc trưng mới được thêm vào, các đặc trưng cũ bị loại bỏ, hoặc tập hợp tất cả các giá trị khả dĩ của một đặc trưng thay đổi. 28 Ví dụ, mô hình của bạn đang sử dụng năm cho đặc trưng 'tuổi', nhưng bây giờ nó sử dụng tháng, vì vậy phạm vi giá trị của đặc trưng này đã thay đổi. Có lần, nhóm của chúng tôi nhận ra rằng hiệu suất của mô hình của chúng tôi giảm mạnh vì một lỗi trong pipeline của chúng tôi khiến một đặc trưng trở thành NaNs (viết tắt của 'không phải là một số').

*Thay đổi lược đồ nhãn* (Label schema change) là khi tập hợp các giá trị khả dĩ cho Y thay đổi. Với dịch chuyển nhãn, P(Y) thay đổi nhưng P(X|Y) vẫn giữ nguyên. Với thay đổi lược đồ nhãn, cả P(Y) và P(X|Y) đều thay đổi. Một lược đồ mô tả cấu trúc của dữ liệu, vì vậy lược đồ nhãn của một tác vụ mô tả cấu trúc của các nhãn của tác vụ đó. Ví dụ, một từ điển ánh xạ từ một lớp sang một giá trị số nguyên, chẳng hạn như {'POSITIVE': 0, 'NEGATIVE': 1}, là một lược đồ.

28 Bạn có thể nghĩ đây là trường hợp cả P(X) và P(Y|X) đều thay đổi.

Đối với các tác vụ hồi quy, thay đổi lược đồ nhãn có thể xảy ra do thay đổi trong phạm vi giá trị nhãn khả dĩ. Hãy tưởng tượng bạn đang xây dựng một mô hình để dự đoán điểm tín dụng của một người. Ban đầu, bạn sử dụng hệ thống điểm tín dụng có phạm vi từ 300 đến 850, nhưng bạn đã chuyển sang hệ thống mới có phạm vi từ 250 đến 900.

Với các tác vụ phân loại, thay đổi lược đồ nhãn có thể xảy ra vì bạn có các lớp mới. Ví dụ, giả sử bạn đang xây dựng một mô hình để chẩn đoán bệnh và có một bệnh mới cần chẩn đoán. Các lớp cũng có thể trở nên lỗi thời hoặc chi tiết hơn. Hãy tưởng tượng bạn phụ trách một mô hình phân tích cảm xúc cho các tweet nhắc đến thương hiệu của bạn. Ban đầu, mô hình của bạn chỉ dự đoán ba lớp: POSITIVE, NEGATIVE và NEUTRAL. Tuy nhiên, bộ phận tiếp thị của bạn nhận ra rằng các tweet gây hại nhất là những tweet giận dữ, vì vậy họ muốn chia lớp NEGATIVE thành hai lớp: SAD và ANGRY. Thay vì có ba lớp, tác vụ của bạn bây giờ có bốn lớp. Khi số lượng lớp thay đổi, cấu trúc mô hình của bạn có thể thay đổi, 29 và bạn có thể cần phải cả gán lại nhãn cho dữ liệu của mình và huấn luyện lại mô hình từ đầu. Thay đổi lược đồ nhãn đặc biệt phổ biến với các tác vụ có tính đa dạng cao – các tác vụ có số lượng lớp lớn – chẳng hạn như phân loại sản phẩm hoặc tài liệu.

Không có quy tắc nào nói rằng chỉ một loại dịch chuyển nên xảy ra tại một thời điểm. Một mô hình có thể bị nhiều loại dịch chuyển, điều này khiến việc xử lý chúng khó khăn hơn rất nhiều.

29 Nếu số lượng lớp thay đổi, lớp đầu ra của mô hình của bạn sẽ cần phải thay đổi để phản ánh các lớp mới, có thể yêu cầu tái kiến trúc một phần mô hình.