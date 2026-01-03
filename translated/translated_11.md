Khi thiết kế **quy trình đánh giá** cho học liên tục, hãy nhớ rằng việc đánh giá tốn thời gian, đây có thể là một nút thắt cổ chai khác đối với tần suất cập nhật mô hình. Ví dụ, một công ty thanh toán trực tuyến lớn mà tôi từng làm việc có một hệ thống ML để phát hiện giao dịch gian lận. 18 Các mẫu gian lận thay đổi nhanh chóng, vì vậy họ muốn cập nhật hệ thống của mình nhanh chóng để thích nghi với các mẫu thay đổi. Họ không thể triển khai mô hình mới trước khi nó được kiểm tra A/B so với mô hình hiện tại. Tuy nhiên, do tính chất mất cân bằng của tác vụ—hầu hết các giao dịch không phải là gian lận—họ mất khoảng hai tuần để thấy đủ các giao dịch gian lận để có thể đánh giá chính xác mô hình nào tốt hơn. 19 Do đó, họ chỉ có thể cập nhật hệ thống của mình hai tuần một lần.

## Thử thách thuật toán

So với thử thách dữ liệu mới và đánh giá, đây là một thử thách "mềm" hơn vì nó chỉ ảnh hưởng đến một số thuật toán và tần suất huấn luyện nhất định. Nói chính xác, nó chỉ ảnh hưởng đến các mô hình dựa trên ma trận và cây muốn được cập nhật rất nhanh (ví dụ: hàng giờ).

Để minh họa điểm này, hãy xem xét hai mô hình khác nhau: một mạng nơ-ron và một mô hình dựa trên ma trận, chẳng hạn như mô hình lọc cộng tác. Mô hình lọc cộng tác sử dụng ma trận người dùng-mục và kỹ thuật giảm chiều.

Bạn có thể cập nhật mô hình mạng nơ-ron với một lô dữ liệu có bất kỳ kích thước nào. Bạn thậm chí có thể thực hiện bước cập nhật chỉ với một mẫu dữ liệu. Tuy nhiên, nếu bạn muốn cập nhật mô hình lọc cộng tác, trước tiên bạn cần sử dụng toàn bộ tập dữ liệu để xây dựng ma trận người dùng-mục trước khi thực hiện giảm chiều trên đó. Tất nhiên, bạn có thể áp dụng giảm chiều cho ma trận của mình mỗi khi bạn cập nhật ma trận

17 James Vincent, 'Twitter Taught Microsoft's Friendly AI Chatbot to Be a Racist Asshole in Less Than a Day, ' The Verge , May 24, 2016, https://oreil.ly/NJEVF .

18 Hệ thống phát hiện gian lận của họ bao gồm nhiều mô hình ML.

19 Trong phần 'Bandits' trên trang 287, chúng ta sẽ tìm hiểu về cách các thuật toán bandit có thể được sử dụng như một giải pháp thay thế hiệu quả hơn về dữ liệu cho thử nghiệm A/B.

với một mẫu dữ liệu mới, nhưng nếu ma trận của bạn lớn, bước giảm chiều sẽ quá chậm và tốn kém để thực hiện thường xuyên. Do đó, mô hình này ít phù hợp để học với tập dữ liệu một phần so với mô hình mạng nơ-ron trước đó. 20

Việc điều chỉnh các mô hình như mạng nơ-ron dễ dàng hơn nhiều so với các mô hình dựa trên ma trận và cây cho mô hình học liên tục. Tuy nhiên, đã có các thuật toán để tạo ra các mô hình dựa trên cây có thể học từ lượng dữ liệu tăng dần, đáng chú ý nhất là Hoeffding Tree và các biến thể của nó như Hoeffding Window Tree và Hoeffding Adaptive Tree, 21 nhưng việc sử dụng chúng vẫn chưa phổ biến rộng rãi.

Không chỉ thuật toán học cần hoạt động với các tập dữ liệu một phần mà mã trích xuất đặc trưng cũng vậy. Chúng ta đã thảo luận trong phần 'Mở rộng quy mô' trên trang 126 rằng thường cần phải mở rộng quy mô các đặc trưng của bạn bằng cách sử dụng các thống kê như min, max, median và variance. Để tính toán các thống kê này cho một tập dữ liệu, bạn thường cần thực hiện một lần quét qua toàn bộ tập dữ liệu. Khi mô hình của bạn chỉ có thể xem một tập con nhỏ của dữ liệu tại một thời điểm, về lý thuyết, bạn có thể tính toán các thống kê này cho mỗi tập con dữ liệu. Tuy nhiên, điều này có nghĩa là các thống kê này sẽ dao động rất nhiều giữa các tập con khác nhau. Các thống kê được tính toán từ một tập con có thể khác biệt rất lớn so với tập con tiếp theo, khiến mô hình được huấn luyện trên một tập con khó khái quát hóa cho tập con tiếp theo.

Để giữ cho các thống kê này ổn định giữa các tập con khác nhau, bạn có thể muốn tính toán các thống kê này trực tuyến. Thay vì sử dụng giá trị trung bình hoặc phương sai từ tất cả dữ liệu của bạn cùng một lúc, bạn tính toán hoặc ước tính các thống kê này tăng dần khi bạn thấy dữ liệu mới, chẳng hạn như các thuật toán được nêu trong 'Optimal Quantile Approximation in Streams.' 22 Các framework phổ biến hiện nay cung cấp một số khả năng để tính toán các thống kê đang chạy—ví dụ, StandardScaler của sklearn có một hàm `partial_fit` cho phép sử dụng bộ chuẩn hóa đặc trưng với các thống kê đang chạy—nhưng các phương pháp tích hợp sẵn chậm và không hỗ trợ nhiều loại thống kê đang chạy.

## Bốn giai đoạn của học liên tục

Chúng ta đã thảo luận về học liên tục là gì, tại sao học liên tục lại quan trọng và những thách thức của học liên tục. Tiếp theo, chúng ta sẽ thảo luận về cách vượt qua những thách thức này và biến học liên tục thành hiện thực. Tại thời điểm viết cuốn sách này, học liên tục không phải là thứ mà các công ty bắt đầu ngay từ đầu. Việc chuyển sang học liên tục

20 Một số người gọi cài đặt này là 'học với thông tin một phần', nhưng học với thông tin một phần đề cập đến một cài đặt khác, như được nêu trong bài báo 'Subspace Learning with Partial Information' của Gonen et al. (2016).

21 Pedro Domingos và Geoff Hulten, 'Mining High-Speed Data Streams,' trong Proceedings of the Sixth International Conference on Knowledge Discovery and Data Mining (Boston: ACM Press, 2000), 71-80; Albert Bifet và Ricard Gavaldà, ' Adaptive Parameter-free Learning from Evolving Data Streams, ' 2009, https://oreil.ly/XIMpl .

22 Zohar Karnin, Kevin Lang, và Edo Liberty, 'Optimal Quantile Approximation in Streams,' arXiv , March 17, 2016, https://oreil.ly/bUu4H .

diễn ra qua bốn giai đoạn, như được trình bày dưới đây. Chúng ta sẽ xem xét những gì xảy ra ở mỗi giai đoạn cũng như các yêu cầu cần thiết để chuyển từ giai đoạn trước sang giai đoạn này.

## Giai đoạn 1: Huấn luyện lại thủ công, không trạng thái

Ban đầu, nhóm ML thường tập trung vào việc phát triển các mô hình ML để giải quyết càng nhiều vấn đề kinh doanh càng tốt. Ví dụ, nếu công ty của bạn là một trang web thương mại điện tử, bạn có thể phát triển bốn mô hình theo trình tự sau:

1.  Một mô hình để phát hiện các giao dịch gian lận
2.  Một mô hình để đề xuất các sản phẩm liên quan đến người dùng
3.  Một mô hình để dự đoán liệu người bán có đang lạm dụng hệ thống hay không
4.  Một mô hình để dự đoán thời gian giao hàng của một đơn đặt hàng

Vì nhóm của bạn đang tập trung vào việc phát triển các mô hình mới, việc cập nhật các mô hình hiện có bị xếp sau. Bạn chỉ cập nhật một mô hình hiện có khi hai điều kiện sau được đáp ứng: hiệu suất của mô hình đã xuống cấp đến mức gây hại nhiều hơn lợi, và nhóm của bạn có thời gian để cập nhật nó. Một số mô hình của bạn được cập nhật sáu tháng một lần. Một số được cập nhật mỗi quý một lần. Một số đã được triển khai trong một năm và chưa được cập nhật chút nào.

Quá trình cập nhật một mô hình là thủ công và ngẫu nhiên. Ai đó, thường là kỹ sư dữ liệu, phải truy vấn kho dữ liệu để lấy dữ liệu mới. Người khác làm sạch dữ liệu mới này, trích xuất đặc trưng từ đó, huấn luyện lại mô hình đó từ đầu trên cả dữ liệu cũ và mới, sau đó xuất mô hình đã cập nhật ra định dạng nhị phân. Sau đó, người khác lấy định dạng nhị phân đó và triển khai mô hình đã cập nhật. Thông thường, mã bao gồm dữ liệu, đặc trưng và logic mô hình đã được thay đổi trong quá trình huấn luyện lại nhưng những thay đổi này không được sao chép vào sản xuất, gây ra các lỗi khó theo dõi.

Nếu quá trình này nghe có vẻ quen thuộc đến mức đau đớn đối với bạn, bạn không đơn độc. Đại đa số các công ty bên ngoài ngành công nghệ—ví dụ, bất kỳ công ty nào áp dụng ML chưa đầy ba năm trước và không có nhóm nền tảng ML—đều ở giai đoạn này. 23

## Giai đoạn 2: Huấn luyện lại tự động

Sau vài năm, nhóm của bạn đã triển khai thành công các mô hình để giải quyết hầu hết các vấn đề rõ ràng. Bạn có từ 5 đến 10 mô hình đang chạy trong sản xuất. Ưu tiên của bạn không còn là phát triển các mô hình mới, mà là duy trì và cải thiện các mô hình hiện có. Quá trình cập nhật mô hình thủ công, ngẫu nhiên được đề cập từ

23 Chúng ta sẽ đề cập đến các nền tảng ML trong phần 'Nền tảng ML' trên trang 319.

giai đoạn trước đã trở thành một điểm đau quá lớn để có thể bỏ qua. Nhóm của bạn quyết định viết một script để tự động thực hiện tất cả các bước huấn luyện lại. Script này sau đó được chạy định kỳ bằng một quy trình hàng loạt như Spark.

Hầu hết các công ty có cơ sở hạ tầng ML tương đối trưởng thành đều ở giai đoạn này. Một số công ty tinh vi hơn chạy các thử nghiệm để xác định tần suất huấn luyện lại tối ưu. Tuy nhiên, đối với hầu hết các công ty ở giai đoạn này, tần suất huấn luyện lại được đặt dựa trên cảm tính—ví dụ, 'một lần mỗi ngày có vẻ hợp lý' hoặc 'hãy khởi động quá trình huấn luyện lại mỗi đêm khi chúng ta có tài nguyên tính toán nhàn rỗi.'

Khi tạo các script để tự động hóa quá trình huấn luyện lại cho hệ thống của bạn, bạn cần xem xét rằng các mô hình khác nhau trong hệ thống của bạn có thể yêu cầu các lịch trình huấn luyện lại khác nhau. Ví dụ, hãy xem xét một hệ thống đề xuất bao gồm hai mô hình: một mô hình để tạo nhúng cho tất cả các sản phẩm, và một mô hình khác để xếp hạng mức độ liên quan của mỗi sản phẩm dựa trên một truy vấn. Mô hình nhúng có thể cần được huấn luyện lại ít thường xuyên hơn nhiều so với mô hình xếp hạng. Vì các đặc điểm của sản phẩm không thay đổi thường xuyên, bạn có thể chỉ cần huấn luyện lại nhúng của mình mỗi tuần một lần, 24 trong khi các mô hình xếp hạng của bạn có thể cần được huấn luyện lại mỗi ngày một lần.

Script tự động hóa có thể trở nên phức tạp hơn nữa nếu có các phụ thuộc giữa các mô hình của bạn. Ví dụ, vì mô hình xếp hạng phụ thuộc vào nhúng, khi nhúng thay đổi, mô hình xếp hạng cũng nên được cập nhật.

**Yêu cầu.** Nếu công ty của bạn có các mô hình ML đang chạy trong sản xuất, rất có thể công ty của bạn đã có hầu hết các phần cơ sở hạ tầng cần thiết cho việc huấn luyện lại tự động. Tính khả thi của giai đoạn này xoay quanh tính khả thi của việc viết một script để tự động hóa quy trình làm việc của bạn và cấu hình cơ sở hạ tầng của bạn để tự động:

1.  Kéo dữ liệu.
2.  Lấy mẫu xuống (downsample) hoặc lấy mẫu lên (upsample) dữ liệu này nếu cần.
3.  Trích xuất đặc trưng.
4.  Xử lý và/hoặc gán nhãn để tạo dữ liệu huấn luyện.
5.  Khởi động quá trình huấn luyện.
6.  Đánh giá mô hình mới được huấn luyện.
7.  Triển khai nó.

Thời gian để viết script này sẽ phụ thuộc vào nhiều yếu tố, bao gồm năng lực của người viết script. Tuy nhiên, nhìn chung, ba yếu tố chính sẽ ảnh hưởng đến tính khả thi của script này là: trình lập lịch, dữ liệu và kho mô hình.

24 Bạn có thể cần huấn luyện mô hình nhúng của mình thường xuyên hơn nếu bạn có nhiều mặt hàng mới mỗi ngày.

Trình lập lịch về cơ bản là một công cụ xử lý việc lập lịch tác vụ, chúng ta sẽ đề cập trong phần 'Cron, Trình lập lịch và Trình điều phối' trên trang 311. Nếu bạn chưa có trình lập lịch, bạn sẽ cần thời gian để thiết lập một cái. Tuy nhiên, nếu bạn đã có một trình lập lịch như Airflow hoặc Argo, việc kết nối các script với nhau sẽ không quá khó.

Yếu tố thứ hai là tính sẵn có và khả năng tiếp cận của dữ liệu của bạn. Bạn có cần tự thu thập dữ liệu vào kho dữ liệu của mình không? Bạn có phải kết hợp dữ liệu từ nhiều tổ chức không? Bạn có cần trích xuất nhiều đặc trưng từ đầu không? Bạn cũng có cần gán nhãn cho dữ liệu của mình không? Càng nhiều câu hỏi bạn trả lời có, càng tốn nhiều thời gian để thiết lập script này. Stefan Krawczyk, quản lý nền tảng ML/dữ liệu tại Stitch Fix, nhận xét rằng ông nghi ngờ hầu hết thời gian của mọi người có thể được dành ở đây.

Yếu tố thứ ba bạn cần là một kho mô hình để tự động quản lý phiên bản và lưu trữ tất cả các artifact cần thiết để tái tạo một mô hình. Kho mô hình đơn giản nhất có lẽ chỉ là một bucket S3 lưu trữ các blob mô hình được tuần tự hóa theo một cấu trúc nào đó. Tuy nhiên, lưu trữ blob như S3 không thực sự tốt trong việc quản lý phiên bản artifact cũng như không dễ đọc đối với con người. Bạn có thể cần một kho mô hình trưởng thành hơn như Amazon SageMaker (dịch vụ được quản lý) và MLflow của Databricks (mã nguồn mở). Chúng ta sẽ đi sâu vào chi tiết kho mô hình là gì và đánh giá các kho mô hình khác nhau trong phần 'Kho mô hình' trên trang 321.

![Image](output_content/DMLS_artifacts/image_000095_7fd63e966f1550419fc5395c3a4ca79cd065d9404015b8f3c7b3399fac849c62.png)

## Tái sử dụng đặc trưng (Log and Wait)

Khi tạo dữ liệu huấn luyện từ dữ liệu mới để cập nhật mô hình của bạn, hãy nhớ rằng dữ liệu mới đã đi qua dịch vụ dự đoán. Dịch vụ dự đoán này đã trích xuất các đặc trưng từ dữ liệu mới này để đưa vào các mô hình cho các dự đoán. Một số công ty tái sử dụng các đặc trưng đã trích xuất này cho việc huấn luyện lại mô hình, điều này vừa tiết kiệm tính toán vừa cho phép sự nhất quán giữa dự đoán và huấn luyện. Phương pháp này được gọi là 'log and wait.' Đây là một phương pháp cổ điển để giảm sự sai lệch giữa huấn luyện và phục vụ (train-serving skew) đã được thảo luận trong Chương 8 (xem phần 'Dữ liệu sản xuất khác biệt với dữ liệu huấn luyện' trên trang 229).

Log and wait chưa phải là một phương pháp phổ biến, nhưng nó đang ngày càng trở nên phổ biến. Faire có một bài đăng blog tuyệt vời thảo luận về ưu và nhược điểm của phương pháp 'log and wait' của họ.

## Giai đoạn 3: Huấn luyện tự động, có trạng thái

Ở giai đoạn 2, mỗi khi bạn huấn luyện lại mô hình của mình, bạn huấn luyện nó từ đầu (huấn luyện lại không trạng thái). Điều này khiến chi phí huấn luyện lại của bạn tốn kém, đặc biệt là khi huấn luyện lại với tần suất cao hơn. Bạn đã đọc phần 'Huấn luyện lại không trạng thái so với Huấn luyện có trạng thái' trên trang 265 và quyết định rằng bạn muốn thực hiện huấn luyện có trạng thái—tại sao phải huấn luyện trên dữ liệu từ ba tháng trước mỗi ngày khi bạn có thể tiếp tục huấn luyện chỉ sử dụng dữ liệu từ ngày hôm qua?

Vì vậy, ở giai đoạn này, bạn cấu hình lại script cập nhật tự động của mình để khi quá trình cập nhật mô hình được khởi động, nó trước tiên sẽ định vị checkpoint trước đó và tải nó vào bộ nhớ trước khi tiếp tục huấn luyện trên checkpoint này.

**Yêu cầu.** Điều chính bạn cần ở giai đoạn này là một sự thay đổi trong tư duy: huấn luyện lại từ đầu là một quy tắc phổ biến—nhiều công ty đã quá quen với việc các nhà khoa học dữ liệu giao mô hình cho các kỹ sư để triển khai từ đầu mỗi lần—đến nỗi nhiều công ty không nghĩ đến việc thiết lập cơ sở hạ tầng của họ để hỗ trợ huấn luyện có trạng thái.

Một khi bạn đã cam kết với huấn luyện có trạng thái, việc cấu hình lại script cập nhật là đơn giản. Điều chính bạn cần ở giai đoạn này là một cách để theo dõi dòng dõi dữ liệu và mô hình của bạn. Hãy tưởng tượng bạn tải lên phiên bản mô hình 1.0. Mô hình này được cập nhật với dữ liệu mới để tạo ra phiên bản mô hình 1.1, và cứ thế tạo ra mô hình 1.2. Sau đó, một mô hình khác được tải lên và gọi là phiên bản mô hình 2.0. Mô hình này được cập nhật với dữ liệu mới để tạo ra phiên bản mô hình 2.1. Sau một thời gian, bạn có thể có phiên bản mô hình 3.32, phiên bản mô hình 2.11, phiên bản mô hình 1.64. Bạn có thể muốn biết các mô hình này phát triển như thế nào theo thời gian, mô hình nào được sử dụng làm mô hình cơ sở của nó và dữ liệu nào được sử dụng để cập nhật nó để bạn có thể tái tạo và gỡ lỗi. Theo như tôi biết, không có kho mô hình hiện có nào có khả năng theo dõi dòng dõi mô hình này, vì vậy bạn có thể sẽ phải tự xây dựng giải pháp nội bộ.

Nếu bạn muốn kéo dữ liệu mới từ các luồng vận chuyển thời gian thực thay vì từ các kho dữ liệu, như đã thảo luận trong phần 'Thử thách truy cập dữ liệu mới' trên trang 270, và cơ sở hạ tầng streaming của bạn chưa đủ trưởng thành, bạn có thể cần cải tổ pipeline streaming của mình.

## Giai đoạn 4: Học liên tục

Ở giai đoạn 3, các mô hình của bạn vẫn được cập nhật dựa trên một lịch trình cố định do các nhà phát triển đặt ra. Việc tìm kiếm lịch trình tối ưu không hề đơn giản và có thể phụ thuộc vào tình huống. Ví dụ, tuần trước, không có nhiều sự kiện xảy ra trên thị trường, vì vậy các mô hình của bạn không suy giảm nhanh chóng. Tuy nhiên, tuần này, rất nhiều sự kiện xảy ra, vì vậy các mô hình của bạn suy giảm nhanh hơn nhiều và yêu cầu một lịch trình huấn luyện lại nhanh hơn nhiều.

Thay vì dựa vào một lịch trình cố định, bạn có thể muốn các mô hình của mình được tự động cập nhật bất cứ khi nào phân phối dữ liệu thay đổi và hiệu suất của mô hình giảm sút.

Mục tiêu cao nhất là khi bạn kết hợp học liên tục với triển khai tại thiết bị (edge deployment). Hãy tưởng tượng bạn có thể vận chuyển một mô hình cơ sở với một thiết bị mới—một điện thoại, một đồng hồ, một máy bay không người lái, v.v.—và mô hình trên thiết bị đó sẽ liên tục cập nhật và thích nghi với môi trường của nó khi cần mà không cần đồng bộ hóa với một máy chủ trung tâm. Sẽ không cần máy chủ trung tâm, điều đó có nghĩa là không có chi phí máy chủ trung tâm. Cũng sẽ không cần truyền dữ liệu qua lại giữa thiết bị và đám mây, điều đó có nghĩa là bảo mật và quyền riêng tư dữ liệu tốt hơn!

**Yêu cầu.** Việc chuyển từ giai đoạn 3 sang giai đoạn 4 là một bước nhảy vọt. Trước tiên, bạn sẽ cần một cơ chế để kích hoạt cập nhật mô hình. Kích hoạt này có thể là:

**Dựa trên thời gian**

Ví dụ: cứ năm phút một lần

**Dựa trên hiệu suất**

Ví dụ: bất cứ khi nào hiệu suất mô hình giảm sút

**Dựa trên khối lượng**

Ví dụ: bất cứ khi nào tổng lượng dữ liệu được gắn nhãn tăng 5%

**Dựa trên sự thay đổi phân phối (drift-based)**

Ví dụ: bất cứ khi nào phát hiện thấy sự thay đổi phân phối dữ liệu lớn

Để cơ chế kích hoạt này hoạt động, bạn sẽ cần một giải pháp giám sát vững chắc. Chúng ta đã thảo luận trong phần 'Giám sát và khả năng quan sát' trên trang 250 rằng phần khó không phải là phát hiện các thay đổi, mà là xác định những thay đổi nào thực sự quan trọng. Nếu giải pháp giám sát của bạn đưa ra nhiều cảnh báo sai, mô hình của bạn cuối cùng sẽ được cập nhật thường xuyên hơn mức cần thiết.

Bạn cũng sẽ cần một pipeline vững chắc để liên tục đánh giá các bản cập nhật mô hình của mình. Viết một hàm để cập nhật mô hình của bạn không khác nhiều so với những gì bạn sẽ làm ở giai đoạn 3. Phần khó là đảm bảo rằng mô hình đã cập nhật đang hoạt động đúng cách. Chúng ta sẽ xem xét các kỹ thuật kiểm thử khác nhau mà bạn có thể sử dụng trong phần 'Kiểm thử trong sản xuất' trên trang 281.

## Cập nhật mô hình thường xuyên đến mức nào

Bây giờ cơ sở hạ tầng của bạn đã được thiết lập để cập nhật mô hình nhanh chóng, bạn bắt đầu đặt câu hỏi đã ám ảnh các kỹ sư ML ở mọi quy mô công ty: 'Tôi nên cập nhật mô hình của mình thường xuyên đến mức nào?' Trước khi cố gắng trả lời câu hỏi đó, trước tiên chúng ta cần tìm ra mô hình của bạn sẽ đạt được bao nhiêu lợi ích từ việc được cập nhật bằng dữ liệu mới. Mô hình của bạn càng nhận được nhiều lợi ích từ dữ liệu mới hơn, thì càng nên được huấn luyện lại thường xuyên hơn.

## Giá trị của sự tươi mới của dữ liệu

Câu hỏi về tần suất cập nhật mô hình sẽ trở nên dễ dàng hơn nhiều nếu chúng ta biết hiệu suất mô hình sẽ cải thiện bao nhiêu khi cập nhật. Ví dụ, nếu chúng ta chuyển từ việc huấn luyện lại mô hình hàng tháng sang hàng tuần, chúng ta có thể đạt được bao nhiêu cải thiện hiệu suất? Điều gì sẽ xảy ra nếu chúng ta chuyển sang huấn luyện lại hàng ngày? Mọi người cứ nói rằng phân phối dữ liệu thay đổi, vì vậy dữ liệu mới hơn sẽ tốt hơn, nhưng dữ liệu mới hơn tốt hơn bao nhiêu?

Một cách để tìm ra lợi ích là huấn luyện mô hình của bạn trên dữ liệu từ các khung thời gian khác nhau trong quá khứ và đánh giá nó trên dữ liệu từ hôm nay để xem hiệu suất thay đổi như thế nào. Ví dụ, giả sử bạn có dữ liệu từ năm 2020. Để đo lường giá trị của sự tươi mới của dữ liệu, bạn có thể thử nghiệm huấn luyện phiên bản mô hình A trên dữ liệu từ tháng 1 đến tháng 6 năm 2020, phiên bản mô hình B trên dữ liệu từ tháng 4 đến tháng 9 và phiên bản mô hình C trên dữ liệu từ tháng 6 đến tháng 11, sau đó kiểm tra từng phiên bản mô hình này trên dữ liệu từ tháng 12, như minh họa trong Hình 9-5. Sự khác biệt về hiệu suất của các phiên bản này sẽ cho bạn cảm nhận về lợi ích hiệu suất mà mô hình của bạn có thể nhận được từ dữ liệu mới hơn. Nếu mô hình được huấn luyện trên dữ liệu từ một quý trước kém hơn nhiều so với mô hình được huấn luyện trên dữ liệu từ một tháng trước, bạn biết rằng bạn không nên đợi một quý để huấn luyện lại mô hình của mình.

Hình 9-5. Để có cảm nhận về mức tăng hiệu suất bạn có thể nhận được từ dữ liệu mới hơn, hãy huấn luyện mô hình của bạn trên dữ liệu từ các khung thời gian khác nhau trong quá khứ và kiểm thử trên dữ liệu từ hôm nay để xem hiệu suất thay đổi như thế nào.

![Image](output_content/DMLS_artifacts/image_000096_e3a7b7ee7be3f3888d5437a9c1b7c0afab83af79c554b5e7e1517bd62ffe7347.png)

Đây là một ví dụ đơn giản để minh họa cách thử nghiệm sự tươi mới của dữ liệu hoạt động. Trong thực tế, bạn có thể muốn các thử nghiệm của mình chi tiết hơn nhiều, hoạt động không phải theo tháng mà theo tuần, ngày, thậm chí giờ hoặc phút. Vào năm 2014, Facebook đã thực hiện một thử nghiệm tương tự để dự đoán tỷ lệ nhấp quảng cáo và phát hiện ra rằng họ có thể giảm 1% mất mát của mô hình bằng cách chuyển từ huấn luyện lại hàng tuần sang hàng ngày, và mức tăng hiệu suất này đủ đáng kể để họ chuyển pipeline huấn luyện lại của mình từ hàng tuần sang hàng ngày. 25 Với việc nội dung trực tuyến ngày nay đa dạng hơn nhiều và sự chú ý của người dùng trực tuyến thay đổi nhanh hơn nhiều, chúng ta có thể hình dung rằng giá trị của sự tươi mới của dữ liệu đối với tỷ lệ nhấp quảng cáo thậm chí còn cao hơn. Một số công ty có cơ sở hạ tầng ML tinh vi đã tìm thấy đủ mức tăng hiệu suất để chuyển pipeline huấn luyện lại của họ sang mỗi vài phút. 26

25 Xinran He, Junfeng Pan, Ou Jin, Tianbing Xu, Bo Liu, Tao Xu, Tanxin Shi, et al., 'Practical Lessons from Predicting Clicks on Ads at Facebook, ' trong ADKDD '14: Proceedings of the Eighth International Workshop on Data Mining for Online Advertising (Tháng 8 năm 2014): 1-9, https://oreil.ly/oS16J .

26 Qian Yu, 'Machine Learning with Flink in Weibo,' QCon 2019, video, 17:57, https://oreil.ly/Yia6v .

## Lặp lại mô hình so với lặp lại dữ liệu

Chúng ta đã thảo luận ở đầu chương này rằng không phải tất cả các bản cập nhật mô hình đều giống nhau. Chúng ta đã phân biệt giữa **lặp lại mô hình** (thêm một đặc trưng mới vào kiến trúc mô hình hiện có hoặc thay đổi kiến trúc mô hình) và **lặp lại dữ liệu** (cùng một kiến trúc mô hình và các đặc trưng nhưng bạn làm mới mô hình này với dữ liệu mới). Bạn có thể tự hỏi không chỉ tần suất cập nhật mô hình của mình, mà còn loại cập nhật mô hình nào cần thực hiện.

Về lý thuyết, bạn có thể thực hiện cả hai loại cập nhật, và trong thực tế, bạn nên thực hiện cả hai theo thời gian. Tuy nhiên, bạn càng dành nhiều tài nguyên cho một phương pháp, bạn càng có ít tài nguyên để dành cho phương pháp kia.

Một mặt, nếu bạn thấy rằng việc lặp lại trên dữ liệu của mình không mang lại nhiều cải thiện hiệu suất, thì bạn nên dành tài nguyên của mình để tìm một mô hình tốt hơn. Mặt khác, nếu việc tìm một kiến trúc mô hình tốt hơn yêu cầu tính toán gấp 100 lần để huấn luyện và mang lại 1% hiệu suất trong khi cập nhật cùng một mô hình trên dữ liệu từ ba giờ gần nhất chỉ yêu cầu tính toán gấp 1 lần và cũng mang lại 1% cải thiện hiệu suất, thì bạn sẽ tốt hơn khi lặp lại trên dữ liệu.

Có thể trong tương lai gần, chúng ta sẽ có nhiều hiểu biết lý thuyết hơn để biết trong tình huống nào một phương pháp sẽ hoạt động tốt hơn (gọi 'kêu gọi nghiên cứu'), nhưng tính đến thời điểm hiện tại, không cuốn sách nào có thể cho bạn câu trả lời về phương pháp nào sẽ hoạt động tốt hơn cho mô hình cụ thể của bạn trên tác vụ cụ thể của bạn. Bạn sẽ phải thực hiện các thử nghiệm để tìm ra.

Câu hỏi về tần suất cập nhật mô hình của bạn là một câu hỏi khó trả lời, và tôi hy vọng phần này đã giải thích đủ các sắc thái của nó. Ban đầu, khi cơ sở hạ tầng của bạn còn sơ khai và quá trình cập nhật mô hình là thủ công và chậm, câu trả lời là: **càng thường xuyên càng tốt**.

Tuy nhiên, khi cơ sở hạ tầng của bạn trưởng thành và quá trình cập nhật mô hình được tự động hóa một phần và có thể được thực hiện trong vài giờ, nếu không phải vài phút, câu trả lời cho câu hỏi này phụ thuộc vào câu trả lời cho câu hỏi sau: **'Tôi sẽ đạt được bao nhiêu lợi ích hiệu suất từ dữ liệu mới hơn?'** Điều quan trọng là phải chạy các thử nghiệm để định lượng giá trị của sự tươi mới của dữ liệu đối với các mô hình của bạn.

## Kiểm thử trong sản xuất

Xuyên suốt cuốn sách này, bao gồm cả chương này, chúng ta đã nói về sự nguy hiểm của việc triển khai các mô hình chưa được đánh giá đầy đủ. Để đánh giá đầy đủ các mô hình của bạn, trước tiên bạn cần kết hợp đánh giá ngoại tuyến được thảo luận trong Chương 6 và đánh giá trực tuyến được thảo luận trong phần này. Để hiểu tại sao đánh giá ngoại tuyến là không đủ, hãy xem xét hai loại kiểm thử chính cho đánh giá ngoại tuyến: phân tách kiểm thử (test splits) và kiểm thử ngược (backtests).

Loại đánh giá mô hình đầu tiên bạn có thể nghĩ đến là các phân tách kiểm thử truyền thống mà bạn có thể sử dụng để đánh giá mô hình của mình ngoại tuyến, như đã thảo luận trong Chương 6. Các phân tách kiểm thử này thường là tĩnh và phải tĩnh để bạn có một tiêu chuẩn đáng tin cậy để so sánh nhiều mô hình. Sẽ rất khó để so sánh kết quả kiểm thử của hai mô hình nếu chúng được kiểm thử trên các tập kiểm thử khác nhau.

Tuy nhiên, nếu bạn cập nhật mô hình để thích ứng với một phân phối dữ liệu mới, việc đánh giá mô hình mới này trên các phân tách kiểm thử từ phân phối cũ là không đủ. Giả sử rằng dữ liệu càng mới thì càng có khả năng đến từ phân phối hiện tại, một ý tưởng là kiểm thử mô hình của bạn trên dữ liệu gần đây nhất mà bạn có quyền truy cập. Vì vậy, sau khi bạn đã cập nhật mô hình của mình trên dữ liệu từ ngày hôm qua, bạn có thể muốn kiểm thử mô hình này trên dữ liệu từ giờ trước (giả sử rằng dữ liệu từ giờ trước không được bao gồm trong dữ liệu được sử dụng để cập nhật mô hình của bạn). Phương pháp kiểm thử một mô hình dự đoán trên dữ liệu từ một khoảng thời gian cụ thể trong quá khứ được gọi là **kiểm thử ngược** (backtest).

Câu hỏi đặt ra là liệu kiểm thử ngược có đủ để thay thế các phân tách kiểm thử tĩnh hay không. Không hẳn. Nếu có điều gì đó không ổn với pipeline dữ liệu của bạn và một số dữ liệu từ giờ trước bị hỏng, việc đánh giá mô hình của bạn chỉ dựa trên dữ liệu gần đây này là không đủ.

Với kiểm thử ngược, bạn vẫn nên đánh giá mô hình của mình trên một tập kiểm thử tĩnh mà bạn đã nghiên cứu kỹ lưỡng và (hầu hết) tin tưởng như một hình thức kiểm tra hợp lý.

Vì phân phối dữ liệu thay đổi, việc một mô hình hoạt động tốt trên dữ liệu từ giờ trước không có nghĩa là nó sẽ tiếp tục hoạt động tốt trên dữ liệu trong tương lai. Cách duy nhất để biết liệu một mô hình có hoạt động tốt trong sản xuất hay không là triển khai nó. Insight này đã dẫn đến một khái niệm có vẻ đáng sợ nhưng cần thiết: **kiểm thử trong sản xuất**. Tuy nhiên, kiểm thử trong sản xuất không nhất thiết phải đáng sợ. Có những kỹ thuật giúp bạn đánh giá các mô hình của mình trong sản xuất (hầu hết) một cách an toàn. Trong phần này, chúng ta sẽ đề cập đến các kỹ thuật sau: triển khai bóng (shadow deployment), kiểm thử A/B (A/B testing), phân tích canary (canary analysis), thử nghiệm xen kẽ (interleaving experiments) và bandit (bandits).

## Triển khai bóng (Shadow Deployment)

Triển khai bóng có thể là cách an toàn nhất để triển khai mô hình của bạn hoặc bất kỳ bản cập nhật phần mềm nào. Triển khai bóng hoạt động như sau:

1.  Triển khai mô hình ứng cử viên song song với mô hình hiện có.
2.  Đối với mỗi yêu cầu đến, định tuyến nó đến cả hai mô hình để đưa ra dự đoán, nhưng chỉ phục vụ dự đoán của mô hình hiện có cho người dùng.
3.  Ghi lại các dự đoán từ mô hình mới cho mục đích phân tích.

Chỉ khi bạn nhận thấy các dự đoán của mô hình mới đạt yêu cầu, bạn mới thay thế mô hình hiện có bằng mô hình mới.

Vì bạn không phục vụ các dự đoán của mô hình mới cho người dùng cho đến khi bạn chắc chắn rằng các dự đoán của mô hình đạt yêu cầu, rủi ro mô hình mới làm điều gì đó bất thường là thấp, ít nhất là không cao hơn mô hình hiện có. Tuy nhiên, kỹ thuật này không phải lúc nào cũng được ưa chuộng vì nó tốn kém. Nó làm tăng gấp đôi số lượng dự đoán mà hệ thống của bạn phải tạo ra, điều này thường có nghĩa là tăng gấp đôi chi phí tính toán suy luận của bạn.

## Kiểm thử A/B (A/B Testing)

Kiểm thử A/B là một cách để so sánh hai biến thể của một đối tượng, thường bằng cách kiểm thử các phản hồi đối với hai biến thể này và xác định biến thể nào hiệu quả hơn. Trong trường hợp của chúng ta, chúng ta có mô hình hiện có là một biến thể, và mô hình ứng cử viên (mô hình mới được cập nhật) là một biến thể khác. Chúng ta sẽ sử dụng kiểm thử A/B để xác định mô hình nào tốt hơn theo một số chỉ số được xác định trước.

Kiểm thử A/B đã trở nên phổ biến đến mức, tính đến năm 2017, các công ty như Microsoft và Google mỗi năm thực hiện hơn 10.000 thử nghiệm A/B. 27 Đây là phản ứng đầu tiên của nhiều kỹ sư ML về cách đánh giá các mô hình ML trong sản xuất. Kiểm thử A/B hoạt động như sau:

1.  Triển khai mô hình ứng cử viên cùng với mô hình hiện có.
2.  Một phần trăm lưu lượng truy cập được định tuyến đến mô hình mới để dự đoán; phần còn lại được định tuyến đến mô hình hiện có để dự đoán. Việc cả hai biến thể phục vụ lưu lượng dự đoán cùng một lúc là phổ biến. Tuy nhiên, có những trường hợp dự đoán của một mô hình có thể ảnh hưởng đến dự đoán của mô hình khác—ví dụ, trong định giá động của dịch vụ gọi xe, giá dự đoán của một mô hình có thể ảnh hưởng đến số lượng tài xế và hành khách khả dụng, đến lượt nó lại ảnh hưởng đến dự đoán của mô hình khác. Trong những trường hợp đó, bạn có thể phải chạy các biến thể của mình luân phiên, ví dụ, phục vụ mô hình A một ngày và sau đó phục vụ mô hình B vào ngày hôm sau.
3.  Giám sát và phân tích các dự đoán và phản hồi của người dùng, nếu có, từ cả hai mô hình để xác định xem sự khác biệt về hiệu suất của hai mô hình có ý nghĩa thống kê hay không.

Để thực hiện kiểm thử A/B đúng cách đòi hỏi phải làm đúng nhiều thứ. Trong cuốn sách này, chúng ta sẽ thảo luận về hai điều quan trọng. Thứ nhất, kiểm thử A/B bao gồm một thử nghiệm ngẫu nhiên: lưu lượng truy cập được định tuyến đến mỗi mô hình phải thực sự ngẫu nhiên. Nếu không, kết quả kiểm thử sẽ không hợp lệ. Ví dụ, nếu có sự sai lệch chọn lọc trong cách lưu lượng truy cập được định tuyến đến hai mô hình, chẳng hạn như người dùng được tiếp xúc với mô hình A thường sử dụng điện thoại trong khi người dùng được tiếp xúc với mô hình B thường sử dụng máy tính để bàn, thì nếu mô hình A có

27 Ron Kohavi và Stefan Thomke, 'The Surprising Power of Online Experiments,' Harvard Business Review , September-October 2017, https://oreil.ly/OHfj0 .

độ chính xác tốt hơn mô hình B, chúng ta không thể biết liệu đó có phải vì A tốt hơn B hay vì 'đang sử dụng điện thoại' ảnh hưởng đến chất lượng dự đoán.

Thứ hai, thử nghiệm A/B của bạn nên được chạy trên đủ số lượng mẫu để có đủ độ tin cậy về kết quả. Cách tính số lượng mẫu cần thiết cho thử nghiệm A/B là một câu hỏi đơn giản với câu trả lời rất phức tạp, và tôi khuyên độc giả nên tham khảo một cuốn sách về kiểm thử A/B để tìm hiểu thêm.

Ý chính ở đây là nếu kết quả kiểm thử A/B của bạn cho thấy một mô hình tốt hơn mô hình khác với ý nghĩa thống kê, bạn có thể xác định mô hình nào thực sự tốt hơn. Để đo lường ý nghĩa thống kê, kiểm thử A/B sử dụng kiểm định giả thuyết thống kê như kiểm định hai mẫu. Chúng ta đã thấy kiểm định hai mẫu trong Chương 8 khi chúng ta sử dụng chúng để phát hiện sự thay đổi phân phối. Để nhắc lại, kiểm định hai mẫu là một kiểm định để xác định xem sự khác biệt giữa hai quần thể này có ý nghĩa thống kê hay không. Trong trường hợp sử dụng thay đổi phân phối, nếu sự khác biệt thống kê cho thấy hai quần thể đến từ các phân phối khác nhau, điều này có nghĩa là phân phối gốc đã thay đổi. Trong trường hợp sử dụng kiểm thử A/B, sự khác biệt thống kê có nghĩa là chúng ta đã thu thập đủ bằng chứng để cho thấy một biến thể tốt hơn biến thể kia.

Ý nghĩa thống kê, mặc dù hữu ích, không phải là không thể sai sót. Giả sử chúng ta chạy một kiểm định hai mẫu và nhận được kết quả rằng mô hình A tốt hơn mô hình B với giá trị p là p = 0.05 hoặc 5%, và chúng ta định nghĩa ý nghĩa thống kê là p ≤ 0.5. Điều này có nghĩa là nếu chúng ta chạy cùng một thử nghiệm A/B nhiều lần, (100 - 5 =) 95% thời gian, chúng ta sẽ nhận được kết quả rằng A tốt hơn B, và 5% thời gian còn lại, B tốt hơn A. Vì vậy, ngay cả khi kết quả có ý nghĩa thống kê, có thể là nếu chúng ta chạy lại thử nghiệm, chúng ta sẽ chọn một mô hình khác.

Ngay cả khi kết quả kiểm thử A/B của bạn không có ý nghĩa thống kê, điều đó không có nghĩa là thử nghiệm A/B này thất bại. Nếu bạn đã chạy thử nghiệm A/B với nhiều mẫu và sự khác biệt giữa hai mô hình được kiểm thử là không đáng kể về mặt thống kê, có lẽ không có nhiều sự khác biệt giữa hai mô hình này, và bạn có thể sử dụng một trong hai.

Đối với những độc giả quan tâm đến việc tìm hiểu thêm về kiểm thử A/B và các khái niệm thống kê quan trọng khác trong ML, tôi khuyên dùng cuốn sách Trustworthy Online Controlled Experiments (A Practical Guide to A/B Testing) của Ron Kohav (Cambridge University Press) và bài giới thiệu tuyệt vời về thống kê cho khoa học dữ liệu của Michael Barber (ngắn hơn nhiều).

Thông thường, trong sản xuất, bạn không chỉ có một mà có nhiều mô hình ứng cử viên. Có thể thực hiện kiểm thử A/B với nhiều hơn hai biến thể, có nghĩa là chúng ta có thể có kiểm thử A/B/C hoặc thậm chí kiểm thử A/B/C/D.

## Triển khai Canary (Canary Release)

Triển khai Canary là một kỹ thuật để giảm rủi ro khi giới thiệu một phiên bản phần mềm mới vào sản xuất bằng cách dần dần triển khai thay đổi cho một tập hợp nhỏ người dùng trước khi triển khai rộng rãi cho toàn bộ cơ sở hạ tầng và cung cấp cho mọi người. 28 Trong bối cảnh triển khai ML, triển khai canary hoạt động như sau:

1.  Triển khai mô hình ứng cử viên cùng với mô hình hiện có. Mô hình ứng cử viên được gọi là canary.
2.  Một phần lưu lượng truy cập được định tuyến đến mô hình ứng cử viên.
3.  Nếu hiệu suất của nó đạt yêu cầu, tăng lưu lượng truy cập đến mô hình ứng cử viên. Nếu không, hủy bỏ canary và định tuyến tất cả lưu lượng truy cập trở lại mô hình hiện có.
4.  Dừng lại khi canary phục vụ tất cả lưu lượng truy cập (mô hình ứng cử viên đã thay thế mô hình hiện có) hoặc khi canary bị hủy bỏ.

Hiệu suất của mô hình ứng cử viên được đo lường so với hiệu suất của mô hình hiện có theo các chỉ số bạn quan tâm. Nếu các chỉ số chính của mô hình ứng cử viên suy giảm đáng kể, canary sẽ bị hủy bỏ và tất cả lưu lượng truy cập sẽ được định tuyến trở lại mô hình hiện có.

Triển khai canary có thể được sử dụng để thực hiện kiểm thử A/B do có những điểm tương đồng trong cách thiết lập của chúng. Tuy nhiên, bạn có thể thực hiện phân tích canary mà không cần kiểm thử A/B. Ví dụ, bạn không cần phải ngẫu nhiên hóa lưu lượng truy cập để định tuyến đến mỗi mô hình. Một kịch bản khả thi là bạn triển khai mô hình ứng cử viên cho một thị trường ít quan trọng hơn trước khi triển khai cho tất cả mọi người.

Đối với những độc giả quan tâm đến cách triển khai canary hoạt động trong ngành, Netflix và Google có một bài đăng blog chung tuyệt vời về cách phân tích canary tự động được sử dụng tại các công ty của họ.

## Thử nghiệm Xen kẽ (Interleaving Experiments)

Hãy tưởng tượng bạn có hai hệ thống đề xuất, A và B, và bạn muốn đánh giá hệ thống nào tốt hơn. Mỗi lần, một mô hình đề xuất 10 mục mà người dùng có thể thích. Với kiểm thử A/B, bạn sẽ chia người dùng của mình thành hai nhóm: một nhóm được tiếp xúc với A và nhóm kia được tiếp xúc với B. Mỗi người dùng sẽ được tiếp xúc với các đề xuất do một mô hình đưa ra.

Điều gì sẽ xảy ra nếu thay vì để người dùng tiếp xúc với các đề xuất từ một mô hình, chúng ta để người dùng đó tiếp xúc với các đề xuất từ cả hai mô hình và xem người dùng sẽ nhấp vào đề xuất của mô hình nào? Đó là ý tưởng đằng sau các thử nghiệm xen kẽ, ban đầu

28 Danilo Sato, 'CanaryRelease, ' June 25, 2014, MartinFowler.com, https://oreil.ly/YtKJE .

được Thorsten Joachims đề xuất vào năm 2002 cho các vấn đề về xếp hạng tìm kiếm. 29 Trong các thử nghiệm, Netflix nhận thấy rằng xen kẽ 'xác định đáng tin cậy các thuật toán tốt nhất với kích thước mẫu nhỏ hơn đáng kể so với kiểm thử A/B truyền thống.' 30

Hình 9-6 cho thấy sự khác biệt giữa xen kẽ và kiểm thử A/B. Trong kiểm thử A/B, các chỉ số cốt lõi như tỷ lệ giữ chân và lượng phát trực tuyến được đo lường và so sánh giữa hai nhóm. Trong xen kẽ, hai thuật toán có thể được so sánh bằng cách đo lường sở thích của người dùng. Vì xen kẽ có thể được quyết định bởi sở thích của người dùng, không có gì đảm bảo rằng sở thích của người dùng sẽ dẫn đến các chỉ số cốt lõi tốt hơn.

Hình 9-6. Minh họa về xen kẽ so với kiểm thử A/B. Nguồn: Chuyển thể từ một hình ảnh của Parks et al.

![Image](output_content/DMLS_artifacts/image_000097_1922e79375c683e074caaffc5ac22b9c8253029af7c8c6e8b3c9c94874c34561.png)

Khi chúng ta hiển thị các đề xuất từ nhiều mô hình cho người dùng, điều quan trọng cần lưu ý là vị trí của một đề xuất ảnh hưởng đến khả năng người dùng nhấp vào nó. Ví dụ, người dùng có nhiều khả năng nhấp vào đề xuất hàng đầu hơn là đề xuất dưới cùng. Để xen kẽ mang lại kết quả hợp lệ, chúng ta phải đảm bảo rằng tại bất kỳ vị trí nào, một đề xuất có khả năng được tạo bởi A hoặc B như nhau. Để đảm bảo điều này, một phương pháp chúng ta có thể sử dụng là xen kẽ theo kiểu chọn đội (team-draft interleaving), bắt chước quá trình chọn cầu thủ trong thể thao. Đối với mỗi vị trí đề xuất, chúng ta ngẫu nhiên chọn A hoặc B với xác suất bằng nhau, và mô hình được chọn sẽ chọn

29 Thorsten Joachims, 'Optimizing Search Engines using Clickthrough Data,' KDD 2002, https://oreil.ly/XnH5G .

30 Joshua Parks, Juliette Aurisset, và Michael Ramm, 'Innovating Faster on Personalization Algorithms at Netflix Using Interleaving, ' Netflix Technology Blog , November 29, 2017, https://oreil.ly/lnvDY .

đề xuất hàng đầu chưa được chọn. 31 Một hình ảnh trực quan về cách phương pháp chọn đội này hoạt động được thể hiện trong Hình 9-7.

Hình 9-7. Xen kẽ các đề xuất video từ hai thuật toán xếp hạng bằng cách sử dụng phương pháp chọn đội. Nguồn: Parks et et al. 32

![Image](output_content/DMLS_artifacts/image_000098_687bce926aec9d8a3d0c9e9d93aed80caf6faecefc4e801d46fce4cad5a12465.png)

## Bandits

Đối với những người chưa quen, thuật toán bandit có nguồn gốc từ cờ bạc. Một sòng bạc có nhiều máy đánh bạc với các khoản thanh toán khác nhau. Một máy đánh bạc còn được gọi là bandit một tay (one-armed bandit), do đó có tên gọi này. Bạn không biết máy đánh bạc nào cho khoản thanh toán cao nhất. Bạn có thể thử nghiệm theo thời gian để tìm ra máy đánh bạc tốt nhất trong khi tối đa hóa khoản thanh toán của mình. Bandits nhiều tay (Multi-armed bandits) là các thuật toán cho phép bạn cân bằng giữa khai thác (chọn máy đánh bạc đã trả nhiều nhất trong quá khứ) và khám phá (chọn các máy đánh bạc khác có thể trả nhiều hơn nữa).

31 Olivier Chapelle, Thorsten Joachims, Filip Radlinski, và Yisong Yue, 'Large-Scale Validation and Analysis of Interleaved Search Evaluation, ' ACM Transactions on Information Systems 30, số 1 (tháng 2 năm 2012): 6, https://oreil.ly/lccvK .

32 Parks et al., 'Innovating Faster on Personalization Algorithms.'

Tính đến thời điểm hiện tại, phương pháp tiêu chuẩn để kiểm thử mô hình trong sản xuất là kiểm thử A/B. Với kiểm thử A/B, bạn ngẫu nhiên định tuyến lưu lượng truy cập đến từng mô hình để dự đoán và đo lường vào cuối thử nghiệm xem mô hình nào hoạt động tốt hơn. Kiểm thử A/B là không trạng thái: bạn có thể định tuyến lưu lượng truy cập đến từng mô hình mà không cần biết về hiệu suất hiện tại của chúng. Bạn có thể thực hiện kiểm thử A/B ngay cả với dự đoán hàng loạt.

Khi bạn có nhiều mô hình để đánh giá, mỗi mô hình có thể được coi là một máy đánh bạc mà bạn không biết khoản thanh toán (tức là độ chính xác dự đoán) của nó. Bandits cho phép bạn xác định cách định tuyến lưu lượng truy cập đến từng mô hình để dự đoán nhằm xác định mô hình tốt nhất đồng thời tối đa hóa độ chính xác dự đoán cho người dùng của bạn. Bandit là có trạng thái: trước khi định tuyến một yêu cầu đến một mô hình, bạn cần tính toán hiệu suất hiện tại của tất cả các mô hình. Điều này đòi hỏi ba điều:

-   Mô hình của bạn phải có khả năng đưa ra dự đoán trực tuyến.
-   Tốt nhất là vòng phản hồi ngắn: bạn cần nhận được phản hồi về việc một dự đoán có tốt hay không. Điều này thường đúng đối với các tác vụ mà nhãn có thể được xác định từ phản hồi của người dùng, như trong các đề xuất—nếu người dùng nhấp vào một đề xuất, nó được suy ra là tốt. Nếu các vòng phản hồi ngắn, bạn có thể cập nhật nhanh chóng khoản thanh toán của từng mô hình.
-   Một cơ chế để thu thập phản hồi, tính toán và theo dõi hiệu suất của từng mô hình, và định tuyến các yêu cầu dự đoán đến các mô hình khác nhau dựa trên hiệu suất hiện tại của chúng.

Bandits được nghiên cứu kỹ lưỡng trong giới học thuật và đã được chứng minh là hiệu quả hơn nhiều về dữ liệu so với kiểm thử A/B (trong nhiều trường hợp, bandits thậm chí còn tối ưu). Bandits yêu cầu ít dữ liệu hơn để xác định mô hình nào là tốt nhất và đồng thời giảm chi phí cơ hội vì chúng định tuyến lưu lượng truy cập đến mô hình tốt hơn nhanh hơn. Xem các cuộc thảo luận về bandits tại LinkedIn, Netflix, Facebook, và Dropbox, Zillow, và Stitch Fix. Để có một cái nhìn lý thuyết hơn, xem Chương 2 của Reinforcement Learning (Sutton và Barto 2020).

Trong một thử nghiệm của Greg Rafferty của Google, kiểm thử A/B yêu cầu hơn 630.000 mẫu để đạt được khoảng tin cậy 95%, trong khi một thuật toán bandit đơn giản (Thompson Sampling) xác định rằng một mô hình tốt hơn 5% so với mô hình khác với ít hơn 12.000 mẫu. 33

Tuy nhiên, bandits khó triển khai hơn nhiều so với kiểm thử A/B vì nó yêu cầu tính toán và theo dõi các khoản thanh toán của mô hình. Do đó, các thuật toán bandit không được sử dụng rộng rãi trong ngành ngoài một số công ty công nghệ lớn.

33 Greg Rafferty, ' A/B Testing-Is There a Better Way? An Exploration of Multi-Armed Bandits, ' Towards Data Science , January 22, 2020, https://oreil.ly/MsaAK .

## Thuật toán Bandit

Nhiều giải pháp cho vấn đề bandit nhiều tay có thể được sử dụng ở đây. Thuật toán đơn giản nhất để khám phá là ε-greedy. Đối với một tỷ lệ thời gian nhất định, ví dụ 90% thời gian hoặc ε = 0.9, bạn định tuyến lưu lượng truy cập đến mô hình hiện đang hoạt động tốt nhất, và trong 10% thời gian còn lại, bạn định tuyến lưu lượng truy cập đến một mô hình ngẫu nhiên. Điều này có nghĩa là đối với mỗi dự đoán mà hệ thống của bạn tạo ra, 90% trong số đó đến từ mô hình tốt nhất tại thời điểm đó.

Hai trong số các thuật toán khám phá phổ biến nhất là Thompson Sampling và Upper Confidence Bound (UCB). Thompson Sampling chọn một mô hình với xác suất mô hình đó là tối ưu dựa trên kiến thức hiện tại. 34 Trong trường hợp của chúng ta, điều này có nghĩa là thuật toán chọn mô hình dựa trên xác suất nó có giá trị cao hơn (hiệu suất tốt hơn) so với tất cả các mô hình khác. Mặt khác, UCB chọn mục có giới hạn tin cậy trên cao nhất. 35 Chúng ta nói rằng UCB thực hiện tính lạc quan khi đối mặt với sự không chắc chắn, nó cung cấp một 'phần thưởng không chắc chắn', còn được gọi là 'phần thưởng khám phá', cho những mục mà nó không chắc chắn.

## Contextual bandits như một chiến lược khám phá

Nếu bandits để đánh giá mô hình là để xác định khoản thanh toán (tức là độ chính xác dự đoán) của mỗi mô hình, thì contextual bandits là để xác định khoản thanh toán của mỗi hành động. Trong trường hợp đề xuất/quảng cáo, một hành động là một mục/quảng cáo để hiển thị cho người dùng, và khoản thanh toán là khả năng người dùng sẽ nhấp vào nó. Contextual bandits, giống như các bandits khác, là một kỹ thuật tuyệt vời để cải thiện hiệu quả dữ liệu của mô hình của bạn.

![Image](output_content/DMLS_artifacts/image_000099_12f91ca88c3fb8d9f2bee326b71f33117a20f8d62d4dda233760ec905ed41685.png)

Một số người cũng gọi bandits để đánh giá mô hình là 'contextual bandits.' Điều này làm cho các cuộc trò chuyện trở nên khó hiểu, vì vậy trong cuốn sách này, 'contextual bandits' đề cập đến các chiến lược khám phá để xác định khoản thanh toán của các dự đoán.

Hãy tưởng tượng bạn đang xây dựng một hệ thống đề xuất với 1.000 mục để đề xuất, điều này biến nó thành một vấn đề bandit 1.000 tay. Mỗi lần, bạn chỉ có thể đề xuất 10 mục liên quan nhất cho người dùng. Về thuật ngữ bandit, bạn sẽ phải chọn 10 tay tốt nhất. Các mục được hiển thị nhận được phản hồi từ người dùng, được suy ra qua việc người dùng có nhấp vào chúng hay không. Nhưng bạn sẽ không nhận được phản hồi về 990 mục còn lại. Đây được gọi là **vấn đề phản hồi một phần**, còn được gọi là **phản hồi bandit**. Bạn cũng có thể coi contextual bandits là một vấn đề phân loại với phản hồi bandit.

34 William R. Thompson, 'On the Likelihood that One Unknown Probability Exceeds Another in View of the Evidence of Two Samples,' Biometrika 25, số 3/4 (tháng 12 năm 1933): 285-94, https://oreil.ly/TH1HC .

35 Peter Auer, 'Using Confidence Bounds for Exploitation-Exploration Trade-offs, ' Journal of Machine Learning Research 3 (tháng 11 năm 2002): 397-422, https://oreil.ly/vp9mI .

Giả sử mỗi khi người dùng nhấp vào một mục, mục này nhận được 1 điểm giá trị. Khi một mục có 0 điểm giá trị, có thể là do mục đó chưa bao giờ được hiển thị cho người dùng, hoặc do nó đã được hiển thị nhưng không được nhấp vào. Bạn muốn hiển thị cho người dùng những mục có giá trị cao nhất đối với họ, nhưng nếu bạn cứ hiển thị cho người dùng chỉ những mục có nhiều điểm giá trị nhất, bạn sẽ tiếp tục đề xuất những mục phổ biến giống nhau, và những mục chưa bao giờ được hiển thị sẽ tiếp tục có 0 điểm giá trị.

Contextual bandits là các thuật toán giúp bạn cân bằng giữa việc hiển thị cho người dùng những mục họ sẽ thích và hiển thị những mục mà bạn muốn nhận phản hồi. 36 Đây là sự đánh đổi giữa khám phá và khai thác tương tự mà nhiều độc giả có thể đã gặp trong học tăng cường (reinforcement learning). Contextual bandits còn được gọi là các vấn đề học tăng cường 'một lần' (one-shot). 37 Trong học tăng cường, bạn có thể cần thực hiện một loạt hành động trước khi thấy phần thưởng. Trong contextual bandits, bạn có thể nhận được phản hồi bandit ngay lập tức sau một hành động—ví dụ, sau khi đề xuất một quảng cáo, bạn nhận được phản hồi về việc người dùng có nhấp vào đề xuất đó hay không.

Contextual bandits đã được nghiên cứu kỹ lưỡng và đã được chứng minh là cải thiện đáng kể hiệu suất của mô hình (xem báo cáo của Twitter và Google). Tuy nhiên, contextual bandits thậm chí còn khó triển khai hơn so với model bandits, vì chiến lược khám phá phụ thuộc vào kiến trúc của mô hình ML (ví dụ: liệu đó là cây quyết định hay mạng nơ-ron), điều này làm cho nó ít khái quát hóa được trên các trường hợp sử dụng. Độc giả quan tâm đến việc kết hợp contextual bandits với học sâu nên xem một bài báo tuyệt vời được viết bởi một nhóm tại Twitter: 'Deep Bayesian Bandits: Exploring in Online Personalized Recommendations' (Guo et al. 2020).

Trước khi kết thúc phần này, có một điểm tôi muốn nhấn mạnh. Chúng ta đã xem xét nhiều loại kiểm thử cho các mô hình ML. Tuy nhiên, điều quan trọng cần lưu ý là một pipeline đánh giá tốt không chỉ về **những kiểm thử nào cần chạy**, mà còn về **ai nên chạy những kiểm thử đó**. Trong ML, quá trình đánh giá thường do các nhà khoa học dữ liệu sở hữu—những người đã phát triển mô hình cũng chịu trách nhiệm đánh giá nó. Các nhà khoa học dữ liệu có xu hướng đánh giá mô hình mới của họ một cách ngẫu hứng bằng cách sử dụng các bộ kiểm thử mà họ thích. Thứ nhất, quá trình này bị ảnh hưởng bởi những thành kiến—các nhà khoa học dữ liệu có bối cảnh về mô hình của họ mà hầu hết người dùng không có, điều này có nghĩa là họ có thể sẽ không sử dụng mô hình này theo cách mà hầu hết người dùng của họ sẽ làm. Thứ hai, bản chất ngẫu hứng của quá trình có nghĩa

36 Lihong Li, Wei Chu, John Langford, và Robert E. Schapire, ' A Contextual-Bandit Approach to Personalized News Article Recommendation,' arXiv , February 28, 2010, https://oreil.ly/uaWHm .

37 Theo Wikipedia, multi-armed bandit là một vấn đề học tăng cường cổ điển minh họa tình thế tiến thoái lưỡng nan giữa khám phá và khai thác (s.v., 'Multi-armed bandit, ' https://oreil.ly/ySjwo ). Tên gọi này xuất phát từ việc tưởng tượng một người chơi cờ bạc đứng trước một dãy máy đánh bạc (đôi khi được gọi là 'one-armed bandits') phải quyết định chơi máy nào, chơi mỗi máy bao nhiêu lần và theo thứ tự nào, cũng như có nên tiếp tục với máy hiện tại hay thử một máy khác.

là kết quả có thể thay đổi. Một nhà khoa học dữ liệu có thể thực hiện một bộ kiểm thử và thấy rằng mô hình A tốt hơn mô hình B, trong khi một nhà khoa học dữ liệu khác có thể báo cáo khác.

Việc thiếu cách để đảm bảo chất lượng mô hình trong sản xuất đã dẫn đến nhiều mô hình thất bại sau khi được triển khai, điều này, đến lượt nó, làm tăng sự lo lắng của các nhà khoa học dữ liệu khi triển khai mô hình. Để giảm thiểu vấn đề này, điều quan trọng là mỗi nhóm phải vạch ra các pipeline rõ ràng về cách các mô hình nên được đánh giá: ví dụ, các kiểm thử cần chạy, thứ tự chúng nên chạy, các ngưỡng chúng phải vượt qua để được đưa lên giai đoạn tiếp theo. Tốt hơn nữa, các pipeline này nên được tự động hóa và khởi động bất cứ khi nào có bản cập nhật mô hình mới. Các kết quả nên được báo cáo và xem xét, tương tự như quy trình tích hợp liên tục/triển khai liên tục (CI/CD) trong kỹ thuật phần mềm truyền thống. Điều quan trọng là phải hiểu rằng một quy trình đánh giá tốt không chỉ liên quan đến việc chạy kiểm thử nào mà còn **ai nên chạy những kiểm thử đó**.

## Tóm tắt

Chương này đề cập đến một chủ đề mà tôi tin rằng là một trong những chủ đề thú vị nhất nhưng chưa được khám phá đầy đủ: cách liên tục cập nhật các mô hình của bạn trong sản xuất để thích ứng chúng với các phân phối dữ liệu đang thay đổi. Chúng ta đã thảo luận về bốn giai đoạn mà một công ty có thể trải qua trong quá trình hiện đại hóa cơ sở hạ tầng của họ cho học liên tục: từ giai đoạn thủ công, huấn luyện từ đầu đến học liên tục tự động, không trạng thái.

Sau đó, chúng ta đã xem xét câu hỏi ám ảnh các kỹ sư ML tại các công ty ở mọi quy mô, 'Tôi nên cập nhật mô hình của mình thường xuyên đến mức nào?' bằng cách khuyến khích họ xem xét giá trị của sự tươi mới của dữ liệu đối với các mô hình của họ và sự đánh đổi giữa lặp lại mô hình và lặp lại dữ liệu.

Tương tự như dự đoán trực tuyến được thảo luận trong Chương 7, học liên tục yêu cầu một cơ sở hạ tầng streaming trưởng thành. Phần huấn luyện của học liên tục có thể được thực hiện theo lô, nhưng phần đánh giá trực tuyến yêu cầu streaming. Nhiều kỹ sư lo lắng rằng streaming khó và tốn kém. Điều đó đúng ba năm trước, nhưng các công nghệ streaming đã trưởng thành đáng kể kể từ đó. Ngày càng có nhiều công ty cung cấp các giải pháp để giúp các công ty dễ dàng chuyển sang streaming hơn, bao gồm Spark Streaming, Snowflake Streaming, Materialize, Decodable, Vectorize, v.v.

Học liên tục là một vấn đề cụ thể của ML, nhưng nó phần lớn đòi hỏi một giải pháp cơ sở hạ tầng. Để có thể tăng tốc chu kỳ lặp và phát hiện lỗi trong các bản cập nhật mô hình mới một cách nhanh chóng, chúng ta cần thiết lập cơ sở hạ tầng của mình đúng cách. Điều này đòi hỏi nhóm khoa học dữ liệu/ML và nhóm nền tảng phải làm việc cùng nhau. Chúng ta sẽ thảo luận về cơ sở hạ tầng cho ML trong chương tiếp theo.

## CHƯƠNG 10 Cơ sở hạ tầng và Công cụ cho MLOps

Trong Chương 4 đến 6, chúng ta đã thảo luận về logic để phát triển các hệ thống ML. Trong Chương 7 đến 9, chúng ta đã thảo luận về những cân nhắc để triển khai, giám sát và cập nhật liên tục một hệ thống ML. Cho đến nay, chúng ta đã giả định rằng các nhà thực hành ML có quyền truy cập vào tất cả các công cụ và cơ sở hạ tầng mà họ cần để thực hiện logic đó và thực hiện những cân nhắc này. Tuy nhiên, giả định đó còn xa mới đúng. Nhiều nhà khoa học dữ liệu đã nói với tôi rằng họ biết những điều đúng đắn cần làm cho hệ thống ML của họ, nhưng họ không thể làm được vì cơ sở hạ tầng của họ không được thiết lập theo cách cho phép họ làm điều đó.

Các hệ thống ML rất phức tạp. Hệ thống càng phức tạp, nó càng có thể hưởng lợi từ cơ sở hạ tầng tốt. Cơ sở hạ tầng, khi được thiết lập đúng cách, có thể giúp tự động hóa các quy trình, giảm nhu cầu về kiến thức chuyên biệt và thời gian kỹ thuật. Điều này, đến lượt nó, có thể tăng tốc phát triển và phân phối các ứng dụng ML, giảm diện tích bề mặt cho lỗi, và cho phép các trường hợp sử dụng mới. Tuy nhiên, khi được thiết lập sai, cơ sở hạ tầng rất khó sử dụng và tốn kém để thay thế. Trong chương này, chúng ta sẽ thảo luận về cách thiết lập cơ sở hạ tầng đúng cách cho các hệ thống ML.

Trước khi đi sâu vào, điều quan trọng cần lưu ý là nhu cầu cơ sở hạ tầng của mỗi công ty là khác nhau. Cơ sở hạ tầng bạn cần phụ thuộc vào số lượng ứng dụng bạn phát triển và mức độ chuyên biệt của các ứng dụng đó. Ở một phía của phổ, bạn có các công ty sử dụng ML cho phân tích kinh doanh ngẫu hứng như để dự báo số lượng người dùng mới họ sẽ có vào năm tới để trình bày tại cuộc họp lập kế hoạch hàng quý của họ. Những công ty này có lẽ sẽ không cần đầu tư vào bất kỳ cơ sở hạ tầng nào—Jupyter Notebooks, Python và Pandas sẽ là những người bạn tốt nhất của họ. Nếu bạn chỉ có một trường hợp sử dụng ML đơn giản, chẳng hạn như một ứng dụng Android để phát hiện đối tượng để khoe với bạn bè, bạn có lẽ cũng sẽ không cần bất kỳ cơ sở hạ tầng nào—bạn chỉ cần một framework ML tương thích Android như TensorFlow Lite.

Ở phía kia của phổ, có những công ty làm việc trên các ứng dụng có yêu cầu độc đáo. Ví dụ, xe tự lái có yêu cầu độ chính xác và độ trễ độc đáo—thuật toán phải có khả năng phản hồi trong vòng mili giây và độ chính xác của nó phải gần như hoàn hảo vì một dự đoán sai có thể dẫn đến tai nạn nghiêm trọng. Tương tự, Google Search có yêu cầu về quy mô độc đáo vì hầu hết các công ty không xử lý 63.000 truy vấn tìm kiếm mỗi giây, tương đương với 234 triệu truy vấn tìm kiếm mỗi giờ, như Google. 1 Những công ty này có thể sẽ cần phát triển cơ sở hạ tầng chuyên biệt cao của riêng họ. Google đã phát triển một phần lớn cơ sở hạ tầng nội bộ của họ cho tìm kiếm; các công ty xe tự lái như Tesla và Waymo cũng vậy. 2 Việc một phần cơ sở hạ tầng chuyên biệt sau đó được công khai và được các công ty khác áp dụng là phổ biến. Ví dụ, Google đã mở rộng cơ sở hạ tầng đám mây nội bộ của họ ra công chúng, dẫn đến Google Cloud Platform.

Ở giữa phổ là phần lớn các công ty, những công ty sử dụng ML cho nhiều ứng dụng phổ biến—mô hình phát hiện gian lận, mô hình tối ưu hóa giá, mô hình dự đoán tỷ lệ rời bỏ, hệ thống đề xuất, v.v.—ở quy mô hợp lý. 'Quy mô hợp lý' đề cập đến các công ty làm việc với dữ liệu theo thứ tự gigabyte và terabyte, thay vì petabyte, mỗi ngày. Nhóm khoa học dữ liệu của họ có thể có từ 10 đến hàng trăm kỹ sư. 3 Danh mục này có thể bao gồm bất kỳ công ty nào từ một startup 20 người đến một công ty ở quy mô của Zillow, nhưng không ở quy mô FAAAM. 4 Ví dụ, trở lại năm 2018, Uber đã thêm hàng chục terabyte dữ liệu mỗi ngày vào data lake của họ, và tập dữ liệu lớn nhất của Zillow mang lại 2 terabyte dữ liệu chưa nén mỗi ngày. 5 Ngược lại, ngay cả vào năm 2014, Facebook đã tạo ra 4 petabyte dữ liệu mỗi ngày. 6

1 Kunal Shah, 'This Is What Makes SEO Important for Every Business,' Entrepreneur India , May 11, 2020, https://oreil.ly/teQlX .

2 Để có cái nhìn thoáng qua về cơ sở hạ tầng tính toán của Tesla cho ML, tôi đặc biệt khuyên bạn nên xem lại bản ghi của Tesla AI Day 2021 trên YouTube.

3 Định nghĩa về 'quy mô hợp lý' được lấy cảm hứng từ Jacopo Tagliabue trong bài báo của ông 'You Do Not Need a Bigger Boat: Recommendations at Reasonable Scale in a (Mostly) Serverless and Open Stack, ' arXiv , July 15, 2021, https://oreil.ly/YNRZQ . Để thảo luận thêm về quy mô hợp lý, xem 'ML and MLOps at a Reasonable Scale' của Ciro Greco (tháng 10 năm 2021).

4 FAAAM là viết tắt của Facebook, Apple, Amazon, Alphabet, Microsoft.

5 Reza Shiftehfar, 'Uber's Big Data Platform: 100+ Petabytes with Minute Latency, ' Uber Engineering , October 17, 2018, https://oreil.ly/6Ykd3 ; Kaushik Krishnamurthi, 'Building a Big Data Pipeline to Process Clickstream Data,' Zillow, April 6, 2018, https://oreil.ly/SGmNe .

6 Nathan Bronson và Janet Wiener, 'Facebook's Top Open Data Problems,' Meta, October 21, 2014, https://oreil.ly/p6QjX .

Các công ty ở giữa phổ có thể sẽ hưởng lợi từ cơ sở hạ tầng ML tổng quát đang ngày càng được tiêu chuẩn hóa (xem Hình 10-1). Trong cuốn sách này, chúng ta sẽ tập trung vào cơ sở hạ tầng cho phần lớn các ứng dụng ML ở quy mô hợp lý.

Hình 10-1. Yêu cầu về cơ sở hạ tầng cho các công ty ở các quy mô sản xuất khác nhau

![Image](output_content/DMLS_artifacts/image_000100_9f3786c9e889ebe756bc597474f02b67e9bc13f57c28b31c71c6967f921027f2.png)

Để thiết lập cơ sở hạ tầng phù hợp với nhu cầu của bạn, điều quan trọng là phải hiểu chính xác cơ sở hạ tầng có nghĩa là gì và bao gồm những gì. Theo Wikipedia, trong thế giới vật chất, 'cơ sở hạ tầng là tập hợp các cơ sở và hệ thống cơ bản hỗ trợ chức năng bền vững của các hộ gia đình và doanh nghiệp.' 7 Trong thế giới ML, cơ sở hạ tầng là tập hợp các cơ sở cơ bản hỗ trợ phát triển và duy trì các hệ thống ML. Điều gì nên được coi là 'cơ sở cơ bản' thay đổi rất nhiều từ công ty này sang công ty khác, như đã thảo luận ở đầu chương này. Trong phần này, chúng ta sẽ xem xét bốn lớp sau:

**Lưu trữ và tính toán**

Lớp lưu trữ là nơi dữ liệu được thu thập và lưu trữ. Lớp tính toán cung cấp tài nguyên tính toán cần thiết để chạy các tác vụ ML của bạn như huấn luyện một mô hình, tính toán đặc trưng, tạo đặc trưng, v.v.

**Quản lý tài nguyên**

Quản lý tài nguyên bao gồm các công cụ để lập lịch và điều phối các tác vụ của bạn nhằm tận dụng tối đa các tài nguyên tính toán có sẵn của bạn. Ví dụ về các công cụ trong danh mục này bao gồm Airflow, Kubeflow và Metaflow.

7 Wikipedia, s.v. 'Infrastructure, ' https://oreil.ly/YaIk8 .

**Nền tảng ML**

Cung cấp các công cụ hỗ trợ phát triển các ứng dụng ML như kho mô hình, kho đặc trưng và công cụ giám sát. Ví dụ về các công cụ trong danh mục này bao gồm SageMaker và MLflow.

**Môi trường phát triển**

Đây thường được gọi là môi trường dev; là nơi mã được viết và các thử nghiệm được chạy. Mã cần được quản lý phiên bản và kiểm thử. Các thử nghiệm cần được theo dõi.

Bốn lớp khác nhau này được thể hiện trong Hình 10-2. Dữ liệu và tính toán là những tài nguyên thiết yếu cần thiết cho bất kỳ dự án ML nào, và do đó, lớp lưu trữ và tính toán tạo thành nền tảng cơ sở hạ tầng cho bất kỳ công ty nào muốn áp dụng ML. Lớp này cũng là lớp trừu tượng nhất đối với một nhà khoa học dữ liệu. Chúng ta sẽ thảo luận về lớp này trước vì những tài nguyên này dễ giải thích nhất.

Hình 10-2. Các lớp cơ sở hạ tầng khác nhau cho ML

![Image](output_content/DMLS_artifacts/image_000101_68ac19005fdaa2ce3c48dabe66774f9a0b284b9cec358373597b1404240825a4.png)

Môi trường dev là nơi các kỹ sư ML phải tương tác hàng ngày, và do đó, nó ít trừu tượng nhất đối với họ. Chúng ta sẽ thảo luận về danh mục này tiếp theo, sau đó chúng ta sẽ thảo luận về quản lý tài nguyên, một chủ đề gây tranh cãi giữa các nhà khoa học dữ liệu—mọi người vẫn đang tranh luận liệu một nhà khoa học dữ liệu có cần biết về lớp này hay không. Vì 'nền tảng ML' là một khái niệm tương đối mới với các thành phần khác nhau của nó vẫn đang phát triển, chúng ta sẽ thảo luận về danh mục này cuối cùng, sau khi chúng ta đã quen thuộc với tất cả các danh mục khác. Một nền tảng ML đòi hỏi công ty phải đầu tư ban đầu, nhưng nếu được thực hiện đúng cách, nó có thể làm cho cuộc sống của các nhà khoa học dữ liệu trong các trường hợp sử dụng kinh doanh tại công ty đó dễ dàng hơn rất nhiều.

Ngay cả khi hai công ty có nhu cầu cơ sở hạ tầng chính xác giống nhau, cơ sở hạ tầng cuối cùng của họ có thể trông khác nhau tùy thuộc vào cách tiếp cận của họ đối với quyết định xây dựng so với mua—tức là, những gì họ muốn xây dựng nội bộ so với những gì họ muốn thuê ngoài từ các công ty khác. Chúng ta sẽ thảo luận về các quyết định xây dựng so với mua trong phần cuối của chương này, nơi chúng ta cũng sẽ thảo luận về hy vọng về các trừu tượng hóa được tiêu chuẩn hóa và thống nhất cho cơ sở hạ tầng ML.

Hãy cùng đi sâu vào!

## Lưu trữ và Tính toán

Các hệ thống ML làm việc với rất nhiều dữ liệu, và dữ liệu này cần được lưu trữ ở đâu đó. Lớp lưu trữ là nơi dữ liệu được thu thập và lưu trữ. Ở dạng đơn giản nhất, lớp lưu trữ có thể là một đĩa cứng (HDD) hoặc một đĩa thể rắn (SSD). Lớp lưu trữ có thể ở một nơi, ví dụ, bạn có thể có tất cả dữ liệu của mình trong Amazon S3 hoặc trong Snowflake, hoặc trải rộng trên nhiều vị trí. 8 Lớp lưu trữ của bạn có thể là tại chỗ trong trung tâm dữ liệu riêng hoặc trên đám mây. Trong quá khứ, các công ty có thể đã cố gắng tự quản lý lớp lưu trữ của riêng mình. Tuy nhiên, trong thập kỷ qua, lớp lưu trữ đã phần lớn trở thành hàng hóa và được chuyển lên đám mây. Lưu trữ dữ liệu đã trở nên rất rẻ đến nỗi hầu hết các công ty chỉ lưu trữ tất cả dữ liệu họ có mà không tốn chi phí. 9 Chúng ta đã đề cập sâu về lớp dữ liệu trong Chương 3, vì vậy trong chương này, chúng ta sẽ tập trung vào lớp tính toán.

Lớp tính toán đề cập đến tất cả các tài nguyên tính toán mà một công ty có quyền truy cập và cơ chế để xác định cách các tài nguyên này có thể được sử dụng. Lượng tài nguyên tính toán có sẵn xác định khả năng mở rộng của các tác vụ của bạn. Bạn có thể coi lớp tính toán như động cơ để thực thi các công việc của bạn. Ở dạng đơn giản nhất, lớp tính toán có thể chỉ là một lõi CPU hoặc một lõi GPU duy nhất thực hiện tất cả các phép tính của bạn. Dạng phổ biến nhất của nó là tính toán đám mây được quản lý bởi một nhà cung cấp đám mây như AWS Elastic Compute Cloud (EC2) hoặc GCP.

Lớp tính toán thường có thể được chia thành các đơn vị tính toán nhỏ hơn để sử dụng đồng thời. Ví dụ, một lõi CPU có thể hỗ trợ hai luồng đồng thời; mỗi luồng được sử dụng làm một đơn vị tính toán để thực thi công việc riêng của nó. Hoặc nhiều lõi CPU có thể được kết hợp với nhau để tạo thành một đơn vị tính toán lớn hơn để thực thi một công việc lớn hơn. Một đơn vị tính toán có thể được tạo ra cho một công việc cụ thể ngắn hạn như AWS Step Function hoặc GCP Cloud Run—đơn vị sẽ bị loại bỏ sau khi công việc kết thúc. Một đơn vị tính toán cũng có thể được tạo ra để 'vĩnh viễn' hơn, tức là không bị ràng buộc với một công việc, giống như một máy ảo. Một đơn vị tính toán vĩnh viễn hơn đôi khi được gọi là 'instance'.

8 Tôi đã thấy một công ty có dữ liệu trải rộng trên Amazon Redshift và GCP BigQuery, và các kỹ sư của họ không hài lòng lắm về điều đó.

9 Chúng tôi chỉ thảo luận về lưu trữ dữ liệu ở đây vì chúng tôi đã thảo luận về các hệ thống dữ liệu trong Chương 2.

Tuy nhiên, lớp tính toán không phải lúc nào cũng sử dụng luồng hoặc lõi làm đơn vị tính toán. Có những lớp tính toán trừu tượng hóa khái niệm về lõi và sử dụng các đơn vị tính toán khác. Ví dụ, các công cụ tính toán như Spark và Ray sử dụng 'công việc' làm đơn vị của chúng, và Kubernetes sử dụng 'pod', một trình bao bọc xung quanh các container, làm đơn vị triển khai nhỏ nhất của nó. Mặc dù bạn có thể có nhiều container trong một pod, bạn không thể độc lập khởi động hoặc dừng các container khác nhau trong cùng một pod.

Để thực hiện một công việc, trước tiên bạn cần tải dữ liệu cần thiết vào bộ nhớ của đơn vị tính toán, sau đó thực hiện các phép toán cần thiết—cộng, nhân, chia, tích chập, v.v.—trên dữ liệu đó. Ví dụ, để cộng hai mảng, bạn sẽ cần tải hai mảng này vào bộ nhớ, sau đó thực hiện phép cộng trên hai mảng. Nếu đơn vị tính toán không có đủ bộ nhớ để tải hai mảng này, phép toán sẽ không thể thực hiện được nếu không có thuật toán xử lý tính toán thiếu bộ nhớ. Do đó, một đơn vị tính toán chủ yếu được đặc trưng bởi hai chỉ số: dung lượng bộ nhớ và tốc độ thực hiện phép toán.

Chỉ số bộ nhớ có thể được chỉ định bằng các đơn vị như GB, và nói chung là dễ đánh giá: một đơn vị tính toán với 8 GB bộ nhớ có thể xử lý nhiều dữ liệu hơn trong bộ nhớ so với một đơn vị tính toán chỉ có 2 GB, và nó thường đắt hơn. 10 Một số công ty không chỉ quan tâm đến dung lượng bộ nhớ của một đơn vị tính toán mà còn quan tâm đến tốc độ tải dữ liệu vào và ra khỏi bộ nhớ, vì vậy một số nhà cung cấp đám mây quảng cáo các instance của họ có 'băng thông bộ nhớ cao' hoặc chỉ định băng thông I/O của các instance của họ.

Tốc độ hoạt động gây nhiều tranh cãi hơn. Chỉ số phổ biến nhất là FLOPS—số phép toán dấu phẩy động mỗi giây. Đúng như tên gọi, chỉ số này biểu thị số phép toán dấu phẩy động mà một đơn vị tính toán có thể chạy mỗi giây. Bạn có thể thấy một nhà cung cấp phần cứng quảng cáo rằng GPU hoặc TPU hoặc IPU (đơn vị xử lý thông minh) của họ có teraFLOPS (một nghìn tỷ FLOPS) hoặc một số lượng FLOPS khổng lồ khác.

Tuy nhiên, chỉ số này gây tranh cãi vì, thứ nhất, các công ty đo lường chỉ số này có thể có những ý tưởng khác nhau về những gì được tính là một phép toán. Ví dụ, nếu một máy kết hợp hai phép toán thành một và thực hiện phép toán kết hợp này, 11 điều này được tính là một phép toán hay hai? Thứ hai, chỉ vì một đơn vị tính toán có khả năng thực hiện một nghìn tỷ FLOPS không có nghĩa là bạn sẽ có thể thực hiện công việc của mình ở tốc độ một nghìn tỷ FLOPS. Tỷ lệ số FLOPS mà một công việc có thể chạy so với số FLOPS mà một đơn vị tính toán có khả năng xử lý được gọi là **mức sử dụng** (utilization). 12 Nếu một instance

10 Tại thời điểm viết cuốn sách này, một tác vụ ML thường yêu cầu từ 4 GB đến 8 GB bộ nhớ; 16 GB bộ nhớ là đủ để xử lý hầu hết các tác vụ ML.

11 Xem hợp nhất hoạt động (operation fusion) trong phần 'Tối ưu hóa mô hình' trên trang 216.

12 'What Is FLOP/s and Is It a Good Measure of Performance?,' Stack Overflow, cập nhật lần cuối ngày 7 tháng 10 năm 2020, https://oreil.ly/M8jPP .

có khả năng thực hiện một triệu FLOP và công việc của bạn chạy với 0.3 triệu FLOPS, đó là tỷ lệ sử dụng 30%. Tất nhiên, bạn sẽ muốn có tỷ lệ sử dụng càng cao càng tốt. Tuy nhiên, gần như không thể đạt được tỷ lệ sử dụng 100%. Tùy thuộc vào phần cứng backend và ứng dụng, tỷ lệ sử dụng 50% có thể được coi là tốt hoặc xấu. Mức sử dụng cũng phụ thuộc vào tốc độ bạn có thể tải dữ liệu vào bộ nhớ để thực hiện các phép toán tiếp theo—do đó tầm quan trọng của băng thông I/O. 13

Khi đánh giá một đơn vị tính toán mới, điều quan trọng là phải đánh giá thời gian mà đơn vị tính toán này sẽ mất để thực hiện các tác vụ phổ biến. Ví dụ, MLPerf là một tiêu chuẩn phổ biến cho các nhà cung cấp phần cứng để đo lường hiệu suất phần cứng của họ bằng cách hiển thị thời gian phần cứng của họ sẽ mất để huấn luyện một mô hình ResNet-50 trên tập dữ liệu ImageNet hoặc sử dụng một mô hình BERT-large để tạo dự đoán cho tập dữ liệu SQuAD.

Vì việc suy nghĩ về FLOPS không thực sự hữu ích, để mọi việc dễ dàng hơn, khi đánh giá hiệu suất tính toán, nhiều người chỉ nhìn vào số lõi mà một đơn vị tính toán có. Vì vậy, bạn có thể sử dụng một instance với 4 lõi CPU và 8 GB bộ nhớ. Hãy nhớ rằng AWS sử dụng khái niệm vCPU, là viết tắt của virtual CPU và, đối với mục đích thực tế, có thể được coi là một nửa lõi vật lý. 14 Bạn có thể thấy số lượng lõi và bộ nhớ được cung cấp bởi một số instance AWS EC2 và GCP trong Hình 10-3.

Hình 10-3. Ví dụ về các instance GPU và TPU có sẵn trên AWS và GCP tính đến tháng 2 năm 2022. Nguồn: Ảnh chụp màn hình từ các trang web của AWS và GCP

![Image](output_content/DMLS_artifacts/image_000102_aa6c089974620fa154ee54dc05a4de6f97091904c23cf0859a83600834d4b00c.png)

13 Đối với độc giả quan tâm đến FLOPS và băng thông cũng như cách tối ưu hóa chúng cho các mô hình học sâu, tôi khuyên bạn nên đọc bài đăng 'Making Deep Learning Go Brrrr From First Principles' (He 2022).

14 Theo Amazon, 'Các instance EC2 hỗ trợ đa luồng, cho phép nhiều luồng chạy đồng thời trên một lõi CPU duy nhất. Mỗi luồng được biểu thị dưới dạng một CPU ảo (vCPU) trên instance. Một instance có số lượng lõi CPU mặc định, thay đổi tùy theo loại instance. Ví dụ, một loại instance m5.xlarge có hai lõi CPU và hai luồng trên mỗi lõi theo mặc định—tổng cộng bốn vCPU' ('Optimize CPU Options,' Amazon Web Services, truy cập lần cuối vào tháng 4 năm 2020, https://oreil.ly/eeOtd ).

## Đám mây công cộng so với Trung tâm dữ liệu riêng

Giống như lưu trữ dữ liệu, lớp tính toán phần lớn đã trở thành hàng hóa. Điều này có nghĩa là thay vì tự thiết lập các trung tâm dữ liệu riêng để lưu trữ và tính toán, các công ty có thể trả tiền cho các nhà cung cấp đám mây như AWS và Azure cho chính xác lượng tài nguyên tính toán mà họ sử dụng. Tính toán đám mây giúp các công ty bắt đầu xây dựng cực kỳ dễ dàng mà không phải lo lắng về lớp tính toán. Điều này đặc biệt hấp dẫn đối với các công ty có khối lượng công việc thay đổi. Hãy tưởng tượng nếu khối lượng công việc của bạn cần 1.000 lõi CPU một ngày trong năm và chỉ 10 lõi CPU trong những ngày còn lại của năm. Nếu bạn xây dựng các trung tâm dữ liệu riêng của mình, bạn sẽ cần phải trả tiền cho 1.000 lõi CPU ngay từ đầu. Với tính toán đám mây, bạn chỉ cần trả tiền cho 1.000 lõi CPU một ngày trong năm và 10 lõi CPU trong những ngày còn lại của năm. Thật tiện lợi khi có thể chỉ cần thêm tài nguyên tính toán hoặc tắt các instance khi cần—hầu hết các nhà cung cấp đám mây thậm chí còn tự động làm điều đó cho bạn—giảm gánh nặng hoạt động kỹ thuật. Điều này đặc biệt hữu ích trong ML vì khối lượng công việc khoa học dữ liệu thường bùng nổ. Các nhà khoa học dữ liệu có xu hướng chạy nhiều thử nghiệm trong vài tuần trong quá trình phát triển, điều này đòi hỏi một lượng lớn sức mạnh tính toán. Sau đó, trong quá trình sản xuất, khối lượng công việc ổn định hơn.

Hãy nhớ rằng tính toán đám mây có tính đàn hồi nhưng không phải là phép thuật. Nó không thực sự có tài nguyên tính toán vô hạn. Hầu hết các nhà cung cấp đám mây đều đặt ra giới hạn về tài nguyên tính toán mà bạn có thể sử dụng tại một thời điểm. Một số, nhưng không phải tất cả, các giới hạn này có thể được nâng lên thông qua các yêu cầu. Ví dụ, tại thời điểm viết cuốn sách này, instance lớn nhất của AWS EC2 là X1e với 128 vCPU và gần 4 TB bộ nhớ. 15 Có nhiều tài nguyên tính toán không có nghĩa là luôn dễ dàng sử dụng chúng, đặc biệt nếu bạn phải làm việc với các spot instance để tiết kiệm chi phí. 16

Do tính đàn hồi và dễ sử dụng của đám mây, ngày càng nhiều công ty chọn trả tiền cho đám mây thay vì xây dựng và duy trì lớp lưu trữ và tính toán của riêng họ. Nghiên cứu của Synergy Research Group cho thấy rằng vào năm 2020, 'chi tiêu của doanh nghiệp cho các dịch vụ cơ sở hạ tầng đám mây [tăng] 35% để đạt gần 130 tỷ đô la' trong khi 'chi tiêu của doanh nghiệp cho [các trung tâm dữ liệu] giảm 6% xuống dưới 90 tỷ đô la,' 17 như được thể hiện trong Hình 10-4.

15 Chi phí 26,688$/giờ.

16 Các instance theo yêu cầu (on-demand instances) là các instance có sẵn khi bạn yêu cầu chúng. Các spot instance là các instance có sẵn khi không ai khác sử dụng chúng. Các nhà cung cấp đám mây có xu hướng cung cấp spot instance với mức chiết khấu so với on-demand instance.

17 Synergy Research Group, '2020-The Year That Cloud Service Revenues Finally Dwarfed Enterprise Spending on Data Centers, ' March 18, 2021, https://oreil.ly/uPx94 .

Hình 10-4. Năm 2020, chi tiêu của doanh nghiệp cho các dịch vụ cơ sở hạ tầng đám mây tăng 35% trong khi chi tiêu cho các trung tâm dữ liệu giảm 6%. Nguồn: Chuyển thể từ một hình ảnh của Synergy Research Group

![Image](output_content/DMLS_artifacts/image_000103_2b7de1155fa85d91436d5a26206939afd541037253a9e12ad45c57396512142b.png)

Mặc dù việc bắt đầu với đám mây dễ dàng, việc rời khỏi đám mây lại khó khăn. Việc hồi hương đám mây đòi hỏi một khoản đầu tư ban đầu không nhỏ cả về hàng hóa và

Sarah Wang và Martin Casado, 'The Cost of Cloud, a Trillion Dollar Paradox, ' a16z, https://oreil.ly/3nWU3 .

18 19 Wang và Casado, 'The Cost of Cloud.'

nỗ lực kỹ thuật. Ngày càng có nhiều công ty áp dụng phương pháp tiếp cận lai: giữ phần lớn khối lượng công việc của họ trên đám mây nhưng dần dần tăng cường đầu tư vào các trung tâm dữ liệu.

## Về chiến lược đa đám mây (Multicloud Strategy)

Một cách khác để các công ty giảm sự phụ thuộc vào bất kỳ nhà cung cấp đám mây đơn lẻ nào là theo chiến lược đa đám mây: phân tán khối lượng công việc của họ trên nhiều nhà cung cấp đám mây. 20 Điều này cho phép các công ty kiến trúc hóa hệ thống của họ để chúng có thể tương thích với nhiều đám mây, cho phép họ tận dụng các công nghệ tốt nhất và hiệu quả chi phí nhất hiện có thay vì bị mắc kẹt với các dịch vụ do một nhà cung cấp đám mây duy nhất cung cấp, một tình huống được gọi là **khóa nhà cung cấp** (vendor lock-in). Một nghiên cứu năm 2019 của Gartner cho thấy 81% tổ chức đang làm việc với hai hoặc nhiều nhà cung cấp đám mây công cộng. 21 Một mô hình phổ biến mà tôi đã thấy đối với khối lượng công việc ML là thực hiện huấn luyện trên GCP hoặc Azure, và triển khai trên AWS.

Chiến lược đa đám mây thường không xảy ra do lựa chọn. Như Josh Wills, một trong những người đánh giá đầu tiên của chúng tôi, đã nói: 'Không ai tỉnh táo lại có ý định sử dụng đa đám mây.' Việc di chuyển dữ liệu và điều phối khối lượng công việc giữa các đám mây cực kỳ khó khăn.

Thông thường, đa đám mây xảy ra đơn giản vì các bộ phận khác nhau trong tổ chức hoạt động độc lập, và mỗi bộ phận đưa ra quyết định đám mây của riêng họ. Nó cũng có thể xảy ra sau một vụ mua lại—nhóm được mua lại đã sử dụng một đám mây khác với tổ chức chủ, và việc di chuyển chưa diễn ra.

Trong công việc của tôi, tôi đã thấy đa đám mây xảy ra do các khoản đầu tư chiến lược. Microsoft và Google là những nhà đầu tư lớn vào hệ sinh thái startup, và một số công ty mà tôi làm việc đã từng sử dụng AWS đã chuyển sang Azure/GCP sau khi Microsoft/Google đầu tư vào họ.

## Môi trường phát triển

Môi trường dev là nơi các kỹ sư ML viết mã, chạy thử nghiệm và tương tác với môi trường sản xuất nơi các mô hình vô địch được triển khai và các mô hình thử thách được đánh giá. Môi trường dev bao gồm các thành phần sau: IDE (môi trường phát triển tích hợp), quản lý phiên bản và CI/CD.

Nếu bạn là một nhà khoa học dữ liệu hoặc kỹ sư ML viết mã hàng ngày, bạn có lẽ rất quen thuộc với tất cả các công cụ này và có thể tự hỏi có gì để nói về chúng. Theo kinh nghiệm của tôi, ngoài một số ít công ty công nghệ, môi trường dev bị đánh giá thấp và thiếu đầu tư nghiêm trọng ở hầu hết các công ty. Theo Ville Tuulos trong cuốn sách *Effective Data Science Infrastructure* của ông, 'bạn sẽ ngạc nhiên khi biết có bao nhiêu công ty có cơ sở hạ tầng sản xuất được tinh chỉnh, có thể mở rộng nhưng câu hỏi về cách mã được phát triển, gỡ lỗi và kiểm thử ngay từ đầu lại được giải quyết một cách ngẫu hứng.' 22

Ông gợi ý rằng 'nếu bạn có thời gian để thiết lập chỉ một phần cơ sở hạ tầng tốt, hãy biến nó thành môi trường phát triển cho các nhà khoa học dữ liệu.' Bởi vì môi trường dev là nơi các kỹ sư làm việc, những cải tiến trong môi trường dev trực tiếp chuyển thành những cải tiến về năng suất kỹ thuật.

Trong phần này, trước tiên chúng ta sẽ đề cập đến các thành phần khác nhau của môi trường dev, sau đó chúng ta sẽ thảo luận về việc tiêu chuẩn hóa môi trường dev trước khi thảo luận về cách đưa các thay đổi của bạn từ môi trường dev sang môi trường sản xuất bằng container.

## Thiết lập môi trường Dev

20 Laurence Goasduff, 'Why Organizations Choose a Multicloud Strategy,' Gartner, May 7, 2019, https://oreil.ly/ZiqzQ .

21 Goasduff, 'Why Organizations Choose a Multicloud Strategy.'

22 Ville Tuulos, *Effective Data Science Infrastructure* (New York: Manning Publications, 2021), 14.