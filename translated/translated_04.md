| Dữ liệu có cấu trúc                             | Dữ liệu phi cấu trúc                                                                                                 |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Lược đồ được định nghĩa rõ ràng             | Dữ liệu không nhất thiết phải tuân theo một lược đồ                                                                    |
| Dễ dàng tìm kiếm và phân tích               | Tốc độ đến nhanh                                                                                                        |
| Chỉ có thể xử lý dữ liệu với một lược đồ cụ thể | Có thể xử lý dữ liệu từ bất kỳ nguồn nào                                                                                |
| Thay đổi lược đồ sẽ gây ra nhiều rắc rối    | Không cần lo lắng về thay đổi lược đồ (tuy nhiên), vì sự lo lắng được chuyển sang các ứng dụng hạ nguồn sử dụng dữ liệu này |
| Lưu trữ trong kho dữ liệu                   | Lưu trữ trong hồ dữ liệu                                                                                               |

## Các Công cụ Lưu trữ và Xử lý Dữ liệu

Định dạng dữ liệu và mô hình dữ liệu xác định giao diện để người dùng có thể lưu trữ và truy xuất dữ liệu. Các công cụ lưu trữ, còn được gọi là cơ sở dữ liệu, là cách triển khai việc dữ liệu được lưu trữ và truy xuất trên máy móc. Việc hiểu các loại cơ sở dữ liệu khác nhau là hữu ích vì nhóm của bạn hoặc nhóm liền kề của bạn có thể cần chọn một cơ sở dữ liệu phù hợp cho ứng dụng của bạn.

Thông thường, có hai loại khối lượng công việc mà các cơ sở dữ liệu được tối ưu hóa cho: xử lý giao dịch và xử lý phân tích, và có một sự khác biệt lớn giữa chúng, mà chúng ta sẽ đề cập trong phần này. Sau đó, chúng ta sẽ tìm hiểu những điều cơ bản về quy trình ETL (trích xuất, chuyển đổi, tải) mà bạn chắc chắn sẽ gặp khi xây dựng một hệ thống ML trong môi trường sản xuất.

## Xử lý Giao dịch và Phân tích

Theo truyền thống, một giao dịch đề cập đến hành động mua hoặc bán một thứ gì đó. Trong thế giới kỹ thuật số, một giao dịch đề cập đến bất kỳ loại hành động nào: đăng tweet, đặt xe thông qua dịch vụ chia sẻ chuyến đi, tải lên một mô hình mới, xem video YouTube, v.v. Mặc dù các giao dịch khác nhau này liên quan đến các loại dữ liệu khác nhau, nhưng cách chúng được xử lý tương tự nhau trên các ứng dụng. Các giao dịch được chèn khi chúng được tạo ra, và đôi khi được cập nhật khi có gì đó thay đổi, hoặc bị xóa khi không còn cần thiết nữa. 19 Loại xử lý này được gọi là xử lý giao dịch trực tuyến (OLTP).

Vì những giao dịch này thường liên quan đến người dùng, chúng cần được xử lý nhanh (độ trễ thấp) để không làm người dùng phải chờ đợi. Phương pháp xử lý cần có tính sẵn sàng cao – nghĩa là hệ thống xử lý cần phải luôn sẵn sàng bất cứ khi nào người dùng muốn thực hiện một giao dịch. Nếu hệ thống của bạn không thể xử lý một giao dịch, giao dịch đó sẽ không được thực hiện.

Cơ sở dữ liệu giao dịch được thiết kế để xử lý các giao dịch trực tuyến và đáp ứng các yêu cầu về độ trễ thấp, tính sẵn sàng cao. Khi mọi người nghe nói đến cơ sở dữ liệu giao dịch, họ thường nghĩ đến ACID (tính nguyên tử, tính nhất quán, tính độc lập, tính bền vững). Dưới đây là định nghĩa của chúng cho những ai cần nhắc lại nhanh:

Tính nguyên tử (Atomicity)

Để đảm bảo rằng tất cả các bước trong một giao dịch đều được hoàn thành thành công như một nhóm. Nếu bất kỳ bước nào trong giao dịch thất bại, tất cả các bước khác cũng phải thất bại. Ví dụ, nếu thanh toán của người dùng thất bại, bạn sẽ không muốn vẫn chỉ định tài xế cho người dùng đó.

Tính nhất quán (Consistency)

Để đảm bảo rằng tất cả các giao dịch đến phải tuân thủ các quy tắc được định nghĩa trước. Ví dụ, một giao dịch phải được thực hiện bởi một người dùng hợp lệ.

Tính độc lập (Isolation)

Để đảm bảo rằng hai giao dịch xảy ra cùng lúc như thể chúng được tách biệt. Hai người dùng truy cập cùng một dữ liệu sẽ không thay đổi nó cùng một lúc. Ví dụ, bạn không muốn hai người dùng đặt cùng một tài xế cùng một lúc.

Tính bền vững (Durability)

Để đảm bảo rằng một khi giao dịch đã được cam kết, nó sẽ vẫn được cam kết ngay cả trong trường hợp hệ thống gặp sự cố. Ví dụ, sau khi bạn đã đặt một chuyến đi và điện thoại của bạn hết pin, bạn vẫn muốn chuyến đi của mình đến.

Tuy nhiên, cơ sở dữ liệu giao dịch không nhất thiết phải là ACID, và một số nhà phát triển thấy ACID quá hạn chế. Theo Martin Kleppmann, 'các hệ thống không đáp ứng tiêu chí ACID đôi khi được gọi là BASE, viết tắt của B asically A vailable (Sẵn sàng cơ bản), S oft state (Trạng thái mềm), và E ventual consistency (Tính nhất quán cuối cùng). Điều này thậm chí còn mơ hồ hơn định nghĩa về ACID.' 20

19 Đoạn văn này, cũng như nhiều phần của chương này, được lấy cảm hứng từ cuốn Thiết kế ứng dụng dữ liệu chuyên sâu của Martin Kleppmann.

20 Kleppmann, Thiết kế ứng dụng dữ liệu chuyên sâu.

Bởi vì mỗi giao dịch thường được xử lý như một đơn vị riêng biệt với các giao dịch khác, các cơ sở dữ liệu giao dịch thường là theo hàng (row-major). Điều này cũng có nghĩa là các cơ sở dữ liệu giao dịch có thể không hiệu quả đối với các câu hỏi như 'Giá trung bình cho tất cả các chuyến đi vào tháng Chín ở San Francisco là bao nhiêu?' Loại câu hỏi phân tích này yêu cầu tổng hợp dữ liệu theo cột trên nhiều hàng dữ liệu. Các cơ sở dữ liệu phân tích được thiết kế cho mục đích này. Chúng hiệu quả với các truy vấn cho phép bạn xem dữ liệu từ các góc độ khác nhau. Chúng ta gọi loại xử lý này là xử lý phân tích trực tuyến (OLAP).

Tuy nhiên, cả hai thuật ngữ OLTP và OLAP đã trở nên lỗi thời, như được thể hiện trong Hình 3-6, vì ba lý do. Thứ nhất, sự phân tách giữa cơ sở dữ liệu giao dịch và phân tích là do những hạn chế của công nghệ – việc có các cơ sở dữ liệu có thể xử lý cả truy vấn giao dịch và phân tích một cách hiệu quả là rất khó khăn. Tuy nhiên, sự phân tách này đang được thu hẹp. Ngày nay, chúng ta có các cơ sở dữ liệu giao dịch có thể xử lý các truy vấn phân tích, chẳng hạn như CockroachDB. Chúng ta cũng có các cơ sở dữ liệu phân tích có thể xử lý các truy vấn giao dịch, chẳng hạn như Apache Iceberg và DuckDB.

Figure 3-6. OLAP and OLTP are outdated terms, as of 2021, according to Google Trends

![Image](output_content/DMLS_artifacts/image_000024_c3e5ccbeba1c4fc45b736360ef13d28ce31e6fe2b6e4ecd46d47560bdb328f22.png)

Thứ hai, trong các mô hình OLTP hoặc OLAP truyền thống, lưu trữ và xử lý được gắn kết chặt chẽ với nhau – cách dữ liệu được lưu trữ cũng là cách dữ liệu được xử lý. Điều này có thể dẫn đến việc cùng một dữ liệu được lưu trữ trong nhiều cơ sở dữ liệu và sử dụng các công cụ xử lý khác nhau để giải quyết các loại truy vấn khác nhau. Một mô hình thú vị trong thập kỷ qua là tách rời lưu trữ khỏi xử lý (còn gọi là tính toán), như được nhiều nhà cung cấp dữ liệu áp dụng bao gồm Google BigQuery, Snowflake, IBM,

và Teradata. 21 Trong mô hình này, dữ liệu có thể được lưu trữ ở cùng một nơi, với một lớp xử lý ở trên có thể được tối ưu hóa cho các loại truy vấn khác nhau.

Thứ ba, 'trực tuyến' đã trở thành một thuật ngữ quá tải có thể có nhiều ý nghĩa khác nhau. 'Trực tuyến' trước đây chỉ có nghĩa là 'được kết nối với internet.' Sau đó, nó phát triển để cũng có nghĩa là 'đang trong sản xuất' – chúng ta nói một tính năng là trực tuyến sau khi tính năng đó đã được triển khai trong sản xuất.

Trong thế giới dữ liệu ngày nay, trực tuyến có thể đề cập đến tốc độ dữ liệu của bạn được xử lý và làm cho sẵn sàng: trực tuyến (online), cận trực tuyến (nearline), hoặc ngoại tuyến (offline). Theo Wikipedia, xử lý trực tuyến có nghĩa là dữ liệu có sẵn ngay lập tức cho đầu vào/đầu ra. Cận trực tuyến, viết tắt của gần trực tuyến, có nghĩa là dữ liệu không có sẵn ngay lập tức nhưng có thể được đưa vào trực tuyến nhanh chóng mà không cần sự can thiệp của con người. Ngoại tuyến có nghĩa là dữ liệu không có sẵn ngay lập tức và yêu cầu một số sự can thiệp của con người để trở thành trực tuyến. 22

## ETL: Trích xuất, Chuyển đổi và Tải

Trong những ngày đầu của mô hình dữ liệu quan hệ, dữ liệu chủ yếu có cấu trúc. Khi dữ liệu được trích xuất từ các nguồn khác nhau, nó được chuyển đổi thành định dạng mong muốn trước khi được tải vào đích đến, chẳng hạn như cơ sở dữ liệu hoặc kho dữ liệu. Quá trình này được gọi là ETL, viết tắt của trích xuất (extract), chuyển đổi (transform) và tải (load).

Ngay cả trước ML, ETL đã rất thịnh hành trong thế giới dữ liệu, và nó vẫn còn phù hợp cho các ứng dụng ML ngày nay. ETL đề cập đến mục đích chung của việc xử lý và tổng hợp dữ liệu thành hình dạng và định dạng mà bạn muốn.

Trích xuất (Extract) là việc trích xuất dữ liệu bạn muốn từ tất cả các nguồn dữ liệu của bạn. Một số trong số đó sẽ bị hỏng hoặc định dạng sai. Trong giai đoạn trích xuất, bạn cần xác thực dữ liệu của mình và từ chối dữ liệu không đáp ứng yêu cầu của bạn. Đối với dữ liệu bị từ chối, bạn có thể phải thông báo cho các nguồn. Vì đây là bước đầu tiên của quá trình, thực hiện đúng cách có thể giúp bạn tiết kiệm rất nhiều thời gian ở các bước sau.

Chuyển đổi (Transform) là phần chính của quá trình, nơi hầu hết các thao tác xử lý dữ liệu được thực hiện. Bạn có thể muốn kết hợp dữ liệu từ nhiều nguồn và làm sạch nó. Bạn có thể muốn chuẩn hóa các dải giá trị (ví dụ: một nguồn dữ liệu có thể sử dụng 'Nam' và 'Nữ' cho giới tính, nhưng một nguồn khác sử dụng 'M' và 'F' hoặc '1' và '2'). Bạn có thể áp dụng các thao tác như chuyển vị, loại bỏ trùng lặp, sắp xếp, tổng hợp, tạo các tính năng mới, xác thực dữ liệu thêm, v.v.

21 Tino Tereshko, 'Separation of Storage and Compute in BigQuery,' blog Google Cloud, 29 tháng 11 năm 2017, https://oreil.ly/utf7z ; Suresh H., 'Snowflake Architecture and Key Concepts: A Comprehensive Guide,' blog Hevo, 18 tháng 1 năm 2019, https://oreil.ly/GyvKl ; Preetam Kumar, 'Cutting the Cord: Separating Data from Compute in Your Data Lake with Object Storage,' blog IBM, 21 tháng 9 năm 2017, https://oreil.ly/ Nd3xD ; 'The Power of Separating Cloud Compute and Cloud Storage,' Teradata, truy cập lần cuối tháng 4 năm 2022, https://oreil.ly/f82gP .

22 Wikipedia, s.v. 'Nearline storage,' truy cập lần cuối tháng 4 năm 2022, https://oreil.ly/OCmiB .

Tải (Load) là quyết định cách thức và tần suất tải dữ liệu đã được chuyển đổi của bạn vào đích đến, có thể là một tệp, cơ sở dữ liệu hoặc kho dữ liệu.

Ý tưởng về ETL nghe có vẻ đơn giản nhưng mạnh mẽ, và nó là cấu trúc cơ bản của lớp dữ liệu tại nhiều tổ chức. Một cái nhìn tổng quan về quy trình ETL được thể hiện trong Hình 3-7.

Figure 3-7. An overview of the ETL process

![Image](output_content/DMLS_artifacts/image_000025_39ae89311cf41f2e84708431ee0a5aa450c29933e2e1502577b1b4abe63dc4fd.png)

Khi internet lần đầu trở nên phổ biến và phần cứng trở nên mạnh mẽ hơn rất nhiều, việc thu thập dữ liệu đột nhiên trở nên dễ dàng hơn nhiều. Lượng dữ liệu tăng nhanh chóng. Không chỉ vậy, bản chất của dữ liệu cũng thay đổi. Số lượng nguồn dữ liệu mở rộng, và các lược đồ dữ liệu cũng phát triển.

Thấy khó khăn trong việc giữ dữ liệu có cấu trúc, một số công ty đã có ý tưởng này: 'Tại sao không chỉ lưu trữ tất cả dữ liệu trong một hồ dữ liệu để chúng ta không phải đối phó với các thay đổi lược đồ? Ứng dụng nào cần dữ liệu chỉ cần lấy dữ liệu thô từ đó và xử lý nó.' Quá trình tải dữ liệu vào bộ lưu trữ trước rồi xử lý sau này đôi khi được gọi là ELT (trích xuất, tải, chuyển đổi). Mô hình này cho phép dữ liệu đến nhanh chóng vì có rất ít quá trình xử lý cần thiết trước khi dữ liệu được lưu trữ.

Tuy nhiên, khi dữ liệu tiếp tục tăng lên, ý tưởng này trở nên kém hấp dẫn hơn. Việc tìm kiếm trong một lượng lớn dữ liệu thô để tìm dữ liệu bạn muốn là không hiệu quả. 23 Đồng thời, khi các công ty chuyển sang chạy ứng dụng trên đám mây

23 Trong bản nháp đầu tiên của cuốn sách này, tôi đã coi chi phí là một lý do tại sao bạn không nên lưu trữ mọi thứ. Tuy nhiên, tính đến ngày nay, bộ nhớ đã trở nên rẻ đến mức chi phí lưu trữ hiếm khi là vấn đề.

và hạ tầng trở nên tiêu chuẩn hóa, cấu trúc dữ liệu cũng trở nên tiêu chuẩn hóa. Việc cam kết dữ liệu theo một lược đồ định sẵn trở nên khả thi hơn.

Khi các công ty cân nhắc ưu và nhược điểm của việc lưu trữ dữ liệu có cấu trúc so với lưu trữ dữ liệu phi cấu trúc, các nhà cung cấp phát triển để đưa ra các giải pháp lai kết hợp tính linh hoạt của hồ dữ liệu và khía cạnh quản lý dữ liệu của kho dữ liệu. Ví dụ, Databricks và Snowflake đều cung cấp các giải pháp lakehouse dữ liệu.

## Các Chế độ Luồng Dữ liệu

Trong chương này, chúng ta đã thảo luận về các định dạng dữ liệu, mô hình dữ liệu, lưu trữ dữ liệu và xử lý dữ liệu được sử dụng trong ngữ cảnh của một quy trình duy nhất. Hầu hết thời gian, trong môi trường sản xuất, bạn không có một quy trình duy nhất mà có nhiều quy trình. Một câu hỏi phát sinh: làm thế nào để chúng ta truyền dữ liệu giữa các quy trình khác nhau mà không chia sẻ bộ nhớ?

Khi dữ liệu được truyền từ một quy trình này sang một quy trình khác, chúng ta nói rằng dữ liệu chảy từ quy trình này sang quy trình khác, tạo thành một luồng dữ liệu. Có ba chế độ luồng dữ liệu chính:

- Dữ liệu truyền qua cơ sở dữ liệu
- Dữ liệu truyền qua các dịch vụ sử dụng các yêu cầu như các yêu cầu được cung cấp bởi REST và RPC API (ví dụ: yêu cầu POST/GET)
- Dữ liệu truyền qua phương tiện truyền tải thời gian thực như Apache Kafka và Amazon Kinesis

Chúng ta sẽ tìm hiểu từng chế độ trong phần này.

## Dữ liệu Truyền qua Cơ sở dữ liệu

Cách dễ nhất để truyền dữ liệu giữa hai quy trình là thông qua cơ sở dữ liệu, mà chúng ta đã thảo luận trong phần 'Công cụ lưu trữ và Xử lý Dữ liệu' ở trang 67. Ví dụ, để truyền dữ liệu từ quy trình A sang quy trình B, quy trình A có thể ghi dữ liệu đó vào một cơ sở dữ liệu, và quy trình B chỉ đơn giản đọc từ cơ sở dữ liệu đó.

Tuy nhiên, chế độ này không phải lúc nào cũng hoạt động vì hai lý do. Thứ nhất, nó yêu cầu cả hai quy trình phải có khả năng truy cập cùng một cơ sở dữ liệu. Điều này có thể không khả thi, đặc biệt nếu hai quy trình được chạy bởi hai công ty khác nhau.

Thứ hai, nó yêu cầu cả hai quy trình truy cập dữ liệu từ cơ sở dữ liệu, và việc đọc/ghi từ cơ sở dữ liệu có thể chậm, khiến nó không phù hợp cho các ứng dụng có yêu cầu độ trễ nghiêm ngặt – ví dụ: hầu hết các ứng dụng hướng tới người tiêu dùng.

## Dữ liệu Truyền qua Dịch vụ

Một cách để truyền dữ liệu giữa hai quy trình là gửi dữ liệu trực tiếp qua mạng kết nối hai quy trình này. Để truyền dữ liệu từ quy trình B sang quy trình A, quy trình A trước tiên gửi một yêu cầu đến quy trình B để chỉ định dữ liệu mà A cần, và B trả về dữ liệu được yêu cầu thông qua cùng một mạng. Vì các quy trình giao tiếp thông qua các yêu cầu, chúng ta nói rằng đây là **kiểu dựa trên yêu cầu**.

Chế độ truyền dữ liệu này gắn chặt với kiến trúc hướng dịch vụ. Một dịch vụ là một quy trình có thể được truy cập từ xa, ví dụ, thông qua mạng. Trong ví dụ này, B được phơi bày cho A như một dịch vụ mà A có thể gửi yêu cầu đến. Để B có thể yêu cầu dữ liệu từ A, A cũng sẽ cần được phơi bày cho B như một dịch vụ.

Hai dịch vụ giao tiếp với nhau có thể được chạy bởi các công ty khác nhau trong các ứng dụng khác nhau. Ví dụ, một dịch vụ có thể được điều hành bởi một sàn giao dịch chứng khoán theo dõi giá cổ phiếu hiện tại. Một dịch vụ khác có thể được điều hành bởi một công ty đầu tư yêu cầu giá cổ phiếu hiện tại và sử dụng chúng để dự đoán giá cổ phiếu trong tương lai.

Hai dịch vụ giao tiếp với nhau cũng có thể là một phần của cùng một ứng dụng. Việc cấu trúc các thành phần khác nhau của ứng dụng thành các dịch vụ riêng biệt cho phép mỗi thành phần được phát triển, kiểm tra và bảo trì độc lập với nhau. Cấu trúc một ứng dụng thành các dịch vụ riêng biệt mang lại cho bạn một kiến trúc microservice.

Để đưa kiến trúc microservice vào ngữ cảnh của hệ thống ML, hãy tưởng tượng bạn là một kỹ sư ML đang làm việc về vấn đề tối ưu hóa giá cho một công ty sở hữu ứng dụng chia sẻ chuyến đi như Lyft. Trong thực tế, Lyft có hàng trăm dịch vụ trong kiến trúc microservice của mình, nhưng để đơn giản, chúng ta hãy xem xét chỉ ba dịch vụ:

## Dịch vụ quản lý tài xế

Dự đoán số lượng tài xế sẽ có mặt trong phút tiếp theo trong một khu vực nhất định.

## Dịch vụ quản lý chuyến đi

Dự đoán số lượng chuyến đi sẽ được yêu cầu trong phút tiếp theo trong một khu vực nhất định.

## Dịch vụ tối ưu hóa giá

Dự đoán giá tối ưu cho mỗi chuyến đi. Giá cho một chuyến đi phải đủ thấp để người dùng sẵn lòng trả, nhưng đủ cao để tài xế sẵn lòng lái và để công ty có lợi nhuận.

Bởi vì giá phụ thuộc vào cung (số tài xế có sẵn) và cầu (số chuyến đi được yêu cầu), dịch vụ tối ưu hóa giá cần dữ liệu từ cả dịch vụ quản lý tài xế và dịch vụ quản lý chuyến đi. Mỗi khi người dùng yêu cầu một chuyến đi, dịch vụ tối ưu hóa giá sẽ yêu cầu số lượng chuyến đi dự đoán và số lượng tài xế dự đoán để dự đoán giá tối ưu cho chuyến đi này. 24

Các kiểu yêu cầu phổ biến nhất được sử dụng để truyền dữ liệu qua mạng là REST (truyền trạng thái đại diện) và RPC (gọi thủ tục từ xa). Phân tích chi tiết của chúng nằm ngoài phạm vi của cuốn sách này, nhưng một khác biệt lớn là REST được thiết kế cho các yêu cầu qua mạng, trong khi RPC 'cố gắng làm cho một yêu cầu đến một dịch vụ mạng từ xa trông giống như việc gọi một hàm hoặc phương thức trong ngôn ngữ lập trình của bạn.' Vì lý do này, 'REST dường như là phong cách chiếm ưu thế cho các API công cộng. Trọng tâm chính của các framework RPC là các yêu cầu giữa các dịch vụ thuộc cùng một tổ chức, thường là trong cùng một trung tâm dữ liệu.' 25

Các triển khai kiến trúc REST được gọi là RESTful. Mặc dù nhiều người coi REST là HTTP, REST không chính xác có nghĩa là HTTP vì HTTP chỉ là một triển khai của REST. 26

## Dữ liệu truyền qua phương tiện vận chuyển thời gian thực

Để hiểu động lực đằng sau các phương tiện vận chuyển thời gian thực, hãy quay lại ví dụ trước về ứng dụng chia sẻ chuyến đi với ba dịch vụ đơn giản: quản lý tài xế, quản lý chuyến đi và tối ưu hóa giá. Trong phần trước, chúng ta đã thảo luận về việc dịch vụ tối ưu hóa giá cần dữ liệu từ các dịch vụ quản lý chuyến đi và tài xế để dự đoán giá tối ưu cho mỗi chuyến đi.

Bây giờ, hãy tưởng tượng rằng dịch vụ quản lý tài xế cũng cần biết số lượng chuyến đi từ dịch vụ quản lý chuyến đi để biết phải huy động bao nhiêu tài xế. Nó cũng muốn biết giá dự đoán từ dịch vụ tối ưu hóa giá để sử dụng chúng làm động lực cho các tài xế tiềm năng (ví dụ: nếu bạn ra đường ngay bây giờ bạn có thể nhận được phí tăng đột biến gấp 2 lần). Tương tự, dịch vụ quản lý chuyến đi cũng có thể muốn dữ liệu từ các dịch vụ quản lý tài xế và tối ưu hóa giá. Nếu chúng ta truyền dữ liệu qua các dịch vụ như đã thảo luận ở phần trước, mỗi dịch vụ này cần gửi yêu cầu đến hai dịch vụ còn lại, như trong Hình 3-8.

24 Trong thực tế, việc tối ưu hóa giá có thể không phải yêu cầu số lượng chuyến đi/tài xế dự đoán mỗi khi nó phải đưa ra dự đoán giá. Một thực tiễn phổ biến là sử dụng số lượng chuyến đi/tài xế dự đoán được lưu trong bộ nhớ cache và yêu cầu dự đoán mới cứ sau mỗi phút hoặc tương tự.

25 Kleppmann, Thiết kế ứng dụng dữ liệu chuyên sâu.

26 Tyson Trautmann, 'Debunking the Myths of RPC and REST,' Ethereal Bits, 4 tháng 12 năm 2012 (truy cập qua Internet Archive), https://oreil.ly/4sUrL.

Figure 3-8. In the request-driven architecture, each service needs to send requests to two other services

![Image](output_content/DMLS_artifacts/image_000026_fb5d60cd97346ffcc68ba59674d699860dc2dab1eb15c441f9d564bc919fcbe1.png)

Chỉ với ba dịch vụ, việc truyền dữ liệu đã trở nên phức tạp. Hãy tưởng tượng có hàng trăm, nếu không phải hàng nghìn dịch vụ như các công ty internet lớn có. Việc truyền dữ liệu giữa các dịch vụ có thể bùng nổ và trở thành nút thắt cổ chai, làm chậm toàn bộ hệ thống.

Việc truyền dữ liệu dựa trên yêu cầu là đồng bộ: dịch vụ đích phải lắng nghe yêu cầu để yêu cầu được thực hiện. Nếu dịch vụ tối ưu hóa giá yêu cầu dữ liệu từ dịch vụ quản lý tài xế và dịch vụ quản lý tài xế bị ngừng hoạt động, dịch vụ tối ưu hóa giá sẽ tiếp tục gửi lại yêu cầu cho đến khi hết thời gian chờ. Và nếu dịch vụ tối ưu hóa giá bị ngừng hoạt động trước khi nhận được phản hồi, phản hồi sẽ bị mất. Một dịch vụ bị ngừng hoạt động có thể làm cho tất cả các dịch vụ yêu cầu dữ liệu từ nó cũng bị ngừng hoạt động.

Điều gì sẽ xảy ra nếu có một bên trung gian điều phối việc truyền dữ liệu giữa các dịch vụ? Thay vì để các dịch vụ yêu cầu dữ liệu trực tiếp từ nhau và tạo ra một mạng lưới truyền dữ liệu phức tạp giữa các dịch vụ, mỗi dịch vụ chỉ cần giao tiếp với bên trung gian, như trong Hình 3-9. Ví dụ, thay vì để các dịch vụ khác yêu cầu dịch vụ quản lý tài xế về số lượng tài xế dự kiến cho phút tiếp theo, điều gì sẽ xảy ra nếu bất cứ khi nào dịch vụ quản lý tài xế đưa ra dự đoán, dự đoán này được truyền đến một bên trung gian? Bất kỳ dịch vụ nào muốn dữ liệu từ dịch vụ quản lý tài xế đều có thể kiểm tra bên trung gian đó để biết số lượng tài xế dự kiến gần đây nhất. Tương tự, bất cứ khi nào dịch vụ tối ưu hóa giá đưa ra dự đoán về phí tăng đột biến cho phút tiếp theo, dự đoán này được truyền đến bên trung gian.

Figure 3-9. With a broker, a service only has to communicate with the broker instead of with other services

![Image](output_content/DMLS_artifacts/image_000027_32081bde660e16d1835d0be6acf9533a267d96526e4bce4c22ad0e391a470f35.png)

Về mặt kỹ thuật, một cơ sở dữ liệu có thể là một trung gian – mỗi dịch vụ có thể ghi dữ liệu vào một cơ sở dữ liệu và các dịch vụ khác cần dữ liệu có thể đọc từ cơ sở dữ liệu đó. Tuy nhiên, như đã đề cập trong phần 'Dữ liệu truyền qua cơ sở dữ liệu' ở trang 72, việc đọc và ghi từ cơ sở dữ liệu quá chậm đối với các ứng dụng có yêu cầu độ trễ nghiêm ngặt. Thay vì sử dụng cơ sở dữ liệu để làm trung gian dữ liệu, chúng ta sử dụng bộ nhớ trong để làm trung gian dữ liệu. Các phương tiện vận chuyển thời gian thực có thể được coi là bộ nhớ trong để truyền dữ liệu giữa các dịch vụ.

Một mảnh dữ liệu được phát sóng đến một phương tiện vận chuyển thời gian thực được gọi là **sự kiện**. Do đó, kiến trúc này còn được gọi là **kiến trúc dựa trên sự kiện**. Một phương tiện vận chuyển thời gian thực đôi khi được gọi là **event bus**.

Kiến trúc dựa trên yêu cầu hoạt động tốt cho các hệ thống phụ thuộc nhiều vào logic hơn là dữ liệu. Kiến trúc dựa trên sự kiện hoạt động tốt hơn cho các hệ thống nặng về dữ liệu.

Hai loại phương tiện truyền tải thời gian thực phổ biến nhất là pubsub, viết tắt của publish-subscribe (phát hành-đăng ký), và hàng đợi thông báo (message queue). Trong mô hình pubsub, bất kỳ dịch vụ nào cũng có thể phát hành đến các chủ đề khác nhau trong một phương tiện truyền tải thời gian thực, và bất kỳ dịch vụ nào đăng ký một chủ đề đều có thể đọc tất cả các sự kiện trong chủ đề đó. Các dịch vụ tạo ra dữ liệu không quan tâm đến việc dịch vụ nào tiêu thụ dữ liệu của chúng. Các giải pháp Pubsub thường có chính sách lưu giữ – dữ liệu sẽ được lưu giữ trong phương tiện truyền tải thời gian thực trong một khoảng thời gian nhất định (ví dụ: bảy ngày) trước khi bị xóa hoặc chuyển sang bộ nhớ vĩnh viễn (như Amazon S3). Xem Hình 3-10.

Figure 3-10. Incoming events are stored in in-memory storage before being discarded or moved to more permanent storage

![Image](output_content/DMLS_artifacts/image_000028_01b2667d277b74eb6b8d0224001584c572abc0be9bfc3d9ca8fb120cac1a9e7e.png)

Trong mô hình hàng đợi thông báo, một sự kiện thường có những người tiêu dùng dự định (một sự kiện với những người tiêu dùng dự định được gọi là một thông báo), và hàng đợi thông báo chịu trách nhiệm đưa thông báo đến đúng người tiêu dùng.

Các ví dụ về giải pháp pubsub là Apache Kafka và Amazon Kinesis. 27 Các ví dụ về hàng đợi thông báo là Apache RocketMQ và RabbitMQ. Cả hai mô hình đều đã nhận được rất nhiều sự chú ý trong vài năm qua. Hình 3-11 cho thấy một số công ty sử dụng Apache Kafka và RabbitMQ.

Figure 3-11. Companies that use Apache Kafka and RabbitMQ. Source: Screenshot from Stackshare

![Image](output_content/DMLS_artifacts/image_000029_0ac119ecf34e192076547a2d4761831cbe41a93fbab8cec79040555e628df054.png)

27 Nếu bạn muốn tìm hiểu thêm về cách Apache Kafka hoạt động, Mitch Seymour có một hình ảnh động tuyệt vời để giải thích nó bằng cách sử dụng rái cá!

## Xử lý theo lô so với Xử lý theo luồng

Khi dữ liệu của bạn đến trong các công cụ lưu trữ dữ liệu như cơ sở dữ liệu, hồ dữ liệu hoặc kho dữ liệu, nó trở thành dữ liệu lịch sử. Điều này trái ngược với dữ liệu luồng (dữ liệu vẫn đang được truyền vào). Dữ liệu lịch sử thường được xử lý theo các công việc hàng loạt (batch jobs) – các công việc được khởi chạy định kỳ. Ví dụ, mỗi ngày một lần, bạn có thể muốn khởi chạy một công việc hàng loạt để tính toán phí tăng đột biến trung bình cho tất cả các chuyến đi trong ngày qua.

Khi dữ liệu được xử lý trong các công việc hàng loạt, chúng ta gọi đó là **xử lý hàng loạt** (batch processing). Xử lý hàng loạt đã là một chủ đề nghiên cứu trong nhiều thập kỷ, và các công ty đã đưa ra các hệ thống phân tán như MapReduce và Spark để xử lý dữ liệu hàng loạt một cách hiệu quả.

Khi bạn có dữ liệu trong các phương tiện truyền tải thời gian thực như Apache Kafka và Amazon Kinesis, chúng ta nói rằng bạn có **dữ liệu luồng**. **Xử lý luồng** (stream processing) đề cập đến việc thực hiện tính toán trên dữ liệu luồng. Tính toán trên dữ liệu luồng cũng có thể được khởi chạy định kỳ, nhưng các chu kỳ thường ngắn hơn nhiều so với các chu kỳ cho công việc hàng loạt (ví dụ: mỗi năm phút thay vì mỗi ngày). Tính toán trên dữ liệu luồng cũng có thể được khởi chạy bất cứ khi nào cần thiết. Ví dụ, bất cứ khi nào người dùng yêu cầu một chuyến đi, bạn xử lý luồng dữ liệu của mình để xem những tài xế nào hiện có sẵn.

Xử lý luồng, nếu được thực hiện đúng cách, có thể mang lại độ trễ thấp vì bạn có thể xử lý dữ liệu ngay khi dữ liệu được tạo ra, mà không cần phải ghi nó vào cơ sở dữ liệu trước. Nhiều người tin rằng xử lý luồng kém hiệu quả hơn xử lý hàng loạt vì bạn không thể tận dụng các công cụ như MapReduce hoặc Spark. Điều này không phải lúc nào cũng đúng, vì hai lý do. Thứ nhất, các công nghệ truyền phát như Apache Flink đã được chứng minh là có khả năng mở rộng cao và phân tán hoàn toàn, có nghĩa là chúng có thể thực hiện tính toán song song. Thứ hai, sức mạnh của xử lý luồng nằm ở tính toán có trạng thái. Hãy xem xét trường hợp bạn muốn xử lý tương tác của người dùng trong thời gian dùng thử 30 ngày. Nếu bạn khởi chạy công việc hàng loạt này mỗi ngày, bạn sẽ phải thực hiện tính toán trên 30 ngày qua mỗi ngày. Với xử lý luồng, có thể tiếp tục tính toán chỉ dữ liệu mới mỗi ngày và kết hợp tính toán dữ liệu mới với tính toán dữ liệu cũ, ngăn ngừa sự dư thừa.

Bởi vì xử lý hàng loạt xảy ra ít thường xuyên hơn nhiều so với xử lý luồng, trong ML, xử lý hàng loạt thường được sử dụng để tính toán các tính năng ít thay đổi hơn, chẳng hạn như xếp hạng của tài xế (nếu một tài xế đã có hàng trăm chuyến đi, xếp hạng của họ ít có khả năng thay đổi đáng kể từ ngày này sang ngày khác). **Tính năng hàng loạt** (Batch features) – các tính năng được trích xuất thông qua xử lý hàng loạt – còn được gọi là **tính năng tĩnh** (static features).

Xử lý luồng được sử dụng để tính toán các tính năng thay đổi nhanh chóng, chẳng hạn như có bao nhiêu tài xế hiện có, có bao nhiêu chuyến đi đã được yêu cầu trong phút trước, có bao nhiêu chuyến đi sẽ hoàn thành trong hai phút tới, giá trung bình của 10 chuyến đi gần nhất trong khu vực này, v.v. Các tính năng về trạng thái hiện tại của hệ thống như vậy rất quan trọng để đưa ra dự đoán giá tối ưu. **Tính năng luồng** (Streaming features) – các tính năng được trích xuất thông qua xử lý luồng – còn được gọi là **tính năng động** (dynamic features).

Đối với nhiều vấn đề, bạn không chỉ cần các tính năng theo lô hoặc tính năng theo luồng, mà cả hai. Bạn cần cơ sở hạ tầng cho phép bạn xử lý dữ liệu theo luồng cũng như dữ liệu theo lô và kết hợp chúng lại với nhau để đưa vào các mô hình ML của bạn. Chúng ta sẽ thảo luận chi tiết hơn về cách các tính năng theo lô và tính năng theo luồng có thể được sử dụng cùng nhau để tạo ra các dự đoán trong Chương 7.

Để thực hiện tính toán trên các luồng dữ liệu, bạn cần một công cụ tính toán luồng (tương tự như cách Spark và MapReduce là các công cụ tính toán theo lô). Đối với các tính toán luồng đơn giản, bạn có thể sử dụng khả năng tính toán luồng tích hợp sẵn của các phương tiện vận chuyển thời gian thực như Apache Kafka, nhưng xử lý luồng của Kafka bị hạn chế trong khả năng xử lý các nguồn dữ liệu khác nhau.

Đối với các hệ thống ML tận dụng các tính năng luồng, tính toán luồng hiếm khi đơn giản. Số lượng tính năng luồng được sử dụng trong một ứng dụng như phát hiện gian lận và chấm điểm tín dụng có thể lên đến hàng trăm, nếu không phải hàng nghìn. Logic trích xuất tính năng luồng có thể yêu cầu các truy vấn phức tạp với các phép nối (join) và tổng hợp (aggregation) theo các chiều khác nhau. Để trích xuất các tính năng này đòi hỏi các công cụ xử lý luồng hiệu quả. Đối với mục đích này, bạn có thể muốn tìm hiểu các công cụ như Apache Flink, KSQL và Spark Streaming. Trong số ba công cụ này, Apache Flink và KSQL được công nhận nhiều hơn trong ngành và cung cấp một lớp trừu tượng SQL tuyệt vời cho các nhà khoa học dữ liệu.

Xử lý luồng khó hơn vì lượng dữ liệu là không giới hạn và dữ liệu đến với tốc độ và tần suất thay đổi. Dễ dàng hơn để một bộ xử lý luồng thực hiện xử lý hàng loạt hơn là một bộ xử lý hàng loạt thực hiện xử lý luồng. Các nhà bảo trì cốt lõi của Apache Flink đã tranh luận trong nhiều năm rằng xử lý hàng loạt là một trường hợp đặc biệt của xử lý luồng. 28

## Tóm tắt

Chương này được xây dựng dựa trên những nền tảng đã được thiết lập trong Chương 2 về tầm quan trọng của dữ liệu trong việc phát triển hệ thống ML. Trong chương này, chúng ta đã học được tầm quan trọng của việc chọn đúng định dạng để lưu trữ dữ liệu nhằm giúp việc sử dụng dữ liệu trong tương lai dễ dàng hơn. Chúng ta đã thảo luận về các định dạng dữ liệu khác nhau và ưu nhược điểm của định dạng theo hàng (row-major) so với định dạng theo cột (column-major) cũng như định dạng văn bản so với định dạng nhị phân.

Chúng ta tiếp tục đề cập đến ba mô hình dữ liệu chính: quan hệ, tài liệu và đồ thị. Mặc dù mô hình quan hệ là nổi tiếng nhất do sự phổ biến của SQL, cả ba mô hình đều được sử dụng rộng rãi ngày nay, và mỗi mô hình đều tốt cho một tập hợp các tác vụ nhất định.

Khi nói về mô hình quan hệ so với mô hình tài liệu, nhiều người nghĩ rằng mô hình quan hệ có cấu trúc và mô hình tài liệu không có cấu trúc. Sự phân chia

28 Kostas Tzoumas, 'Batch Is a Special Case of Streaming,' Ververica, 15 tháng 9 năm 2015, https://oreil.ly/IcIl2.

giữa dữ liệu có cấu trúc và phi cấu trúc khá linh hoạt – câu hỏi chính là ai phải chịu trách nhiệm đảm bảo cấu trúc của dữ liệu. Dữ liệu có cấu trúc có nghĩa là mã ghi dữ liệu phải tuân theo cấu trúc. Dữ liệu phi cấu trúc có nghĩa là mã đọc dữ liệu phải tuân theo cấu trúc.

Chúng ta tiếp tục chương với các công cụ lưu trữ và xử lý dữ liệu. Chúng ta đã nghiên cứu các cơ sở dữ liệu được tối ưu hóa cho hai loại xử lý dữ liệu riêng biệt: xử lý giao dịch và xử lý phân tích. Chúng ta đã nghiên cứu các công cụ lưu trữ và xử lý dữ liệu cùng nhau vì theo truyền thống, lưu trữ được gắn kết với xử lý: cơ sở dữ liệu giao dịch cho xử lý giao dịch và cơ sở dữ liệu phân tích cho xử lý phân tích. Tuy nhiên, trong những năm gần đây, nhiều nhà cung cấp đã làm việc để tách rời lưu trữ và xử lý. Ngày nay, chúng ta có các cơ sở dữ liệu giao dịch có thể xử lý các truy vấn phân tích và các cơ sở dữ liệu phân tích có thể xử lý các truy vấn giao dịch.

Khi thảo luận về định dạng dữ liệu, mô hình dữ liệu, công cụ lưu trữ dữ liệu và xử lý, dữ liệu được giả định nằm trong một quy trình. Tuy nhiên, khi làm việc trong môi trường sản xuất, bạn có thể sẽ làm việc với nhiều quy trình, và bạn có thể cần truyền dữ liệu giữa chúng. Chúng ta đã thảo luận về ba chế độ truyền dữ liệu. Chế độ đơn giản nhất là truyền qua cơ sở dữ liệu. Chế độ truyền dữ liệu phổ biến nhất cho các quy trình là truyền dữ liệu qua các dịch vụ. Trong chế độ này, một quy trình được phơi bày như một dịch vụ mà một quy trình khác có thể gửi yêu cầu dữ liệu. Chế độ truyền dữ liệu này gắn chặt với kiến trúc microservice, nơi mỗi thành phần của một ứng dụng được thiết lập như một dịch vụ.

Một chế độ truyền dữ liệu ngày càng trở nên phổ biến trong thập kỷ qua là truyền dữ liệu qua phương tiện vận chuyển thời gian thực như Apache Kafka và RabbitMQ. Chế độ truyền dữ liệu này nằm ở giữa việc truyền qua cơ sở dữ liệu và truyền qua các dịch vụ: nó cho phép truyền dữ liệu không đồng bộ với độ trễ tương đối thấp.

Do dữ liệu trong các phương tiện vận chuyển thời gian thực có các thuộc tính khác với dữ liệu trong cơ sở dữ liệu, chúng yêu cầu các kỹ thuật xử lý khác nhau, như đã thảo luận trong phần 'Xử lý theo lô so với Xử lý theo luồng' ở trang 78. Dữ liệu trong cơ sở dữ liệu thường được xử lý theo công việc hàng loạt và tạo ra các tính năng tĩnh, trong khi dữ liệu trong các phương tiện vận chuyển thời gian thực thường được xử lý bằng các công cụ tính toán luồng và tạo ra các tính năng động. Một số người cho rằng xử lý hàng loạt là một trường hợp đặc biệt của xử lý luồng, và các công cụ tính toán luồng có thể được sử dụng để hợp nhất cả hai đường ống xử lý.

Khi đã thiết lập xong các hệ thống dữ liệu của mình, chúng ta có thể thu thập dữ liệu và tạo dữ liệu huấn luyện, đây sẽ là trọng tâm của chương tiếp theo.

## CHƯƠNG 4 Dữ liệu huấn luyện

Trong Chương 3, chúng ta đã đề cập đến cách xử lý dữ liệu từ góc độ hệ thống. Trong chương này, chúng ta sẽ xem xét cách xử lý dữ liệu từ góc độ khoa học dữ liệu. Mặc dù tầm quan trọng của dữ liệu huấn luyện trong việc phát triển và cải thiện các mô hình ML, các chương trình đào tạo ML lại quá tập trung vào mô hình hóa, điều mà nhiều chuyên gia coi là phần 'thú vị' của quá trình. Xây dựng một mô hình tiên tiến rất thú vị. Dành nhiều ngày để vật lộn với một lượng lớn dữ liệu định dạng sai không phù hợp với bộ nhớ máy tính của bạn thì thật đáng thất vọng.

Dữ liệu lộn xộn, phức tạp, không thể đoán trước và có thể nguy hiểm. Nếu không được xử lý đúng cách, nó có thể dễ dàng làm chìm toàn bộ hoạt động ML của bạn. Nhưng đây chính là lý do tại sao các nhà khoa học dữ liệu và kỹ sư ML nên học cách xử lý dữ liệu tốt, giúp chúng ta tiết kiệm thời gian và đau đầu sau này.

Trong chương này, chúng ta sẽ tìm hiểu các kỹ thuật để thu thập hoặc tạo dữ liệu huấn luyện tốt. Dữ liệu huấn luyện, trong chương này, bao gồm tất cả dữ liệu được sử dụng trong giai đoạn phát triển mô hình ML, bao gồm các phần chia khác nhau được sử dụng để huấn luyện, xác thực và kiểm thử (các phần chia huấn luyện, xác thực, kiểm thử). Chương này bắt đầu với các kỹ thuật lấy mẫu khác nhau để chọn dữ liệu để huấn luyện. Sau đó, chúng ta sẽ đề cập đến các thách thức phổ biến trong việc tạo dữ liệu huấn luyện, bao gồm vấn đề đa nhãn, vấn đề thiếu nhãn, vấn đề mất cân bằng lớp và các kỹ thuật tăng cường dữ liệu để giải quyết vấn đề thiếu dữ liệu.

Chúng ta sử dụng thuật ngữ 'dữ liệu huấn luyện' thay vì 'tập dữ liệu huấn luyện' vì 'tập dữ liệu' biểu thị một tập hợp hữu hạn và tĩnh. Dữ liệu trong môi trường sản xuất không hữu hạn cũng không tĩnh, một hiện tượng mà chúng ta sẽ đề cập trong phần 'Thay đổi phân phối dữ liệu' ở trang 237. Giống như các bước khác trong việc xây dựng hệ thống ML, việc tạo dữ liệu huấn luyện là một quá trình lặp đi lặp lại. Khi mô hình của bạn phát triển qua vòng đời dự án, dữ liệu huấn luyện của bạn có thể cũng sẽ phát triển.

Trước khi chúng ta tiếp tục, tôi chỉ muốn nhắc lại một lời cảnh báo đã được nói nhiều lần nhưng vẫn chưa đủ. Dữ liệu đầy tiềm năng thiên vị. Những thiên vị này có nhiều nguyên nhân có thể xảy ra. Có những thiên vị gây ra trong quá trình thu thập, lấy mẫu hoặc gán nhãn. Dữ liệu lịch sử có thể được nhúng với những thiên vị của con người, và các mô hình ML, được huấn luyện trên dữ liệu này, có thể duy trì chúng. Sử dụng dữ liệu nhưng đừng quá tin tưởng vào nó!

## Lấy mẫu

Lấy mẫu là một phần không thể thiếu của quy trình làm việc ML mà, thật không may, thường bị bỏ qua trong các khóa học ML điển hình. Lấy mẫu xảy ra ở nhiều bước trong vòng đời dự án ML, chẳng hạn như lấy mẫu từ tất cả dữ liệu thực tế có thể có để tạo dữ liệu huấn luyện; lấy mẫu từ một tập dữ liệu đã cho để tạo các phần chia cho huấn luyện, xác thực và kiểm thử; hoặc lấy mẫu từ tất cả các sự kiện có thể xảy ra trong hệ thống ML của bạn cho mục đích giám sát. Trong phần này, chúng ta sẽ tập trung vào các phương pháp lấy mẫu để tạo dữ liệu huấn luyện, nhưng các phương pháp lấy mẫu này cũng có thể được sử dụng cho các bước khác trong vòng đời dự án ML.

Trong nhiều trường hợp, việc lấy mẫu là cần thiết. Một trường hợp là khi bạn không có quyền truy cập vào tất cả dữ liệu có thể có trong thế giới thực, dữ liệu bạn sử dụng để huấn luyện mô hình của mình là một tập hợp con của dữ liệu thế giới thực, được tạo ra bằng một phương pháp lấy mẫu này hay phương pháp lấy mẫu khác. Một trường hợp khác là khi không thể xử lý tất cả dữ liệu bạn có – vì nó đòi hỏi quá nhiều thời gian hoặc tài nguyên – vì vậy bạn phải lấy mẫu dữ liệu đó để tạo một tập hợp con có thể xử lý được. Trong nhiều trường hợp khác, việc lấy mẫu hữu ích vì nó cho phép bạn hoàn thành một nhiệm vụ nhanh hơn và rẻ hơn. Ví dụ, khi xem xét một mô hình mới, bạn có thể muốn thực hiện một thử nghiệm nhanh với một tập hợp con nhỏ dữ liệu của mình để xem liệu mô hình mới có hứa hẹn hay không trước khi huấn luyện mô hình mới này trên tất cả dữ liệu của bạn. 1

Hiểu các phương pháp lấy mẫu khác nhau và cách chúng được sử dụng trong quy trình làm việc của chúng ta, thứ nhất, có thể giúp chúng ta tránh các sai lệch lấy mẫu tiềm ẩn, và thứ hai, giúp chúng ta chọn các phương pháp cải thiện hiệu quả của dữ liệu mà chúng ta lấy mẫu.

Có hai họ lấy mẫu: lấy mẫu không xác suất và lấy mẫu ngẫu nhiên. Chúng ta sẽ bắt đầu với các phương pháp lấy mẫu không xác suất, tiếp theo là một số phương pháp lấy mẫu ngẫu nhiên phổ biến.

1 Một số độc giả có thể lập luận rằng cách tiếp cận này có thể không hiệu quả với các mô hình lớn, vì một số mô hình lớn không hoạt động với các tập dữ liệu nhỏ mà hoạt động tốt với nhiều dữ liệu hơn. Trong trường hợp này, việc thử nghiệm với các tập dữ liệu có kích thước khác nhau vẫn quan trọng để tìm ra ảnh hưởng của kích thước tập dữ liệu đối với mô hình của bạn.

## Lấy mẫu không xác suất

Lấy mẫu không xác suất là khi việc chọn dữ liệu không dựa trên bất kỳ tiêu chí xác suất nào. Dưới đây là một số tiêu chí cho việc lấy mẫu không xác suất:

Lấy mẫu tiện lợi (Convenience sampling)

Các mẫu dữ liệu được chọn dựa trên tính sẵn có của chúng. Phương pháp lấy mẫu này phổ biến bởi vì, đơn giản là nó tiện lợi.

Lấy mẫu quả cầu tuyết (Snowball sampling)

Các mẫu trong tương lai được chọn dựa trên các mẫu hiện có. Ví dụ, để cạo các tài khoản Twitter hợp lệ mà không có quyền truy cập vào cơ sở dữ liệu Twitter, bạn bắt đầu với một số ít tài khoản, sau đó bạn cạo tất cả các tài khoản mà họ theo dõi, và cứ thế tiếp tục.

## Lấy mẫu theo phán đoán (Judgment sampling)

Các chuyên gia quyết định những mẫu nào sẽ được đưa vào.

Lấy mẫu theo định mức (Quota sampling)

Bạn chọn các mẫu dựa trên các định mức cho các phân khúc dữ liệu nhất định mà không có bất kỳ sự ngẫu nhiên hóa nào. Ví dụ, khi thực hiện một cuộc khảo sát, bạn có thể muốn 100 phản hồi từ mỗi nhóm tuổi: dưới 30 tuổi, từ 30 đến 60 tuổi và trên 60 tuổi, bất kể phân bố tuổi thực tế.

Các mẫu được chọn theo tiêu chí không xác suất không đại diện cho dữ liệu thực tế và do đó chứa đầy các sai lệch lựa chọn. 2 Vì những sai lệch này, bạn có thể nghĩ rằng việc chọn dữ liệu để huấn luyện mô hình ML bằng cách sử dụng họ các phương pháp lấy mẫu này là một ý tưởng tồi. Bạn đúng. Thật không may, trong nhiều trường hợp, việc chọn dữ liệu cho các mô hình ML vẫn được thúc đẩy bởi sự tiện lợi.

Một ví dụ về các trường hợp này là mô hình ngôn ngữ. Các mô hình ngôn ngữ thường được huấn luyện không phải với dữ liệu đại diện cho tất cả các văn bản có thể có mà với dữ liệu có thể dễ dàng thu thập – Wikipedia, Common Crawl, Reddit.

Một ví dụ khác là dữ liệu để phân tích cảm xúc của văn bản chung. Phần lớn dữ liệu này được thu thập từ các nguồn có nhãn tự nhiên (xếp hạng) như đánh giá trên IMDB và đánh giá trên Amazon. Các tập dữ liệu này sau đó được sử dụng cho các nhiệm vụ phân tích cảm xúc khác. Đánh giá trên IMDB và Amazon bị thiên vị đối với những người dùng sẵn sàng để lại đánh giá trực tuyến, và không nhất thiết đại diện cho những người không có quyền truy cập internet hoặc những người không sẵn lòng đăng đánh giá trực tuyến.

2 James J. Heckman, 'Sample Selection Bias as a Specification Error,' Econometrica 47, no. 1 (tháng 1 năm 1979): 153-61, https://oreil.ly/I5AhM.

Ví dụ thứ ba là dữ liệu để huấn luyện xe tự lái. Ban đầu, dữ liệu thu thập cho xe tự lái chủ yếu đến từ hai khu vực: Phoenix, Arizona (vì các quy định lỏng lẻo của nó), và Khu vực Vịnh ở California (vì nhiều công ty xây dựng xe tự lái đặt trụ sở tại đây). Cả hai khu vực đều có thời tiết nắng đẹp. Năm 2016, Waymo mở rộng hoạt động sang Kirkland, Washington, đặc biệt là vì thời tiết mưa ở Kirkland, 3 nhưng vẫn còn nhiều dữ liệu xe tự lái cho thời tiết nắng hơn là thời tiết mưa hoặc tuyết.

Lấy mẫu không xác suất có thể là một cách nhanh chóng và dễ dàng để thu thập dữ liệu ban đầu để khởi động dự án của bạn. Tuy nhiên, để có các mô hình đáng tin cậy, bạn có thể muốn sử dụng lấy mẫu dựa trên xác suất, mà chúng ta sẽ đề cập tiếp theo.

## Lấy mẫu ngẫu nhiên đơn giản

Trong hình thức lấy mẫu ngẫu nhiên đơn giản nhất, bạn cấp cho tất cả các mẫu trong quần thể xác suất được chọn như nhau. 4 Ví dụ, bạn chọn ngẫu nhiên 10% dân số, cấp cho tất cả các thành viên của dân số này cơ hội được chọn là 10% như nhau.

Ưu điểm của phương pháp này là dễ thực hiện. Nhược điểm là các danh mục dữ liệu hiếm có thể không xuất hiện trong lựa chọn của bạn. Hãy xem xét trường hợp một lớp chỉ xuất hiện trong 0,01% dân số dữ liệu của bạn. Nếu bạn chọn ngẫu nhiên 1% dữ liệu của mình, các mẫu của lớp hiếm này sẽ không có khả năng được chọn. Các mô hình được huấn luyện trên lựa chọn này có thể nghĩ rằng lớp hiếm này không tồn tại.

## Lấy mẫu phân tầng

Để tránh nhược điểm của việc lấy mẫu ngẫu nhiên đơn giản, bạn có thể chia quần thể của mình thành các nhóm mà bạn quan tâm trước, sau đó lấy mẫu riêng từ mỗi nhóm. Ví dụ, để lấy mẫu 1% dữ liệu có hai lớp, A và B, bạn có thể lấy mẫu 1% từ lớp A và 1% từ lớp B. Bằng cách này, bất kể lớp A hoặc B hiếm đến mức nào, bạn sẽ đảm bảo rằng các mẫu từ nó sẽ được đưa vào lựa chọn. Mỗi nhóm được gọi là một tầng (stratum), và phương pháp này được gọi là lấy mẫu phân tầng (stratified sampling).

3 Rachel Lerman, 'Google Is Testing Its Self-Driving Car in Kirkland,' Seattle Times, 3 tháng 2 năm 2016, https://oreil.ly/3IA1V.

4 Quần thể ở đây đề cập đến một 'quần thể thống kê', một tập hợp (có thể vô hạn) của tất cả các mẫu có thể được lấy mẫu.

Một nhược điểm của phương pháp lấy mẫu này là không phải lúc nào cũng khả thi, chẳng hạn như khi không thể chia tất cả các mẫu thành các nhóm. Điều này đặc biệt khó khăn khi một mẫu có thể thuộc nhiều nhóm, như trong trường hợp các tác vụ đa nhãn. 5 Ví dụ, một mẫu có thể thuộc cả lớp A và lớp B.

## Lấy mẫu có trọng số

Trong lấy mẫu có trọng số, mỗi mẫu được gán một trọng số, quyết định xác suất được chọn của nó. Ví dụ, nếu bạn có ba mẫu A, B và C, và muốn chúng được chọn với xác suất tương ứng là 50%, 30% và 20%, bạn có thể gán cho chúng trọng số 0.5, 0.3 và 0.2.

Phương pháp này cho phép bạn tận dụng kiến thức chuyên môn. Ví dụ, nếu bạn biết rằng một tập hợp con dữ liệu nhất định, chẳng hạn như dữ liệu gần đây hơn, có giá trị hơn đối với mô hình của bạn và muốn nó có cơ hội được chọn cao hơn, bạn có thể gán cho nó trọng số cao hơn.

Điều này cũng giúp ích trong trường hợp dữ liệu bạn có đến từ một phân phối khác so với dữ liệu thực. Ví dụ, nếu trong dữ liệu của bạn, các mẫu màu đỏ chiếm 25% và các mẫu màu xanh chiếm 75%, nhưng bạn biết rằng trong thế giới thực, màu đỏ và màu xanh có xác suất xảy ra bằng nhau, bạn có thể gán cho các mẫu màu đỏ trọng số cao gấp ba lần các mẫu màu xanh.

Trong Python, bạn có thể thực hiện lấy mẫu có trọng số với `random.choices` như sau:

```
# Choose two items from the list such that 1, 2, 3, 4 each has # 20% chance of being selected, while 100 and 1000 each have only 10% chance. import random random.choices(population=[1, 2, 3, 4, 100, 1000], weights=[0.2, 0.2, 0.2, 0.2, 0.1, 0.1], k=2) # This is equivalent to the following random.choices(population=[1, 1, 2, 2, 3, 3, 4, 4, 100, 1000], k=2)
```

Một khái niệm phổ biến trong ML có liên quan chặt chẽ đến lấy mẫu có trọng số là trọng số mẫu (sample weights). Lấy mẫu có trọng số được sử dụng để chọn các mẫu để huấn luyện mô hình của bạn, trong khi trọng số mẫu được sử dụng để gán 'trọng số' hoặc 'tầm quan trọng' cho các mẫu huấn luyện. Các mẫu có trọng số cao hơn ảnh hưởng đến hàm mất mát nhiều hơn. Thay đổi trọng số mẫu có thể thay đổi đáng kể ranh giới quyết định của mô hình của bạn, như được thể hiện trong Hình 4-1.

5 Các tác vụ đa nhãn là các tác vụ mà một ví dụ có thể có nhiều nhãn.

Figure 4-1. Sample weights can affect the decision boundary. On the left is when all samples are given equal weights. On the right is when samples are given different weights. Source: scikit-learn 6

![Image](output_content/DMLS_artifacts/image_000030_ce0dc48e931be40b3ee2c4918da76caa79c1386143cf37d3e66346745c781be7.png)

## Lấy mẫu hồ chứa (Reservoir Sampling)

Lấy mẫu hồ chứa là một thuật toán hấp dẫn đặc biệt hữu ích khi bạn phải xử lý dữ liệu luồng, thường là những gì bạn có trong sản xuất.

Hãy tưởng tượng bạn có một luồng tweet đến và bạn muốn lấy mẫu một số lượng tweet nhất định, k, để phân tích hoặc huấn luyện mô hình. Bạn không biết có bao nhiêu tweet, nhưng bạn biết bạn không thể chứa tất cả chúng trong bộ nhớ, điều đó có nghĩa là bạn không biết trước xác suất mà một tweet nên được chọn. Bạn muốn đảm bảo rằng:

- Mỗi tweet có xác suất được chọn như nhau.
- Bạn có thể dừng thuật toán bất cứ lúc nào và các tweet được lấy mẫu với xác suất chính xác.

Một giải pháp cho vấn đề này là lấy mẫu hồ chứa. Thuật toán này liên quan đến một hồ chứa, có thể là một mảng, và bao gồm ba bước:

1. Đặt k phần tử đầu tiên vào hồ chứa.
2. Đối với mỗi phần tử thứ n đến, tạo một số ngẫu nhiên i sao cho 1 ≤ i ≤ n. 2.
3. Nếu 1 ≤ i ≤ k: thay thế phần tử thứ i trong hồ chứa bằng phần tử thứ n. Ngược lại, không làm gì cả.

6 'SVM: Weighted Samples,' scikit-learn, https://oreil.ly/BDqbk.

Điều này có nghĩa là mỗi phần tử thứ n đến có xác suất k/n nằm trong hồ chứa. Bạn cũng có thể chứng minh rằng mỗi phần tử trong hồ chứa có xác suất k/n nằm trong đó. Điều này có nghĩa là tất cả các mẫu đều có cơ hội được chọn như nhau. Nếu chúng ta dừng thuật toán bất cứ lúc nào, tất cả các mẫu trong hồ chứa đã được lấy mẫu với xác suất chính xác. Hình 4-2 cho thấy một ví dụ minh họa về cách lấy mẫu hồ chứa hoạt động.

Figure 4-2. A visualization of how reservoir sampling works

![Image](output_content/DMLS_artifacts/image_000031_d10d04cfd22b74eb6b8d0224001584c572abc0be9bfc3d9ca8fb120cac1a9e7e.png)

## Lấy mẫu quan trọng

Lấy mẫu quan trọng là một trong những phương pháp lấy mẫu quan trọng nhất, không chỉ trong ML. Nó cho phép chúng ta lấy mẫu từ một phân phối khi chúng ta chỉ có quyền truy cập vào một phân phối khác.

Hãy tưởng tượng bạn phải lấy mẫu x từ một phân phối P(x), nhưng P(x) thực sự đắt, chậm hoặc không khả thi để lấy mẫu. Tuy nhiên, bạn có một phân phối Q(x) dễ lấy mẫu hơn nhiều. Vì vậy, bạn lấy mẫu x từ Q(x) thay vì P(x) và trọng số mẫu này bằng P(x)/Q(x). Q(x) được gọi là phân phối đề xuất hoặc phân phối quan trọng. Q(x) có thể là bất kỳ phân phối nào miễn là Q(x) > 0 bất cứ khi nào P(x) ≠ 0. Phương trình sau đây cho thấy rằng theo kỳ vọng, x lấy mẫu từ P(x) bằng với x lấy mẫu từ Q(x) có trọng số bởi P(x)/Q(x):

<!-- formula-not-decoded -->

Một ví dụ về việc lấy mẫu quan trọng được sử dụng trong ML là học tăng cường dựa trên chính sách. Hãy xem xét trường hợp bạn muốn cập nhật chính sách của mình. Bạn muốn ước tính các hàm giá trị của chính sách mới, nhưng việc tính toán tổng phần thưởng khi thực hiện một hành động có thể tốn kém vì nó yêu cầu xem xét tất cả các kết quả có thể xảy ra cho đến cuối chân trời thời gian sau hành động đó. Tuy nhiên, nếu chính sách mới tương đối gần với chính sách cũ, bạn có thể tính toán tổng phần thưởng dựa trên chính sách cũ và điều chỉnh trọng số chúng theo chính sách mới. Phần thưởng từ chính sách cũ tạo nên phân phối đề xuất.

## Gán nhãn

Mặc dù có những hứa hẹn của ML không giám sát, hầu hết các mô hình ML trong sản xuất ngày nay là mô hình giám sát, có nghĩa là chúng cần dữ liệu đã gán nhãn để học. Hiệu suất của một mô hình ML vẫn phụ thuộc nhiều vào chất lượng và số lượng dữ liệu đã gán nhãn mà nó được huấn luyện.

Trong một buổi nói chuyện với sinh viên của tôi, Andrej Karpathy, giám đốc AI tại Tesla, đã chia sẻ một giai thoại về việc khi ông quyết định có một nhóm gán nhãn nội bộ, người tuyển dụng của ông đã hỏi ông cần nhóm này trong bao lâu. Ông trả lời: 'Chúng ta cần một nhóm kỹ sư trong bao lâu?' Gán nhãn dữ liệu đã từ một nhiệm vụ phụ trợ trở thành một chức năng cốt lõi của nhiều nhóm ML trong môi trường sản xuất.

Trong phần này, chúng ta sẽ thảo luận về thách thức trong việc thu thập nhãn cho dữ liệu của bạn. Đầu tiên, chúng ta sẽ thảo luận về phương pháp gán nhãn thường xuất hiện đầu tiên trong tâm trí các nhà khoa học dữ liệu khi nói về gán nhãn: gán nhãn thủ công. Sau đó, chúng ta sẽ thảo luận về các tác vụ với nhãn tự nhiên, là các tác vụ mà nhãn có thể được suy ra từ hệ thống mà không cần chú thích của con người, tiếp theo là phải làm gì khi thiếu nhãn tự nhiên và nhãn thủ công.

## Nhãn thủ công

Bất cứ ai đã từng làm việc với dữ liệu trong môi trường sản xuất có lẽ đều cảm nhận được điều này một cách sâu sắc: việc thu thập nhãn thủ công cho dữ liệu của bạn rất khó khăn vì nhiều lý do. Thứ nhất, việc gán nhãn dữ liệu thủ công có thể tốn kém, đặc biệt nếu yêu cầu chuyên môn về lĩnh vực. Để phân loại xem một bình luận có phải là spam hay không, bạn có thể tìm thấy 20 người chú thích trên một nền tảng crowdsourcing và đào tạo họ trong 15 phút để gán nhãn dữ liệu của bạn. Tuy nhiên, nếu bạn muốn gán nhãn ảnh chụp X-quang ngực, bạn sẽ cần tìm các bác sĩ X-quang được chứng nhận, những người có thời gian hạn chế và chi phí đắt đỏ.

Thứ hai, việc gán nhãn thủ công gây ra mối đe dọa đối với quyền riêng tư dữ liệu. Gán nhãn thủ công có nghĩa là ai đó phải xem dữ liệu của bạn, điều này không phải lúc nào cũng khả thi nếu dữ liệu của bạn có các yêu cầu quyền riêng tư nghiêm ngặt. Ví dụ, bạn không thể chỉ gửi hồ sơ y tế của bệnh nhân hoặc thông tin tài chính bí mật của công ty bạn cho một dịch vụ bên thứ ba để gán nhãn. Trong nhiều trường hợp, dữ liệu của bạn thậm chí có thể không được phép rời khỏi tổ chức của bạn, và bạn có thể phải thuê hoặc hợp đồng với những người chú thích để gán nhãn dữ liệu của bạn tại chỗ.

Thứ ba, việc gán nhãn thủ công rất chậm. Ví dụ, việc ghi chép chính xác lời nói ở cấp độ ngữ âm có thể mất gấp 400 lần thời lượng lời nói. 7 Vì vậy, nếu bạn muốn chú thích 1 giờ lời nói, sẽ mất 400 giờ hoặc gần 3 tháng để một người thực hiện. Trong một nghiên cứu sử dụng ML để giúp phân loại ung thư phổi từ ảnh X-quang, các đồng nghiệp của tôi đã phải đợi gần một năm để thu thập đủ nhãn.

7 Xiaojin Zhu, 'Semi-Supervised Learning with Graphs' (luận văn tiến sĩ, Đại học Carnegie Mellon, 2005), https://oreil.ly/VYy4C.

Gán nhãn chậm dẫn đến tốc độ lặp lại chậm và làm cho mô hình của bạn kém thích nghi với các môi trường và yêu cầu thay đổi. Nếu nhiệm vụ thay đổi hoặc dữ liệu thay đổi, bạn sẽ phải đợi dữ liệu của mình được gán nhãn lại trước khi cập nhật mô hình. Hãy tưởng tượng kịch bản khi bạn có một mô hình phân tích cảm xúc để phân tích cảm xúc của mọi tweet nhắc đến thương hiệu của bạn. Nó chỉ có hai lớp: TIÊU CỰC và TÍCH CỰC. Tuy nhiên, sau khi triển khai, nhóm PR của bạn nhận ra rằng thiệt hại lớn nhất đến từ các tweet tức giận và họ muốn giải quyết các tin nhắn tức giận nhanh hơn. Vì vậy, bạn phải cập nhật mô hình phân tích cảm xúc của mình để có ba lớp: TIÊU CỰC, TÍCH CỰC và TỨC GIẬN. Để làm như vậy, bạn sẽ cần xem lại dữ liệu của mình để xem những ví dụ huấn luyện hiện có nào nên được gán nhãn lại là TỨC GIẬN. Nếu bạn không có đủ ví dụ TỨC GIẬN, bạn sẽ phải thu thập thêm dữ liệu. Quá trình này càng mất nhiều thời gian, hiệu suất mô hình hiện có của bạn sẽ càng suy giảm.

## Đa nhãn

Thông thường, để có đủ dữ liệu đã gán nhãn, các công ty phải sử dụng dữ liệu từ nhiều nguồn và dựa vào nhiều người chú thích có trình độ chuyên môn khác nhau. Các nguồn dữ liệu và người chú thích khác nhau này cũng có các mức độ chính xác khác nhau. Điều này dẫn đến vấn đề mơ hồ về nhãn hoặc đa nhãn: phải làm gì khi có nhiều nhãn mâu thuẫn cho một phiên bản dữ liệu.

Hãy xem xét nhiệm vụ nhận dạng thực thể đơn giản này. Bạn giao cho ba người chú thích mẫu sau và yêu cầu họ chú thích tất cả các thực thể mà họ có thể tìm thấy:

Darth Sidious, được biết đến đơn giản là Hoàng đế, là một Chúa tể Bóng tối của Sith, người đã trị vì thiên hà với tư cách là Hoàng đế Thiên hà của Đế chế Thiên hà thứ nhất.

Bạn nhận được ba giải pháp khác nhau, như trong Bảng 4-1. Ba người chú thích đã xác định các thực thể khác nhau. Mô hình của bạn nên được huấn luyện dựa trên cái nào? Một mô hình được huấn luyện trên dữ liệu do người chú thích 1 gán nhãn sẽ hoạt động rất khác so với một mô hình được huấn luyện trên dữ liệu do người chú thích 2 gán nhãn.

Bảng 4-1. Các thực thể được xác định bởi các người chú thích khác nhau có thể rất khác nhau

| Người chú thích | # thực thể | Chú thích                                                                                                                                                                                           |
|----------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1              | 3          | [ Darth Sidious ], được biết đến đơn giản là Hoàng đế, là một [ Chúa tể Bóng tối của Sith ] người đã trị vì thiên hà với tư cách là [ Hoàng đế Thiên hà của Đế chế Thiên hà thứ nhất ].             |
| 2              | 6          | [ Darth Sidious ], được biết đến đơn giản là [ Hoàng đế ], là một [ Chúa tể Bóng tối ] của [ Sith ] người đã trị vì thiên hà với tư cách là [ Hoàng đế Thiên hà ] của [ Đế chế Thiên hà thứ nhất ]. |
| 3              | 4          | [ Darth Sidious ], được biết đến đơn giản là [ Hoàng đế ], là một [ Chúa tể Bóng tối của Sith ] người đã trị vì thiên hà với tư cách là [ Hoàng đế Thiên hà của Đế chế Thiên hà thứ nhất ].         |

Sự bất đồng giữa những người chú thích là cực kỳ phổ biến. Mức độ chuyên môn miền càng cao, khả năng bất đồng trong chú thích càng lớn. 8 Nếu một chuyên gia con người cho rằng nhãn phải là A trong khi một người khác tin rằng nó phải là B, làm thế nào chúng ta giải quyết xung đột này để có được một sự thật duy nhất? Nếu các chuyên gia con người không thể đồng ý về một nhãn, thì hiệu suất ở cấp độ con người có nghĩa là gì?

Để giảm thiểu sự bất đồng giữa các người chú thích, điều quan trọng là phải có một định nghĩa vấn đề rõ ràng. Ví dụ, trong tác vụ nhận dạng thực thể trước đó, một số bất đồng có thể đã được loại bỏ nếu chúng ta làm rõ rằng trong trường hợp có nhiều thực thể khả thi, hãy chọn thực thể bao gồm chuỗi con dài nhất. Điều này có nghĩa là Hoàng đế Thiên hà của Đế chế Thiên hà thứ nhất thay vì Hoàng đế Thiên hà và Đế chế Thiên hà thứ nhất. Thứ hai, bạn cần tích hợp định nghĩa đó vào quá trình đào tạo của người chú thích để đảm bảo rằng tất cả người chú thích đều hiểu các quy tắc.

## Nguồn gốc dữ liệu

Việc sử dụng dữ liệu từ nhiều nguồn một cách bừa bãi, được tạo ra bởi những người chú thích khác nhau, mà không kiểm tra chất lượng của chúng có thể khiến mô hình của bạn thất bại một cách bí ẩn. Hãy xem xét một trường hợp khi bạn đã huấn luyện một mô hình khá tốt với 100K mẫu dữ liệu. Các kỹ sư ML của bạn tự tin rằng nhiều dữ liệu hơn sẽ cải thiện hiệu suất mô hình, vì vậy bạn chi rất nhiều tiền để thuê những người chú thích gán nhãn thêm một triệu mẫu dữ liệu.

Tuy nhiên, hiệu suất mô hình thực sự giảm sau khi được huấn luyện trên dữ liệu mới. Lý do là một triệu mẫu mới đã được crowdsourcing cho những người chú thích đã gán nhãn dữ liệu với độ chính xác thấp hơn nhiều so với dữ liệu gốc. Việc khắc phục điều này có thể đặc biệt khó khăn nếu bạn đã trộn lẫn dữ liệu của mình và không thể phân biệt dữ liệu mới với dữ liệu cũ.

Việc theo dõi nguồn gốc của từng mẫu dữ liệu cũng như các nhãn của nó là một thông lệ tốt, một kỹ thuật được gọi là **nguồn gốc dữ liệu** (data lineage). Nguồn gốc dữ liệu giúp bạn vừa phát hiện các sai lệch tiềm ẩn trong dữ liệu vừa gỡ lỗi các mô hình của bạn. Ví dụ, nếu mô hình của bạn thất bại chủ yếu trên các mẫu dữ liệu mới được thu thập gần đây, bạn có thể muốn xem xét cách dữ liệu mới được thu thập. Hơn một lần, chúng tôi đã phát hiện ra rằng vấn đề không phải ở mô hình của chúng tôi, mà là do số lượng nhãn sai bất thường cao trong dữ liệu mà chúng tôi đã thu thập gần đây.

8 Nếu một thứ gì đó quá rõ ràng để gán nhãn, bạn sẽ không cần chuyên môn miền.

## Nhãn tự nhiên

Gán nhãn thủ công không phải là nguồn duy nhất cho nhãn. Bạn có thể may mắn làm việc với các nhiệm vụ có nhãn tự nhiên. Các nhiệm vụ có nhãn tự nhiên là các nhiệm vụ mà dự đoán của mô hình có thể được hệ thống tự động đánh giá hoặc đánh giá một phần. Một ví dụ là mô hình ước tính thời gian đến cho một tuyến đường nhất định trên Google Maps. Nếu bạn đi tuyến đường đó, vào cuối chuyến đi của bạn, Google Maps biết chuyến đi thực sự mất bao lâu, và do đó có thể đánh giá độ chính xác của thời gian đến dự đoán. Một ví dụ khác là dự đoán giá cổ phiếu. Nếu mô hình của bạn dự đoán giá cổ phiếu trong hai phút tới, thì sau hai phút, bạn có thể so sánh giá dự đoán với giá thực tế.

Ví dụ điển hình về các tác vụ có nhãn tự nhiên là hệ thống đề xuất. Mục tiêu của hệ thống đề xuất là giới thiệu cho người dùng các mục phù hợp với họ. Việc người dùng nhấp vào mục được đề xuất hay không có thể được coi là phản hồi cho đề xuất đó. Một đề xuất được nhấp vào có thể được coi là tốt (tức là nhãn là TÍCH CỰC) và một đề xuất không được nhấp vào sau một khoảng thời gian, ví dụ 10 phút, có thể được coi là xấu (tức là nhãn là TIÊU CỰC).

Nhiều nhiệm vụ có thể được đóng khung thành các nhiệm vụ đề xuất. Ví dụ, bạn có thể đóng khung nhiệm vụ dự đoán tỷ lệ nhấp quảng cáo thành việc đề xuất các quảng cáo phù hợp nhất cho người dùng dựa trên lịch sử hoạt động và hồ sơ của họ. Các nhãn tự nhiên được suy ra từ hành vi người dùng như nhấp chuột và xếp hạng cũng được gọi là **nhãn hành vi**.

Ngay cả khi nhiệm vụ của bạn không có nhãn tự nhiên, bạn vẫn có thể thiết lập hệ thống của mình theo cách cho phép bạn thu thập một số phản hồi về mô hình của mình. Ví dụ, nếu bạn đang xây dựng một hệ thống dịch máy như Google Dịch, bạn có thể có tùy chọn cho cộng đồng gửi các bản dịch thay thế cho các bản dịch kém – những bản dịch thay thế này có thể được sử dụng để huấn luyện phiên bản tiếp theo của mô hình của bạn (mặc dù bạn có thể muốn xem xét các bản dịch được đề xuất này trước). Xếp hạng tin tức không phải là một nhiệm vụ có nhãn tự nhiên, nhưng bằng cách thêm nút Thích và các biểu tượng cảm xúc khác vào mỗi mục tin tức, Facebook có thể thu thập phản hồi về thuật toán xếp hạng của họ.

Các nhiệm vụ có nhãn tự nhiên khá phổ biến trong ngành. Trong một khảo sát 86 công ty trong mạng lưới của tôi, tôi thấy rằng 63% trong số họ làm việc với các nhiệm vụ có nhãn tự nhiên, như được thể hiện trong Hình 4-3. Điều này không có nghĩa là 63% các nhiệm vụ có thể hưởng lợi từ các giải pháp ML có nhãn tự nhiên. Điều có nhiều khả năng hơn là các công ty thấy dễ dàng và rẻ hơn để bắt đầu với các nhiệm vụ có nhãn tự nhiên.

Figure 4-3. Sixty-three percent of companies in my network work on tasks with natural labels. The percentages don't sum to 1 because a company can work with tasks with different label sources. 9

![Image](output_content/DMLS_artifacts/image_000032_0aab0ad15ff0d911e134c696c6ba110dce69f6dd72c72a25a8340a0761f200e7.png)

Trong ví dụ trước, một đề xuất không được nhấp vào sau một khoảng thời gian có thể được coi là xấu. Đây được gọi là **nhãn ẩn** (implicit label), vì nhãn tiêu cực này được suy đoán từ việc thiếu nhãn tích cực. Nó khác với **nhãn rõ ràng** (explicit labels) nơi người dùng thể hiện rõ ràng phản hồi của họ về một đề xuất bằng cách đánh giá thấp hoặc bỏ phiếu xuống.

## Độ dài vòng lặp phản hồi

Đối với các tác vụ có nhãn tự nhiên thực tế, thời gian từ khi một dự đoán được đưa ra cho đến khi phản hồi về nó được cung cấp là **độ dài vòng lặp phản hồi**. Các tác vụ có vòng lặp phản hồi ngắn là các tác vụ mà nhãn thường có sẵn trong vòng vài phút. Nhiều hệ thống đề xuất có vòng lặp phản hồi ngắn. Nếu các mục được đề xuất là sản phẩm liên quan trên Amazon hoặc những người để theo dõi trên Twitter, thời gian giữa khi mục được đề xuất cho đến khi nó được nhấp vào, nếu có, là ngắn.

9 Chúng ta sẽ đề cập đến các nhãn có thể lập trình trong phần 'Giám sát yếu' ở trang 95.

Tuy nhiên, không phải tất cả các hệ thống đề xuất đều có vòng lặp phản hồi dài hàng phút. Nếu bạn làm việc với các loại nội dung dài hơn như bài đăng trên blog hoặc bài viết hoặc video YouTube, vòng lặp phản hồi có thể kéo dài hàng giờ. Nếu bạn xây dựng một hệ thống để đề xuất quần áo cho người dùng như hệ thống của Stitch Fix, bạn sẽ không nhận được phản hồi cho đến khi người dùng nhận được các món đồ và thử chúng, điều này có thể mất vài tuần sau đó.

## Các loại phản hồi người dùng khác nhau

Nếu bạn muốn trích xuất nhãn từ phản hồi của người dùng, điều quan trọng cần lưu ý là có nhiều loại phản hồi khác nhau của người dùng. Chúng có thể xảy ra ở các giai đoạn khác nhau trong hành trình của người dùng trên ứng dụng của bạn và khác nhau về khối lượng, cường độ tín hiệu và độ dài vòng lặp phản hồi.

Ví dụ, hãy xem xét một ứng dụng thương mại điện tử tương tự như Amazon. Các loại phản hồi mà người dùng trên ứng dụng này có thể cung cấp có thể bao gồm nhấp vào đề xuất sản phẩm, thêm sản phẩm vào giỏ hàng, mua sản phẩm, đánh giá, để lại nhận xét và trả lại sản phẩm đã mua trước đó.

Việc nhấp vào một sản phẩm xảy ra nhanh hơn và thường xuyên hơn nhiều (và do đó tạo ra khối lượng lớn hơn) so với việc mua một sản phẩm. Tuy nhiên, mua một sản phẩm là một tín hiệu mạnh mẽ hơn nhiều về việc người dùng có thích sản phẩm đó hay không so với việc chỉ nhấp vào nó.

Khi xây dựng một hệ thống đề xuất sản phẩm, nhiều công ty tập trung vào việc tối ưu hóa cho số lượt nhấp, điều này mang lại cho họ khối lượng phản hồi cao hơn để đánh giá mô hình của họ. Tuy nhiên, một số công ty tập trung vào số lượt mua, điều này mang lại cho họ một tín hiệu mạnh mẽ hơn, cũng tương quan nhiều hơn với các chỉ số kinh doanh của họ (ví dụ: doanh thu từ bán sản phẩm). Cả hai cách tiếp cận đều hợp lệ. Không có câu trả lời xác định về loại phản hồi bạn nên tối ưu hóa cho trường hợp sử dụng của mình, và điều này đòi hỏi những cuộc thảo luận nghiêm túc giữa tất cả các bên liên quan.

Việc chọn độ dài cửa sổ phù hợp đòi hỏi sự cân nhắc kỹ lưỡng, vì nó liên quan đến sự đánh đổi giữa tốc độ và độ chính xác. Độ dài cửa sổ ngắn có nghĩa là bạn có thể thu thập nhãn nhanh hơn, cho phép bạn sử dụng các nhãn này để phát hiện các vấn đề với mô hình của bạn và giải quyết những vấn đề đó càng sớm càng tốt. Tuy nhiên, độ dài cửa sổ ngắn cũng có nghĩa là bạn có thể gán nhãn một đề xuất là xấu quá sớm trước khi nó được nhấp vào.

Bất kể bạn đặt độ dài cửa sổ là bao nhiêu, vẫn có thể có các nhãn tiêu cực sớm. Đầu năm 2021, một nghiên cứu của nhóm Ads tại Twitter đã phát hiện ra rằng mặc dù phần lớn số lượt nhấp vào quảng cáo xảy ra trong vòng năm phút đầu tiên, một số lượt nhấp

xảy ra hàng giờ sau khi quảng cáo được hiển thị. 10 Điều này có nghĩa là loại nhãn này có xu hướng đưa ra ước tính thấp hơn tỷ lệ nhấp thực tế. Nếu bạn chỉ ghi lại 1.000 nhãn TÍCH CỰC, số lượt nhấp thực tế có thể cao hơn một chút so với 1.000.

Đối với các tác vụ có vòng lặp phản hồi dài, nhãn tự nhiên có thể không đến trong nhiều tuần hoặc thậm chí nhiều tháng. Phát hiện gian lận là một ví dụ về một tác vụ có vòng lặp phản hồi dài. Trong một khoảng thời gian nhất định sau một giao dịch, người dùng có thể tranh chấp liệu giao dịch đó có gian lận hay không. Ví dụ, khi một khách hàng đọc bảng sao kê thẻ tín dụng của họ và thấy một giao dịch mà họ không nhận ra, họ có thể tranh chấp nó với ngân hàng của họ, cung cấp cho ngân hàng phản hồi để gắn nhãn giao dịch đó là gian lận. Một cửa sổ tranh chấp điển hình là từ một đến ba tháng. Sau khi cửa sổ tranh chấp đã qua, nếu không có tranh chấp từ người dùng, bạn có thể coi giao dịch đó là hợp pháp.

Các nhãn có vòng lặp phản hồi dài hữu ích cho việc báo cáo hiệu suất của mô hình trong các báo cáo kinh doanh hàng quý hoặc hàng năm. Tuy nhiên, chúng không hữu ích lắm nếu bạn muốn phát hiện các vấn đề với mô hình của mình càng sớm càng tốt. Nếu có vấn đề với mô hình phát hiện gian lận của bạn và bạn mất nhiều tháng để phát hiện ra, thì vào thời điểm vấn đề được khắc phục, tất cả các giao dịch gian lận mà mô hình lỗi của bạn đã để lọt có thể đã khiến một doanh nghiệp nhỏ phá sản.

## Xử lý khi thiếu nhãn

Vì những thách thức trong việc thu thập đủ nhãn chất lượng cao, nhiều kỹ thuật đã được phát triển để giải quyết các vấn đề phát sinh. Trong phần này, chúng ta sẽ đề cập đến bốn kỹ thuật đó: giám sát yếu, bán giám sát, học chuyển giao và học tích cực. Một bản tóm tắt các phương pháp này được thể hiện trong Bảng 4-2.

Bảng 4-2. Tóm tắt bốn kỹ thuật xử lý khi thiếu dữ liệu gán nhãn thủ công

| Phương pháp        | Cách thực hiện                                                 | Cần dữ liệu thực tế không?                                                                                                                                                                                |
|--------------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Giám sát yếu       | Tận dụng các heuristic (thường nhiễu) để tạo nhãn              | Không, nhưng một số ít nhãn được khuyến nghị để hướng dẫn phát triển heuristic                                                                                                                            |
| Bán giám sát       | Tận dụng các giả định cấu trúc để tạo nhãn                      | Có, một số ít nhãn ban đầu làm hạt giống để tạo ra nhiều nhãn hơn                                                                                                                                     |
| Học chuyển giao    | Tận dụng các mô hình đã được huấn luyện trước trên một tác vụ khác cho tác vụ mới của bạn | Không đối với học không mẫu (zero-shot learning) Có đối với tinh chỉnh (fine-tuning), mặc dù số lượng dữ liệu thực tế cần thiết thường nhỏ hơn nhiều so với khi bạn huấn luyện mô hình từ đầu |
| Học tích cực       | Gán nhãn các mẫu dữ liệu hữu ích nhất cho mô hình của bạn      | Có                                                                                                                                                                                                      |

## Giám sát yếu

Nếu gán nhãn thủ công có quá nhiều vấn đề, thì sao nếu chúng ta không sử dụng nhãn thủ công nào cả? Một cách tiếp cận đã trở nên phổ biến là giám sát yếu (weak supervision). Một trong những công cụ mã nguồn mở phổ biến nhất cho giám sát yếu là Snorkel, được phát triển tại Phòng thí nghiệm AI Stanford. 11 Thấu hiểu đằng sau giám sát yếu là mọi người dựa vào các quy tắc heuristic, có thể được phát triển với chuyên môn trong lĩnh vực, để gán nhãn dữ liệu. Ví dụ, một bác sĩ có thể sử dụng các quy tắc heuristic sau để quyết định xem trường hợp của bệnh nhân có nên được ưu tiên là khẩn cấp hay không:

Nếu ghi chú của y tá đề cập đến một tình trạng nghiêm trọng như viêm phổi, trường hợp của bệnh nhân nên được xem xét ưu tiên.

Các thư viện như Snorkel được xây dựng xung quanh khái niệm **hàm gán nhãn (labeling function - LF)**: một hàm mã hóa các heuristic. Các heuristic trên có thể được thể hiện bằng hàm sau:

<!-- formula-not-decoded -->

Các LF có thể mã hóa nhiều loại heuristic khác nhau. Dưới đây là một số trong số đó:

## Heuristic từ khóa

- Như ví dụ trên

## Biểu thức chính quy

Chẳng hạn như nếu ghi chú khớp hoặc không khớp với một biểu thức chính quy cụ thể

- Tra cứu cơ sở dữ liệu

Chẳng hạn như nếu ghi chú chứa bệnh được liệt kê trong danh sách bệnh nguy hiểm
