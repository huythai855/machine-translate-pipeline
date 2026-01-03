![Image](output_content/DMLS_artifacts/image_000001_0ab75191b372af1d3855331f5b9565fd4e96c339f195c56973786b301b894ce7.png)

<div class="page-break"></div>

## Lời khen ngợi dành cho Designing Machine Learning Systems

Một kỹ sư học máy hiệu quả cần biết rất nhiều thông tin. Thật khó để lọc bỏ những thứ không cần thiết để có được thông tin phù hợp nhất, nhưng Chip đã làm được điều đó một cách đáng ngưỡng mộ với cuốn sách này. Nếu bạn nghiêm túc về ML trong môi trường sản xuất và quan tâm đến cách thiết kế và triển khai các hệ thống ML từ đầu đến cuối, cuốn sách này là điều cần thiết.

-Laurence Moroney, Trưởng nhóm AI và ML, Google

Một trong những tài liệu tốt nhất tập trung vào các nguyên tắc cơ bản đằng sau việc thiết kế hệ thống ML cho sản xuất. Một cuốn sách phải đọc để điều hướng bối cảnh công cụ và tùy chọn nền tảng luôn thay đổi.

-Goku Mohandas, Người sáng lập Made With ML

Cuốn cẩm nang của Chip là cuốn sách chúng ta xứng đáng có và là cuốn sách chúng ta cần ngay lúc này. Trong một hệ sinh thái đang phát triển nhưng hỗn loạn, cái nhìn có nguyên tắc này về ML từ đầu đến cuối vừa là bản đồ vừa là la bàn của bạn: một cuốn sách phải đọc cho các học viên trong và ngoài Big Tech—đặc biệt là những người làm việc ở 'quy mô hợp lý'. Cuốn sách này cũng sẽ hấp dẫn các nhà lãnh đạo dữ liệu đang tìm kiếm các phương pháp hay nhất về cách triển khai, quản lý và giám sát các hệ thống trong thực tế.

-Jacopo Tagliabue, Giám đốc AI, Coveo; Phó giáo sư MLSys, NYU

Đây đơn giản là cuốn sách hay nhất bạn có thể đọc về cách xây dựng, triển khai và mở rộng các mô hình học máy tại một công ty để đạt được tác động tối đa. Chip là một giáo viên bậc thầy, và sự rộng lớn cũng như sâu sắc trong kiến thức của cô ấy là vô song.

-Josh Wills, Kỹ sư phần mềm tại WeaveGrid và cựu Giám đốc Kỹ thuật Dữ liệu, Slack

Đây là cuốn sách tôi ước mình đã đọc khi bắt đầu làm kỹ sư ML.

-Shreya Shankar, Sinh viên Tiến sĩ MLOps

Designing Machine Learning Systems là một sự bổ sung đáng hoan nghênh cho lĩnh vực học máy ứng dụng. Cuốn sách cung cấp một hướng dẫn chi tiết cho những người xây dựng hệ thống học máy từ đầu đến cuối. Chip Huyen viết từ kinh nghiệm thực tế sâu rộng của mình trong việc xây dựng các ứng dụng học máy trong thế giới thực.

-Brian Spiering, Giảng viên Khoa học Dữ liệu tại Metis

Chip thực sự là một chuyên gia đẳng cấp thế giới về các hệ thống học máy, cũng như một nhà văn xuất sắc. Cả hai điều này đều thể hiện rõ trong cuốn sách này, đây là một tài liệu tuyệt vời cho bất kỳ ai muốn tìm hiểu về chủ đề này.

-Andrey Kurenkov, Nghiên cứu sinh Tiến sĩ tại Phòng thí nghiệm AI Stanford

Chip Huyen đã tạo ra một sự bổ sung quan trọng vào kho tàng tài liệu học máy – một cuốn sách có kiến thức sâu rộng về các nguyên tắc cơ bản của ML, nhưng có một cách tiếp cận cụ thể và thực tế hơn hầu hết các cuốn sách khác. Việc chỉ tập trung vào các yêu cầu kinh doanh là điều không phổ biến và có giá trị. Cuốn sách này sẽ gây tiếng vang với các kỹ sư mới bắt đầu với ML và với những người khác trong bất kỳ bộ phận nào của tổ chức đang cố gắng hiểu cách ML hoạt động.

-Todd Underwood, Giám đốc Kỹ thuật Cấp cao về ML SRE, Google, và Đồng tác giả của Reliable Machine Learning

<div class="page-break"></div>

## Mục lục

| Lời nói đầu. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . ix |
|:---------------------------------------------------------------------------------------------------------------|:-----|
| 1. Tổng quan về các hệ thống học máy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . 1 |
| Khi nào nên sử dụng học máy | 3 |
| Các trường hợp sử dụng học máy | 9 |
| Hiểu các hệ thống học máy | 12 |
| Học máy trong nghiên cứu so với trong sản phẩm thực tế | 12 |
| Hệ thống học máy so với phần mềm truyền thống | 22 |
| Tóm tắt | 23 |
| 2. Giới thiệu về thiết kế hệ thống học máy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 25 |
| Mục tiêu kinh doanh và ML | 26 |
| Yêu cầu đối với hệ thống ML | 29 |
| Độ tin cậy | 29 |
| Khả năng mở rộng | 30 |
| Khả năng bảo trì | 31 |
| Khả năng thích ứng | 31 |
| Quy trình lặp đi lặp lại | 32 |
| Định hình các bài toán ML | 35 |
| Các loại tác vụ ML | 36 |
| Hàm mục tiêu | 40 |
| Tư duy so với Dữ liệu | 43 |
| Tóm tắt | 46 |
| 3. Các nguyên tắc cơ bản về kỹ thuật dữ liệu. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 49 |
| Nguồn dữ liệu | 50 |
| Định dạng dữ liệu JSON | 53 54 |

4.

5.

| Định dạng theo hàng so với theo cột | 54 |
|:------------------------------------------------------------------|:----|
| Định dạng văn bản so với nhị phân | 57 |
| Các mô hình dữ liệu | 58 |
| Mô hình quan hệ | 59 |
| NoSQL | 63 |
| Dữ liệu có cấu trúc so với không có cấu trúc | 66 |
| Công cụ lưu trữ và xử lý dữ liệu | 67 |
| Xử lý giao dịch và phân tích | 67 |
| ETL: Trích xuất, Biến đổi và Tải | 70 |
| Các chế độ luồng dữ liệu | 72 |
| Dữ liệu đi qua cơ sở dữ liệu | 72 |
| Dữ liệu đi qua các dịch vụ | 73 |
| Dữ liệu đi qua truyền tải thời gian thực | 74 |
| Xử lý theo lô so với xử lý luồng | 78 |
| Tóm tắt | 79 |
| Dữ liệu huấn luyện. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 81 |
| Lấy mẫu | 82 |
| Lấy mẫu không xác suất | 83 |
| Lấy mẫu ngẫu nhiên đơn giản | 84 |
| Lấy mẫu phân tầng | 84 |
| Lấy mẫu có trọng số | 85 |
| Lấy mẫu Reservoir | 86 |
| Lấy mẫu quan trọng | 87 |
| Gán nhãn | 88 |
| Nhãn thủ công | 88 |
| Nhãn tự nhiên | 91 |
| Xử lý việc thiếu nhãn | 94 |
| Mất cân bằng lớp | 102 |
| Thách thức của mất cân bằng lớp | 103 |
| Xử lý mất cân bằng lớp | 105 |
| Tăng cường dữ liệu | 113 |
| Các phép biến đổi đơn giản bảo toàn nhãn | 114 |
| Nhiễu loạn | 114 |
| Tổng hợp dữ liệu | 116 |
| Tóm tắt | 118 |
| Kỹ thuật đặc trưng. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 119 |
| Các đặc trưng đã học so với các đặc trưng được kỹ thuật | 120 |
| Các thao tác kỹ thuật đặc trưng phổ biến | 123 |
| Xử lý các giá trị bị thiếu | 123 |
| Tỷ lệ hóa | 126 |

6.

7.

| Rời rạc hóa | 128 |
|:-----------------------------------------------------------------------------------------------------------------------|:------|
| Mã hóa các đặc trưng phân loại | 129 |
| Kết hợp đặc trưng | 132 |
| Nhúng vị trí rời rạc và liên tục | 133 |
| Rò rỉ dữ liệu | 135 |
| Các nguyên nhân phổ biến gây rò rỉ dữ liệu | 137 |
| Phát hiện rò rỉ dữ liệu | 140 |
| Kỹ thuật các đặc trưng tốt | 141 |
| Tầm quan trọng của đặc trưng | 142 |
| Khả năng khái quát hóa đặc trưng | 144 |
| Tóm tắt | 146 |
| Phát triển mô hình và đánh giá ngoại tuyến. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 149 |
| Phát triển và huấn luyện mô hình | 150 |
| Đánh giá các mô hình ML | 150 |
| Tập hợp | 156 |
| Theo dõi và tạo phiên bản thử nghiệm | 162 |
| Huấn luyện phân tán | 168 |
| AutoML | 172 |
| Đánh giá mô hình ngoại tuyến | 178 |
| Đường cơ sở | 179 |
| Phương pháp đánh giá | 181 |
| Tóm tắt | 188 |
| Triển khai mô hình và dịch vụ dự đoán. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 191 |
| Những lầm tưởng về triển khai học máy | 194 |
| Lầm tưởng 1: Bạn chỉ triển khai một hoặc hai mô hình ML cùng lúc | 194 |
| Lầm tưởng 2: Nếu chúng ta không làm gì, hiệu suất mô hình vẫn giữ nguyên | 195 |
| Lầm tưởng 3: Bạn sẽ không cần cập nhật mô hình của mình nhiều | 196 |
| Lầm tưởng 4: Hầu hết các kỹ sư ML không cần lo lắng về quy mô | 196 |
| Dự đoán theo lô so với dự đoán trực tuyến | 197 |
| Từ dự đoán theo lô đến dự đoán trực tuyến | 201 |
| Thống nhất pipeline theo lô và pipeline luồng | 203 |
| Nén mô hình | 206 |
| Phân tích yếu tố hạng thấp | 206 |
| Chưng cất tri thức | 208 |
| Tỉa cây | 208 |
| Lượng tử hóa | 209 |
| ML trên đám mây và trên thiết bị biên | 212 |
| Biên dịch và tối ưu hóa mô hình cho thiết bị biên | 214 |
| ML trên trình duyệt | 222 |
| Tóm tắt | 223 |

|

10.

| 8. Thay đổi phân phối dữ liệu và giám sát. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 225 |
|:------------------------------------------------------------------------------------------------|:----|
| Các nguyên nhân gây lỗi hệ thống ML | 226 |
| Lỗi hệ thống phần mềm | 227 |
| Lỗi cụ thể của ML | 229 |
| Thay đổi phân phối dữ liệu | 237 |
| Các loại thay đổi phân phối dữ liệu | 237 |
| Thay đổi phân phối dữ liệu chung | 241 |
| Phát hiện thay đổi phân phối dữ liệu | 242 |
| Xử lý thay đổi phân phối dữ liệu | 248 |
| Giám sát và khả năng quan sát | 250 |
| Các chỉ số cụ thể của ML | 251 |
| Hộp công cụ giám sát | 256 |
| Khả năng quan sát | 259 |
| Tóm tắt | 261 |
| 9. Học liên tục và kiểm thử trong môi trường sản xuất. . . . . . . . . . . . . . . . . . . . . . | . 263 |
| Học liên tục | 264 |
| Huấn luyện lại không trạng thái so với huấn luyện có trạng thái | 265 |
| Tại sao phải học liên tục? | 268 |
| Thách thức của học liên tục | 270 |
| Bốn giai đoạn của học liên tục | 274 |
| Tần suất cập nhật mô hình của bạn | 279 |
| Kiểm thử trong môi trường sản xuất | 281 |
| Triển khai bóng | 282 |
| Thử nghiệm A/B | 283 |
| Phát hành Canary | 285 |
| Thử nghiệm xen kẽ | 285 |
| Bandits | 287 |
| Tóm tắt | 291 |
| Cơ sở hạ tầng và công cụ cho MLOps. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 293 |
| Lưu trữ và tính toán | 297 |
| Đám mây công cộng so với trung tâm dữ liệu riêng | 300 |
| Môi trường phát triển | 302 |
| Thiết lập môi trường phát triển | 303 |
| Tiêu chuẩn hóa môi trường phát triển | 306 |
| Từ Dev đến Prod: Container | 308 |
| Quản lý tài nguyên | 311 |
| Cron, Trình lập lịch và Trình điều phối | 311 |
| Quản lý quy trình làm việc khoa học dữ liệu | 314 |
| Triển khai mô hình nền tảng ML | 319 320 |

| Kho mô hình | 321 |
|:-------------------------------------------------------------------------------------------|:----|
| Kho đặc trưng | 325 |
| Tự xây dựng so với mua | 327 |
| Tóm tắt | 329 |
| 11. Khía cạnh con người của học máy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 331 |
| Trải nghiệm người dùng | 331 |
| Đảm bảo tính nhất quán của trải nghiệm người dùng | 332 |
| Chống lại các dự đoán 'gần đúng' | 332 |
| Thất bại một cách mượt mà | 334 |
| Cấu trúc nhóm | 334 |
| Hợp tác nhóm đa chức năng | 335 |
| Các nhà khoa học dữ liệu từ đầu đến cuối | 335 |
| AI có trách nhiệm | 339 |
| AI vô trách nhiệm: Nghiên cứu điển hình | 341 |
| Một khuôn khổ cho AI có trách nhiệm | 347 |
| Tóm tắt | 353 |
| Lời bạt. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 355 |
| Mục lục. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 357 |

<div class="page-break"></div>

## Lời nói đầu

Kể từ khóa học học máy đầu tiên tôi dạy tại Stanford vào năm 2017, nhiều người đã hỏi tôi lời khuyên về cách triển khai các mô hình ML tại tổ chức của họ. Những câu hỏi này có thể là chung chung, chẳng hạn như 'Tôi nên sử dụng mô hình nào?' 'Tôi nên huấn luyện lại mô hình của mình thường xuyên như thế nào?' 'Làm cách nào để tôi có thể phát hiện sự thay đổi phân phối dữ liệu?' 'Làm cách nào để đảm bảo rằng các đặc trưng được sử dụng trong quá trình huấn luyện nhất quán với các đặc trưng được sử dụng trong quá trình suy luận?'

Những câu hỏi này cũng có thể cụ thể, chẳng hạn như 'Tôi tin rằng việc chuyển từ dự đoán theo lô sang dự đoán trực tuyến sẽ giúp mô hình của chúng tôi tăng hiệu suất, nhưng làm thế nào để tôi thuyết phục người quản lý cho phép tôi làm như vậy?' hoặc 'Tôi là nhà khoa học dữ liệu cấp cao nhất tại công ty của mình và gần đây tôi được giao nhiệm vụ thiết lập nền tảng học máy đầu tiên của chúng tôi; tôi nên bắt đầu từ đâu?'

Câu trả lời ngắn gọn của tôi cho tất cả những câu hỏi này luôn là: 'Tùy thuộc.' Câu trả lời dài của tôi thường bao gồm nhiều giờ thảo luận để hiểu người hỏi đến từ đâu, họ thực sự muốn đạt được điều gì và ưu nhược điểm của các phương pháp khác nhau cho trường hợp sử dụng cụ thể của họ.

Các hệ thống ML vừa phức tạp vừa độc đáo. Chúng phức tạp vì chúng bao gồm nhiều thành phần khác nhau (thuật toán ML, dữ liệu, logic nghiệp vụ, các chỉ số đánh giá, cơ sở hạ tầng cơ bản, v.v.) và liên quan đến nhiều bên liên quan khác nhau (các nhà khoa học dữ liệu, kỹ sư ML, các nhà lãnh đạo kinh doanh, người dùng, thậm chí cả xã hội nói chung). Các hệ thống ML độc đáo vì chúng phụ thuộc vào dữ liệu, và dữ liệu thay đổi rất nhiều từ trường hợp sử dụng này sang trường hợp sử dụng khác.

Ví dụ, hai công ty có thể cùng lĩnh vực (thương mại điện tử) và có cùng vấn đề muốn ML giải quyết (hệ thống đề xuất), nhưng các hệ thống ML của họ có thể có kiến trúc mô hình khác nhau, sử dụng các bộ đặc trưng khác nhau, được đánh giá dựa trên các chỉ số khác nhau và mang lại lợi tức đầu tư khác nhau.

Nhiều bài đăng trên blog và hướng dẫn về sản xuất ML tập trung vào việc trả lời một câu hỏi cụ thể. Mặc dù sự tập trung giúp truyền đạt ý tưởng, nhưng chúng có thể tạo ấn tượng rằng có thể xem xét từng câu hỏi này một cách độc lập. Trong thực tế, những thay đổi trong một thành phần có thể sẽ ảnh hưởng đến các thành phần khác. Do đó, cần phải xem xét hệ thống một cách tổng thể khi cố gắng đưa ra bất kỳ quyết định thiết kế nào.

Cuốn sách này áp dụng cách tiếp cận toàn diện đối với các hệ thống ML. Nó xem xét các thành phần khác nhau của hệ thống và mục tiêu của các bên liên quan. Nội dung trong cuốn sách này được minh họa bằng các nghiên cứu điển hình thực tế, nhiều trong số đó tôi đã trực tiếp thực hiện, được hỗ trợ bởi nhiều tài liệu tham khảo, và được đánh giá bởi các chuyên gia ML trong cả học thuật và công nghiệp. Các phần yêu cầu kiến thức chuyên sâu về một chủ đề nhất định—ví dụ, xử lý theo lô so với xử lý luồng, cơ sở hạ tầng lưu trữ và tính toán, và AI có trách nhiệm—được các chuyên gia có công việc tập trung vào chủ đề đó đánh giá thêm. Nói cách khác, cuốn sách này là một nỗ lực để đưa ra những câu trả lời có sắc thái cho các câu hỏi đã nêu ở trên và nhiều hơn nữa.

Khi lần đầu viết các ghi chú bài giảng làm nền tảng cho cuốn sách này, tôi nghĩ rằng tôi viết chúng cho sinh viên của mình để chuẩn bị cho họ những yêu cầu của công việc tương lai với tư cách là các nhà khoa học dữ liệu và kỹ sư ML. Tuy nhiên, tôi sớm nhận ra rằng tôi cũng đã học được rất nhiều qua quá trình này. Các bản nháp ban đầu tôi chia sẻ với những người đọc sớm đã khơi gợi nhiều cuộc trò chuyện kiểm tra các giả định của tôi, buộc tôi phải xem xét các quan điểm khác nhau và giới thiệu cho tôi những vấn đề mới và những cách tiếp cận mới.

Tôi hy vọng rằng quá trình học hỏi này sẽ tiếp tục đối với tôi bây giờ khi cuốn sách đã nằm trong tay bạn, vì bạn có những trải nghiệm và quan điểm độc đáo của riêng mình. Xin đừng ngần ngại chia sẻ với tôi bất kỳ phản hồi nào bạn có thể có cho cuốn sách này, thông qua máy chủ MLOps Discord mà tôi điều hành (nơi bạn cũng có thể tìm thấy những người đọc khác của cuốn sách này), Twitter, LinkedIn, hoặc các kênh khác mà bạn có thể tìm thấy trên trang web của tôi.

## Cuốn sách này dành cho ai

Cuốn sách này dành cho bất kỳ ai muốn tận dụng ML để giải quyết các vấn đề trong thế giới thực. ML trong cuốn sách này đề cập đến cả học sâu và các thuật toán cổ điển, với xu hướng nghiêng về các hệ thống ML ở quy mô lớn, chẳng hạn như những gì thấy ở các doanh nghiệp vừa và lớn và các công ty khởi nghiệp phát triển nhanh. Các hệ thống ở quy mô nhỏ hơn thường ít phức tạp hơn và có thể ít được hưởng lợi hơn từ cách tiếp cận toàn diện được trình bày trong cuốn sách này.

Vì nền tảng của tôi là kỹ thuật, ngôn ngữ của cuốn sách này hướng đến các kỹ sư, bao gồm kỹ sư ML, nhà khoa học dữ liệu, kỹ sư dữ liệu, kỹ sư nền tảng ML và quản lý kỹ thuật. Bạn có thể liên hệ với một trong các tình huống sau:

- Bạn được giao một vấn đề kinh doanh và rất nhiều dữ liệu thô. Bạn muốn kỹ thuật dữ liệu này và chọn các chỉ số phù hợp để giải quyết vấn đề này.
- Các mô hình ban đầu của bạn hoạt động tốt trong các thử nghiệm ngoại tuyến và bạn muốn triển khai chúng.
- Bạn có ít phản hồi về cách các mô hình của mình đang hoạt động sau khi chúng được triển khai, và bạn muốn tìm cách nhanh chóng phát hiện, gỡ lỗi và giải quyết bất kỳ vấn đề nào mà mô hình của bạn có thể gặp phải trong môi trường sản xuất.
- Quá trình phát triển, đánh giá, triển khai và cập nhật mô hình cho nhóm của bạn chủ yếu là thủ công, chậm chạp và dễ xảy ra lỗi. Bạn muốn tự động hóa và cải thiện quá trình này.
- Mỗi trường hợp sử dụng ML trong tổ chức của bạn đã được triển khai bằng quy trình làm việc riêng, và bạn muốn đặt nền móng (ví dụ: kho mô hình, kho đặc trưng, công cụ giám sát) có thể được chia sẻ và tái sử dụng trên các trường hợp sử dụng.
- Bạn lo lắng rằng có thể có sự thiên vị trong các hệ thống ML của mình và bạn muốn làm cho các hệ thống của mình có trách nhiệm!

Bạn cũng có thể hưởng lợi từ cuốn sách nếu bạn thuộc một trong các nhóm sau:

- Các nhà phát triển công cụ muốn xác định các lĩnh vực chưa được phục vụ trong sản xuất ML và tìm cách định vị công cụ của mình trong hệ sinh thái.
- Các cá nhân đang tìm kiếm các vai trò liên quan đến ML trong ngành.
- Các nhà lãnh đạo kỹ thuật và kinh doanh đang cân nhắc áp dụng các giải pháp ML để cải thiện sản phẩm và/hoặc quy trình kinh doanh của mình. Độc giả không có nền tảng kỹ thuật vững chắc có thể hưởng lợi nhiều nhất từ Chương 1, 2 và 11.

## Cuốn sách này không phải là gì

Cuốn sách này không phải là phần giới thiệu về ML. Có rất nhiều sách, khóa học và tài liệu có sẵn về lý thuyết ML, và do đó, cuốn sách này tránh xa các khái niệm này để tập trung vào các khía cạnh thực tiễn của ML. Cụ thể, cuốn sách giả định rằng độc giả có hiểu biết cơ bản về các chủ đề sau:

- Các mô hình ML như phân cụm, hồi quy logistic, cây quyết định, lọc cộng tác và các kiến trúc mạng nơ-ron khác nhau bao gồm mạng truyền thẳng, mạng hồi quy, mạng tích chập và transformer
- Các kỹ thuật ML như học có giám sát so với không giám sát, hạ gradient, hàm mục tiêu/hàm mất mát, điều hòa, tổng quát hóa và tinh chỉnh siêu tham số
- Các chỉ số như độ chính xác (accuracy), F1, độ chính xác (precision), độ thu hồi (recall), ROC, sai số bình phương trung bình (mean squared error) và log-likelihood

- Các khái niệm thống kê như phương sai, xác suất và phân phối chuẩn/phân phối đuôi dài
- Các tác vụ ML phổ biến như mô hình ngôn ngữ, phát hiện bất thường, phân loại đối tượng và dịch máy

Bạn không cần phải biết rõ những chủ đề này — đối với các khái niệm mà định nghĩa chính xác có thể mất một chút công sức để ghi nhớ, ví dụ, điểm F1, chúng tôi bao gồm các ghi chú ngắn gọn để tham khảo — nhưng bạn nên có một cảm giác sơ bộ về ý nghĩa của chúng khi bắt đầu.

Mặc dù cuốn sách này có đề cập đến các công cụ hiện tại để minh họa một số khái niệm và giải pháp, nhưng nó không phải là một cuốn sách hướng dẫn. Công nghệ phát triển theo thời gian. Các công cụ nhanh chóng trở nên lỗi thời, nhưng các cách tiếp cận cơ bản để giải quyết vấn đề sẽ tồn tại lâu hơn một chút. Cuốn sách này cung cấp một khuôn khổ để bạn đánh giá công cụ hoạt động tốt nhất cho trường hợp sử dụng của mình. Khi có một công cụ bạn muốn sử dụng, việc tìm hướng dẫn trực tuyến thường đơn giản. Do đó, cuốn sách này có ít đoạn mã và thay vào đó tập trung vào việc cung cấp nhiều cuộc thảo luận về các đánh đổi, ưu và nhược điểm, và các ví dụ cụ thể.

## Hướng dẫn đọc sách này

Các chương trong cuốn sách này được sắp xếp để phản ánh các vấn đề mà các nhà khoa học dữ liệu có thể gặp phải khi họ tiến bộ trong vòng đời của một dự án ML. Hai chương đầu tiên đặt nền móng để thiết lập một dự án ML thành công, bắt đầu từ câu hỏi cơ bản nhất: liệu dự án của bạn có cần ML không? Nó cũng bao gồm việc lựa chọn các mục tiêu cho dự án của bạn và cách định hình vấn đề của bạn theo cách tạo ra các giải pháp đơn giản hơn. Nếu bạn đã quen thuộc với những cân nhắc này và không kiên nhẫn muốn đến các giải pháp kỹ thuật, hãy bỏ qua hai chương đầu tiên.

Chương 4 đến 6 bao gồm giai đoạn trước khi triển khai của một dự án ML: từ việc tạo dữ liệu huấn luyện và kỹ thuật các đặc trưng đến phát triển và đánh giá mô hình của bạn trong môi trường phát triển. Đây là giai đoạn đặc biệt cần đến chuyên môn về cả ML và lĩnh vực vấn đề.

Chương 7 đến 9 bao gồm giai đoạn triển khai và sau triển khai của một dự án ML. Chúng ta sẽ học qua một câu chuyện mà nhiều độc giả có thể liên hệ rằng việc triển khai một mô hình không phải là kết thúc của quá trình triển khai. Mô hình đã triển khai sẽ cần được giám sát và cập nhật liên tục để phù hợp với môi trường và yêu cầu kinh doanh thay đổi.

Chương 3 và 10 tập trung vào cơ sở hạ tầng cần thiết để cho phép các bên liên quan từ các nền tảng khác nhau hợp tác để cung cấp các hệ thống ML thành công. Chương 3 tập trung vào các hệ thống dữ liệu, trong khi Chương 10 tập trung vào cơ sở hạ tầng tính toán và các nền tảng ML. Tôi đã tranh luận rất lâu về việc đi sâu đến mức nào vào các hệ thống dữ liệu và nên giới thiệu nó ở đâu trong cuốn sách. Các hệ thống dữ liệu, bao gồm cơ sở dữ liệu, định dạng dữ liệu,

di chuyển dữ liệu và các công cụ xử lý dữ liệu, thường ít được đề cập trong các khóa học ML, và do đó nhiều nhà khoa học dữ liệu có thể nghĩ chúng là cấp thấp hoặc không liên quan. Sau khi tham khảo ý kiến của nhiều đồng nghiệp, tôi quyết định rằng vì các hệ thống ML phụ thuộc vào dữ liệu, việc trình bày các nguyên tắc cơ bản của hệ thống dữ liệu sớm sẽ giúp chúng ta có cùng một quan điểm để thảo luận về các vấn đề dữ liệu trong phần còn lại của cuốn sách.

Mặc dù chúng ta sẽ đề cập đến nhiều khía cạnh kỹ thuật của một hệ thống ML trong cuốn sách này, nhưng các hệ thống ML được xây dựng bởi con người, vì con người, và có thể có tác động lớn đến cuộc sống của nhiều người. Sẽ là thiếu sót nếu viết một cuốn sách về sản xuất ML mà không có một chương về khía cạnh con người của nó, đây là trọng tâm của Chương 11, chương cuối cùng.

Lưu ý rằng 'nhà khoa học dữ liệu' là một vai trò đã phát triển rất nhiều trong vài năm qua, và đã có nhiều cuộc thảo luận để xác định vai trò này nên bao gồm những gì – chúng ta sẽ đi sâu vào một số cuộc thảo luận này trong Chương 10. Trong cuốn sách này, chúng tôi sử dụng 'nhà khoa học dữ liệu' như một thuật ngữ chung để bao gồm bất kỳ ai làm việc phát triển và triển khai các mô hình ML, bao gồm những người có chức danh công việc có thể là kỹ sư ML, kỹ sư dữ liệu, nhà phân tích dữ liệu, v.v.

## Kho lưu trữ GitHub và Cộng đồng

Cuốn sách này đi kèm với một kho lưu trữ GitHub chứa:

- Tổng quan về các khái niệm ML cơ bản
- Danh sách các tài liệu tham khảo được sử dụng trong cuốn sách này và các tài liệu nâng cao, cập nhật khác
- Các đoạn mã được sử dụng trong cuốn sách này
- Danh sách các công cụ bạn có thể sử dụng cho một số vấn đề bạn có thể gặp phải trong quy trình làm việc của mình

Tôi cũng điều hành một máy chủ Discord về MLOps, nơi bạn được khuyến khích thảo luận và đặt câu hỏi về cuốn sách.

## Các quy ước được sử dụng trong cuốn sách này

Các quy ước kiểu chữ sau được sử dụng trong cuốn sách này:

_Nghiêng_

Chỉ các thuật ngữ mới, URL, địa chỉ email, tên tệp và phần mở rộng tệp.

`Độ rộng cố định`

Được sử dụng cho các danh sách chương trình, cũng như trong các đoạn văn để chỉ các phần tử chương trình như tên biến hoặc hàm, cơ sở dữ liệu, kiểu dữ liệu, biến môi trường, câu lệnh và từ khóa.

![Image](output_content/DMLS_artifacts/image_000002_c9e921a91758f80917b4e11910104d597ca2bb45365eed2d0aeb4bebeb26144d.png)

Phần tử này biểu thị một ghi chú chung.

![Image](output_content/DMLS_artifacts/image_000003_53950febf057d10d838126465a16f497dd9782a1a36b0fe00c723d09770ffd33.png)

Phần tử này chỉ ra một cảnh báo hoặc thận trọng.

## Sử dụng ví dụ mã

Như đã đề cập, tài liệu bổ sung (ví dụ mã, bài tập, v.v.) có sẵn để tải xuống tại https://oreil.ly/designing-machine-learning-systems-code.

Nếu bạn có câu hỏi kỹ thuật hoặc vấn đề khi sử dụng các ví dụ mã, vui lòng gửi email đến bookquestions@oreilly.com.

Cuốn sách này ở đây để giúp bạn hoàn thành công việc của mình. Nói chung, nếu mã ví dụ được cung cấp cùng với cuốn sách này, bạn có thể sử dụng nó trong các chương trình và tài liệu của mình. Bạn không cần liên hệ với chúng tôi để xin phép trừ khi bạn sao chép một phần đáng kể của mã. Ví dụ, viết một chương trình sử dụng một vài đoạn mã từ cuốn sách này không yêu cầu xin phép. Bán hoặc phân phối các ví dụ từ sách của O'Reilly yêu cầu xin phép. Trả lời một câu hỏi bằng cách trích dẫn cuốn sách này và trích dẫn mã ví dụ không yêu cầu xin phép. Kết hợp một lượng đáng kể mã ví dụ từ cuốn sách này vào tài liệu sản phẩm của bạn yêu cầu xin phép.

Chúng tôi đánh giá cao, nhưng thường không yêu cầu, việc ghi công. Một ghi công thường bao gồm tiêu đề, tác giả, nhà xuất bản và ISBN. Ví dụ: 'Designing Machine Learning Systems của Chip Huyen (O'Reilly). Bản quyền 2022 Huyen Thi Khanh Nguyen, 978-1-098-10796-3.'

Nếu bạn cảm thấy việc sử dụng ví dụ mã của bạn nằm ngoài giới hạn sử dụng hợp lý hoặc sự cho phép đã nêu trên, vui lòng liên hệ với chúng tôi tại permissions@oreilly.com.

## Lời cảm ơn

Cuốn sách này mất hai năm để viết, và nhiều năm hơn nữa để chuẩn bị. Nhìn lại, tôi vừa ngạc nhiên vừa biết ơn vô cùng vì lượng giúp đỡ to lớn mà tôi đã nhận được trong quá trình viết cuốn sách này. Tôi đã cố gắng hết sức để bao gồm tên của tất cả những người đã giúp đỡ tôi ở đây, nhưng do sự sai sót vốn có của trí nhớ con người, tôi chắc chắn đã bỏ sót nhiều người. Nếu tôi quên không đề cập tên của bạn, xin hãy biết rằng đó không phải vì tôi không trân trọng đóng góp của bạn và xin vui lòng nhắc nhở tôi để tôi có thể sửa chữa sớm nhất có thể!

Trước hết, tôi xin cảm ơn đội ngũ khóa học đã giúp tôi phát triển khóa học và tài liệu mà cuốn sách này dựa trên: Michael Cooper, Xi Yin, Chloe He, Kinbert Chou, Megan Leszczynski, Karan Goel và Michele Catasta. Tôi xin cảm ơn các giáo sư của tôi, Christopher Ré và Mehran Sahami, nếu không có họ thì khóa học đã không tồn tại ngay từ đầu.

Tôi xin cảm ơn danh sách dài các nhà phê bình đã không chỉ động viên mà còn cải thiện cuốn sách lên nhiều bậc: Eugene Yan, Josh Wills, Han-chung Lee, Thomas Dietterich, Irene Tematelewo, Goku Mohandas, Jacopo Tagliabue, Andrey Kurenkov, Zach Nussbaum, Jay Chia, Laurens Geffert, Brian Spiering, Erin Ledell, Rosanne Liu, Chin Ling, Shreya Shankar và Sara Hooker.

Tôi xin cảm ơn tất cả những độc giả đã đọc phiên bản phát hành sớm của cuốn sách và đã cho tôi những ý tưởng về cách cải thiện cuốn sách, bao gồm Charles Frye, Xintong Yu, Jordan Zhang, Jonathon Belotti và Cynthia Yu.

Tất nhiên, cuốn sách đã không thể hoàn thành nếu không có đội ngũ tại O'Reilly, đặc biệt là biên tập viên phát triển của tôi, Jill Leonard, và các biên tập viên sản xuất của tôi, Kristen Brown, Sharon Tripp và Gregory Hyman. Tôi xin cảm ơn Laurence Moroney, Hannes Hapke và Rebecca Novack, những người đã giúp tôi biến ý tưởng thành đề xuất cho cuốn sách này.

Sau cùng, cuốn sách này là sự tích lũy những bài học vô giá tôi đã học được trong suốt sự nghiệp của mình cho đến nay. Tôi mang ơn những bài học này từ những đồng nghiệp và cựu đồng nghiệp vô cùng tài năng và kiên nhẫn của tôi tại Claypot AI, Primer AI, Netflix, NVIDIA và Snorkel AI. Mỗi người tôi đã làm việc cùng đều đã dạy tôi điều gì đó mới mẻ về việc đưa ML vào thế giới.

Xin gửi lời cảm ơn đặc biệt tới người đồng sáng lập của tôi Zhenzhong Xu vì đã dập tắt những vấn đề tại công ty khởi nghiệp của chúng tôi và cho phép tôi dành thời gian cho cuốn sách này. Cảm ơn Luke, vì đã luôn ủng hộ mọi điều tôi muốn làm, dù tham vọng đến mấy.

<div class="page-break"></div>

## CHƯƠNG 1

## Tổng quan về các hệ thống học máy

Vào tháng 11 năm 2016, Google đã công bố rằng họ đã tích hợp hệ thống dịch máy thần kinh đa ngôn ngữ của mình vào Google Dịch, đánh dấu một trong những câu chuyện thành công đầu tiên của mạng nơ-ron nhân tạo sâu trong môi trường sản xuất ở quy mô lớn. 1 Theo Google, với bản cập nhật này, chất lượng dịch đã cải thiện đáng kể hơn trong một bước nhảy vọt so với những gì họ đã thấy trong 10 năm trước đó cộng lại.

1 Mike Schuster, Melvin Johnson và Nikhil Thorat, 'Zero-Shot Translation with Google's Multilingual Neural Machine Translation System,' Google AI Blog, ngày 22 tháng 11 năm 2016, https://oreil.ly/2R1CB.

Sự thành công của học sâu đã làm mới sự quan tâm đến học máy (ML) nói chung. Kể từ đó, ngày càng nhiều công ty đã chuyển sang ML để tìm giải pháp cho những vấn đề khó khăn nhất của họ. Chỉ trong năm năm, ML đã len lỏi vào hầu hết mọi khía cạnh trong cuộc sống của chúng ta: cách chúng ta tiếp cận thông tin, cách chúng ta giao tiếp, cách chúng ta làm việc, cách chúng ta tìm kiếm tình yêu. Sự lan rộng của ML nhanh đến mức thật khó hình dung cuộc sống không có nó. Tuy nhiên, vẫn còn nhiều trường hợp sử dụng ML đang chờ được khám phá trong các lĩnh vực như chăm sóc sức khỏe, giao thông vận tải, nông nghiệp và thậm chí trong việc giúp chúng ta hiểu vũ trụ. 2

2 Larry Hardesty, 'A Method to Image Black Holes,' MIT News, ngày 6 tháng 6 năm 2016, https://oreil.ly/HpL2F.

Nhiều người, khi nghe 'hệ thống học máy,' chỉ nghĩ đến các thuật toán ML đang được sử dụng như hồi quy logistic hoặc các loại mạng nơ-ron khác nhau. Tuy nhiên, thuật toán chỉ là một phần nhỏ của một hệ thống ML trong môi trường sản xuất. Hệ thống còn bao gồm các yêu cầu nghiệp vụ đã khai sinh ra dự án ML ngay từ đầu, giao diện nơi người dùng và nhà phát triển tương tác với hệ thống của bạn, ngăn xếp dữ liệu và logic để phát triển, giám sát và cập nhật mô hình của bạn, cũng như cơ sở hạ tầng cho phép phân phối logic đó. Hình 1-1 cho bạn thấy các thành phần khác nhau của một hệ thống ML và chúng sẽ được đề cập trong chương nào của cuốn sách này.

## Mối quan hệ giữa MLOps và Thiết kế hệ thống ML

Ops trong MLOps xuất phát từ DevOps, viết tắt của Phát triển và Vận hành (Developments and Operations). Để vận hành một cái gì đó có nghĩa là đưa nó vào môi trường sản xuất, bao gồm triển khai, giám sát và bảo trì nó. MLOps là một tập hợp các công cụ và phương pháp hay nhất để đưa ML vào môi trường sản xuất.

Thiết kế hệ thống ML áp dụng cách tiếp cận hệ thống đối với MLOps, nghĩa là nó xem xét một hệ thống ML một cách toàn diện để đảm bảo rằng tất cả các thành phần và các bên liên quan có thể làm việc cùng nhau để đáp ứng các mục tiêu và yêu cầu đã định.

Figure 1-1. Các thành phần khác nhau của một hệ thống ML. 'Các thuật toán ML' thường là những gì mọi người nghĩ đến khi nói học máy, nhưng nó chỉ là một phần nhỏ của toàn bộ hệ thống.

![Image](output_content/DMLS_artifacts/image_000004_c4d4ad627d98ded4b38c5d513e5833f31cc691c027afc111f2a8c17a107fc2f2.png)

Có rất nhiều cuốn sách tuyệt vời về các thuật toán ML khác nhau. Cuốn sách này không đề cập chi tiết đến bất kỳ thuật toán cụ thể nào mà thay vào đó giúp độc giả hiểu toàn bộ hệ thống ML một cách tổng thể. Nói cách khác, mục tiêu của cuốn sách này là cung cấp cho bạn một khuôn khổ để phát triển giải pháp phù hợp nhất cho vấn đề của bạn, bất kể bạn có thể sử dụng thuật toán nào. Các thuật toán có thể nhanh chóng trở nên lỗi thời khi các thuật toán mới liên tục được phát triển, nhưng khuôn khổ được đề xuất trong cuốn sách này vẫn sẽ hoạt động với các thuật toán mới.

Chương đầu tiên của cuốn sách nhằm mục đích cung cấp cho bạn cái nhìn tổng quan về những gì cần thiết để đưa một mô hình ML vào môi trường sản xuất. Trước khi thảo luận về cách phát triển một hệ thống ML, điều quan trọng là phải đặt ra câu hỏi cơ bản về thời điểm nên và không nên sử dụng ML. Chúng ta sẽ đề cập đến một số trường hợp sử dụng phổ biến của ML để minh họa điểm này.

Sau các trường hợp sử dụng, chúng ta sẽ chuyển sang các thách thức khi triển khai hệ thống ML, và chúng ta sẽ làm như vậy bằng cách so sánh ML trong môi trường sản xuất với ML trong nghiên cứu cũng như với phần mềm truyền thống. Nếu bạn đã từng trải qua quá trình phát triển hệ thống ML ứng dụng, bạn có thể đã quen thuộc với những gì được viết trong chương này. Tuy nhiên, nếu bạn chỉ có kinh nghiệm với ML trong môi trường học thuật, chương này sẽ mang đến một cái nhìn chân thực về ML trong thế giới thực và giúp ứng dụng đầu tiên của bạn thành công.

## Khi nào nên sử dụng học máy

Khi được áp dụng nhanh chóng trong ngành, ML đã chứng tỏ là một công cụ mạnh mẽ cho nhiều vấn đề khác nhau. Mặc dù có một lượng lớn sự phấn khích và cường điệu được tạo ra bởi những người trong và ngoài lĩnh vực, ML không phải là một công cụ thần kỳ có thể giải quyết mọi vấn đề. Ngay cả đối với những vấn đề mà ML có thể giải quyết, giải pháp ML có thể không phải là giải pháp tối ưu. Trước khi bắt đầu một dự án ML, bạn có thể muốn hỏi liệu ML có cần thiết hoặc hiệu quả về chi phí hay không. 3

3 Tôi đã không hỏi liệu ML có đủ hay không vì câu trả lời luôn là không.

Để hiểu những gì ML có thể làm, chúng ta hãy xem xét những gì các giải pháp ML thường thực hiện:

**Học máy** là một cách tiếp cận để (1) **học** (2) **các mẫu phức tạp** từ (3) **dữ liệu hiện có** và sử dụng các mẫu này để (4) **dự đoán** trên (5) **dữ liệu chưa từng thấy**.

Chúng ta sẽ xem xét từng cụm từ chính được in nghiêng trong khuôn khổ trên để hiểu ý nghĩa của chúng đối với các vấn đề mà ML có thể giải quyết:

1.  **Học**: hệ thống có khả năng học

Một cơ sở dữ liệu quan hệ không phải là một hệ thống ML vì nó không có khả năng học. Bạn có thể chỉ rõ mối quan hệ giữa hai cột trong cơ sở dữ liệu quan hệ, nhưng nó khó có khả năng tự mình tìm ra mối quan hệ giữa hai cột này.

Để một hệ thống ML học, phải có điều gì đó để nó học hỏi. Trong hầu hết các trường hợp, hệ thống ML học từ dữ liệu. Trong học có giám sát, dựa trên các cặp đầu vào và đầu ra ví dụ, hệ thống ML học cách tạo ra đầu ra cho các đầu vào tùy ý. Ví dụ, nếu bạn muốn xây dựng một hệ thống ML để học cách dự đoán giá thuê cho các danh sách Airbnb, bạn cần cung cấp một bộ dữ liệu trong đó mỗi đầu vào là một danh sách với các đặc điểm liên quan (diện tích, số phòng, khu phố, tiện nghi, xếp hạng của danh sách đó, v.v.) và đầu ra liên quan là giá thuê của danh sách đó. Sau khi học, hệ thống ML này sẽ có thể dự đoán giá của một danh sách mới dựa trên các đặc điểm của nó.

## 2. Các mẫu phức tạp: có các mẫu để học, và chúng phức tạp

Các giải pháp ML chỉ hữu ích khi có các mẫu để học. Người tỉnh táo không đầu tư tiền vào việc xây dựng một hệ thống ML để dự đoán kết quả tiếp theo của một con xúc xắc công bằng vì không có mẫu nào trong cách tạo ra các kết quả này. 4 Tuy nhiên, có các mẫu trong cách định giá cổ phiếu, và do đó các công ty đã đầu tư hàng tỷ đô la vào việc xây dựng hệ thống ML để học các mẫu đó.

4 Các mẫu khác với phân phối. Chúng ta biết phân phối các kết quả của một con xúc xắc công bằng, nhưng không có mẫu nào trong cách tạo ra các kết quả.

Liệu một mẫu có tồn tại hay không có thể không rõ ràng, hoặc nếu các mẫu tồn tại, bộ dữ liệu hoặc thuật toán ML của bạn có thể không đủ để nắm bắt chúng. Ví dụ, có thể có một mẫu trong cách các tweet của Elon Musk ảnh hưởng đến giá tiền điện tử. Tuy nhiên, bạn sẽ không biết cho đến khi bạn đã huấn luyện và đánh giá mô hình ML của mình một cách nghiêm ngặt trên các tweet của ông ấy. Ngay cả khi tất cả các mô hình của bạn không đưa ra được các dự đoán hợp lý về giá tiền điện tử, điều đó không có nghĩa là không có mẫu nào.

Hãy xem xét một trang web như Airbnb với rất nhiều danh sách nhà; mỗi danh sách đi kèm với một mã zip. Nếu bạn muốn sắp xếp các danh sách vào các tiểu bang mà chúng nằm, bạn sẽ không cần một hệ thống ML. Vì mẫu rất đơn giản – mỗi mã zip tương ứng với một tiểu bang đã biết – bạn chỉ cần sử dụng bảng tra cứu.

Mối quan hệ giữa giá thuê và tất cả các đặc điểm của nó tuân theo một mẫu phức tạp hơn nhiều, điều này sẽ rất khó để chỉ định thủ công. ML là một giải pháp tốt cho vấn đề này. Thay vì cho hệ thống của bạn biết cách tính giá từ danh sách các đặc điểm, bạn có thể cung cấp giá và đặc điểm, và để hệ thống ML của bạn tìm ra mẫu. Sự khác biệt giữa các giải pháp ML và giải pháp bảng tra cứu cũng như các giải pháp phần mềm truyền thống nói chung được thể hiện trong Hình 1-2. Vì lý do này, ML còn được gọi là Phần mềm 2.0. 5

5 Andrej Karpathy, 'Software 2.0,' Medium, ngày 11 tháng 11 năm 2017, https://oreil.ly/yHZrE.

ML đã rất thành công với các tác vụ có mẫu phức tạp như phát hiện đối tượng và nhận dạng giọng nói. Những gì phức tạp đối với máy móc khác với những gì phức tạp đối với con người. Nhiều tác vụ khó đối với con người lại dễ đối với máy móc – ví dụ, nâng một số lên lũy thừa 10. Mặt khác, nhiều tác vụ dễ đối với con người lại khó đối với máy móc – ví dụ, quyết định xem có một con mèo trong ảnh hay không.

Figure 1-2. Thay vì yêu cầu các mẫu được chỉ định thủ công để tính toán đầu ra, các giải pháp ML học các mẫu từ đầu vào và đầu ra

![Image](output_content/DMLS_artifacts/image_000006_b446706750697b713ca26a1f18c488a602e2e6ba2ec50482eea96e7541ab6d9b.png)

## 3. Dữ liệu hiện có: dữ liệu có sẵn, hoặc có thể thu thập dữ liệu

Vì ML học từ dữ liệu, nên phải có dữ liệu để nó học. Thật buồn cười khi nghĩ về việc xây dựng một mô hình để dự đoán một người phải trả bao nhiêu thuế một năm, nhưng điều đó không thể thực hiện được trừ khi bạn có quyền truy cập vào dữ liệu thuế và thu nhập của một dân số lớn.

Trong ngữ cảnh học không cần dữ liệu (zero-shot learning, đôi khi còn gọi là zero-data learning), một hệ thống ML có thể đưa ra các dự đoán tốt cho một tác vụ mà không cần được huấn luyện trên dữ liệu cho tác vụ đó. Tuy nhiên, hệ thống ML này đã được huấn luyện trước đó trên dữ liệu cho các tác vụ khác, thường liên quan đến tác vụ đang được xem xét. Vì vậy, ngay cả khi hệ thống không yêu cầu dữ liệu cho tác vụ hiện tại để học, nó vẫn yêu cầu dữ liệu để học.

Cũng có thể triển khai một hệ thống ML mà không cần dữ liệu. Ví dụ, trong bối cảnh học liên tục, các mô hình ML có thể được triển khai mà không cần được huấn luyện trên bất kỳ dữ liệu nào, nhưng chúng sẽ học từ dữ liệu đến trong môi trường sản xuất. 6 Tuy nhiên, việc phục vụ các mô hình chưa được huấn luyện đầy đủ cho người dùng đi kèm với một số rủi ro, chẳng hạn như trải nghiệm khách hàng kém.

6 Chúng ta sẽ đi sâu vào học trực tuyến trong Chương 9.

Nếu không có dữ liệu và không có học liên tục, nhiều công ty tuân theo cách tiếp cận 'giả vờ cho đến khi bạn làm được' (fake-it-til-you-make-it): ra mắt một sản phẩm cung cấp các dự đoán được thực hiện bởi con người, thay vì các mô hình ML, với hy vọng sử dụng dữ liệu được tạo ra để huấn luyện các mô hình ML sau này.

4.  **Dự đoán**: đó là một vấn đề dự đoán

Các mô hình ML đưa ra dự đoán, vì vậy chúng chỉ có thể giải quyết các vấn đề yêu cầu câu trả lời dự đoán. ML có thể đặc biệt hấp dẫn khi bạn có thể hưởng lợi từ một lượng lớn các dự đoán rẻ nhưng gần đúng. Trong tiếng Anh, 'predict' có nghĩa là 'ước tính một giá trị trong tương lai'. Ví dụ, thời tiết ngày mai sẽ như thế nào? Ai sẽ thắng Super Bowl năm nay? Người dùng sẽ muốn xem bộ phim nào tiếp theo?

Khi các máy dự đoán (ví dụ: mô hình ML) ngày càng hiệu quả, ngày càng nhiều vấn đề được tái định hình thành các vấn đề dự đoán. Bất kể bạn có câu hỏi gì, bạn luôn có thể định hình nó thành: 'Câu trả lời cho câu hỏi này sẽ là gì?' bất kể câu hỏi này là về một điều gì đó trong tương lai, hiện tại, hoặc thậm chí là quá khứ.

Các vấn đề cần nhiều tính toán là một loại vấn đề đã được tái định hình rất thành công thành vấn đề dự đoán. Thay vì tính toán chính xác kết quả của một quá trình, điều này thậm chí có thể tốn kém hơn về mặt tính toán và thời gian hơn ML, bạn có thể định hình vấn đề là: 'Kết quả của quá trình này sẽ trông như thế nào?' và ước tính nó bằng một mô hình ML. Đầu ra sẽ là một giá trị gần đúng của đầu ra chính xác, nhưng thường thì nó đủ tốt. Bạn có thể thấy rất nhiều điều này trong kết xuất đồ họa, chẳng hạn như loại bỏ nhiễu hình ảnh và tô bóng không gian màn hình. 7

7 Steke Bako, Thijs Vogels, Brian McWilliams, Mark Meyer, Jan Novák, Alex Harvill, Pradeep Sen, Tony Derose, và Fabrice Rousselle, 'Kernel-Predicting Convolutional Networks for Denoising Monte Carlo Renderings,' ACM Transactions on Graphics 36, no. 4 (2017): 97, https://oreil.ly/EeI3j; Oliver Nalbach, Elena Arabadzhiyska, Dushyant Mehta, Hans-Peter Seidel, và Tobias Ritschel, 'Deep Shading: Convolutional Neural Networks for Screen-Space Shading,' arXiv, 2016, https://oreil.ly/dSspz.

## 5. Dữ liệu chưa từng thấy: dữ liệu chưa từng thấy chia sẻ các mẫu với dữ liệu huấn luyện

Các mẫu mà mô hình của bạn học từ dữ liệu hiện có chỉ hữu ích nếu dữ liệu chưa từng thấy cũng chia sẻ các mẫu này. Một mô hình dự đoán liệu một ứng dụng có được tải xuống vào Giáng sinh năm 2020 sẽ không hoạt động tốt nếu nó được huấn luyện trên dữ liệu từ năm 2008, khi ứng dụng phổ biến nhất trên App Store là Koi Pond. Koi Pond là gì? Chính xác.

Về mặt kỹ thuật, điều đó có nghĩa là dữ liệu chưa từng thấy và dữ liệu huấn luyện của bạn phải đến từ các phân phối tương tự. Bạn có thể hỏi: 'Nếu dữ liệu chưa từng thấy, làm sao chúng ta biết nó đến từ phân phối nào?' Chúng ta không biết, nhưng chúng ta có thể đưa ra các giả định – chẳng hạn như chúng ta có thể giả định rằng hành vi của người dùng vào ngày mai sẽ không quá khác biệt so với hành vi của người dùng hôm nay – và hy vọng rằng các giả định của chúng ta sẽ đúng. Nếu không, chúng ta sẽ có một mô hình hoạt động kém, điều mà chúng ta có thể phát hiện được bằng cách giám sát, như được đề cập trong Chương 8, và kiểm thử trong môi trường sản xuất, như được đề cập trong Chương 9.

Do cách hầu hết các thuật toán ML hiện nay học, các giải pháp ML sẽ đặc biệt tỏa sáng nếu vấn đề của bạn có thêm các đặc điểm sau:

## 6. Tính lặp đi lặp lại

Con người rất giỏi trong việc học ít lần (few-shot learning): bạn có thể cho trẻ em xem một vài bức ảnh mèo và hầu hết chúng sẽ nhận ra mèo vào lần tiếp theo chúng nhìn thấy. Mặc dù có những tiến bộ thú vị trong nghiên cứu học ít lần, hầu hết các thuật toán ML vẫn yêu cầu nhiều ví dụ để học một mẫu. Khi một tác vụ có tính lặp đi lặp lại, mỗi mẫu được lặp lại nhiều lần, điều này giúp máy móc dễ dàng học hơn.

## 7. Chi phí cho các dự đoán sai là thấp

Trừ khi hiệu suất của mô hình ML của bạn đạt 100% mọi lúc, điều này rất khó xảy ra đối với bất kỳ tác vụ có ý nghĩa nào, mô hình của bạn sẽ mắc lỗi. ML đặc biệt phù hợp khi chi phí của một dự đoán sai là thấp. Ví dụ, một trong những trường hợp sử dụng lớn nhất của ML hiện nay là trong các hệ thống đề xuất vì với các hệ thống đề xuất, một đề xuất không tốt thường dễ tha thứ – người dùng chỉ đơn giản là sẽ không nhấp vào đề xuất đó.

Nếu một lỗi dự đoán có thể gây ra hậu quả thảm khốc, ML vẫn có thể là một giải pháp phù hợp nếu, trung bình, lợi ích của các dự đoán đúng lớn hơn chi phí của các dự đoán sai. Phát triển ô tô tự lái là một thách thức vì lỗi thuật toán có thể dẫn đến tử vong. Tuy nhiên, nhiều công ty vẫn muốn phát triển ô tô tự lái vì chúng có tiềm năng cứu nhiều mạng sống một khi ô tô tự lái an toàn hơn về mặt thống kê so với người lái.

## 8. Ở quy mô lớn

Các giải pháp ML thường đòi hỏi đầu tư ban đầu không nhỏ vào dữ liệu, tính toán, cơ sở hạ tầng và nhân tài, vì vậy sẽ hợp lý nếu chúng ta có thể sử dụng các giải pháp này nhiều.

'Ở quy mô lớn' có ý nghĩa khác nhau đối với các tác vụ khác nhau, nhưng, nói chung, nó có nghĩa là đưa ra nhiều dự đoán. Ví dụ bao gồm sắp xếp hàng triệu email mỗi năm hoặc dự đoán hàng nghìn yêu cầu hỗ trợ nên được chuyển đến bộ phận nào mỗi ngày.

Một vấn đề có vẻ như là một dự đoán đơn lẻ, nhưng thực chất nó là một chuỗi các dự đoán. Ví dụ, một mô hình dự đoán ai sẽ thắng cuộc bầu cử tổng thống Hoa Kỳ dường như chỉ đưa ra một dự đoán cứ bốn năm một lần, nhưng thực tế nó có thể đưa ra dự đoán mỗi giờ hoặc thậm chí thường xuyên hơn vì dự đoán đó phải được cập nhật liên tục để kết hợp thông tin mới.

Có một vấn đề ở quy mô lớn cũng có nghĩa là có rất nhiều dữ liệu để bạn thu thập, điều này hữu ích cho việc huấn luyện các mô hình ML.


## 9. Các mô hình thay đổi liên tục

Văn hóa thay đổi. Thị hiếu thay đổi. Công nghệ thay đổi. Những gì thịnh hành hôm nay có thể trở thành tin tức cũ vào ngày mai. Hãy xem xét tác vụ phân loại thư rác email. Hôm nay, dấu hiệu của một email rác có thể là một hoàng tử Nigeria, nhưng ngày mai nó có thể là một nhà văn Việt Nam đang gặp khó khăn.

Nếu vấn đề của bạn liên quan đến một hoặc nhiều mô hình thay đổi liên tục, các giải pháp mã hóa cứng như các quy tắc được viết thủ công có thể nhanh chóng trở nên lỗi thời. Việc tìm hiểu cách vấn đề của bạn đã thay đổi để bạn có thể cập nhật các quy tắc viết thủ công của mình cho phù hợp có thể quá tốn kém hoặc không thể thực hiện được. Bởi vì Học máy (ML) học từ dữ liệu, bạn có thể cập nhật mô hình ML của mình bằng dữ liệu mới mà không cần phải tìm hiểu xem dữ liệu đã thay đổi như thế nào. Cũng có thể thiết lập hệ thống của bạn để thích ứng với các phân phối dữ liệu thay đổi, một cách tiếp cận mà chúng ta sẽ thảo luận trong phần 'Học liên tục' trên trang 264.

Danh sách các trường hợp sử dụng có thể kéo dài và sẽ còn tăng lên khi việc áp dụng ML trưởng thành hơn trong ngành. Mặc dù ML có thể giải quyết rất tốt một tập hợp con các vấn đề, nhưng nó không thể giải quyết và/hoặc không nên được sử dụng cho nhiều vấn đề. Hầu hết các thuật toán ML hiện nay không nên được sử dụng trong bất kỳ điều kiện nào sau đây:

-   Nó phi đạo đức. Chúng ta sẽ xem xét một trường hợp nghiên cứu mà việc sử dụng thuật toán ML có thể bị coi là phi đạo đức trong phần 'Nghiên cứu điển hình I: Thiên vị của hệ thống chấm điểm tự động' trên trang 341.
-   Các giải pháp đơn giản hơn đã đủ. Trong Chương 6, chúng ta sẽ đề cập đến bốn giai đoạn phát triển mô hình ML, trong đó giai đoạn đầu tiên nên là các giải pháp không phải ML.
-   Nó không hiệu quả về chi phí.

Tuy nhiên, ngay cả khi ML không thể giải quyết vấn đề của bạn, có thể chia nhỏ vấn đề của bạn thành các thành phần nhỏ hơn và sử dụng ML để giải quyết một số trong số đó. Ví dụ, nếu bạn không thể xây dựng một chatbot để trả lời tất cả các truy vấn của khách hàng, có thể xây dựng một mô hình ML để dự đoán liệu một truy vấn có khớp với một trong các câu hỏi thường gặp hay không. Nếu có, hãy hướng khách hàng đến câu trả lời. Nếu không, hãy hướng họ đến dịch vụ khách hàng.

Tôi cũng muốn cảnh báo không nên bỏ qua một công nghệ mới vì nó không hiệu quả về chi phí bằng các công nghệ hiện có vào thời điểm hiện tại. Hầu hết các tiến bộ công nghệ đều mang tính gia tăng. Một loại công nghệ có thể chưa hiệu quả bây giờ, nhưng có thể sẽ hiệu quả hơn theo thời gian với nhiều khoản đầu tư hơn. Nếu bạn chờ đợi công nghệ chứng minh giá trị của nó cho phần còn lại của ngành trước khi tham gia, bạn có thể sẽ bị tụt hậu nhiều năm hoặc nhiều thập kỷ so với các đối thủ cạnh tranh của mình.

## Các Trường hợp sử dụng Học máy

Học máy đã được sử dụng ngày càng nhiều trong cả các ứng dụng doanh nghiệp và người tiêu dùng. Kể từ giữa những năm 2010, đã có một sự bùng nổ các ứng dụng tận dụng ML để cung cấp các dịch vụ vượt trội hoặc không thể thực hiện được trước đây cho người tiêu dùng.

Với sự bùng nổ của thông tin và dịch vụ, sẽ rất khó khăn để chúng ta tìm thấy những gì mình muốn nếu không có sự trợ giúp của ML, thể hiện dưới dạng công cụ tìm kiếm hoặc hệ thống gợi ý. Khi bạn truy cập một trang web như Amazon hoặc Netflix, bạn được gợi ý các mặt hàng được dự đoán là phù hợp nhất với sở thích của bạn. Nếu bạn không thích bất kỳ gợi ý nào của mình, bạn có thể muốn tìm kiếm các mặt hàng cụ thể và kết quả tìm kiếm của bạn có thể được cung cấp bởi ML.

Nếu bạn có điện thoại thông minh, ML có thể đã hỗ trợ bạn trong nhiều hoạt động hàng ngày. Việc gõ trên điện thoại của bạn trở nên dễ dàng hơn với tính năng gõ dự đoán, một hệ thống ML cung cấp cho bạn các gợi ý về những gì bạn có thể muốn nói tiếp theo. Một hệ thống ML có thể chạy trong ứng dụng chỉnh sửa ảnh của bạn để gợi ý cách tốt nhất để cải thiện ảnh của bạn. Bạn có thể xác thực điện thoại của mình bằng dấu vân tay hoặc khuôn mặt, điều này yêu cầu một hệ thống ML để dự đoán liệu dấu vân tay hoặc khuôn mặt đó có khớp với của bạn hay không.

Trường hợp sử dụng ML đã thu hút tôi vào lĩnh vực này là dịch máy, tự động dịch từ ngôn ngữ này sang ngôn ngữ khác. Nó có tiềm năng cho phép mọi người từ các nền văn hóa khác nhau giao tiếp với nhau, xóa bỏ rào cản ngôn ngữ. Cha mẹ tôi không nói tiếng Anh, nhưng nhờ Google Dịch, bây giờ họ có thể đọc bài viết của tôi và nói chuyện với bạn bè của tôi những người không nói tiếng Việt.

ML ngày càng hiện diện trong gia đình chúng ta với các trợ lý cá nhân thông minh như Alexa và Google Assistant. Camera an ninh thông minh có thể cho bạn biết khi thú cưng của bạn rời nhà hoặc nếu bạn có một vị khách không mời. Một người bạn của tôi lo lắng về mẹ già của anh ấy sống một mình - nếu bà ngã, không có ai giúp bà dậy - vì vậy anh ấy đã dựa vào một hệ thống giám sát sức khỏe tại nhà dự đoán liệu ai đó có bị ngã trong nhà hay không.

Mặc dù thị trường ứng dụng ML dành cho người tiêu dùng đang bùng nổ, nhưng phần lớn các trường hợp sử dụng ML vẫn nằm trong thế giới doanh nghiệp. Các ứng dụng ML dành cho doanh nghiệp có xu hướng có các yêu cầu và cân nhắc rất khác so với các ứng dụng dành cho người tiêu dùng. Có nhiều ngoại lệ, nhưng trong hầu hết các trường hợp, các ứng dụng doanh nghiệp có thể có yêu cầu độ chính xác nghiêm ngặt hơn nhưng lại dễ tính hơn với các yêu cầu về độ trễ. Ví dụ, cải thiện độ chính xác của hệ thống nhận dạng giọng nói từ 95% lên 95,5% có thể không được hầu hết người tiêu dùng nhận thấy, nhưng cải thiện hiệu quả của hệ thống phân bổ tài nguyên chỉ 0,1% có thể giúp một tập đoàn như Google hoặc General Motors tiết kiệm hàng triệu đô la. Đồng thời, độ trễ một giây có thể khiến người tiêu dùng mất tập trung và mở thứ khác, nhưng người dùng doanh nghiệp có thể chịu đựng độ trễ cao hơn. Đối với những người quan tâm đến việc xây dựng công ty từ các ứng dụng ML,

ứng dụng dành cho người tiêu dùng có thể dễ phân phối hơn nhưng khó kiếm tiền hơn nhiều. Tuy nhiên, hầu hết các trường hợp sử dụng trong doanh nghiệp không rõ ràng trừ khi bạn tự mình gặp phải chúng.

Theo khảo sát về tình hình học máy trong doanh nghiệp năm 2020 của Algorithmia, các ứng dụng ML trong doanh nghiệp rất đa dạng, phục vụ cả các trường hợp sử dụng nội bộ (giảm chi phí, tạo hiểu biết sâu sắc và thông tin tình báo về khách hàng, tự động hóa quy trình nội bộ) và các trường hợp sử dụng bên ngoài (cải thiện trải nghiệm khách hàng, giữ chân khách hàng, tương tác với khách hàng) như được thể hiện trong Hình 1-3. 8

Hình 1-3. Tình hình học máy trong doanh nghiệp năm 2020. Nguồn: Phỏng theo hình ảnh của Algorithmia

![Image](output_content/DMLS_artifacts/image_000007_c7b793ac4ff46a24a5c627ecff5aa282039d9b3d8b7c0ce7b3d366b6f7289ecd.png)

8 'Tình hình học máy trong doanh nghiệp năm 2020,' Algorithmia, 2020, https://oreil.ly/wKMZB.

Phát hiện gian lận là một trong những ứng dụng lâu đời nhất của ML trong thế giới doanh nghiệp. Nếu sản phẩm hoặc dịch vụ của bạn liên quan đến các giao dịch có bất kỳ giá trị nào, nó sẽ dễ bị gian lận. Bằng cách tận dụng các giải pháp ML để phát hiện bất thường, bạn có thể có các hệ thống học từ các giao dịch gian lận trong lịch sử và dự đoán liệu một giao dịch trong tương lai có phải là gian lận hay không.

Quyết định mức giá cho sản phẩm hoặc dịch vụ của bạn có lẽ là một trong những quyết định kinh doanh khó khăn nhất; tại sao không để ML làm điều đó cho bạn? Tối ưu hóa giá là quá trình ước tính một mức giá tại một khoảng thời gian nhất định để tối đa hóa một hàm mục tiêu đã xác định, chẳng hạn như biên lợi nhuận, doanh thu hoặc tốc độ tăng trưởng của công ty. Tối ưu hóa giá dựa trên ML phù hợp nhất cho các trường hợp có số lượng giao dịch lớn, nơi nhu cầu dao động và người tiêu dùng sẵn sàng trả một mức giá động – ví dụ, quảng cáo internet, vé máy bay, đặt phòng chỗ ở, chia sẻ chuyến đi và sự kiện.

Để điều hành một doanh nghiệp, điều quan trọng là có thể dự báo nhu cầu của khách hàng để bạn có thể chuẩn bị ngân sách, dự trữ hàng tồn kho, phân bổ tài nguyên và cập nhật chiến lược định giá. Ví dụ, nếu bạn điều hành một cửa hàng tạp hóa, bạn muốn dự trữ đủ để khách hàng tìm thấy những gì họ đang tìm kiếm, nhưng bạn không muốn dự trữ quá nhiều, bởi vì nếu làm vậy, hàng tạp hóa của bạn có thể bị hỏng và bạn mất tiền.

Thu hút người dùng mới rất tốn kém. Tính đến năm 2019, chi phí trung bình để một ứng dụng thu hút một người dùng sẽ thực hiện mua hàng trong ứng dụng là 86,61 đô la. 9 Chi phí thu hút cho Lyft được ước tính là 158 đô la/người đi xe. 10 Chi phí này cao hơn rất nhiều đối với khách hàng doanh nghiệp. Chi phí thu hút khách hàng được các nhà đầu tư coi là sát thủ khởi nghiệp. 11 Giảm chi phí thu hút khách hàng một lượng nhỏ có thể dẫn đến tăng lợi nhuận lớn. Điều này có thể được thực hiện thông qua việc xác định khách hàng tiềm năng tốt hơn, hiển thị quảng cáo nhắm mục tiêu tốt hơn, giảm giá vào đúng thời điểm, v.v. – tất cả đều là các tác vụ phù hợp cho ML.

Sau khi bạn đã chi rất nhiều tiền để thu hút một khách hàng, sẽ thật đáng tiếc nếu họ rời đi. Chi phí thu hút một người dùng mới được ước tính là tốn kém hơn 5 đến 25 lần so với việc giữ chân một người dùng hiện có. 12 Dự đoán tỷ lệ rời bỏ là dự đoán khi nào một khách hàng cụ thể sắp ngừng sử dụng sản phẩm hoặc dịch vụ của bạn để bạn có thể thực hiện các hành động thích hợp để giành lại họ. Dự đoán tỷ lệ rời bỏ có thể được sử dụng không chỉ cho khách hàng mà còn cho nhân viên.

9 'Chi phí thu hút người dùng ứng dụng di động trung bình trên toàn thế giới từ tháng 9 năm 2018 đến tháng 8 năm 2019, theo hành động của người dùng và hệ điều hành,' Statista, 2019, https://oreil.ly/2pTCH.

10 Jeff Henriksen, 'Định giá Lyft yêu cầu nhìn sâu vào kinh tế học đơn vị,' Forbes, ngày 17 tháng 5 năm 2019, https://oreil.ly/VeSt4.

11 David Skok, 'Sát thủ khởi nghiệp: Chi phí thu hút khách hàng,' For Entrepreneurs, 2018, https://oreil.ly/L3tQ7.

12 Amy Gallo, 'Giá trị của việc giữ chân đúng khách hàng,' Harvard Business Review, ngày 29 tháng 10 năm 2014, https://oreil.ly/OlNkl.

Để ngăn khách hàng rời đi, điều quan trọng là phải giữ cho họ hài lòng bằng cách giải quyết các mối quan tâm của họ ngay khi chúng phát sinh. Phân loại yêu cầu hỗ trợ tự động có thể giúp ích điều đó. Trước đây, khi một khách hàng mở một yêu cầu hỗ trợ hoặc gửi email, nó cần được xử lý trước rồi chuyển qua các bộ phận khác nhau cho đến khi nó đến hộp thư của người có thể giải quyết. Một hệ thống ML có thể phân tích nội dung yêu cầu và dự đoán nơi nó nên đến, điều này có thể rút ngắn thời gian phản hồi và cải thiện sự hài lòng của khách hàng. Nó cũng có thể được sử dụng để phân loại các yêu cầu IT nội bộ.

Một trường hợp sử dụng ML phổ biến khác trong doanh nghiệp là giám sát thương hiệu. Thương hiệu là một tài sản quý giá của một doanh nghiệp. 13 Điều quan trọng là phải theo dõi cách công chúng và khách hàng của bạn nhìn nhận thương hiệu của bạn. Bạn có thể muốn biết khi nào/ở đâu/như thế nào nó được đề cập, cả rõ ràng (ví dụ, khi ai đó nhắc đến 'Google') hoặc ngụ ý (ví dụ, khi ai đó nói 'gã khổng lồ tìm kiếm'), cũng như cảm xúc liên quan đến nó. Nếu đột nhiên có một sự gia tăng cảm xúc tiêu cực trong các đề cập về thương hiệu của bạn, bạn có thể muốn giải quyết nó càng sớm càng tốt. Phân tích cảm xúc là một tác vụ ML điển hình.

Một tập hợp các trường hợp sử dụng ML gần đây đã tạo ra nhiều hứng thú là trong lĩnh vực chăm sóc sức khỏe. Có các hệ thống ML có thể phát hiện ung thư da và chẩn đoán bệnh tiểu đường. Mặc dù nhiều ứng dụng chăm sóc sức khỏe hướng đến người tiêu dùng, nhưng do các yêu cầu nghiêm ngặt về độ chính xác và quyền riêng tư, chúng thường được cung cấp thông qua nhà cung cấp dịch vụ chăm sóc sức khỏe như bệnh viện hoặc được sử dụng để hỗ trợ bác sĩ trong việc chẩn đoán.

## Hiểu các Hệ thống Học máy

Việc hiểu các hệ thống ML sẽ hữu ích trong việc thiết kế và phát triển chúng. Trong phần này, chúng ta sẽ xem xét cách các hệ thống ML khác biệt so với cả ML trong nghiên cứu (hoặc như thường được dạy ở trường) và phần mềm truyền thống, điều này thúc đẩy sự cần thiết của cuốn sách này.

## Học máy trong Nghiên cứu so với trong Sản xuất

Vì việc sử dụng ML trong ngành vẫn còn khá mới, hầu hết những người có chuyên môn về ML đều có được nó thông qua giới học thuật: tham gia các khóa học, nghiên cứu, đọc các bài báo khoa học. Nếu điều đó mô tả nền tảng của bạn, có thể sẽ là một đường cong học tập dốc để bạn hiểu những thách thức khi triển khai các hệ thống ML trong thực tế và điều hướng một tập hợp các giải pháp áp đảo cho những thách thức này. ML trong sản xuất rất khác so với ML trong nghiên cứu. Bảng 1-1 cho thấy năm khác biệt chính.

13 Marty Swant, '20 Thương hiệu giá trị nhất thế giới,' Forbes, 2020, https://oreil.ly/4uS5i.

Bảng 1-1. Những khác biệt chính giữa Học máy trong nghiên cứu và Học máy trong sản xuất

|                          | Nghiên cứu                                                 | Sản xuất                                         |
|--------------------------|-----------------------------------------------------------|--------------------------------------------------|
| Yêu cầu                  | Hiệu suất mô hình hiện đại trên các tập dữ liệu chuẩn     | Các bên liên quan khác nhau có yêu cầu khác nhau |
| Ưu tiên tính toán        | Huấn luyện nhanh, thông lượng cao                         | Suy luận nhanh, độ trễ thấp                      |
| Dữ liệu                  | Tĩnh a                                                    | Liên tục thay đổi                                |
| Công bằng                | Thường không phải là trọng tâm                            | Phải được xem xét                                |
| Khả năng giải thích     | Thường không phải là trọng tâm                            | Phải được xem xét                                |

a Một phân ngành nghiên cứu tập trung vào học liên tục: phát triển các mô hình để hoạt động với các phân phối dữ liệu thay đổi. Chúng ta sẽ đề cập đến học liên tục trong Chương 9.

## Các bên liên quan và yêu cầu khác nhau

Những người tham gia vào một dự án nghiên cứu và bảng xếp hạng thường thống nhất về một mục tiêu duy nhất. Mục tiêu phổ biến nhất là hiệu suất mô hình – phát triển một mô hình đạt được kết quả hiện đại nhất trên các tập dữ liệu chuẩn. Để đạt được một cải thiện nhỏ về hiệu suất, các nhà nghiên cứu thường sử dụng các kỹ thuật làm cho các mô hình trở nên quá phức tạp để có thể hữu ích.

Có nhiều bên liên quan tham gia vào việc đưa một hệ thống ML vào sản xuất. Mỗi bên liên quan có các yêu cầu riêng. Việc có các yêu cầu khác nhau, thường mâu thuẫn, có thể gây khó khăn trong việc thiết kế, phát triển và lựa chọn một mô hình ML đáp ứng tất cả các yêu cầu.

Hãy xem xét một ứng dụng di động gợi ý nhà hàng cho người dùng. Ứng dụng kiếm tiền bằng cách tính phí nhà hàng 10% phí dịch vụ trên mỗi đơn hàng. Điều này có nghĩa là các đơn hàng đắt tiền mang lại cho ứng dụng nhiều tiền hơn các đơn hàng rẻ tiền. Dự án bao gồm các kỹ sư ML, đội ngũ bán hàng, quản lý sản phẩm, kỹ sư cơ sở hạ tầng và một quản lý:

## Kỹ sư Học máy

Muốn một mô hình gợi ý các nhà hàng mà người dùng rất có thể sẽ đặt hàng từ đó, và họ tin rằng họ có thể làm điều đó bằng cách sử dụng một mô hình phức tạp hơn với nhiều dữ liệu hơn.

## Đội ngũ bán hàng

Muốn một mô hình gợi ý các nhà hàng đắt tiền hơn vì những nhà hàng này mang lại nhiều phí dịch vụ hơn.

## Đội ngũ sản phẩm

Nhận thấy rằng mỗi lần tăng độ trễ đều dẫn đến giảm số lượng đơn hàng thông qua dịch vụ, vì vậy họ muốn một mô hình có thể trả về các gợi ý nhà hàng trong vòng chưa đầy 100 mili giây.

Đội ngũ nền tảng ML

Khi lưu lượng truy cập tăng lên, đội ngũ này đã bị đánh thức giữa đêm vì các vấn đề về khả năng mở rộng của hệ thống hiện có, vì vậy họ muốn tạm hoãn việc cập nhật mô hình để ưu tiên cải thiện nền tảng ML.

Quản lý

Muốn tối đa hóa lợi nhuận, và một cách để đạt được điều này có thể là sa thải đội ngũ ML. 14

'Gợi ý các nhà hàng mà người dùng rất có thể sẽ nhấp vào' và 'gợi ý các nhà hàng sẽ mang lại nhiều tiền nhất cho ứng dụng' là hai mục tiêu khác nhau, và trong phần 'Tách rời các mục tiêu' trên trang 41, chúng ta sẽ thảo luận cách phát triển một hệ thống ML đáp ứng các mục tiêu khác nhau. Tiết lộ: chúng ta sẽ phát triển một mô hình cho mỗi mục tiêu và kết hợp các dự đoán của chúng.

Hãy tưởng tượng bây giờ chúng ta có hai mô hình khác nhau. Mô hình A là mô hình gợi ý các nhà hàng mà người dùng rất có thể sẽ nhấp vào, và mô hình B là mô hình gợi ý các nhà hàng sẽ mang lại nhiều tiền nhất cho ứng dụng. A và B có thể là những mô hình rất khác nhau. Mô hình nào nên được triển khai cho người dùng? Để việc ra quyết định khó khăn hơn, cả A lẫn B đều không đáp ứng yêu cầu do đội ngũ sản phẩm đưa ra: chúng không thể trả về các gợi ý nhà hàng trong vòng chưa đầy 100 mili giây.

Khi phát triển một dự án ML, điều quan trọng đối với các kỹ sư ML là phải hiểu các yêu cầu từ tất cả các bên liên quan và mức độ nghiêm ngặt của các yêu cầu này. Ví dụ, nếu khả năng trả về các gợi ý trong vòng 100 mili giây là một yêu cầu bắt buộc – công ty nhận thấy rằng nếu mô hình của bạn mất hơn 100 mili giây để gợi ý nhà hàng, 10% người dùng sẽ mất kiên nhẫn và đóng ứng dụng – thì cả mô hình A lẫn mô hình B đều không hoạt động. Tuy nhiên, nếu đó chỉ là một yêu cầu "có thì tốt", bạn vẫn có thể muốn xem xét mô hình A hoặc mô hình B.

Việc sản xuất có các yêu cầu khác với nghiên cứu là một trong những lý do tại sao các dự án nghiên cứu thành công không phải lúc nào cũng được sử dụng trong sản xuất. Ví dụ, kỹ thuật kết hợp mô hình (ensembling) là một kỹ thuật phổ biến trong số những người chiến thắng nhiều cuộc thi ML, bao gồm cả giải thưởng Netflix trị giá 1 triệu đô la, nhưng nó lại không được sử dụng rộng rãi trong sản xuất. Ensembling kết hợp 'nhiều thuật toán học để đạt được hiệu suất dự đoán tốt hơn so với bất kỳ thuật toán học thành phần nào có thể đạt được một mình.' 15 Mặc dù nó có thể mang lại cho hệ thống ML của bạn một cải thiện hiệu suất nhỏ, nhưng ensembling có xu hướng làm cho một hệ thống quá phức tạp để hữu ích trong sản xuất, ví dụ,

14 Không có gì lạ khi các nhóm ML và khoa học dữ liệu là một trong những nhóm đầu tiên bị sa thải trong đợt sa thải hàng loạt của công ty, như đã được báo cáo tại IBM, Uber, Airbnb. Xem thêm phân tích của Sejuti Das 'Các nhà khoa học dữ liệu cũng dễ bị sa thải trong khủng hoảng như thế nào,' Analytics India Magazine, ngày 21 tháng 5 năm 2020, https://oreil.ly/jobmz.

15 Wikipedia, s.v. 'Học kết hợp,' https://oreil.ly/5qkgp.

chậm hơn trong việc đưa ra dự đoán hoặc khó giải thích kết quả hơn. Chúng ta sẽ thảo luận thêm về ensembling trong phần 'Các mô hình kết hợp (Ensembles)' trên trang 156.

Đối với nhiều tác vụ, một cải thiện nhỏ về hiệu suất có thể dẫn đến tăng doanh thu hoặc tiết kiệm chi phí rất lớn. Ví dụ, cải thiện 0,2% tỷ lệ nhấp chuột cho một hệ thống gợi ý sản phẩm có thể dẫn đến hàng triệu đô la tăng doanh thu cho một trang thương mại điện tử. Tuy nhiên, đối với nhiều tác vụ, một cải thiện nhỏ có thể không được người dùng nhận thấy. Đối với loại tác vụ thứ hai, nếu một mô hình đơn giản có thể làm tốt công việc, thì các mô hình phức tạp phải hoạt động tốt hơn đáng kể để biện minh cho sự phức tạp của chúng.

## Phê bình các Bảng xếp hạng Học máy

Trong những năm gần đây, đã có nhiều lời phê bình về các bảng xếp hạng ML, cả các cuộc thi như Kaggle và các bảng xếp hạng nghiên cứu như ImageNet hoặc GLUE.

Một lập luận rõ ràng là trong các cuộc thi này, nhiều bước khó khăn cần thiết để xây dựng hệ thống ML đã được thực hiện sẵn cho bạn. 16

Một lập luận ít rõ ràng hơn là do kịch bản kiểm định đa giả thuyết xảy ra khi bạn có nhiều nhóm kiểm thử trên cùng một tập kiểm thử giữ lại, một mô hình có thể hoạt động tốt hơn phần còn lại chỉ do may mắn. 17

Sự không phù hợp về lợi ích giữa nghiên cứu và sản xuất đã được các nhà nghiên cứu nhận thấy. Trong một bài báo EMNLP 2020, Ethayarajh và Jurafsky lập luận rằng các tiêu chuẩn đã giúp thúc đẩy các tiến bộ trong xử lý ngôn ngữ tự nhiên (NLP) bằng cách khuyến khích tạo ra các mô hình chính xác hơn với chi phí của các phẩm chất khác được các nhà thực hành coi trọng như tính nhỏ gọn, công bằng và hiệu quả năng lượng. 18

## Ưu tiên tính toán

Khi thiết kế một hệ thống ML, những người chưa từng triển khai hệ thống ML thường mắc lỗi khi tập trung quá nhiều vào phần phát triển mô hình và không đủ vào phần triển khai và bảo trì mô hình.

Trong quá trình phát triển mô hình, bạn có thể huấn luyện nhiều mô hình khác nhau, và mỗi mô hình thực hiện nhiều lượt đi qua dữ liệu huấn luyện. Mỗi mô hình đã huấn luyện sau đó tạo ra các dự đoán trên dữ liệu xác thực một lần để báo cáo điểm số. Dữ liệu xác thực thường nhỏ hơn nhiều so với dữ liệu huấn luyện. Trong quá trình phát triển mô hình,

16 Julia Evans, 'Học máy không phải là các cuộc thi Kaggle,' 2014, https://oreil.ly/p8mZq.

17 Lauren Oakden-Rayner, 'Các cuộc thi AI không tạo ra các mô hình hữu ích,' ngày 19 tháng 9 năm 2019, https://oreil.ly/X6RlT.

18 Kawin Ethayarajh và Dan Jurafsky, 'Tính hữu ích nằm ở mắt người dùng: Phê bình các bảng xếp hạng NLP,' EMNLP, 2020, https://oreil.ly/4Ud8P.

huấn luyện là nút thắt cổ chai. Tuy nhiên, một khi mô hình đã được triển khai, công việc của nó là tạo ra các dự đoán, vì vậy suy luận là nút thắt cổ chai. Nghiên cứu thường ưu tiên huấn luyện nhanh, trong khi sản xuất thường ưu tiên suy luận nhanh.

Một hệ quả của điều này là nghiên cứu ưu tiên thông lượng cao trong khi sản xuất ưu tiên độ trễ thấp. Trong trường hợp bạn cần làm mới, độ trễ đề cập đến thời gian từ khi nhận được một truy vấn đến khi trả về kết quả. Thông lượng đề cập đến số lượng truy vấn được xử lý trong một khoảng thời gian cụ thể.

![Image](output_content/DMLS_artifacts/image_000008_3068f6b27bf79066350d8a1b6bed4d18e02ffd99cb4da1af5bff15a9e0dcf3bf.png)

## Xung đột Thuật ngữ

Một số cuốn sách phân biệt giữa độ trễ (latency) và thời gian phản hồi (response time). Theo Martin Kleppmann trong cuốn sách Designing Data-Intensive Applications của ông, 'Thời gian phản hồi là thứ khách hàng nhìn thấy: ngoài thời gian thực tế để xử lý yêu cầu (thời gian dịch vụ), nó bao gồm độ trễ mạng và độ trễ hàng đợi. Độ trễ là thời gian một yêu cầu đang chờ được xử lý - trong thời gian đó nó tiềm ẩn, chờ được phục vụ.' 19

Trong cuốn sách này, để đơn giản hóa thảo luận và nhất quán với thuật ngữ được sử dụng trong cộng đồng Học máy, chúng tôi sử dụng độ trễ để chỉ thời gian phản hồi, vì vậy độ trễ của một yêu cầu đo thời gian từ khi yêu cầu được gửi đến khi nhận được phản hồi.

Ví dụ, độ trễ trung bình của Google Dịch là thời gian trung bình từ khi người dùng nhấp vào Dịch đến khi bản dịch được hiển thị, và thông lượng là số lượng truy vấn nó xử lý và phục vụ mỗi giây.

Nếu hệ thống của bạn luôn xử lý một truy vấn tại một thời điểm, độ trễ cao hơn có nghĩa là thông lượng thấp hơn. Nếu độ trễ trung bình là 10 mili giây, có nghĩa là mất 10 mili giây để xử lý một truy vấn, thì thông lượng là 100 truy vấn/giây. Nếu độ trễ trung bình là 100 mili giây, thì thông lượng là 10 truy vấn/giây.

Tuy nhiên, vì hầu hết các hệ thống phân tán hiện đại đều gom truy vấn theo lô để xử lý chúng cùng nhau, thường là đồng thời, độ trễ cao hơn cũng có thể có nghĩa là thông lượng cao hơn. Nếu bạn xử lý 10 truy vấn tại một thời điểm và mất 10 mili giây để chạy một lô, độ trễ trung bình vẫn là 10 mili giây nhưng thông lượng bây giờ cao hơn 10 lần – 1.000 truy vấn/giây. Nếu bạn xử lý 50 truy vấn tại một thời điểm và mất 20 mili giây để chạy một lô, độ trễ trung bình bây giờ là 20 mili giây và thông lượng là 2.500 truy vấn/giây. Cả độ trễ và thông lượng đều tăng! Sự khác biệt trong việc đánh đổi giữa độ trễ và thông lượng khi xử lý từng truy vấn một và xử lý truy vấn theo lô được minh họa trong Hình 1-4.

19 Martin Kleppmann, Designing Data-Intensive Applications (Sebastopol, CA: O'Reilly, 2017).

Hình 1-4. Khi xử lý từng truy vấn một, độ trễ cao hơn có nghĩa là thông lượng thấp hơn. Tuy nhiên, khi xử lý truy vấn theo lô, độ trễ cao hơn cũng có thể có nghĩa là thông lượng cao hơn.

![Image](output_content/DMLS_artifacts/image_000009_4432e03ceb2510b7567fd74c73e0c360be01486e381b6a11af8dcfe025a5d99b.png)

Điều này thậm chí còn phức tạp hơn nếu bạn muốn gom các truy vấn trực tuyến. Việc gom lô yêu cầu hệ thống của bạn phải chờ đủ truy vấn đến trong một lô trước khi xử lý chúng, điều này càng làm tăng độ trễ.

Trong nghiên cứu, bạn quan tâm nhiều hơn đến số lượng mẫu bạn có thể xử lý trong một giây (thông lượng) và ít hơn về thời gian cần thiết để xử lý mỗi mẫu (độ trễ). Bạn sẵn sàng tăng độ trễ để tăng thông lượng, ví dụ, bằng cách gom lô tích cực.

Tuy nhiên, một khi bạn triển khai mô hình của mình vào thế giới thực, độ trễ rất quan trọng. Năm 2017, một nghiên cứu của Akamai cho thấy độ trễ 100 mili giây có thể làm giảm tỷ lệ chuyển đổi 7%. 20 Năm 2019, Booking.com nhận thấy rằng việc tăng khoảng 30% độ trễ đã tiêu tốn khoảng 0,5% tỷ lệ chuyển đổi – 'một chi phí đáng kể cho doanh nghiệp của chúng tôi.' 21 Năm 2016, Google nhận thấy rằng hơn một nửa số người dùng di động sẽ rời khỏi một trang nếu mất hơn ba giây để tải. 22 Người dùng ngày nay thậm chí còn ít kiên nhẫn hơn.

20 Akamai Technologies, Báo cáo hiệu suất bán lẻ trực tuyến của Akamai: Mili giây là rất quan trọng, ngày 19 tháng 4 năm 2017, https://oreil.ly/bEtRu.

21 Lucas Bernardi, Themis Mavridis và Pablo Estevez, '150 mô hình Học máy thành công: 6 bài học kinh nghiệm tại Booking.com,' KDD '19, ngày 4-8 tháng 8 năm 2019, Anchorage, AK, https://oreil.ly/G5QNA.

22 'Thông tin chi tiết về người tiêu dùng,' Think with Google, https://oreil.ly/JCp6Z.

Để giảm độ trễ trong sản xuất, bạn có thể phải giảm số lượng truy vấn bạn có thể xử lý trên cùng một phần cứng tại một thời điểm. Nếu phần cứng của bạn có khả năng xử lý nhiều truy vấn hơn tại một thời điểm, việc sử dụng nó để xử lý ít truy vấn hơn có nghĩa là sử dụng phần cứng kém hiệu quả, làm tăng chi phí xử lý mỗi truy vấn.

Khi nghĩ về độ trễ, điều quan trọng là phải ghi nhớ rằng độ trễ không phải là một con số riêng lẻ mà là một phân phối. Thật hấp dẫn khi đơn giản hóa phân phối này bằng cách sử dụng một con số duy nhất như độ trễ trung bình (trung bình cộng) của tất cả các yêu cầu trong một khoảng thời gian, nhưng con số này có thể gây hiểu lầm. Hãy tưởng tượng bạn có 10 yêu cầu có độ trễ là 100 ms, 102 ms, 100 ms, 100 ms, 99 ms, 104 ms, 110 ms, 90 ms, 3.000 ms, 95 ms. Độ trễ trung bình là 390 ms, điều này làm cho hệ thống của bạn có vẻ chậm hơn thực tế. Điều có thể đã xảy ra là có lỗi mạng khiến một yêu cầu chậm hơn nhiều so với những yêu cầu khác, và bạn nên điều tra yêu cầu rắc rối đó.

Thông thường, tốt hơn là nên nghĩ theo phần trăm vị, vì chúng cho bạn biết điều gì đó về một tỷ lệ phần trăm nhất định trong các yêu cầu của bạn. Phần trăm vị phổ biến nhất là phần trăm vị thứ 50, viết tắt là p50. Nó còn được gọi là trung vị. Nếu trung vị là 100 ms, một nửa số yêu cầu mất hơn 100 ms, và một nửa số yêu cầu mất ít hơn 100 ms.

Các phần trăm vị cao hơn cũng giúp bạn phát hiện các giá trị ngoại lai, có thể là triệu chứng của điều gì đó không ổn. Thông thường, các phần trăm vị bạn muốn xem xét là p90, p95 và p99. Phần trăm vị thứ 90 (p90) cho 10 yêu cầu trên là 3.000 ms, đây là một giá trị ngoại lai.

Các phần trăm vị cao hơn rất quan trọng để xem xét vì mặc dù chúng chỉ chiếm một tỷ lệ nhỏ người dùng của bạn, nhưng đôi khi họ có thể là những người dùng quan trọng nhất. Ví dụ, trên trang web Amazon, những khách hàng có yêu cầu chậm nhất thường là những người có nhiều dữ liệu nhất trong tài khoản của họ vì họ đã thực hiện nhiều giao dịch mua hàng – tức là họ là những khách hàng có giá trị nhất. 23

Việc sử dụng các phần trăm vị cao để chỉ định các yêu cầu hiệu suất cho hệ thống của bạn là một thông lệ phổ biến; ví dụ, một quản lý sản phẩm có thể chỉ định rằng độ trễ phần trăm vị thứ 90 hoặc 99,9 của một hệ thống phải dưới một con số nhất định.

## Dữ liệu

Trong giai đoạn nghiên cứu, các tập dữ liệu bạn làm việc thường sạch và được định dạng tốt, giúp bạn tập trung vào việc phát triển mô hình. Chúng có tính chất tĩnh để cộng đồng có thể sử dụng chúng để so sánh các kiến trúc và kỹ thuật mới. Điều này có nghĩa là nhiều người có thể đã sử dụng và thảo luận về cùng các tập dữ liệu, và các đặc điểm riêng của tập dữ liệu đã được biết đến. Bạn thậm chí có thể tìm thấy các tập lệnh mã nguồn mở để xử lý và đưa dữ liệu trực tiếp vào mô hình của bạn.

23 Kleppmann, Designing Data-Intensive Applications.

Trong sản xuất, dữ liệu, nếu có, thì lộn xộn hơn nhiều. Nó nhiễu loạn, có thể không có cấu trúc, thay đổi liên tục. Nó có thể bị sai lệch, và bạn có thể không biết nó bị sai lệch như thế nào. Các nhãn, nếu có, có thể thưa thớt, không cân bằng hoặc không chính xác. Các yêu cầu dự án hoặc kinh doanh thay đổi có thể yêu cầu cập nhật một số hoặc tất cả các nhãn hiện có của bạn. Nếu bạn làm việc với dữ liệu người dùng, bạn cũng sẽ phải lo lắng về quyền riêng tư và các vấn đề pháp lý. Chúng ta sẽ thảo luận về một trường hợp nghiên cứu mà dữ liệu người dùng được xử lý không đầy đủ trong phần 'Nghiên cứu điển hình II: Nguy hiểm của dữ liệu 'ẩn danh'' trên trang 344.

Trong nghiên cứu, bạn chủ yếu làm việc với dữ liệu lịch sử, ví dụ, dữ liệu đã tồn tại và được lưu trữ ở đâu đó. Trong sản xuất, rất có thể bạn cũng sẽ phải làm việc với dữ liệu đang liên tục được tạo ra bởi người dùng, hệ thống và dữ liệu của bên thứ ba.

Hình 1-5 được phỏng theo từ một đồ họa tuyệt vời của Andrej Karpathy, giám đốc AI tại Tesla, minh họa các vấn đề dữ liệu mà anh ấy gặp phải trong thời gian làm tiến sĩ so với thời gian làm việc tại Tesla.

Hình 1-5. Dữ liệu trong nghiên cứu so với dữ liệu trong sản xuất. Nguồn: Phỏng theo hình ảnh của Andrej Karpathy 24

![Image](output_content/DMLS_artifacts/image_000010_89d130be4484d4f171a619fbc0795486b6dc8d56cf3edcb7c204a1e6f916ed82.png)

## Công bằng

Trong giai đoạn nghiên cứu, một mô hình chưa được sử dụng trên người, vì vậy các nhà nghiên cứu dễ dàng gạt vấn đề công bằng sang một bên: 'Hãy cố gắng đạt được hiệu suất hiện đại nhất trước và lo lắng về sự công bằng khi chúng ta chuyển sang sản xuất.' Khi nó được đưa vào sản xuất, thì đã quá muộn. Nếu bạn tối ưu hóa mô hình của mình để có độ chính xác tốt hơn hoặc độ trễ thấp hơn, bạn có thể cho thấy mô hình của mình đánh bại hiệu suất hiện đại nhất. Nhưng, tại thời điểm viết cuốn sách này, không có tiêu chuẩn hiện đại tương đương cho các số liệu công bằng.

24 Andrej Karpathy, 'Xây dựng ngăn xếp phần mềm 2.0,' Spark+AI Summit 2018, video, 17:54, https://oreil.ly/Z21Oz.

Bạn hoặc ai đó trong cuộc sống của bạn có thể đã là nạn nhân của các thuật toán toán học thiên vị mà không biết. Đơn xin vay của bạn có thể bị từ chối vì thuật toán ML chọn mã bưu điện của bạn, điều này thể hiện sự thiên vị về nền tảng kinh tế xã hội của một người. Hồ sơ xin việc của bạn có thể bị xếp hạng thấp hơn vì hệ thống xếp hạng mà các nhà tuyển dụng sử dụng chọn lỗi chính tả trong tên của bạn. Khoản thế chấp của bạn có thể nhận lãi suất cao hơn vì nó phụ thuộc một phần vào điểm tín dụng, vốn ưu ái người giàu và trừng phạt người nghèo. Các ví dụ khác về sự thiên vị của ML trong thế giới thực là trong các thuật toán cảnh sát dự đoán, các bài kiểm tra tính cách do các nhà tuyển dụng tiềm năng thực hiện và xếp hạng các trường đại học.

Năm 2019, 'các nhà nghiên cứu Berkeley phát hiện ra rằng cả người cho vay trực tiếp và trực tuyến đã từ chối tổng cộng 1,3 triệu người da đen và Latinh đủ điều kiện vay giữa năm 2008 và 2015.' Khi các nhà nghiên cứu 'sử dụng thu nhập và điểm tín dụng của các đơn xin bị từ chối nhưng xóa bỏ các yếu tố nhận dạng chủng tộc, đơn xin thế chấp đã được chấp nhận.' 25 Để có thêm các ví dụ gây phẫn nộ hơn, tôi khuyên đọc cuốn Weapons of Math Destruction của Cathy O'Neil. 26

Các thuật toán ML không dự đoán tương lai, mà mã hóa quá khứ, do đó duy trì các sai lệch trong dữ liệu và hơn thế nữa. Khi các thuật toán ML được triển khai ở quy mô lớn, chúng có thể phân biệt đối xử với con người ở quy mô lớn. Nếu một nhà điều hành con người chỉ có thể đưa ra những đánh giá tổng quát về một vài cá nhân tại một thời điểm, thì một thuật toán ML có thể đưa ra những đánh giá tổng quát về hàng triệu người trong tích tắc. Điều này đặc biệt có thể gây tổn hại cho các thành viên của các nhóm thiểu số vì việc phân loại sai đối với họ chỉ có thể có ảnh hưởng nhỏ đến các số liệu hiệu suất tổng thể của mô hình.

Nếu một thuật toán đã có thể đưa ra các dự đoán chính xác trên 98% dân số, và việc cải thiện các dự đoán trên 2% còn lại sẽ phải chịu chi phí gấp nhiều lần, thì một số công ty có thể, thật không may, chọn không làm điều đó. Trong một nghiên cứu của McKinsey & Company vào năm 2019, chỉ 13% các công ty lớn được khảo sát cho biết họ đang thực hiện các bước để giảm thiểu rủi ro về công bằng và bình đẳng, chẳng hạn như thiên vị thuật toán và phân biệt đối xử. 27 Tuy nhiên, điều này đang thay đổi nhanh chóng. Chúng ta sẽ đề cập đến công bằng và các khía cạnh khác của AI có trách nhiệm trong Chương 11.

## Khả năng giải thích

Vào đầu năm 2020, Giáo sư Geoffrey Hinton, người đoạt giải Turing, đã đưa ra một câu hỏi gây tranh cãi về tầm quan trọng của khả năng giải thích trong các hệ thống ML. 'Giả sử bạn bị ung thư và bạn phải chọn giữa một bác sĩ phẫu thuật AI hộp đen không thể giải thích cách nó hoạt động nhưng có tỷ lệ chữa khỏi 90% và một bác sĩ phẫu thuật con người có tỷ lệ chữa khỏi 80%. Bạn có muốn bác sĩ phẫu thuật AI là bất hợp pháp không?' 28

25 Khristopher J. Brooks, 'Sự chênh lệch trong cho vay mua nhà khiến người thiểu số mất hàng triệu đô la, các nhà nghiên cứu tìm thấy,' CBS News, ngày 15 tháng 11 năm 2019, https://oreil.ly/UiHUB.

26 Cathy O'Neil, Weapons of Math Destruction (New York: Crown Books, 2016).

27 Stanford University Human-Centered Artificial Intelligence (HAI), Báo cáo chỉ số AI 2019, 2019, https://oreil.ly/xs8mG.

28 Tweet của Geoffrey Hinton (@geoffreyhinton), ngày 20 tháng 2 năm 2020, https://oreil.ly/KdfD8.

Vài tuần sau, khi tôi hỏi câu hỏi này với một nhóm 30 giám đốc điều hành công nghệ tại các công ty phi công nghệ đại chúng, chỉ một nửa trong số họ muốn bác sĩ phẫu thuật AI hiệu quả cao nhưng không thể giải thích hoạt động trên họ. Nửa còn lại muốn bác sĩ phẫu thuật con người.

Trong khi hầu hết chúng ta đều thoải mái sử dụng lò vi sóng mà không hiểu cách nó hoạt động, nhiều người lại không cảm thấy như vậy đối với AI, đặc biệt nếu AI đó đưa ra các quyết định quan trọng về cuộc sống của họ.

Vì hầu hết nghiên cứu ML vẫn được đánh giá trên một mục tiêu duy nhất là hiệu suất mô hình, các nhà nghiên cứu không được khuyến khích làm việc về khả năng giải thích của mô hình. Tuy nhiên, khả năng giải thích không chỉ là tùy chọn cho hầu hết các trường hợp sử dụng ML trong ngành, mà là một yêu cầu bắt buộc.

Đầu tiên, khả năng giải thích rất quan trọng đối với người dùng, cả lãnh đạo doanh nghiệp và người dùng cuối, để hiểu tại sao một quyết định được đưa ra để họ có thể tin tưởng vào một mô hình và phát hiện ra các sai lệch tiềm ẩn đã được đề cập trước đó. 29 Thứ hai, điều quan trọng đối với các nhà phát triển là có thể gỡ lỗi và cải thiện một mô hình.

Chỉ vì khả năng giải thích là một yêu cầu không có nghĩa là mọi người đều đang thực hiện nó. Tính đến năm 2019, chỉ 19% các công ty lớn đang nỗ lực cải thiện khả năng giải thích của thuật toán của họ. 30

## Thảo luận

Một số người có thể lập luận rằng việc chỉ biết về khía cạnh học thuật của Học máy là ổn vì có rất nhiều công việc trong nghiên cứu. Phần đầu tiên – việc chỉ biết về khía cạnh học thuật của Học máy là ổn – là đúng. Phần thứ hai là sai.

Mặc dù việc theo đuổi nghiên cứu thuần túy là quan trọng, hầu hết các công ty không thể chi trả cho nó trừ khi nó dẫn đến các ứng dụng kinh doanh ngắn hạn. Điều này đặc biệt đúng hiện nay khi cộng đồng nghiên cứu đã áp dụng cách tiếp cận 'lớn hơn, tốt hơn'. Thông thường, các mô hình mới yêu cầu một lượng lớn dữ liệu và hàng chục triệu đô la chỉ riêng cho việc tính toán.

Khi nghiên cứu ML và các mô hình có sẵn ngày càng dễ tiếp cận hơn, nhiều người và tổ chức sẽ muốn tìm các ứng dụng cho chúng, điều này làm tăng nhu cầu về ML trong sản xuất.

Đại đa số các công việc liên quan đến ML sẽ là, và đã là, trong việc đưa ML vào sản xuất.

29 Đối với một số trường hợp sử dụng nhất định ở một số quốc gia, người dùng có 'quyền được giải thích': quyền được giải thích về kết quả đầu ra của thuật toán.

30 Stanford HAI, Báo cáo chỉ số AI 2019.

## Hệ thống Học máy so với Phần mềm Truyền thống

Vì ML là một phần của kỹ thuật phần mềm (SWE), và phần mềm đã được sử dụng thành công trong sản xuất hơn nửa thế kỷ, một số người có thể tự hỏi tại sao chúng ta không chỉ áp dụng các thực tiễn tốt nhất đã được kiểm chứng trong kỹ thuật phần mềm vào ML.

Đó là một ý tưởng tuyệt vời. Thực tế, sản xuất ML sẽ tốt hơn nhiều nếu các chuyên gia ML là những kỹ sư phần mềm giỏi hơn. Nhiều công cụ SWE truyền thống có thể được sử dụng để phát triển và triển khai các ứng dụng ML.

Tuy nhiên, nhiều thách thức là độc đáo đối với các ứng dụng ML và đòi hỏi các công cụ riêng của chúng. Trong SWE, có một giả định cơ bản rằng mã và dữ liệu được tách rời. Thực tế, trong SWE, chúng ta muốn giữ mọi thứ càng mô-đun và tách biệt càng tốt (xem trang Wikipedia về sự tách biệt các mối quan tâm).

Ngược lại, các hệ thống ML là một phần mã, một phần dữ liệu, và một phần các tạo phẩm được tạo ra từ cả hai. Xu hướng trong thập kỷ qua cho thấy các ứng dụng được phát triển với dữ liệu tốt nhất/nhiều nhất sẽ thắng. Thay vì tập trung vào việc cải thiện các thuật toán ML, hầu hết các công ty sẽ tập trung vào việc cải thiện dữ liệu của họ. Vì dữ liệu có thể thay đổi nhanh chóng, các ứng dụng ML cần phải thích ứng với môi trường thay đổi, điều này có thể yêu cầu chu trình phát triển và triển khai nhanh hơn.

Trong SWE truyền thống, bạn chỉ cần tập trung vào việc kiểm thử và quản lý phiên bản mã của mình. Với ML, chúng ta cũng phải kiểm thử và quản lý phiên bản dữ liệu của mình, và đó là phần khó khăn. Làm thế nào để quản lý phiên bản các tập dữ liệu lớn? Làm thế nào để biết liệu một mẫu dữ liệu là tốt hay xấu cho hệ thống của bạn? Không phải tất cả các mẫu dữ liệu đều như nhau – một số có giá trị hơn đối với mô hình của bạn so với những mẫu khác. Ví dụ, nếu mô hình của bạn đã được huấn luyện trên một triệu bản quét phổi bình thường và chỉ một nghìn bản quét phổi ung thư, thì một bản quét phổi ung thư có giá trị hơn nhiều so với một bản quét phổi bình thường. Việc chấp nhận indiscriminately tất cả dữ liệu có sẵn có thể làm giảm hiệu suất của mô hình và thậm chí làm cho nó dễ bị tấn công độc hại dữ liệu. 31

Kích thước của các mô hình ML là một thách thức khác. Tính đến năm 2022, các mô hình ML thường có hàng trăm triệu, nếu không phải hàng tỷ, tham số, điều này yêu cầu gigabyte bộ nhớ truy cập ngẫu nhiên (RAM) để tải chúng vào bộ nhớ. Vài năm nữa, một tỷ tham số có thể có vẻ lỗi thời – như kiểu, 'Bạn có tin rằng máy tính đã đưa con người lên mặt trăng chỉ có 32 MB RAM không?'

Tuy nhiên, hiện tại, việc đưa các mô hình lớn này vào sản xuất, đặc biệt trên các thiết bị biên, 32 là một thách thức kỹ thuật lớn. Sau đó là câu hỏi làm thế nào để các mô hình này chạy đủ nhanh để hữu ích. Một mô hình tự động hoàn thành là vô dụng nếu

31 Xinyun Chen, Chang Liu, Bo Li, Kimberly Lu, và Dawn Song, 'Các cuộc tấn công cửa hậu có mục tiêu vào hệ thống học sâu sử dụng độc dữ liệu,' arXiv, ngày 15 tháng 12 năm 2017, https://oreil.ly/OkAjb.

32 Chúng ta sẽ đề cập đến các thiết bị biên trong Chương 7.

thời gian để gợi ý ký tự tiếp theo lâu hơn thời gian bạn gõ.

Giám sát và gỡ lỗi các mô hình này trong sản xuất cũng không hề đơn giản. Khi các mô hình ML ngày càng phức tạp, cùng với việc thiếu khả năng hiển thị vào hoạt động của chúng, thật khó để tìm ra điều gì đã sai hoặc được cảnh báo đủ nhanh khi mọi thứ trở nên tồi tệ.

Tin tốt là những thách thức kỹ thuật này đang được giải quyết với tốc độ chóng mặt. Trở lại năm 2018, khi bài báo Bidirectional Encoder Representations from Transformers (BERT) lần đầu tiên ra mắt, mọi người đang nói về việc BERT quá lớn, quá phức tạp và quá chậm để thực tế. Mô hình BERT lớn đã được huấn luyện trước có 340 triệu tham số và dung lượng 1,35 GB. 33 Hai năm sau, BERT và các biến thể của nó đã được sử dụng trong hầu hết các tìm kiếm tiếng Anh trên Google. 34

## Tóm tắt

Chương mở đầu này nhằm mục đích cung cấp cho độc giả sự hiểu biết về những gì cần thiết để đưa ML vào thế giới thực. Chúng ta bắt đầu bằng một chuyến tham quan các trường hợp sử dụng ML rộng lớn trong sản xuất ngày nay. Mặc dù hầu hết mọi người đều quen thuộc với ML trong các ứng dụng hướng đến người tiêu dùng, phần lớn các trường hợp sử dụng ML là dành cho doanh nghiệp. Chúng ta cũng đã thảo luận khi nào các giải pháp ML sẽ phù hợp. Mặc dù ML có thể giải quyết nhiều vấn đề rất tốt, nhưng nó không thể giải quyết tất cả các vấn đề và chắc chắn không phù hợp cho tất cả các vấn đề. Tuy nhiên, đối với những vấn đề mà ML không thể giải quyết, có thể ML có thể là một phần của giải pháp.

Chương này cũng nêu bật sự khác biệt giữa ML trong nghiên cứu và ML trong sản xuất. Các khác biệt bao gồm sự tham gia của các bên liên quan, ưu tiên tính toán, các thuộc tính của dữ liệu được sử dụng, mức độ nghiêm trọng của các vấn đề công bằng và các yêu cầu về khả năng giải thích. Phần này hữu ích nhất cho những người đến với sản xuất ML từ giới học thuật. Chúng ta cũng đã thảo luận về cách các hệ thống ML khác biệt so với các hệ thống phần mềm truyền thống, điều này đã thúc đẩy sự cần thiết của cuốn sách này.

Các hệ thống ML rất phức tạp, bao gồm nhiều thành phần khác nhau. Các nhà khoa học dữ liệu và kỹ sư ML làm việc với các hệ thống ML trong sản xuất có thể sẽ thấy rằng việc chỉ tập trung vào phần thuật toán ML là chưa đủ. Điều quan trọng là phải biết về các khía cạnh khác của hệ thống, bao gồm ngăn xếp dữ liệu, triển khai, giám sát, bảo trì, cơ sở hạ tầng, v.v. Cuốn sách này áp dụng cách tiếp cận hệ thống để phát triển các hệ thống ML, điều đó có nghĩa là chúng ta sẽ xem xét tất cả các thành phần của một hệ thống một cách toàn diện thay vì chỉ nhìn vào các thuật toán ML. Chúng ta sẽ cung cấp chi tiết về ý nghĩa của cách tiếp cận toàn diện này trong chương tiếp theo.

33 Jacob Devlin, Ming-Wei Chang, Kenton Lee, và Kristina Toutanova, 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,' arXiv, ngày 11 tháng 10 năm 2018, https://oreil.ly/TG3ZW.

34 Google Search On, 2020, https://oreil.ly/M7YjM.

<div class="page-break"></div>

## CHƯƠNG 2 Giới thiệu về Thiết kế Hệ thống Học máy

Bây giờ chúng ta đã đi qua một cái nhìn tổng quan về các hệ thống ML trong thế giới thực, chúng ta có thể đến phần thú vị là thực sự thiết kế một hệ thống ML. Để nhắc lại từ chương đầu tiên, thiết kế hệ thống ML áp dụng cách tiếp cận hệ thống đối với MLOps, điều đó có nghĩa là chúng ta sẽ xem xét một hệ thống ML một cách toàn diện để đảm bảo rằng tất cả các thành phần – các yêu cầu kinh doanh, ngăn xếp dữ liệu, cơ sở hạ tầng, triển khai, giám sát, v.v. – và các bên liên quan của chúng có thể làm việc cùng nhau để đáp ứng các mục tiêu và yêu cầu đã xác định.

Chúng ta sẽ bắt đầu chương với một cuộc thảo luận về các mục tiêu. Trước khi chúng ta phát triển một hệ thống ML, chúng ta phải hiểu tại sao hệ thống này lại cần thiết. Nếu hệ thống này được xây dựng cho một doanh nghiệp, nó phải được thúc đẩy bởi các mục tiêu kinh doanh, sau đó sẽ cần được dịch thành các mục tiêu ML để hướng dẫn việc phát triển các mô hình ML.

Khi mọi người đã thống nhất về các mục tiêu cho hệ thống ML của chúng ta, chúng ta sẽ cần đặt ra một số yêu cầu để hướng dẫn việc phát triển hệ thống này. Trong cuốn sách này, chúng ta sẽ xem xét bốn yêu cầu: độ tin cậy, khả năng mở rộng, khả năng bảo trì và khả năng thích ứng. Sau đó, chúng ta sẽ giới thiệu quy trình lặp lại để thiết kế hệ thống đáp ứng các yêu cầu đó.

Bạn có thể tự hỏi: với tất cả các mục tiêu, yêu cầu và quy trình này, liệu tôi đã có thể bắt đầu xây dựng mô hình ML của mình chưa? Chưa đâu! Trước khi sử dụng các thuật toán ML để giải quyết vấn đề của bạn, bạn cần phải định hình vấn đề của mình thành một tác vụ mà ML có thể giải quyết. Chúng ta sẽ tiếp tục chương này với cách định hình các vấn đề ML của bạn. Độ khó của công việc của bạn có thể thay đổi đáng kể tùy thuộc vào cách bạn định hình vấn đề của mình.

Vì ML là một cách tiếp cận dựa trên dữ liệu, một cuốn sách về thiết kế hệ thống ML sẽ thiếu sót nếu không thảo luận về tầm quan trọng của dữ liệu trong các hệ thống ML. Phần cuối của chương này đề cập đến một cuộc tranh luận đã tiêu tốn nhiều tài liệu ML trong những năm gần đây: điều gì quan trọng hơn – dữ liệu hay các thuật toán thông minh?

Hãy bắt đầu nào!

## Mục tiêu Kinh doanh và ML

Chúng ta trước tiên cần xem xét các mục tiêu của các dự án ML được đề xuất. Khi làm việc trong một dự án ML, các nhà khoa học dữ liệu có xu hướng quan tâm đến các mục tiêu ML: các số liệu mà họ có thể đo lường về hiệu suất của các mô hình ML của họ như độ chính xác, điểm F1, độ trễ suy luận, v.v. Họ rất hào hứng khi cải thiện độ chính xác của mô hình từ 94% lên 94,2% và có thể dành rất nhiều tài nguyên – dữ liệu, tính toán và thời gian kỹ thuật – để đạt được điều đó.

Nhưng sự thật là: hầu hết các công ty không quan tâm đến các số liệu ML đẹp mắt. Họ không quan tâm đến việc tăng độ chính xác của mô hình từ 94% lên 94,2% trừ khi nó thúc đẩy một số số liệu kinh doanh. Một mô hình tôi thấy trong nhiều dự án ML tồn tại trong thời gian ngắn là các nhà khoa học dữ liệu quá tập trung vào việc hack các số liệu ML mà không chú ý đến các số liệu kinh doanh. Tuy nhiên, các quản lý của họ chỉ quan tâm đến các số liệu kinh doanh và, sau khi không thấy một dự án ML có thể giúp thúc đẩy các số liệu kinh doanh của họ như thế nào, đã chấm dứt các dự án sớm (và có thể sa thải đội ngũ khoa học dữ liệu liên quan). 1

Vậy các công ty quan tâm đến những số liệu nào? Mặc dù hầu hết các công ty muốn thuyết phục bạn ngược lại, mục đích duy nhất của doanh nghiệp, theo nhà kinh tế học đoạt giải Nobel Milton Friedman, là tối đa hóa lợi nhuận cho các cổ đông. 2

Do đó, mục tiêu cuối cùng của bất kỳ dự án nào trong một doanh nghiệp là tăng lợi nhuận, dù trực tiếp hay gián tiếp: trực tiếp như tăng doanh số (tỷ lệ chuyển đổi) và cắt giảm chi phí; gián tiếp như tăng sự hài lòng của khách hàng và tăng thời gian sử dụng trên một trang web.

Để một dự án ML thành công trong một tổ chức kinh doanh, điều quan trọng là phải gắn hiệu suất của một hệ thống ML với hiệu suất kinh doanh tổng thể. Hệ thống ML mới này được cho là sẽ ảnh hưởng đến những số liệu hiệu suất kinh doanh nào, ví dụ, số lượng doanh thu quảng cáo, số lượng người dùng hoạt động hàng tháng?

1 Eugene Yan có một bài viết tuyệt vời về cách các nhà khoa học dữ liệu có thể hiểu mục đích kinh doanh và ngữ cảnh của các dự án mà họ đang làm.

2 Milton Friedman, 'Học thuyết Friedman – Trách nhiệm xã hội của doanh nghiệp là tăng lợi nhuận,' Tạp chí New York Times, ngày 13 tháng 9 năm 1970, https://oreil.ly/Fmbem.

Hãy tưởng tượng bạn làm việc cho một trang thương mại điện tử quan tâm đến tỷ lệ mua hàng và bạn muốn chuyển hệ thống gợi ý của mình từ dự đoán theo lô sang dự đoán trực tuyến. 3 Bạn có thể lập luận rằng dự đoán trực tuyến sẽ cho phép các gợi ý phù hợp hơn với người dùng ngay lập tức, điều này có thể dẫn đến tỷ lệ mua hàng cao hơn. Bạn thậm chí có thể thực hiện một thử nghiệm để cho thấy rằng dự đoán trực tuyến có thể cải thiện độ chính xác dự đoán của hệ thống gợi ý của bạn thêm X% và, trong lịch sử trên trang web của bạn, mỗi phần trăm tăng độ chính xác dự đoán của hệ thống gợi ý đã dẫn đến một mức tăng nhất định trong tỷ lệ mua hàng.

Một trong những lý do tại sao dự đoán tỷ lệ nhấp chuột quảng cáo và phát hiện gian lận là một trong những trường hợp sử dụng phổ biến nhất cho ML ngày nay là vì dễ dàng ánh xạ hiệu suất của mô hình ML với các số liệu kinh doanh: mỗi lần tăng tỷ lệ nhấp chuột đều dẫn đến doanh thu quảng cáo thực tế, và mỗi giao dịch gian lận bị chặn đều dẫn đến số tiền thực tế được tiết kiệm.

Nhiều công ty tạo ra các số liệu riêng của họ để ánh xạ các số liệu kinh doanh với các số liệu ML. Ví dụ, Netflix đo lường hiệu suất của hệ thống gợi ý của họ bằng cách sử dụng tỷ lệ chấp nhận: số lượng lượt phát chất lượng chia cho số lượng gợi ý mà người dùng nhìn thấy. 4 Tỷ lệ chấp nhận càng cao, hệ thống gợi ý càng tốt. Netflix cũng đặt tỷ lệ chấp nhận của hệ thống gợi ý trong ngữ cảnh của các số liệu kinh doanh khác của họ như tổng số giờ xem trực tuyến và tỷ lệ hủy đăng ký. Họ nhận thấy rằng tỷ lệ chấp nhận cao hơn cũng dẫn đến tổng số giờ xem trực tuyến cao hơn và tỷ lệ hủy đăng ký thấp hơn. 5

Ảnh hưởng của một dự án ML đến các mục tiêu kinh doanh có thể khó lý giải. Ví dụ, một mô hình ML cung cấp cho khách hàng các giải pháp cá nhân hóa hơn có thể làm họ hài lòng hơn, điều này khiến họ chi tiêu nhiều tiền hơn cho dịch vụ của bạn. Mô hình ML tương tự cũng có thể giải quyết vấn đề của họ nhanh hơn, điều này khiến họ chi tiêu ít tiền hơn cho dịch vụ của bạn.

Để có câu trả lời rõ ràng về việc các số liệu ML ảnh hưởng đến các số liệu kinh doanh như thế nào, các thử nghiệm thường là cần thiết. Nhiều công ty thực hiện điều đó bằng các thử nghiệm như thử nghiệm A/B và chọn mô hình dẫn đến các số liệu kinh doanh tốt hơn, bất kể mô hình này có các số liệu ML tốt hơn hay không.

3 Chúng ta sẽ đề cập đến dự đoán theo lô và dự đoán trực tuyến trong Chương 7.

4 Ashok Chandrashekar, Fernando Amat, Justin Basilico và Tony Jebara, 'Cá nhân hóa tác phẩm nghệ thuật tại Netflix,' Netflix Technology Blog, ngày 7 tháng 12 năm 2017, https://oreil.ly/UEDmw.

5 Carlos A. Gomez-Uribe và Neil Hunt, 'Hệ thống gợi ý của Netflix: Thuật toán, giá trị kinh doanh và đổi mới,' ACM Transactions on Management Information Systems 6, số 4 (tháng 1 năm 2016): 13, https://oreil.ly/JkEPB.

Tuy nhiên, ngay cả các thử nghiệm nghiêm ngặt cũng có thể không đủ để hiểu mối quan hệ giữa các đầu ra của mô hình ML và các chỉ số kinh doanh. Hãy tưởng tượng bạn làm việc cho một công ty an ninh mạng chuyên phát hiện và ngăn chặn các mối đe dọa an ninh, và ML chỉ là một thành phần trong quy trình phức tạp của họ. Một mô hình ML được sử dụng để phát hiện các bất thường trong mẫu lưu lượng. Các bất thường này sau đó trải qua một tập hợp logic (ví dụ: một loạt các câu lệnh if-else) để phân loại liệu chúng có phải là các mối đe dọa tiềm tàng hay không. Các mối đe dọa tiềm tàng này sau đó được các chuyên gia an ninh xem xét để xác định liệu chúng có phải là mối đe dọa thực sự hay không. Các mối đe dọa thực sự sau đó sẽ trải qua một quy trình khác, khác biệt nhằm ngăn chặn chúng. Khi quy trình này không ngăn chặn được một mối đe dọa, có thể không thể tìm ra liệu thành phần ML có liên quan gì đến nó hay không.

Nhiều công ty thích nói rằng họ sử dụng ML trong các hệ thống của mình vì chỉ riêng việc 'được hỗ trợ bởi AI' đã giúp họ thu hút khách hàng, bất kể phần AI đó thực sự có làm được điều gì hữu ích hay không. 6

Khi đánh giá các giải pháp ML thông qua lăng kính kinh doanh, điều quan trọng là phải thực tế về lợi tức dự kiến. Do tất cả sự cường điệu xung quanh ML, được tạo ra bởi cả giới truyền thông và các nhà thực hành có lợi ích trong việc áp dụng ML, một số công ty có thể có quan niệm rằng ML có thể thay đổi hoạt động kinh doanh của họ một cách kỳ diệu chỉ sau một đêm.

Kỳ diệu: có thể. Sau một đêm: không.

Có nhiều công ty đã thấy được lợi ích từ ML. Ví dụ, ML đã giúp Google tìm kiếm tốt hơn, bán được nhiều quảng cáo hơn với giá cao hơn, cải thiện chất lượng dịch thuật và xây dựng các ứng dụng Android tốt hơn. Nhưng lợi ích này hầu như không xảy ra chỉ sau một đêm. Google đã đầu tư vào ML trong nhiều thập kỷ.

Lợi tức đầu tư vào ML phụ thuộc rất nhiều vào giai đoạn trưởng thành của việc áp dụng. Bạn càng áp dụng ML lâu, quy trình của bạn sẽ chạy càng hiệu quả, chu kỳ phát triển của bạn sẽ càng nhanh, thời gian kỹ thuật bạn cần sẽ càng ít, và hóa đơn đám mây của bạn sẽ càng thấp, tất cả đều dẫn đến lợi nhuận cao hơn. Theo một khảo sát năm 2020 của Algorithmia, trong số các công ty có trình độ cao hơn trong việc áp dụng ML (có mô hình trong sản xuất hơn năm năm), gần 75% có thể triển khai một mô hình trong vòng 30 ngày. Trong số những công ty mới bắt đầu với quy trình ML của họ, 60% mất hơn 30 ngày để triển khai một mô hình (xem Hình 2-1). 7

6 Parmy Olson, 'Gần một nửa số 'Startup AI' đang kiếm tiền từ sự cường điệu,' Forbes, ngày 4 tháng 3 năm 2019, https://oreil.ly/w5kOr.

7 'Tình hình học máy trong doanh nghiệp năm 2020,' Algorithmia, 2020, https://oreil.ly/FlIV1.

Hình 2-1. Thời gian một công ty đưa một mô hình vào sản xuất tỷ lệ thuận với thời gian công ty đó đã sử dụng ML. Nguồn: Phỏng theo hình ảnh của Algorithmia

![Image](output_content/DMLS_artifacts/image_000011_42913139070ac5ca8a7c8d9b6dee3e708fafd8ca93713e4777234f63643c3e3a.png)

## Các Yêu cầu đối với Hệ thống Học máy

Chúng ta không thể nói rằng chúng ta đã xây dựng thành công một hệ thống ML mà không biết hệ thống đó phải đáp ứng những yêu cầu gì. Các yêu cầu cụ thể cho một hệ thống ML thay đổi tùy theo từng trường hợp sử dụng. Tuy nhiên, hầu hết các hệ thống nên có bốn đặc điểm sau: độ tin cậy, khả năng mở rộng, khả năng bảo trì và khả năng thích ứng. Chúng ta sẽ xem xét chi tiết từng khái niệm này. Trước tiên, hãy xem xét kỹ hơn về độ tin cậy.

## Độ tin cậy

Hệ thống phải tiếp tục thực hiện chức năng chính xác ở mức hiệu suất mong muốn ngay cả khi đối mặt với nghịch cảnh (lỗi phần cứng hoặc phần mềm, và thậm chí cả lỗi của con người).

'Tính đúng đắn' có thể khó xác định đối với các hệ thống ML. Ví dụ, hệ thống của bạn có thể gọi hàm dự đoán – ví dụ: `model.predict()` – một cách chính xác, nhưng các dự đoán lại sai. Làm thế nào chúng ta biết được một dự đoán là sai nếu chúng ta không có nhãn giá trị thực để so sánh?

Với các hệ thống phần mềm truyền thống, bạn thường nhận được cảnh báo, chẳng hạn như hệ thống gặp sự cố hoặc lỗi thời gian chạy hoặc 404. Tuy nhiên, các hệ thống ML có thể lỗi âm thầm. Người dùng cuối thậm chí không biết rằng hệ thống đã gặp lỗi và có thể tiếp tục sử dụng nó như thể nó đang hoạt động. Ví dụ, nếu bạn sử dụng Google Dịch để dịch một câu sang một ngôn ngữ bạn không biết, có thể rất khó để bạn nhận ra ngay cả khi bản dịch sai. Chúng ta sẽ thảo luận về cách các hệ thống ML thất bại trong sản xuất trong Chương 8.

## Khả năng mở rộng

Có nhiều cách một hệ thống ML có thể phát triển. Nó có thể phát triển về độ phức tạp. Năm ngoái bạn đã sử dụng một mô hình hồi quy logistic phù hợp với một phiên bản tầng miễn phí của Dịch vụ web Amazon (AWS) với 1 GB RAM, nhưng năm nay, bạn đã chuyển sang một mạng thần kinh với 100 triệu tham số yêu cầu 16 GB RAM để tạo ra các dự đoán.

Hệ thống ML của bạn có thể phát triển về khối lượng lưu lượng. Khi bạn bắt đầu triển khai một hệ thống ML, bạn chỉ phục vụ 10.000 yêu cầu dự đoán hàng ngày. Tuy nhiên, khi cơ sở người dùng của công ty bạn phát triển, số lượng yêu cầu dự đoán mà hệ thống ML của bạn phục vụ hàng ngày dao động giữa 1 triệu và 10 triệu.

Một hệ thống ML có thể phát triển về số lượng mô hình ML. Ban đầu, bạn có thể chỉ có một mô hình cho một trường hợp sử dụng, chẳng hạn như phát hiện các hashtag thịnh hành trên một trang mạng xã hội như Twitter. Tuy nhiên, theo thời gian, bạn muốn thêm nhiều tính năng hơn cho trường hợp sử dụng này, vì vậy bạn sẽ thêm một mô hình nữa để lọc nội dung NSFW (không an toàn cho công việc) và một mô hình khác để lọc các tweet do bot tạo ra. Mô hình tăng trưởng này đặc biệt phổ biến trong các hệ thống ML nhắm mục tiêu các trường hợp sử dụng doanh nghiệp. Ban đầu, một công ty khởi nghiệp có thể chỉ phục vụ một khách hàng doanh nghiệp, điều đó có nghĩa là công ty khởi nghiệp này chỉ có một mô hình. Tuy nhiên, khi công ty khởi nghiệp này có thêm khách hàng, họ có thể có một mô hình cho mỗi khách hàng. Một công ty khởi nghiệp mà tôi đã làm việc có 8.000 mô hình trong sản xuất cho 8.000 khách hàng doanh nghiệp của họ.

Dù hệ thống của bạn phát triển theo cách nào, cũng phải có những cách hợp lý để xử lý sự tăng trưởng đó. Khi nói về khả năng mở rộng, hầu hết mọi người nghĩ đến việc mở rộng tài nguyên, bao gồm tăng quy mô (mở rộng tài nguyên để xử lý tăng trưởng) và giảm quy mô (giảm tài nguyên khi không cần thiết). 8

Ví dụ, ở mức cao điểm, hệ thống của bạn có thể yêu cầu 100 GPU (đơn vị xử lý đồ họa). Tuy nhiên, hầu hết thời gian, nó chỉ cần 10 GPU. Duy trì 100 GPU hoạt động liên tục có thể tốn kém, vì vậy hệ thống của bạn phải có khả năng giảm xuống còn 10 GPU.

Một tính năng không thể thiếu trong nhiều dịch vụ đám mây là tự động điều chỉnh quy mô: tự động tăng và giảm số lượng máy tùy thuộc vào mức sử dụng. Tính năng này có thể khó triển khai. Ngay cả Amazon cũng là nạn nhân của điều này khi tính năng tự động điều chỉnh quy mô của họ gặp lỗi vào ngày Prime Day, khiến hệ thống của họ bị sập. Một giờ ngừng hoạt động được ước tính gây thiệt hại cho Amazon từ 72 triệu đến 99 triệu đô la. 9

8 Tăng quy mô và giảm quy mô là hai khía cạnh của 'mở rộng ngang', khác với 'mở rộng dọc'. Mở rộng ngang là thêm nhiều thành phần chức năng tương đương song song để phân tán tải. Mở rộng dọc là làm cho một thành phần lớn hơn hoặc nhanh hơn để xử lý tải lớn hơn (Leah Schoeb, 'Khả năng mở rộng đám mây: Mở rộng dọc so với Mở rộng ngang,' Turbonomic Blog, ngày 15 tháng 3 năm 2018, https://oreil.ly/CFPtb).

9 Sean Wolfe, 'Một giờ ngừng hoạt động của Amazon vào ngày Prime Day có thể đã khiến họ mất tới 100 triệu đô la doanh thu bị mất,' Business Insider, ngày 19 tháng 7 năm 2018, https://oreil.ly/VBezI.

Tuy nhiên, việc xử lý tăng trưởng không chỉ là mở rộng tài nguyên mà còn là quản lý tạo phẩm. Quản lý một trăm mô hình rất khác so với quản lý một mô hình. Với một mô hình, bạn có thể, có lẽ, theo dõi thủ công hiệu suất của mô hình này và cập nhật thủ công mô hình bằng dữ liệu mới. Vì chỉ có một mô hình, bạn có thể chỉ cần có một tệp giúp bạn tái tạo mô hình này bất cứ khi nào cần. Tuy nhiên, với một trăm mô hình, cả việc giám sát và khía cạnh tái huấn luyện sẽ cần được tự động hóa. Bạn sẽ cần một cách để quản lý việc tạo mã để bạn có thể tái tạo đầy đủ một mô hình khi bạn cần.

Vì khả năng mở rộng là một chủ đề quan trọng trong toàn bộ quy trình làm việc của dự án ML, chúng ta sẽ thảo luận về nó ở các phần khác nhau của cuốn sách. Cụ thể, chúng ta sẽ đề cập đến khía cạnh mở rộng tài nguyên trong phần 'Huấn luyện phân tán' trên trang 168, phần 'Tối ưu hóa mô hình' trên trang 216 và phần 'Quản lý tài nguyên' trên trang 311. Chúng ta sẽ thảo luận về khía cạnh quản lý tạo phẩm trong phần 'Theo dõi thử nghiệm và quản lý phiên bản' trên trang 162 và phần 'Môi trường phát triển' trên trang 302.

## Khả năng bảo trì

Có nhiều người sẽ làm việc trên một hệ thống ML. Đó là các kỹ sư ML, kỹ sư DevOps và các chuyên gia chủ đề (SME). Họ có thể đến từ các nền tảng rất khác nhau, với các ngôn ngữ lập trình và công cụ rất khác nhau, và có thể sở hữu các phần khác nhau của quy trình.

Điều quan trọng là cấu trúc khối lượng công việc của bạn và thiết lập cơ sở hạ tầng của bạn theo cách mà các cộng tác viên khác nhau có thể làm việc bằng các công cụ mà họ cảm thấy thoải mái, thay vì một nhóm cộng tác viên buộc các công cụ của họ lên các nhóm khác. Mã phải được tài liệu hóa. Mã, dữ liệu và tạo phẩm phải được quản lý phiên bản. Các mô hình phải có khả năng tái tạo đầy đủ để ngay cả khi các tác giả ban đầu không có mặt, các cộng tác viên khác vẫn có đủ ngữ cảnh để xây dựng dựa trên công việc của họ. Khi một vấn đề xảy ra, các cộng tác viên khác nhau phải có khả năng làm việc cùng nhau để xác định vấn đề và triển khai một giải pháp mà không đổ lỗi.

Chúng ta sẽ đi sâu hơn vào vấn đề này trong phần 'Cấu trúc nhóm' trên trang 334.

## Khả năng thích ứng

Để thích ứng với các phân phối dữ liệu và yêu cầu kinh doanh đang thay đổi, hệ thống phải có khả năng khám phá các khía cạnh cần cải thiện hiệu suất và cho phép cập nhật mà không làm gián đoạn dịch vụ.

Vì các hệ thống ML là một phần mã, một phần dữ liệu, và dữ liệu có thể thay đổi nhanh chóng, các hệ thống ML cần phải có khả năng phát triển nhanh chóng. Điều này liên quan chặt chẽ đến khả năng bảo trì. Chúng ta sẽ thảo luận về các phân phối dữ liệu thay đổi trong phần 'Thay đổi phân phối dữ liệu' trên trang 237, và cách liên tục cập nhật mô hình của bạn bằng dữ liệu mới trong phần 'Học liên tục' trên trang 264.

## Quy trình lặp lại

Phát triển một hệ thống ML là một quá trình lặp lại và, trong hầu hết các trường hợp, không ngừng nghỉ. 10 Một khi hệ thống được đưa vào sản xuất, nó sẽ cần được liên tục giám sát và cập nhật.

Trước khi triển khai hệ thống ML đầu tiên của mình, tôi nghĩ rằng quy trình sẽ tuyến tính và đơn giản. Tôi nghĩ tất cả những gì tôi phải làm là thu thập dữ liệu, huấn luyện một mô hình, triển khai mô hình đó, và xong. Tuy nhiên, tôi sớm nhận ra rằng quy trình trông giống như một chu trình với rất nhiều sự qua lại giữa các bước khác nhau.

Ví dụ, đây là một quy trình làm việc mà bạn có thể gặp phải khi xây dựng một mô hình ML để dự đoán liệu một quảng cáo có nên được hiển thị khi người dùng nhập một truy vấn tìm kiếm hay không: 11

1.  Chọn một số liệu để tối ưu hóa. Ví dụ, bạn có thể muốn tối ưu hóa cho số lượt hiển thị – số lần một quảng cáo được hiển thị.
2.  Thu thập dữ liệu và thu thập nhãn.
3.  Kỹ thuật tính năng.
4.  Huấn luyện mô hình.
5.  Trong quá trình phân tích lỗi, bạn nhận ra rằng các lỗi do nhãn sai gây ra, vì vậy bạn gán nhãn lại dữ liệu.
6.  Huấn luyện lại mô hình.
7.  Trong quá trình phân tích lỗi, bạn nhận ra rằng mô hình của bạn luôn dự đoán rằng quảng cáo không nên được hiển thị, và lý do là vì 99,99% dữ liệu bạn có có nhãn ÂM TÍNH (quảng cáo không nên được hiển thị). Vì vậy, bạn phải thu thập thêm dữ liệu về các quảng cáo nên được hiển thị.

10 Điều này, như một người đánh giá sớm đã chỉ ra, là một thuộc tính của phần mềm truyền thống.

11 Cầu nguyện và khóc không được nhắc đến, nhưng có mặt trong toàn bộ quá trình.

8.  Huấn luyện lại mô hình.
9.  Mô hình hoạt động tốt trên dữ liệu kiểm thử hiện có của bạn, vốn đã hai tháng tuổi. Tuy nhiên, nó hoạt động kém trên dữ liệu từ ngày hôm qua. Mô hình của bạn giờ đã cũ, vì vậy bạn cần cập nhật nó trên dữ liệu gần đây hơn.
10. Huấn luyện lại mô hình.
11. Triển khai mô hình.
12. Mô hình có vẻ hoạt động tốt, nhưng sau đó những người làm kinh doanh đến gõ cửa hỏi tại sao doanh thu lại giảm. Hóa ra quảng cáo đang được hiển thị, nhưng ít người nhấp vào. Vì vậy, bạn muốn thay đổi mô hình của mình để tối ưu hóa cho tỷ lệ nhấp chuột quảng cáo.
13. Chuyển đến bước 1.

Hình 2-2 cho thấy một biểu diễn đơn giản hóa quá trình lặp lại để phát triển các hệ thống ML trong sản xuất theo quan điểm của một nhà khoa học dữ liệu hoặc một kỹ sư ML. Quá trình này trông khác biệt từ quan điểm của một kỹ sư nền tảng ML hoặc một kỹ sư DevOps, vì họ có thể không có nhiều ngữ cảnh về phát triển mô hình và có thể dành nhiều thời gian hơn cho việc thiết lập cơ sở hạ tầng.

Hình 2-2. Quy trình phát triển một hệ thống Học máy giống như một vòng lặp với nhiều bước lặp lại giữa các giai đoạn

![Image](output_content/DMLS_artifacts/image_000012_5ab64b37c7fcebdc0d19bb5879fe70110f3d97e7af208e867253b9f39059aabc.png)

Các chương sau sẽ đi sâu hơn vào những gì mỗi bước này yêu cầu trong thực tế. Ở đây, chúng ta hãy xem xét ngắn gọn ý nghĩa của chúng:

Bước 1. Xác định phạm vi dự án

Một dự án bắt đầu bằng việc xác định phạm vi dự án, đặt ra các mục tiêu, mục đích và ràng buộc. Các bên liên quan nên được xác định và tham gia. Nguồn lực nên được ước tính và phân bổ. Chúng ta đã thảo luận về các bên liên quan khác nhau và một số trọng tâm cho các dự án ML trong sản xuất ở Chương 1. Chúng ta cũng đã thảo luận về cách xác định phạm vi một dự án ML trong bối cảnh kinh doanh sớm hơn trong chương này. Chúng ta sẽ thảo luận về cách tổ chức các nhóm để đảm bảo sự thành công của một dự án ML trong Chương 11.

Bước 2. Kỹ thuật dữ liệu

Phần lớn các mô hình ML hiện nay học từ dữ liệu, vì vậy việc phát triển các mô hình ML bắt đầu bằng kỹ thuật dữ liệu. Trong Chương 3, chúng ta sẽ thảo luận về các nguyên tắc cơ bản của kỹ thuật dữ liệu, bao gồm việc xử lý dữ liệu từ các nguồn và định dạng khác nhau. Với quyền truy cập vào dữ liệu thô, chúng ta sẽ muốn chuẩn bị dữ liệu huấn luyện từ đó bằng cách lấy mẫu và tạo nhãn, được thảo luận trong Chương 4.

Bước 3. Phát triển mô hình Học máy

Với tập dữ liệu huấn luyện ban đầu, chúng ta sẽ cần trích xuất tính năng và phát triển các mô hình ban đầu tận dụng các tính năng này. Đây là giai đoạn đòi hỏi nhiều kiến thức về ML nhất và thường được đề cập trong các khóa học ML. Trong Chương 5, chúng ta sẽ thảo luận về kỹ thuật tính năng. Trong Chương 6, chúng ta sẽ thảo luận về lựa chọn mô hình, huấn luyện và đánh giá.

Bước 4. Triển khai

Sau khi một mô hình được phát triển, nó cần được cung cấp cho người dùng. Phát triển một hệ thống ML giống như viết lách – bạn sẽ không bao giờ đạt đến điểm mà hệ thống của mình hoàn thành. Nhưng bạn sẽ đạt đến điểm mà bạn phải đưa hệ thống của mình ra ngoài. Chúng ta sẽ thảo luận về các cách khác nhau để triển khai một mô hình ML trong Chương 7.

Bước 5. Giám sát và học liên tục

Sau khi đưa vào sản xuất, các mô hình cần được giám sát để phát hiện sự suy giảm hiệu suất và được bảo trì để thích ứng với môi trường và yêu cầu thay đổi. Bước này sẽ được thảo luận trong Chương 8 và 9.

Bước 6. Phân tích kinh doanh

Hiệu suất mô hình cần được đánh giá dựa trên các mục tiêu kinh doanh và được phân tích để tạo ra các hiểu biết kinh doanh. Những hiểu biết này sau đó có thể được sử dụng để loại bỏ các dự án không hiệu quả hoặc xác định phạm vi các dự án mới. Bước này có liên quan chặt chẽ đến bước đầu tiên.

## Định hình các vấn đề Học máy

Hãy tưởng tượng bạn là trưởng nhóm kỹ thuật Học máy tại một ngân hàng nhắm mục tiêu đến người dùng thế hệ Y. Một ngày nọ, sếp của bạn nghe nói về một ngân hàng đối thủ sử dụng ML để tăng tốc hỗ trợ dịch vụ khách hàng của họ, được cho là giúp ngân hàng đối thủ xử lý các yêu cầu của khách hàng nhanh gấp đôi. Ông ấy ra lệnh cho nhóm của bạn nghiên cứu việc sử dụng ML để tăng tốc hỗ trợ dịch vụ khách hàng của bạn.

Hỗ trợ khách hàng chậm là một vấn đề, nhưng nó không phải là một vấn đề ML. Một vấn đề ML được định nghĩa bởi đầu vào, đầu ra và hàm mục tiêu hướng dẫn quá trình học tập – không có ba thành phần nào trong số này rõ ràng từ yêu cầu của sếp bạn. Công việc của bạn, với tư cách là một kỹ sư ML dày dặn kinh nghiệm, là sử dụng kiến thức của mình về những vấn đề ML có thể giải quyết để định hình yêu cầu này thành một vấn đề ML.

Khi điều tra, bạn phát hiện ra rằng nút thắt cổ chai trong việc phản hồi yêu cầu của khách hàng nằm ở việc chuyển yêu cầu của khách hàng đến đúng bộ phận trong số bốn bộ phận: kế toán, kho hàng, nhân sự (HR) và IT. Bạn có thể giảm bớt nút thắt cổ chai này bằng cách phát triển một mô hình ML để dự đoán yêu cầu đó nên đến bộ phận nào trong số bốn bộ phận này. Điều này biến nó thành một bài toán phân loại. Đầu vào là yêu cầu của khách hàng. Đầu ra là bộ phận mà yêu cầu nên đến. Hàm mục tiêu là tối thiểu hóa sự khác biệt giữa bộ phận dự đoán và bộ phận thực tế.

Chúng ta sẽ thảo luận rộng rãi về cách trích xuất tính năng từ dữ liệu thô để đưa vào mô hình ML của bạn trong Chương 5. Trong phần này, chúng ta sẽ tập trung vào hai khía cạnh: đầu ra của mô hình của bạn và hàm mục tiêu hướng dẫn quá trình học tập.

## Các loại tác vụ Học máy

Đầu ra của mô hình của bạn quyết định loại tác vụ của vấn đề ML của bạn. Các loại tác vụ ML chung nhất là phân loại và hồi quy. Trong phân loại, có nhiều loại phụ hơn, như được thể hiện trong Hình 2-3. Chúng ta sẽ xem xét từng loại tác vụ này.

Hình 2-3. Các loại tác vụ phổ biến trong Học máy

![Ảnh](output_content/DMLS_artifacts/image_000013_fbac9f8fa7e9c13ad9128d75babc0400d01797bdcbd5cbaf5924d59465619c34.png)

## Phân loại so với hồi quy

Các mô hình phân loại phân loại đầu vào thành các danh mục khác nhau. Ví dụ, bạn muốn phân loại từng email là thư rác hay không phải thư rác. Các mô hình hồi quy xuất ra một giá trị liên tục. Một ví dụ là mô hình dự đoán nhà ở, đưa ra giá của một ngôi nhà cụ thể.

Một mô hình hồi quy có thể dễ dàng được đóng khung thành một mô hình phân loại và ngược lại. Ví dụ, dự đoán nhà ở có thể trở thành một nhiệm vụ phân loại nếu chúng ta định lượng giá nhà thành các khoảng như dưới 100.000 đô la, 100.000-200.000 đô la, 200.000-500.000 đô la, v.v. và dự đoán khoảng giá mà ngôi nhà đó thuộc về.

Mô hình phân loại email có thể trở thành một mô hình hồi quy nếu chúng ta làm cho nó xuất ra các giá trị từ 0 đến 1, và quyết định một ngưỡng để xác định giá trị nào nên là THƯ RÁC (ví dụ, nếu giá trị trên 0.5, email là thư rác), như được minh họa trong Hình 2-4.

Hình 2-4. Nhiệm vụ phân loại email cũng có thể được đóng khung thành một nhiệm vụ hồi quy

![Ảnh](output_content/DMLS_artifacts/image_000014_72c5b3fb431044c1f307dd54b927381185fc1dab795b067245a1593aa7fd5c56.png)

## Phân loại nhị phân so với phân loại đa lớp

Trong các bài toán phân loại, càng ít lớp cần phân loại, bài toán càng đơn giản. Đơn giản nhất là **phân loại nhị phân**, trong đó chỉ có hai lớp có thể. Các ví dụ về phân loại nhị phân bao gồm phân loại liệu một bình luận có độc hại hay không, liệu một bản chụp phổi có dấu hiệu ung thư hay không, liệu một giao dịch có gian lận hay không. Không rõ liệu loại vấn đề này có phổ biến trong ngành công nghiệp hay không vì chúng phổ biến trong tự nhiên hay đơn giản vì các nhà thực hành ML thoải mái nhất khi xử lý chúng.

Khi có nhiều hơn hai lớp, bài toán trở thành **phân loại đa lớp**. Xử lý các bài toán phân loại nhị phân dễ dàng hơn nhiều so với xử lý các bài toán đa lớp. Ví dụ, tính toán F1 và trực quan hóa ma trận nhầm lẫn sẽ trực quan hơn rất nhiều khi chỉ có hai lớp.

Khi **số lượng lớp lớn**, chẳng hạn như chẩn đoán bệnh, nơi số lượng bệnh có thể lên đến hàng nghìn, hoặc phân loại sản phẩm, nơi số lượng sản phẩm có thể lên đến hàng chục nghìn, chúng ta nói nhiệm vụ phân loại có **tính đa dạng cao (high cardinality)**. Các bài toán có tính đa dạng cao có thể rất thách thức. Thách thức đầu tiên là trong việc thu thập dữ liệu. Theo kinh nghiệm của tôi, các mô hình ML thường cần ít nhất 100 ví dụ cho mỗi lớp để học cách phân loại lớp đó. Vì vậy, nếu bạn có 1.000 lớp, bạn đã cần ít nhất 100.000 ví dụ. Việc thu thập dữ liệu có thể đặc biệt khó khăn đối với các lớp hiếm. Khi bạn có hàng nghìn lớp, rất có thể một số trong số chúng là hiếm.

Khi số lượng lớp lớn, **phân loại theo cấp bậc** có thể hữu ích. Trong phân loại theo cấp bậc, bạn có một bộ phân loại để trước tiên phân loại mỗi ví dụ vào một trong các nhóm lớn. Sau đó, bạn có một bộ phân loại khác để phân loại ví dụ này vào một trong các nhóm con. Ví dụ, đối với phân loại sản phẩm, bạn có thể trước tiên phân loại mỗi sản phẩm vào một trong bốn danh mục chính: điện tử, đồ gia dụng và nhà bếp, thời trang, hoặc đồ dùng cho thú cưng. Sau khi một sản phẩm đã được phân loại vào một danh mục, chẳng hạn như thời trang, bạn có thể sử dụng một bộ phân loại khác để đưa sản phẩm này vào một trong các nhóm con: giày dép, áo sơ mi, quần jean, hoặc phụ kiện.

## Phân loại đa lớp so với phân loại đa nhãn

Trong cả phân loại nhị phân và đa lớp, mỗi ví dụ thuộc về chính xác một lớp. Khi một ví dụ có thể thuộc về nhiều lớp, chúng ta có một bài toán **phân loại đa nhãn**. Ví dụ, khi xây dựng một mô hình để phân loại bài báo thành bốn chủ đề – công nghệ, giải trí, tài chính và chính trị – một bài báo có thể thuộc cả công nghệ và tài chính.

Có hai cách tiếp cận chính đối với các bài toán phân loại đa nhãn. Cách thứ nhất là coi nó như bạn sẽ làm với phân loại đa lớp. Trong phân loại đa lớp, nếu có bốn lớp có thể [công nghệ, giải trí, tài chính, chính trị] và nhãn cho một ví dụ là giải trí, bạn biểu diễn nhãn này bằng vector [0, 1, 0, 0]. Trong phân loại đa nhãn, nếu một ví dụ có cả nhãn giải trí và tài chính, nhãn của nó sẽ được biểu diễn là [0, 1, 1, 0].

Cách tiếp cận thứ hai là biến nó thành một tập hợp các bài toán phân loại nhị phân. Đối với bài toán phân loại bài báo, bạn có thể có bốn mô hình tương ứng với bốn chủ đề, mỗi mô hình xuất ra liệu một bài báo có thuộc chủ đề đó hay không.

Trong tất cả các loại nhiệm vụ, phân loại đa nhãn thường là loại mà tôi thấy các công ty gặp nhiều vấn đề nhất. Đa nhãn có nghĩa là số lượng lớp mà một ví dụ có thể có thay đổi từ ví dụ này sang ví dụ khác. Thứ nhất, điều này gây khó khăn cho việc gán nhãn vì nó làm tăng vấn đề đa dạng nhãn mà chúng ta sẽ thảo luận trong Chương 4. Ví dụ, một người gán nhãn có thể tin rằng một ví dụ thuộc về hai lớp trong khi một người gán nhãn khác có thể tin rằng cùng một ví dụ chỉ thuộc về một lớp, và có thể khó giải quyết sự bất đồng của họ.

Thứ hai, số lượng lớp thay đổi này gây khó khăn trong việc trích xuất dự đoán từ xác suất thô. Hãy xem xét cùng nhiệm vụ phân loại bài báo thành bốn chủ đề. Hãy tưởng tượng rằng, với một bài báo, mô hình của bạn xuất ra phân phối xác suất thô này: [0.45, 0.2, 0.02, 0.33]. Trong cài đặt đa lớp, khi bạn biết rằng một ví dụ chỉ có thể thuộc về một danh mục, bạn chỉ cần chọn danh mục có xác suất cao nhất, trong trường hợp này là 0.45. Trong cài đặt đa nhãn, vì bạn không biết một ví dụ có thể thuộc về bao nhiêu danh mục, bạn có thể chọn hai danh mục có xác suất cao nhất (tương ứng với 0.45 và 0.33) hoặc ba danh mục có xác suất cao nhất (tương ứng với 0.45, 0.2 và 0.33).

## Nhiều cách để định khung một vấn đề

Thay đổi cách bạn định khung vấn đề của mình có thể làm cho vấn đề đó trở nên khó khăn hoặc dễ dàng hơn đáng kể. Hãy xem xét nhiệm vụ dự đoán ứng dụng nào người dùng điện thoại muốn sử dụng tiếp theo. Một thiết lập đơn giản sẽ là định khung điều này thành một nhiệm vụ phân loại đa lớp – sử dụng các tính năng của người dùng và môi trường (thông tin nhân khẩu học của người dùng, thời gian, địa điểm, các ứng dụng đã sử dụng trước đó) làm đầu vào, và xuất ra phân phối xác suất cho mọi ứng dụng trên điện thoại của người dùng. Gọi N là số lượng ứng dụng bạn muốn xem xét đề xuất cho người dùng. Trong cách định khung này, đối với một người dùng nhất định tại một thời điểm nhất định, chỉ có một dự đoán cần thực hiện, và dự đoán đó là một vectơ có kích thước N. Thiết lập này được trực quan hóa trong Hình 2-5.

Hình 2-5. Với bài toán dự đoán ứng dụng mà người dùng có khả năng mở tiếp theo, bạn có thể định khung nó thành bài toán phân loại. Đầu vào là các đặc trưng của người dùng và đặc trưng của môi trường. Đầu ra là phân phối xác suất trên tất cả các ứng dụng trên điện thoại.

![Ảnh](output_content/DMLS_artifacts/image_000015_d69c9c46a982fa7fc8e0c2bca6fb122a51c84c54acd2f9f001537a6ed607d81f.png)

Đây là một cách tiếp cận tồi vì bất cứ khi nào một ứng dụng mới được thêm vào, bạn có thể phải đào tạo lại mô hình của mình từ đầu, hoặc ít nhất là đào tạo lại tất cả các thành phần của mô hình mà số lượng tham số của chúng phụ thuộc vào N. Một cách tiếp cận tốt hơn là định khung điều này thành một nhiệm vụ hồi quy. Đầu vào là các tính năng của người dùng, môi trường và ứng dụng. Đầu ra là một giá trị duy nhất từ 0 đến 1; giá trị càng cao, người dùng càng có khả năng mở ứng dụng đó trong ngữ cảnh đã cho. Trong cách định khung này, đối với một người dùng nhất định tại một thời điểm nhất định, có N dự đoán cần thực hiện, mỗi dự đoán cho một ứng dụng, nhưng mỗi dự đoán chỉ là một con số. Thiết lập được cải tiến này được trực quan hóa trong Hình 2-6.

Hình 2-6. Với bài toán dự đoán ứng dụng mà người dùng có khả năng mở tiếp theo, bạn có thể định khung nó thành bài toán hồi quy. Đầu vào là các đặc trưng của người dùng, đặc trưng của môi trường và đặc trưng của một ứng dụng. Đầu ra là một giá trị duy nhất từ 0 đến 1 cho biết khả năng người dùng sẽ mở ứng dụng trong ngữ cảnh đã cho.

![Ảnh](output_content/DMLS_artifacts/image_000016_3655e8f939ed8de55088da625a4781f57cd26cfafce0be8804bc344a72fb8087.png)

Trong cách định khung mới này, bất cứ khi nào có một ứng dụng mới bạn muốn xem xét đề xuất cho người dùng, bạn chỉ cần sử dụng đầu vào mới với tính năng của ứng dụng mới này thay vì phải đào tạo lại mô hình của bạn hoặc một phần của mô hình từ đầu.

## Hàm mục tiêu

Để học, một mô hình ML cần một hàm mục tiêu để hướng dẫn quá trình học. 12 Một hàm mục tiêu còn được gọi là hàm mất mát, bởi vì mục tiêu của quá trình học thường là giảm thiểu (hoặc tối ưu hóa) mất mát gây ra bởi các dự đoán sai. Đối với ML có giám sát, mất mát này có thể được tính toán bằng cách so sánh đầu ra của mô hình với nhãn thực tế bằng cách sử dụng một phép đo như sai số căn bậc hai trung bình (RMSE) hoặc entropy chéo.

Để minh họa điểm này, hãy quay lại nhiệm vụ phân loại bài báo thành bốn chủ đề [công nghệ, giải trí, tài chính, chính trị]. Giả sử một bài báo thuộc lớp chính trị, ví dụ, nhãn thực tế của nó là [0, 0, 0, 1]. Hãy tưởng tượng rằng, với bài báo này, mô hình của bạn xuất ra phân phối xác suất thô này: [0.45, 0.2, 0.02, 0.33]. Mất mát entropy chéo của mô hình này, với ví dụ này, là entropy chéo của [0.45, 0.2, 0.02, 0.33] so với [0, 0, 0, 1]. Trong Python, bạn có thể tính toán entropy chéo bằng đoạn mã sau:

12 Lưu ý rằng các hàm mục tiêu là các hàm toán học, khác với các mục tiêu kinh doanh và ML mà chúng ta đã thảo luận ở đầu chương này.

```
import numpy as np
def cross_entropy(p, q):
    return -sum([p[i] * np.log(q[i]) for i in range(len(p))])

p = [0, 0, 0, 1]
q = [0.45, 0.2, 0.02, 0.33]
cross_entropy(p, q)
```

Việc chọn một hàm mục tiêu thường khá đơn giản, mặc dù không phải vì các hàm mục tiêu dễ dàng. Việc đưa ra các hàm mục tiêu có ý nghĩa đòi hỏi kiến thức đại số, vì vậy hầu hết các kỹ sư ML chỉ sử dụng các hàm mất mát phổ biến như RMSE hoặc MAE (mean absolute error) cho hồi quy, mất mát logistic (cũng là log loss) cho phân loại nhị phân, và entropy chéo cho phân loại đa lớp.

## Tách rời các mục tiêu

Việc định hình các bài toán ML có thể phức tạp khi bạn muốn giảm thiểu nhiều hàm mục tiêu. Hãy tưởng tượng bạn đang xây dựng một hệ thống để xếp hạng các mục trên bảng tin của người dùng. Mục tiêu ban đầu của bạn là tối đa hóa sự tương tác của người dùng. Bạn muốn đạt được mục tiêu này thông qua ba mục tiêu sau:

- Lọc thư rác
- Lọc nội dung NSFW (không an toàn cho công việc)
- Xếp hạng bài đăng theo mức độ tương tác: khả năng người dùng nhấp vào nó

Tuy nhiên, bạn nhanh chóng nhận ra rằng việc chỉ tối ưu hóa sự tương tác của người dùng có thể dẫn đến những lo ngại về đạo đức đáng ngờ. Bởi vì các bài đăng cực đoan có xu hướng nhận được nhiều tương tác hơn, thuật toán của bạn đã học cách ưu tiên nội dung cực đoan. 13 Bạn muốn tạo một bảng tin lành mạnh hơn. Vì vậy, bạn có một mục tiêu mới: tối đa hóa sự tương tác của người dùng đồng thời giảm thiểu sự lan truyền của các quan điểm cực đoan và thông tin sai lệch. Để đạt được mục tiêu này, bạn thêm hai mục tiêu mới vào kế hoạch ban đầu của mình:

- Lọc thư rác
- Lọc nội dung NSFW
- Lọc thông tin sai lệch
- Xếp hạng bài đăng theo chất lượng
- Xếp hạng bài đăng theo mức độ tương tác: khả năng người dùng nhấp vào nó

13 Joe Kukura, 'Facebook Employee Raises Powered by 'Really Dangerous' Algorithm That Favors Angry Posts,' SFist, 24 tháng 9, 2019, https://oreil.ly/PXtGi ; Kevin Roose, 'The Making of a YouTube Radical,' New York Times, 8 tháng 6, 2019, https://oreil.ly/KYqzF.

|

Bây giờ hai mục tiêu đang mâu thuẫn với nhau. Nếu một bài đăng hấp dẫn nhưng chất lượng đáng ngờ, thì bài đăng đó nên xếp hạng cao hay thấp?

Một mục tiêu được biểu diễn bằng một hàm mục tiêu. Để xếp hạng các bài đăng theo chất lượng, trước tiên bạn cần dự đoán chất lượng của bài đăng, và bạn muốn chất lượng dự đoán của bài đăng càng gần với chất lượng thực tế của chúng càng tốt. Về cơ bản, bạn muốn giảm thiểu **mất mát_chất lượng** (quality\_loss): sự khác biệt giữa chất lượng dự đoán của mỗi bài đăng và chất lượng thực tế của nó. 14

Tương tự, để xếp hạng các bài đăng theo mức độ tương tác, trước tiên bạn cần dự đoán số lượt nhấp mà mỗi bài đăng sẽ nhận được. Bạn muốn giảm thiểu **mất mát_tương tác** (engagement\_loss): sự khác biệt giữa số lượt nhấp dự đoán của mỗi bài đăng và số lượt nhấp thực tế của nó.

Một cách tiếp cận là kết hợp hai mất mát này thành một mất mát duy nhất và huấn luyện một mô hình để giảm thiểu mất mát đó:

`loss = ɑ quality_loss + β engagement_loss`

Bạn có thể ngẫu nhiên thử các giá trị khác nhau của α và β để tìm các giá trị hoạt động tốt nhất. Nếu bạn muốn hệ thống hơn trong việc điều chỉnh các giá trị này, bạn có thể tìm hiểu về tối ưu hóa Pareto, "một lĩnh vực ra quyết định đa tiêu chí liên quan đến các bài toán tối ưu hóa toán học bao gồm nhiều hơn một hàm mục tiêu cần được tối ưu hóa đồng thời." 15

Một vấn đề với cách tiếp cận này là mỗi khi bạn điều chỉnh α và β – ví dụ, nếu chất lượng bảng tin của người dùng tăng lên nhưng sự tương tác của người dùng giảm xuống, bạn có thể muốn giảm α và tăng β – bạn sẽ phải huấn luyện lại mô hình của mình.

Một cách tiếp cận khác là huấn luyện hai mô hình khác nhau, mỗi mô hình tối ưu hóa một mất mát. Vì vậy, bạn có hai mô hình:

`quality_model`

Giảm thiểu `quality_loss` và xuất ra chất lượng dự đoán của mỗi bài đăng
`engagement_model`

Giảm thiểu `engagement_loss` và xuất ra số lượt nhấp dự đoán của mỗi bài đăng

14 Để đơn giản, bây giờ chúng ta hãy giả vờ rằng chúng ta biết cách đo chất lượng của một bài đăng.

15 Wikipedia, s.v. 'Pareto optimization, ' https://oreil.ly/NdApy. Nhân tiện, bạn cũng có thể muốn đọc bài báo tuyệt vời của Jin và Sendhoff về việc áp dụng tối ưu hóa Pareto cho ML, trong đó các tác giả đã tuyên bố rằng 'machine learning vốn là một nhiệm vụ đa mục tiêu' (Yaochu Jin và Bernhard Sendhoff, 'Pareto-Based Multiobjective Machine Learning: An Overview and Case Studies,' IEEE Transactions on Systems, Man, and Cybernetics-Part C: Applications and Reviews 38, no. 3 [Tháng 5 năm 2008], https://oreil.ly/f1aKk).

Bạn có thể kết hợp đầu ra của các mô hình và xếp hạng các bài đăng theo điểm kết hợp của chúng:

`ɑ quality_score + β engagement_score`

Bây giờ bạn có thể điều chỉnh α và β mà không cần huấn luyện lại mô hình của mình!

Nói chung, khi có nhiều mục tiêu, việc tách rời chúng trước là một ý tưởng hay vì nó làm cho việc phát triển và bảo trì mô hình dễ dàng hơn. Thứ nhất, việc điều chỉnh hệ thống dễ dàng hơn mà không cần huấn luyện lại mô hình, như đã giải thích trước đó. Thứ hai, việc bảo trì dễ dàng hơn vì các mục tiêu khác nhau có thể cần các lịch bảo trì khác nhau. Các kỹ thuật spam phát triển nhanh hơn nhiều so với cách cảm nhận chất lượng bài đăng, vì vậy các hệ thống lọc spam cần cập nhật thường xuyên hơn nhiều so với các hệ thống xếp hạng chất lượng.

## Tư duy so với Dữ liệu

Tiến bộ trong thập kỷ qua cho thấy sự thành công của một hệ thống ML phụ thuộc phần lớn vào dữ liệu mà nó được huấn luyện. Thay vì tập trung vào việc cải thiện các thuật toán ML, hầu hết các công ty tập trung vào việc quản lý và cải thiện dữ liệu của họ. 16

Bất chấp sự thành công của các mô hình sử dụng lượng dữ liệu khổng lồ, nhiều người vẫn hoài nghi về việc nhấn mạnh dữ liệu là con đường phía trước. Trong năm năm qua, tại mỗi hội nghị học thuật mà tôi tham dự, luôn có một số cuộc tranh luận công khai về sức mạnh của tư duy so với dữ liệu. Tư duy có thể được ngụy trang dưới dạng thiên kiến quy nạp hoặc thiết kế kiến trúc thông minh. Dữ liệu có thể được nhóm lại với tính toán vì nhiều dữ liệu hơn có xu hướng đòi hỏi nhiều tính toán hơn.

Về lý thuyết, bạn có thể theo đuổi cả thiết kế kiến trúc và tận dụng dữ liệu lớn cùng với tính toán, nhưng dành thời gian cho cái này thường làm mất thời gian cho cái kia. 17

Trong phe "tư duy hơn dữ liệu", có Tiến sĩ Judea Pearl, người đoạt giải Turing Award nổi tiếng với công trình về suy luận nhân quả và mạng lưới Bayes. Phần giới thiệu cuốn sách *The Book of Why* của ông có tiêu đề "Tư duy hơn Dữ liệu", trong đó ông nhấn mạnh: "Dữ liệu thực sự rất ngu ngốc." Trong một trong những bài đăng gây tranh cãi hơn của ông trên Twitter vào năm 2020, ông bày tỏ quan điểm mạnh mẽ chống lại các phương pháp ML phụ thuộc nhiều vào dữ liệu và cảnh báo rằng những người ML tập trung vào dữ liệu có thể sẽ thất nghiệp trong ba đến năm năm tới: "ML sẽ không còn như cũ trong 3-5 năm nữa, và những người làm ML tiếp tục theo đuổi mô hình lấy dữ liệu làm trung tâm hiện tại sẽ thấy mình lỗi thời, nếu không muốn nói là thất nghiệp. Hãy lưu ý." 18

16 Anand Rajaraman, 'More Data Usually Beats Better Algorithms,' Datawocky, 24 tháng 3, 2008, https://oreil.ly/wNwhV.

17 Rich Sutton, 'The Bitter Lesson,' 13 tháng 3, 2019, https://oreil.ly/RhOp9.

18 Tweet của Tiến sĩ Judea Pearl (@yudapearl), 27 tháng 9, 2020, https://oreil.ly/wFbHb.

Cũng có một ý kiến ôn hòa hơn từ Giáo sư Christopher Manning, giám đốc Phòng thí nghiệm Trí tuệ Nhân tạo Stanford, người lập luận rằng tính toán khổng lồ và lượng dữ liệu lớn với một thuật toán học đơn giản tạo ra những người học cực kỳ tệ. Cấu trúc cho phép chúng ta thiết kế các hệ thống có thể học hỏi nhiều hơn từ ít dữ liệu hơn. 19

Nhiều người trong lĩnh vực ML ngày nay thuộc phe "dữ liệu hơn tư duy". Giáo sư Richard Sutton, giáo sư khoa học máy tính tại Đại học Alberta và là nhà khoa học nghiên cứu xuất sắc tại DeepMind, đã viết một bài blog tuyệt vời trong đó ông tuyên bố rằng các nhà nghiên cứu chọn theo đuổi các thiết kế thông minh hơn các phương pháp tận dụng tính toán cuối cùng sẽ học được một bài học cay đắng: "Bài học lớn nhất có thể rút ra từ 70 năm nghiên cứu AI là các phương pháp tổng quát tận dụng tính toán cuối cùng là hiệu quả nhất, và với một biên độ lớn.… Để tìm kiếm một cải tiến tạo ra sự khác biệt trong ngắn hạn, các nhà nghiên cứu tìm cách tận dụng kiến thức chuyên môn của con người, nhưng điều duy nhất quan trọng về lâu dài là việc tận dụng tính toán." 20

Khi được hỏi Google Search hoạt động tốt như thế nào, Peter Norvig, giám đốc chất lượng tìm kiếm của Google, nhấn mạnh tầm quan trọng của việc có lượng dữ liệu lớn hơn các thuật toán thông minh trong thành công của họ: "Chúng tôi không có thuật toán tốt hơn. Chúng tôi chỉ có nhiều dữ liệu hơn." 21

Tiến sĩ Monica Rogati, cựu Phó chủ tịch dữ liệu tại Jawbone, lập luận rằng dữ liệu là nền tảng của khoa học dữ liệu, như thể hiện trong Hình 2-7. Nếu bạn muốn sử dụng khoa học dữ liệu, một lĩnh vực mà ML là một phần của nó, để cải thiện sản phẩm hoặc quy trình của mình, bạn cần bắt đầu bằng cách xây dựng dữ liệu của mình, cả về chất lượng và số lượng. Không có dữ liệu, không có khoa học dữ liệu.

Cuộc tranh luận không phải là về việc liệu dữ liệu hữu hạn có cần thiết hay không, mà là liệu nó có đủ hay không. Thuật ngữ hữu hạn ở đây rất quan trọng, bởi vì nếu chúng ta có dữ liệu vô hạn, có thể chúng ta sẽ có thể tìm ra câu trả lời. Có nhiều dữ liệu khác với có dữ liệu vô hạn.

19 'Deep Learning and Innate Priors' (Cuộc tranh luận giữa Chris Manning và Yann LeCun), 2 tháng 2, 2018, video, 1:02:55, https://oreil.ly/b3hb1.

20 Sutton, 'The Bitter Lesson.'

21 Alon Halevy, Peter Norvig, và Fernando Pereira, 'The Unreasonable Effectiveness of Data,' IEEE Computer Society, Tháng 3/Tháng 4 năm 2009, https://oreil.ly/WkN6p.

Hình 2-7. Tháp nhu cầu khoa học dữ liệu. Nguồn: Chỉnh sửa từ hình ảnh của Monica Rogati 22

![Ảnh](output_content/DMLS_artifacts/image_000017_ecbcb53dd5c502e076dead54a1e94566a61381608b8a3a7add57e884d6de011c.png)

Bất kể phe nào cuối cùng sẽ chứng minh là đúng, không ai có thể phủ nhận rằng dữ liệu là yếu tố thiết yếu, ít nhất là hiện tại. Cả xu hướng nghiên cứu và công nghiệp trong những thập kỷ gần đây đều cho thấy sự thành công của ML ngày càng phụ thuộc vào chất lượng và số lượng dữ liệu. Các mô hình ngày càng lớn hơn và sử dụng nhiều dữ liệu hơn. Trở lại năm 2013, mọi người đã rất phấn khích khi Tập dữ liệu Chuẩn Một Tỷ Từ (One Billion Word Benchmark) cho Mô hình Ngôn ngữ được phát hành, chứa 0.8 tỷ token. 23 Sáu năm sau, GPT-2 của OpenAI sử dụng tập dữ liệu 10 tỷ token. Và một năm sau đó, GPT-3 sử dụng 500 tỷ token. Tốc độ tăng trưởng kích thước của các tập dữ liệu được thể hiện trong Hình 2-8.

22 Monica Rogati, 'The AI Hierarchy of Needs,' Hackernoon Newsletter, 12 tháng 6, 2017, https://oreil.ly/3nxJ8.

23 Ciprian Chelba, Tomas Mikolov, Mike Schuster, Qi Ge, Thorsten Brants, Phillipp Koehn, và Tony Robinson, 'One Billion Word Benchmark for Measuring Progress in Statistical Language Modeling,' arXiv, 11 tháng 12, 2013, https://oreil.ly/1AdO6.

Hình 2-8. Kích thước của các tập dữ liệu (thang log) được sử dụng cho các mô hình ngôn ngữ theo thời gian

![Ảnh](output_content/DMLS_artifacts/image_000018_5e74b6786479900c2fbe16068a07b1f0a459293e0e2356a2b22c6295158df446.png)

Mặc dù phần lớn tiến bộ trong học sâu trong thập kỷ qua được thúc đẩy bởi lượng dữ liệu ngày càng lớn, nhiều dữ liệu hơn không phải lúc nào cũng dẫn đến hiệu suất tốt hơn cho mô hình của bạn. Nhiều dữ liệu hơn nhưng chất lượng thấp hơn, chẳng hạn như dữ liệu đã lỗi thời hoặc dữ liệu có nhãn không chính xác, thậm chí có thể làm giảm hiệu suất của mô hình của bạn.

## Tóm tắt

Tôi hy vọng chương này đã cung cấp cho bạn phần giới thiệu về thiết kế hệ thống ML và những cân nhắc chúng ta cần tính đến khi thiết kế một hệ thống ML.

Mọi dự án phải bắt đầu với lý do tại sao dự án này cần được thực hiện, và các dự án ML cũng không ngoại lệ. Chúng ta đã bắt đầu chương với một giả định rằng hầu hết các doanh nghiệp không quan tâm đến các chỉ số ML trừ khi chúng có thể thúc đẩy các chỉ số kinh doanh. Do đó, nếu một hệ thống ML được xây dựng cho một doanh nghiệp, nó phải được thúc đẩy bởi các mục tiêu kinh doanh, cần được chuyển đổi thành các mục tiêu ML để hướng dẫn phát triển các mô hình ML.

Trước khi xây dựng một hệ thống ML, chúng ta cần hiểu các yêu cầu mà hệ thống cần đáp ứng để được coi là một hệ thống tốt. Các yêu cầu chính xác khác nhau tùy thuộc vào trường hợp sử dụng, và trong chương này, chúng ta đã tập trung vào bốn yêu cầu tổng quát nhất: độ tin cậy, khả năng mở rộng, khả năng bảo trì và khả năng thích ứng. Các kỹ thuật để đáp ứng từng yêu cầu này sẽ được đề cập trong suốt cuốn sách.

Xây dựng một hệ thống ML không phải là một nhiệm vụ một lần mà là một quá trình lặp đi lặp lại. Trong chương này, chúng ta đã thảo luận về quy trình lặp đi lặp lại để phát triển một hệ thống ML đáp ứng các yêu cầu đã nêu trên.

Chúng ta kết thúc chương bằng một cuộc thảo luận triết học về vai trò của dữ liệu trong các hệ thống ML. Vẫn còn nhiều người tin rằng việc có các thuật toán thông minh cuối cùng sẽ vượt trội hơn việc có lượng dữ liệu lớn. Tuy nhiên, sự thành công của các hệ thống bao gồm AlexNet, BERT và GPT đã cho thấy rằng tiến bộ của ML trong thập kỷ qua dựa vào việc tiếp cận lượng dữ liệu lớn. 24 Bất kể liệu dữ liệu có thể vượt qua thiết kế thông minh hay không, không ai có thể phủ nhận tầm quan trọng của dữ liệu trong ML. Một phần không nhỏ của cuốn sách này sẽ dành để làm rõ các câu hỏi về dữ liệu khác nhau.

Các hệ thống ML phức tạp được tạo thành từ các khối xây dựng đơn giản hơn. Giờ đây chúng ta đã nắm được tổng quan cấp cao về một hệ thống ML trong sản xuất, chúng ta sẽ đi sâu vào các khối xây dựng của nó trong các chương tiếp theo, bắt đầu với các nguyên tắc cơ bản của kỹ thuật dữ liệu trong chương tiếp theo. Nếu bất kỳ thách thức nào được đề cập trong chương này có vẻ trừu tượng đối với bạn, tôi hy vọng rằng các ví dụ cụ thể trong các chương sau sẽ làm chúng trở nên cụ thể hơn.

24 Alex Krizhevsky, Ilya Sutskever, và Geoffrey E Hinton, 'ImageNet Classification with Deep Convolutional Neural Networks,' trong Advances in Neural Information Processing Systems, tập 25, biên tập bởi F. Pereira, C.J. Burges, L. Bottou, và K.Q. Weinberger (Curran Associates, 2012), https://oreil.ly/MFYp9 ; Jacob Devlin, Ming-Wei Chang, Kenton Lee, và Kristina Toutanova, 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,' arXiv, 2019, https://oreil.ly/TN8fN ; 'Better Language Models and Their Implications,' blog OpenAI, 14 tháng 2, 2019, https://oreil.ly/SGV7g.

<div class="page-break"></div>

## CHƯƠNG 3 Nền tảng Kỹ thuật Dữ liệu

Sự trỗi dậy của ML trong những năm gần đây gắn liền chặt chẽ với sự trỗi dậy của dữ liệu lớn. Các hệ thống dữ liệu lớn, ngay cả khi không có ML, cũng rất phức tạp. Nếu bạn chưa dành nhiều năm làm việc với chúng, rất dễ bị lạc trong các từ viết tắt. Có rất nhiều thách thức và giải pháp khả thi mà các hệ thống này tạo ra. Các tiêu chuẩn ngành, nếu có, phát triển nhanh chóng khi các công cụ mới ra đời và nhu cầu của ngành mở rộng, tạo ra một môi trường năng động và luôn thay đổi. Nếu bạn xem xét ngăn xếp dữ liệu (data stack) của các công ty công nghệ khác nhau, có vẻ như mỗi công ty đang làm việc theo cách riêng của mình.

Trong chương này, chúng ta sẽ đề cập đến các kiến thức cơ bản về kỹ thuật dữ liệu, hy vọng sẽ cung cấp cho bạn một nền tảng vững chắc để bạn tự khám phá bối cảnh theo nhu cầu của riêng mình. Chúng ta sẽ bắt đầu với các nguồn dữ liệu khác nhau mà bạn có thể làm việc trong một dự án ML điển hình. Chúng ta sẽ tiếp tục thảo luận về các định dạng mà dữ liệu có thể được lưu trữ. Lưu trữ dữ liệu chỉ thú vị nếu bạn có ý định truy xuất dữ liệu đó sau này. Để truy xuất dữ liệu đã lưu trữ, điều quan trọng là phải biết không chỉ cách dữ liệu được định dạng mà còn cả cách nó được cấu trúc. Các mô hình dữ liệu (data models) định nghĩa cách dữ liệu được lưu trữ trong một định dạng dữ liệu cụ thể được cấu trúc.

Nếu các mô hình dữ liệu mô tả dữ liệu trong thế giới thực, thì các cơ sở dữ liệu chỉ định cách dữ liệu nên được lưu trữ trên máy móc. Chúng ta sẽ tiếp tục thảo luận về các công cụ lưu trữ dữ liệu, còn được gọi là cơ sở dữ liệu, cho hai loại xử lý chính: giao dịch và phân tích.

Khi làm việc với dữ liệu trong sản xuất, bạn thường làm việc với dữ liệu trên nhiều quy trình và dịch vụ. Ví dụ, bạn có thể có một dịch vụ kỹ thuật tính năng (feature engineering service) tính toán các tính năng từ dữ liệu thô, và một dịch vụ dự đoán để tạo ra các dự đoán dựa trên các tính năng đã tính toán. Điều này có nghĩa là bạn sẽ phải chuyển các tính năng đã tính toán từ dịch vụ kỹ thuật tính năng sang dịch vụ dự đoán. Trong phần tiếp theo của chương, chúng ta sẽ thảo luận về các chế độ truyền dữ liệu khác nhau giữa các quy trình.

Trong quá trình thảo luận về các chế độ truyền dữ liệu khác nhau, chúng ta sẽ tìm hiểu về hai loại dữ liệu khác biệt: dữ liệu lịch sử trong các công cụ lưu trữ dữ liệu và dữ liệu luồng (streaming data) trong các phương tiện truyền tải thời gian thực. Hai loại dữ liệu khác nhau này yêu cầu các mô hình xử lý khác nhau, mà chúng ta sẽ thảo luận trong phần "Xử lý hàng loạt so với Xử lý luồng" (Batch Processing Versus Stream Processing) ở trang 78.

Việc biết cách thu thập, xử lý, lưu trữ, truy xuất và xử lý lượng dữ liệu ngày càng tăng là điều cần thiết đối với những người muốn xây dựng hệ thống ML trong sản xuất. Nếu bạn đã quen thuộc với các hệ thống dữ liệu, bạn có thể muốn chuyển thẳng sang Chương 4 để tìm hiểu thêm về cách lấy mẫu và tạo nhãn để tạo dữ liệu huấn luyện. Nếu bạn muốn tìm hiểu thêm về kỹ thuật dữ liệu từ góc độ hệ thống, tôi khuyên bạn nên đọc cuốn sách tuyệt vời của Martin Kleppmann *Designing Data-Intensive Applications* (O'Reilly, 2017).

## Nguồn Dữ liệu

Một hệ thống ML có thể làm việc với dữ liệu từ nhiều nguồn khác nhau. Chúng có những đặc điểm khác nhau, có thể được sử dụng cho các mục đích khác nhau và yêu cầu các phương pháp xử lý khác nhau. Hiểu rõ các nguồn dữ liệu của bạn có thể giúp bạn sử dụng dữ liệu hiệu quả hơn. Phần này nhằm mục đích cung cấp tổng quan nhanh về các nguồn dữ liệu khác nhau cho những người chưa quen thuộc với dữ liệu trong môi trường sản xuất. Nếu bạn đã làm việc với ML trong sản xuất một thời gian, hãy thoải mái bỏ qua phần này.

Một nguồn là **dữ liệu đầu vào của người dùng**, dữ liệu được người dùng nhập vào một cách rõ ràng. Đầu vào của người dùng có thể là văn bản, hình ảnh, video, tệp tải lên, v.v. Nếu có khả năng người dùng nhập sai dữ liệu, họ sẽ làm vậy. Kết quả là, dữ liệu đầu vào của người dùng có thể dễ dàng bị định dạng sai. Văn bản có thể quá dài hoặc quá ngắn. Nơi mong đợi các giá trị số, người dùng có thể vô tình nhập văn bản. Nếu bạn cho phép người dùng tải tệp lên, họ có thể tải lên các tệp sai định dạng. Dữ liệu đầu vào của người dùng yêu cầu kiểm tra và xử lý mạnh mẽ hơn.

Trên hết, người dùng cũng rất ít kiên nhẫn. Trong hầu hết các trường hợp, khi chúng ta nhập dữ liệu, chúng ta mong muốn nhận được kết quả ngay lập tức. Do đó, dữ liệu đầu vào của người dùng có xu hướng yêu cầu xử lý nhanh.

Một nguồn khác là **dữ liệu do hệ thống tạo ra**. Đây là dữ liệu được tạo ra bởi các thành phần khác nhau của hệ thống của bạn, bao gồm các loại nhật ký và đầu ra của hệ thống như dự đoán của mô hình.

Nhật ký có thể ghi lại trạng thái và các sự kiện quan trọng của hệ thống, chẳng hạn như mức sử dụng bộ nhớ, số lượng phiên bản, các dịch vụ được gọi, các gói được sử dụng, v.v. Chúng có thể ghi lại kết quả của các công việc khác nhau, bao gồm các công việc xử lý dữ liệu hàng loạt lớn và huấn luyện mô hình. Các loại nhật ký này cung cấp khả năng hiển thị về cách hệ thống đang hoạt động. Mục đích chính của khả năng hiển thị này là để gỡ lỗi và có thể cải thiện ứng dụng. Hầu hết thời gian, bạn không phải xem các loại nhật ký này, nhưng chúng rất cần thiết khi có sự cố.

Vì nhật ký do hệ thống tạo ra, chúng ít có khả năng bị định dạng sai như dữ liệu đầu vào của người dùng. Nhìn chung, nhật ký không cần được xử lý ngay khi chúng đến, theo cách bạn muốn xử lý dữ liệu đầu vào của người dùng. Đối với nhiều trường hợp sử dụng, việc xử lý nhật ký định kỳ, chẳng hạn như hàng giờ hoặc thậm chí hàng ngày, là chấp nhận được. Tuy nhiên, bạn vẫn có thể muốn xử lý nhật ký của mình nhanh chóng để có thể phát hiện và được thông báo bất cứ khi nào có điều gì thú vị xảy ra. 1

Bởi vì gỡ lỗi các hệ thống ML rất khó, một thực tiễn phổ biến là ghi lại mọi thứ bạn có thể. Điều này có nghĩa là khối lượng nhật ký của bạn có thể tăng lên rất, rất nhanh. Điều này dẫn đến hai vấn đề. Thứ nhất là có thể khó biết nên tìm ở đâu vì các tín hiệu bị mất trong nhiễu. Có nhiều dịch vụ xử lý và phân tích nhật ký, chẳng hạn như Logstash, Datadog, Logz.io, v.v. Nhiều trong số đó sử dụng các mô hình ML để giúp bạn xử lý và hiểu được lượng lớn nhật ký của mình.

Vấn đề thứ hai là cách lưu trữ một lượng nhật ký đang tăng nhanh chóng. May mắn thay, trong hầu hết các trường hợp, bạn chỉ cần lưu trữ nhật ký miễn là chúng còn hữu ích và có thể loại bỏ chúng khi chúng không còn phù hợp để bạn gỡ lỗi hệ thống hiện tại của mình. Nếu bạn không phải truy cập nhật ký thường xuyên, chúng cũng có thể được lưu trữ trong bộ nhớ truy cập thấp, tốn ít chi phí hơn nhiều so với bộ nhớ truy cập thường xuyên hơn. 2

Hệ thống cũng tạo ra dữ liệu để ghi lại hành vi của người dùng, chẳng hạn như nhấp chuột, chọn một gợi ý, cuộn, phóng to, bỏ qua một cửa sổ bật lên hoặc dành một lượng thời gian bất thường trên một số trang nhất định. Mặc dù đây là dữ liệu do hệ thống tạo ra, nó vẫn được coi là một phần của dữ liệu người dùng và có thể phải tuân theo các quy định về quyền riêng tư. 3

1 'Thú vị' trong sản xuất thường có nghĩa là thảm khốc, chẳng hạn như sự cố hoặc khi hóa đơn điện toán đám mây của bạn đạt một con số khổng lồ.

2 Tính đến tháng 11 năm 2021, AWS S3 Standard, tùy chọn lưu trữ cho phép bạn truy cập dữ liệu của mình với độ trễ tính bằng mili giây, có giá cao hơn khoảng năm lần mỗi GB so với S3 Glacier, tùy chọn lưu trữ cho phép bạn truy xuất dữ liệu của bạn với độ trễ từ 1 phút đến 12 giờ.

3 Một kỹ sư ML từng nói với tôi rằng nhóm của anh ấy chỉ sử dụng lịch sử duyệt sản phẩm và mua hàng của người dùng để đưa ra các đề xuất về những gì họ có thể muốn xem tiếp theo. Tôi trả lời: "Vậy là bạn không sử dụng dữ liệu cá nhân nào cả?" Anh ấy nhìn tôi, bối rối. "Nếu bạn muốn nói đến dữ liệu nhân khẩu học như tuổi, vị trí của người dùng, thì không, chúng tôi không dùng. Nhưng tôi sẽ nói rằng hoạt động duyệt và mua hàng của một người là cực kỳ cá nhân."

Ngoài ra còn có **cơ sở dữ liệu nội bộ**, được tạo ra bởi nhiều dịch vụ và ứng dụng doanh nghiệp trong một công ty. Các cơ sở dữ liệu này quản lý tài sản của họ như hàng tồn kho, quan hệ khách hàng, người dùng, và nhiều hơn nữa. Loại dữ liệu này có thể được sử dụng trực tiếp bởi các mô hình ML hoặc bởi các thành phần khác nhau của một hệ thống ML. Ví dụ, khi người dùng nhập một truy vấn tìm kiếm trên Amazon, một hoặc nhiều mô hình ML xử lý truy vấn đó để phát hiện ý định của nó – nếu ai đó gõ "frozen", họ đang tìm kiếm thực phẩm đông lạnh hay thương hiệu phim *Frozen* của Disney? – sau đó Amazon cần kiểm tra các cơ sở dữ liệu nội bộ của mình về sự có sẵn của các sản phẩm này trước khi xếp hạng chúng và hiển thị cho người dùng.

Sau đó là thế giới kỳ diệu của **dữ liệu bên thứ ba**. **Dữ liệu bên thứ nhất** là dữ liệu mà công ty của bạn đã thu thập về người dùng hoặc khách hàng của bạn. **Dữ liệu bên thứ hai** là dữ liệu được một công ty khác thu thập về khách hàng của họ mà họ cung cấp cho bạn, mặc dù bạn có thể sẽ phải trả tiền cho nó. Các công ty **dữ liệu bên thứ ba** thu thập dữ liệu về công chúng không phải là khách hàng trực tiếp của họ.

Sự trỗi dậy của internet và điện thoại thông minh đã làm cho việc thu thập tất cả các loại dữ liệu trở nên dễ dàng hơn nhiều. Điều này đặc biệt dễ dàng với điện thoại thông minh vì mỗi điện thoại từng có một ID nhà quảng cáo duy nhất – iPhone với Apple's Identifier for Advertisers (IDFA) và điện thoại Android với Android Advertising ID (AAID) của chúng – hoạt động như một ID duy nhất để tổng hợp tất cả các hoạt động trên điện thoại. Dữ liệu từ các ứng dụng, trang web, dịch vụ check-in, v.v. được thu thập và (hy vọng là) ẩn danh để tạo lịch sử hoạt động cho mỗi người.

Dữ liệu thuộc mọi loại có thể được mua, chẳng hạn như hoạt động trên mạng xã hội, lịch sử mua hàng, thói quen duyệt web, thuê xe và xu hướng chính trị cho các nhóm nhân khẩu học khác nhau, cụ thể đến mức nam giới, độ tuổi 25-34, làm việc trong lĩnh vực công nghệ, sống ở Vùng Vịnh. Từ dữ liệu này, bạn có thể suy luận thông tin như những người thích thương hiệu A cũng thích thương hiệu B. Dữ liệu này có thể đặc biệt hữu ích cho các hệ thống như hệ thống đề xuất để tạo ra kết quả phù hợp với sở thích của người dùng. Dữ liệu bên thứ ba thường được bán sau khi đã được các nhà cung cấp làm sạch và xử lý.

Tuy nhiên, khi người dùng yêu cầu quyền riêng tư dữ liệu cao hơn, các công ty đã thực hiện các bước để hạn chế việc sử dụng ID nhà quảng cáo. Đầu năm 2021, Apple đã chuyển IDFA của họ sang dạng tùy chọn tham gia (opt-in). Thay đổi này đã giảm đáng kể lượng dữ liệu bên thứ ba có sẵn trên iPhone, buộc nhiều công ty phải tập trung hơn vào dữ liệu bên thứ nhất. 4 Để chống lại sự thay đổi này, các nhà quảng cáo đã đầu tư vào các giải pháp thay thế. Ví dụ, Hiệp hội Quảng cáo Trung Quốc, một hiệp hội thương mại do nhà nước hỗ trợ cho ngành quảng cáo của Trung Quốc, đã đầu tư vào một hệ thống định danh thiết bị (device fingerprinting system) có tên CAID cho phép các ứng dụng như TikTok và Tencent tiếp tục theo dõi người dùng iPhone. 5

4 John Koetsier, 'Apple Just Crippled IDFA, Sending an $80 Billion Industry Into Upheaval,' Forbes, 24 tháng 6, 2020, https://oreil.ly/rqPX9.

5 Patrick McGee và Yuan Yang, 'TikTok Wants to Keep Tracking iPhone Users with State-Backed Workaround,' Ars Technica, 16 tháng 3, 2021, https://oreil.ly/54pkg.

## Định dạng Dữ liệu

Khi bạn có dữ liệu, bạn có thể muốn lưu trữ nó (hay "lưu trữ vĩnh viễn" theo thuật ngữ kỹ thuật). Vì dữ liệu của bạn đến từ nhiều nguồn với các mẫu truy cập khác nhau, 6 nên việc lưu trữ dữ liệu không phải lúc nào cũng đơn giản và, trong một số trường hợp, có thể tốn kém. Điều quan trọng là phải suy nghĩ về cách dữ liệu sẽ được sử dụng trong tương lai để định dạng bạn sử dụng có ý nghĩa. Dưới đây là một số câu hỏi bạn có thể muốn xem xét:

- Làm cách nào để lưu trữ dữ liệu đa phương thức, ví dụ: một mẫu có thể chứa cả hình ảnh và văn bản?
- Tôi nên lưu trữ dữ liệu ở đâu để vừa rẻ vừa nhanh để truy cập?
- Làm cách nào để lưu trữ các mô hình phức tạp để chúng có thể được tải và chạy chính xác trên các phần cứng khác nhau?

Quá trình chuyển đổi cấu trúc dữ liệu hoặc trạng thái đối tượng thành một định dạng có thể được lưu trữ hoặc truyền đi và xây dựng lại sau này được gọi là **tuần tự hóa dữ liệu (data serialization)**. Có rất nhiều định dạng tuần tự hóa dữ liệu. Khi xem xét một định dạng để làm việc, bạn có thể muốn xem xét các đặc điểm khác nhau như khả năng đọc của con người, các mẫu truy cập và liệu nó dựa trên văn bản hay nhị phân, điều này ảnh hưởng đến kích thước tệp của nó. Bảng 3-1 bao gồm một vài trong số các định dạng phổ biến mà bạn có thể gặp trong công việc của mình. Để có danh sách đầy đủ hơn, hãy xem trang Wikipedia tuyệt vời "Comparison of Data-Serialization Formats".

Bảng 3-1. Các định dạng dữ liệu phổ biến và nơi chúng được sử dụng

| Định dạng   | Nhị phân/Văn bản | Dễ đọc bởi con người | Ví dụ trường hợp sử dụng        |
|------------|----------------|------------------|------------------------------|
| JSON       | Văn bản        | Có               | Mọi nơi                      |
| CSV        | Văn bản        | Có               | Mọi nơi                      |
| Parquet    | Nhị phân       | Không             | Hadoop, Amazon Redshift      |
| Avro       | Nhị phân chính | Không             | Hadoop                       |
| Protobuf   | Nhị phân chính | Không             | Google, TensorFlow (TFRecord)|
| Pickle     | Nhị phân       | Không             | Python, tuần tự hóa PyTorch  |

Chúng ta sẽ xem xét một vài định dạng này, bắt đầu với JSON. Chúng ta cũng sẽ xem xét hai định dạng phổ biến và đại diện cho hai mô hình khác biệt: CSV và Parquet.

6 "Mẫu truy cập" có nghĩa là mẫu mà một hệ thống hoặc chương trình đọc hoặc ghi dữ liệu.

## JSON

JSON, JavaScript Object Notation, có mặt ở khắp mọi nơi. Mặc dù nó được phát triển từ JavaScript, nhưng nó độc lập với ngôn ngữ – hầu hết các ngôn ngữ lập trình hiện đại đều có thể tạo và phân tích cú pháp JSON. Nó dễ đọc bởi con người. Mô hình cặp khóa-giá trị của nó đơn giản nhưng mạnh mẽ, có khả năng xử lý dữ liệu ở các mức độ cấu trúc khác nhau. Ví dụ, dữ liệu của bạn có thể được lưu trữ ở định dạng có cấu trúc như sau:

```
{
    "firstName" : "Boatie",
    "lastName" : "McBoatFace",
    "isVibing" : true ,
    "age" : 12,
    "address" : {
        "streetAddress" : "12 Ocean Drive",
        "city" : "Port Royal",
        "postalCode" : "10021-3100"
    }
}
```

Dữ liệu tương tự cũng có thể được lưu trữ trong một khối văn bản không có cấu trúc như sau:

```
{
    "text" : "Boatie McBoatFace, aged 12, is vibing, at 12 Ocean Drive, Port Royal, 10021-3100"
}
```

Bởi vì JSON phổ biến, những vấn đề nó gây ra cũng có thể được cảm nhận ở khắp mọi nơi. Khi bạn đã lưu trữ dữ liệu trong các tệp JSON của mình theo một lược đồ, việc quay lại thay đổi lược đồ khá đau đớn. Các tệp JSON là tệp văn bản, có nghĩa là chúng chiếm rất nhiều không gian, như chúng ta sẽ thấy trong phần "Định dạng Văn bản so với Nhị phân" ở trang 57.

## Định dạng Theo hàng so với Định dạng Theo cột

Hai định dạng phổ biến và đại diện cho hai mô hình khác biệt là CSV và Parquet. CSV (comma-separated values) là định dạng theo hàng (row-major), có nghĩa là các phần tử liên tiếp trong một hàng được lưu trữ cạnh nhau trong bộ nhớ. Parquet là định dạng theo cột (column-major), có nghĩa là các phần tử liên tiếp trong một cột được lưu trữ cạnh nhau.

Bởi vì máy tính hiện đại xử lý dữ liệu tuần tự hiệu quả hơn dữ liệu không tuần tự, nếu một bảng là định dạng theo hàng, việc truy cập các hàng của nó sẽ nhanh hơn việc truy cập các cột của nó theo kỳ vọng. Điều này có nghĩa là đối với các định dạng theo hàng, việc truy cập dữ liệu theo hàng được dự kiến sẽ nhanh hơn việc truy cập dữ liệu theo cột.

|

Hãy tưởng tượng chúng ta có một tập dữ liệu gồm 1.000 ví dụ, và mỗi ví dụ có 10 đặc trưng. Nếu chúng ta coi mỗi ví dụ là một hàng và mỗi đặc trưng là một cột, như thường thấy trong ML, thì các định dạng theo hàng như CSV tốt hơn để truy cập các ví dụ, ví dụ: truy cập tất cả các ví dụ được thu thập hôm nay. Các định dạng theo cột như Parquet tốt hơn để truy cập các đặc trưng, ví dụ: truy cập dấu thời gian của tất cả các ví dụ của bạn. Xem Hình 3-1.

Hình 3-1. Định dạng theo hàng so với định dạng theo cột

![Ảnh](output_content/DMLS_artifacts/image_000019_83a27384e4da2f1dd06709c436f3bcf7216735f53a084d60ea6c0ffa4748798d.png)

Các định dạng theo cột cho phép đọc dựa trên cột linh hoạt, đặc biệt nếu dữ liệu của bạn lớn với hàng nghìn, thậm chí hàng triệu đặc trưng. Hãy xem xét nếu bạn có dữ liệu về các giao dịch chia sẻ chuyến đi có 1.000 đặc trưng nhưng bạn chỉ muốn 4 đặc trưng: thời gian, địa điểm, khoảng cách, giá. Với các định dạng theo cột, bạn có thể đọc trực tiếp bốn cột tương ứng với bốn đặc trưng này. Tuy nhiên, với các định dạng theo hàng, nếu bạn không biết kích thước của các hàng, bạn sẽ phải đọc tất cả các cột sau đó lọc xuống bốn cột này. Ngay cả khi bạn biết kích thước của các hàng, nó vẫn có thể chậm vì bạn sẽ phải nhảy xung quanh bộ nhớ, không thể tận dụng bộ nhớ đệm.

Các định dạng theo hàng cho phép ghi dữ liệu nhanh hơn. Hãy xem xét tình huống khi bạn phải tiếp tục thêm các ví dụ riêng lẻ mới vào dữ liệu của mình. Đối với mỗi ví dụ riêng lẻ, việc ghi nó vào một tệp nơi dữ liệu của bạn đã ở định dạng theo hàng sẽ nhanh hơn nhiều.

Nhìn chung, các định dạng theo hàng tốt hơn khi bạn phải ghi nhiều, trong khi các định dạng theo cột tốt hơn khi bạn phải đọc nhiều dựa trên cột.

## NumPy so với pandas

Một điểm tinh tế mà nhiều người không chú ý, dẫn đến việc sử dụng pandas sai cách, là thư viện này được xây dựng xung quanh định dạng cột.

pandas được xây dựng xung quanh DataFrame, một khái niệm lấy cảm hứng từ R's Data Frame, là định dạng theo cột. Một DataFrame là một bảng hai chiều với các hàng và cột.

Trong NumPy, thứ tự chính có thể được chỉ định. Khi một `ndarray` được tạo, nó mặc định là theo hàng nếu bạn không chỉ định thứ tự. Những người chuyển từ NumPy sang pandas có xu hướng xử lý DataFrame theo cách họ xử lý `ndarray`, ví dụ: cố gắng truy cập dữ liệu theo hàng, và thấy DataFrame chậm.

Trong bảng điều khiển bên trái của Hình 3-2, bạn có thể thấy rằng việc truy cập DataFrame theo hàng chậm hơn rất nhiều so với việc truy cập cùng một DataFrame theo cột. Nếu bạn chuyển đổi cùng DataFrame này thành một `ndarray` của NumPy, việc truy cập một hàng sẽ trở nên nhanh hơn nhiều, như bạn có thể thấy trong bảng điều khiển bên phải của hình. 7

Hình 3-2. (Trái) Lặp qua DataFrame của pandas theo cột mất 0.07 giây nhưng lặp qua cùng DataFrame đó theo hàng mất 2.41 giây. (Phải) Khi bạn chuyển đổi cùng DataFrame đó thành một `ndarray` của NumPy, việc truy cập các hàng của nó trở nên nhanh hơn nhiều.

7 Để biết thêm các điểm kỳ lạ của pandas, hãy xem kho lưu trữ GitHub Just pandas Things của tôi.

|

![Ảnh](output_content/DMLS_artifacts/image_000020_24e27f4eb1fcd892e9d3ff25ee5e70cbfdbdd2f7264af04bb48660726d9f18a2.png)

Tôi sử dụng CSV làm ví dụ về định dạng theo hàng vì nó phổ biến và thường được mọi người tôi nói chuyện trong ngành công nghệ nhận biết. Tuy nhiên, một số nhà xem xét sớm của cuốn sách này đã chỉ ra rằng họ tin rằng CSV là một định dạng dữ liệu kinh khủng. Nó tuần tự hóa các ký tự không phải văn bản kém. Ví dụ, khi bạn ghi các giá trị float vào một tệp CSV, một số độ chính xác có thể bị mất – 0.12345678901232323 có thể bị làm tròn tùy tiện thành '0.12345678901' – như đã được than phiền trong một luồng Stack Overflow và luồng Microsoft Community. Mọi người trên Hacker News đã nhiệt tình tranh luận chống lại việc sử dụng CSV.

## Định dạng Văn bản so với Nhị phân

CSV và JSON là các tệp văn bản, trong khi các tệp Parquet là các tệp nhị phân. Các tệp văn bản là các tệp ở dạng văn bản thuần túy, thường có nghĩa là chúng dễ đọc bởi con người. Các tệp nhị phân là thuật ngữ chung để chỉ tất cả các tệp không phải văn bản. Đúng như tên gọi, các tệp nhị phân thường là các tệp chỉ chứa 0 và 1, và được thiết kế để được đọc hoặc sử dụng bởi các chương trình biết cách diễn giải các byte thô. Một chương trình phải biết chính xác cách dữ liệu bên trong tệp nhị phân được sắp xếp để sử dụng tệp đó. Nếu bạn mở các tệp văn bản trong trình soạn thảo văn bản của mình (ví dụ: VS Code, Notepad), bạn sẽ có thể đọc văn bản trong đó. Nếu bạn mở một tệp nhị phân trong trình soạn thảo văn bản của mình, bạn sẽ thấy các khối số, có thể là giá trị thập lục phân, cho các byte tương ứng của tệp.

Các tệp nhị phân nhỏ gọn hơn. Dưới đây là một ví dụ đơn giản để cho thấy các tệp nhị phân có thể tiết kiệm không gian so với các tệp văn bản như thế nào. Giả sử bạn muốn lưu trữ số 1000000. Nếu bạn lưu trữ nó trong một tệp văn bản, nó sẽ yêu cầu 7 ký tự, và nếu mỗi ký tự là 1 byte, nó sẽ yêu cầu 7 byte. Nếu bạn lưu trữ nó trong một tệp nhị phân dưới dạng int32, nó sẽ chỉ mất 32 bit hoặc 4 byte.

Để minh họa, tôi sử dụng `interviews.csv`, một tệp CSV (định dạng văn bản) gồm 17.654 hàng và 10 cột. Khi tôi chuyển đổi nó sang định dạng nhị phân (Parquet), kích thước tệp giảm từ 14 MB xuống 6 MB, như thể hiện trong Hình 3-3.

AWS khuyến nghị sử dụng định dạng Parquet vì "định dạng Parquet nhanh hơn tới 2 lần để giải nén và tiêu thụ ít hơn tới 6 lần dung lượng lưu trữ trong Amazon S3, so với các định dạng văn bản." 8

8 'Announcing Amazon Redshift Data Lake Export: Share Data in Apache Parquet Format,' Amazon AWS, 3 tháng 12, 2019, https://oreil.ly/ilDb6.

Hình 3-3. Khi được lưu trữ ở định dạng CSV, tệp phỏng vấn của tôi là 14 MB. Nhưng khi được lưu trữ ở định dạng Parquet, cùng một tệp là 6 MB.

![Ảnh](output_content/DMLS_artifacts/image_000021_b12dba88e69a7dcbd4648d1a04937fcebb8caaa5fbebdfeba813ca27c6d21539.png)

## Mô hình Dữ liệu

Các mô hình dữ liệu mô tả cách dữ liệu được biểu diễn. Hãy xem xét những chiếc ô tô trong thế giới thực. Trong một cơ sở dữ liệu, một chiếc ô tô có thể được mô tả bằng hãng sản xuất, mẫu xe, năm sản xuất, màu sắc và giá của nó. Các thuộc tính này tạo nên một mô hình dữ liệu cho ô tô. Thay vào đó, bạn cũng có thể mô tả một chiếc ô tô bằng chủ sở hữu, biển số xe và lịch sử địa chỉ đã đăng ký của nó. Đây là một mô hình dữ liệu khác cho ô tô.

Cách bạn chọn biểu diễn dữ liệu không chỉ ảnh hưởng đến cách các hệ thống của bạn được xây dựng, mà còn ảnh hưởng đến các vấn đề mà hệ thống của bạn có thể giải quyết. Ví dụ, cách bạn biểu diễn ô tô trong mô hình dữ liệu thứ nhất giúp những người muốn mua ô tô dễ dàng hơn, trong khi mô hình dữ liệu thứ hai giúp cảnh sát dễ dàng theo dõi tội phạm hơn.

Trong phần này, chúng ta sẽ nghiên cứu hai loại mô hình dường như đối lập nhau nhưng thực ra đang hội tụ: mô hình quan hệ và mô hình NoSQL. Chúng ta sẽ xem xét các ví dụ để cho thấy các loại vấn đề mà mỗi mô hình phù hợp.

## Mô hình Quan hệ

Các mô hình quan hệ là một trong những ý tưởng bền bỉ nhất trong khoa học máy tính. Được Edgar F. Codd phát minh vào năm 1970, 9 mô hình quan hệ vẫn đang phát triển mạnh mẽ cho đến ngày nay, thậm chí ngày càng trở nên phổ biến hơn. Ý tưởng đơn giản nhưng mạnh mẽ. Trong mô hình này, dữ liệu được tổ chức thành các quan hệ; mỗi quan hệ là một tập hợp các tuple. Một bảng là một biểu diễn trực quan được chấp nhận của một quan hệ, và mỗi hàng của một bảng tạo thành một tuple, 10 như được thể hiện trong Hình 3-4. Các quan hệ không có thứ tự. Bạn có thể xáo trộn thứ tự các hàng hoặc thứ tự các cột trong một quan hệ và nó vẫn là cùng một quan hệ. Dữ liệu tuân theo mô hình quan hệ thường được lưu trữ trong các định dạng tệp như CSV hoặc Parquet.

Hình 3-4. Trong một quan hệ, thứ tự của các hàng hay các cột đều không quan trọng

![Ảnh](output_content/DMLS_artifacts/image_000022_1a5a7b7b11f3f6540a16100a71913a62eed4f28d76c09b892c94da0fda98fa29.png)

Việc các quan hệ được chuẩn hóa thường là điều mong muốn. Chuẩn hóa dữ liệu có thể tuân theo các dạng chuẩn như dạng chuẩn thứ nhất (1NF), dạng chuẩn thứ hai (2NF), v.v., và độc giả quan tâm có thể đọc thêm về nó trên Wikipedia. Trong cuốn sách này, chúng ta sẽ đi qua một ví dụ để cho thấy cách chuẩn hóa hoạt động và cách nó có thể giảm sự dư thừa dữ liệu và cải thiện tính toàn vẹn dữ liệu.

Hãy xem xét quan hệ **Sách** được hiển thị trong Bảng 3-2. Có rất nhiều dữ liệu trùng lặp trong dữ liệu này. Ví dụ, hàng 1 và 2 gần như giống hệt nhau, ngoại trừ định dạng và giá cả. Nếu thông tin nhà xuất bản thay đổi – ví dụ, tên của nó thay đổi từ 'Banana Press' thành 'Pineapple Press' – hoặc quốc gia của nó thay đổi, chúng ta sẽ phải cập nhật các hàng 1, 2 và 4. Nếu chúng ta tách thông tin nhà xuất bản thành một bảng riêng, như được thể hiện trong Bảng 3-3 và 3-4, khi thông tin của một nhà xuất bản thay đổi, chúng ta chỉ cần cập nhật quan hệ **Nhà xuất bản**. 11 Cách làm này cho phép chúng ta chuẩn hóa cách viết chính tả của cùng một giá trị trên các cột khác nhau. Nó cũng giúp việc thực hiện thay đổi đối với các giá trị này dễ dàng hơn, dù là do các giá trị này thay đổi hay khi bạn muốn dịch chúng sang các ngôn ngữ khác.

Bảng 3-2. Quan hệ Sách ban đầu

| Tiêu đề         | Tác giả        | Định dạng    | Nhà xuất bản | Quốc gia | Giá    |
|-----------------|----------------|-------------|--------------|----------|--------|
| Harry Potter    | J.K. Rowling   | Bìa mềm     | Banana Press | Anh      | 20 đô la |
| Harry Potter    | J.K. Rowling   | Sách điện tử | Banana Press | Anh      | 10 đô la |
| Sherlock Holmes | Conan Doyle    | Bìa mềm     | Guava Press  | Mỹ       | 30 đô la |
| The Hobbit      | J.R.R. Tolkien | Bìa mềm     | Banana Press | Anh      | 30 đô la |
| Sherlock Holmes | Conan Doyle    | Bìa mềm     | Guava Press  | Mỹ       | 15 đô la |

Bảng 3-3. Quan hệ Sách đã cập nhật

| Tiêu đề         | Tác giả        | Định dạng    |   ID Nhà xuất bản | Giá    |
|-----------------|----------------|-------------|-----------------|--------|
| Harry Potter    | J.K. Rowling   | Bìa mềm     |               1 | 20 đô la |
| Harry Potter    | J.K. Rowling   | Sách điện tử |               1 | 10 đô la |
| Sherlock Holmes | Conan Doyle    | Bìa mềm     |               2 | 30 đô la |
| The Hobbit      | J.R.R. Tolkien | Bìa mềm     |               1 | 30 đô la |
| Sherlock Holmes | Conan Doyle    | Bìa mềm     |               2 | 15 đô la |

Bảng 3-4. Quan hệ Nhà xuất bản

|   ID Nhà xuất bản | Nhà xuất bản | Quốc gia |
|-----------------|--------------|----------|
|               1 | Banana Press | Anh      |
|               2 | Guava Press  | Mỹ       |

Một nhược điểm lớn của chuẩn hóa là dữ liệu của bạn hiện được phân tán trên nhiều quan hệ. Bạn có thể nối dữ liệu từ các quan hệ khác nhau lại với nhau, nhưng việc nối có thể tốn kém đối với các bảng lớn.

Các cơ sở dữ liệu được xây dựng xung quanh mô hình dữ liệu quan hệ được gọi là cơ sở dữ liệu quan hệ. Sau khi bạn đã đưa dữ liệu vào cơ sở dữ liệu của mình, bạn sẽ muốn có một cách để truy xuất nó. Ngôn ngữ mà bạn có thể sử dụng để chỉ định dữ liệu bạn muốn từ một cơ sở dữ liệu được gọi là **ngôn ngữ truy vấn**. Ngôn ngữ truy vấn phổ biến nhất cho các cơ sở dữ liệu quan hệ hiện nay là SQL. Mặc dù được truyền cảm hứng từ mô hình quan hệ, mô hình dữ liệu đằng sau SQL đã sai lệch so với mô hình quan hệ gốc. Ví dụ, các bảng SQL có thể chứa các hàng trùng lặp, trong khi các quan hệ thực sự không thể chứa các bản sao. Tuy nhiên, sự khác biệt tinh tế này đã bị hầu hết mọi người bỏ qua một cách an toàn.

Điều quan trọng nhất cần lưu ý về SQL là nó là một ngôn ngữ **khai báo**, trái ngược với Python, vốn là một ngôn ngữ **mệnh lệnh**. Trong mô hình mệnh lệnh, bạn chỉ định các bước cần thiết cho một hành động và máy tính thực hiện các bước này để trả về đầu ra. Trong mô hình khai báo, bạn chỉ định đầu ra bạn muốn và máy tính sẽ tìm ra các bước cần thiết để cung cấp cho bạn các đầu ra được truy vấn.

Với cơ sở dữ liệu SQL, bạn chỉ định mẫu dữ liệu bạn muốn – các bảng bạn muốn lấy dữ liệu từ, các điều kiện mà kết quả phải đáp ứng, các phép biến đổi dữ liệu cơ bản như nối, sắp xếp, nhóm, tổng hợp, v.v. – nhưng không chỉ định cách truy xuất dữ liệu. Việc quyết định cách chia truy vấn thành các phần khác nhau, các phương pháp sử dụng để thực thi từng phần của truy vấn và thứ tự mà các phần khác nhau của truy vấn nên được thực thi là tùy thuộc vào hệ thống cơ sở dữ liệu.

Với một số tính năng bổ sung, SQL có thể hoàn chỉnh Turing (Turing-complete), có nghĩa là, về lý thuyết, SQL có thể được sử dụng để giải quyết bất kỳ vấn đề tính toán nào (mà không đưa ra bất kỳ đảm bảo nào về thời gian hoặc bộ nhớ cần thiết). Tuy nhiên, trên thực tế, không phải lúc nào cũng dễ dàng viết một truy vấn để giải quyết một nhiệm vụ cụ thể, và không phải lúc nào cũng khả thi hoặc thực tế để thực thi một truy vấn. Bất kỳ ai làm việc với cơ sở dữ liệu SQL có thể có những ký ức kinh hoàng về các truy vấn SQL dài một cách đau đớn, không thể hiểu được và không ai dám động vào vì sợ rằng mọi thứ có thể hỏng hóc. 12

Việc tìm ra cách thực thi một truy vấn tùy ý là phần khó, đây là công việc của các trình tối ưu hóa truy vấn. Một trình tối ưu hóa truy vấn kiểm tra tất cả các cách có thể để thực thi một truy vấn và tìm ra cách nhanh nhất để làm điều đó. 13 Có thể sử dụng ML để cải thiện các trình tối ưu hóa truy vấn dựa trên việc học từ các truy vấn đến. 14 Tối ưu hóa truy vấn là một trong những vấn đề thách thức nhất trong các hệ thống cơ sở dữ liệu, và chuẩn hóa có nghĩa là dữ liệu được phân tán trên nhiều quan hệ, điều này làm cho việc nối chúng lại với nhau thậm chí còn khó hơn. Mặc dù việc phát triển một trình tối ưu hóa truy vấn là khó, tin tốt là bạn thường chỉ cần một trình tối ưu hóa truy vấn và tất cả các ứng dụng của bạn có thể tận dụng nó.

12 Greg Kemnitz, một trong những đồng tác giả của bài báo Postgres gốc, đã chia sẻ trên Quora rằng anh ấy từng viết một truy vấn SQL báo cáo dài 700 dòng và truy cập 27 bảng khác nhau trong các tra cứu hoặc nối. Truy vấn có khoảng 1.000 dòng bình luận để giúp anh ấy nhớ mình đang làm gì. Anh ấy mất ba ngày để soạn thảo, gỡ lỗi và điều chỉnh.

13 Yannis E. Ioannidis, 'Query Optimization,' ACM Computing Surveys (CSUR) 28, số 1 (1996): 121-23, https://oreil.ly/omXMg

14 Ryan Marcus và cộng sự, 'Neo: A Learned Query Optimizer,' arXiv preprint arXiv:1904.03711 (2019), https://oreil.ly/wHy6p.

## Từ Hệ thống Dữ liệu Khai báo đến Hệ thống ML Khai báo

Có lẽ được truyền cảm hứng từ sự thành công của các hệ thống dữ liệu khai báo, nhiều người đã mong đợi đến **ML khai báo**. 15 Với một hệ thống ML khai báo, người dùng chỉ cần khai báo lược đồ của các tính năng và nhiệm vụ, và hệ thống sẽ tìm ra mô hình tốt nhất để thực hiện nhiệm vụ đó với các tính năng đã cho. Người dùng sẽ không phải viết mã để xây dựng, huấn luyện và điều chỉnh mô hình. Các khung công tác phổ biến cho ML khai báo là Ludwig, được phát triển tại Uber, và H2O AutoML. Trong Ludwig, người dùng có thể chỉ định cấu trúc mô hình – chẳng hạn như số lớp kết nối đầy đủ và số đơn vị ẩn – ngoài lược đồ và đầu ra của các tính năng. Trong H2O AutoML, bạn không cần chỉ định cấu trúc mô hình hoặc siêu tham số. Nó thử nghiệm với nhiều kiến trúc mô hình và chọn ra mô hình tốt nhất dựa trên các tính năng và nhiệm vụ.

Đây là một ví dụ cho thấy H2O AutoML hoạt động như thế nào. Bạn cung cấp cho hệ thống dữ liệu của mình (đầu vào và đầu ra) và chỉ định số lượng mô hình bạn muốn thử nghiệm. Nó sẽ thử nghiệm với số lượng mô hình đó và hiển thị cho bạn mô hình hoạt động tốt nhất:

```
# Xác định các yếu tố dự đoán và phản hồi
```

```
x = train.columns
y = "response"
x.remove(y)
# Đối với phân loại nhị phân, phản hồi nên là một yếu tố
train[y] = train[y].asfactor()
test[y] = test[y].asfactor()

# Chạy AutoML cho 20 mô hình cơ sở
aml = H2OAutoML(max_models=20, seed=1)
aml.train(x=x, y=y, training_frame=train)

# Hiển thị các mô hình hoạt động tốt nhất trên Bảng xếp hạng AutoML
lb = aml.leaderboard
# Lấy mô hình hoạt động tốt nhất
aml.leader
```

Mặc dù ML khai báo có thể hữu ích trong nhiều trường hợp, nhưng nó vẫn bỏ ngỏ những thách thức lớn nhất của ML trong sản xuất. Các hệ thống ML khai báo ngày nay trừu tượng hóa phần phát triển mô hình, và như chúng ta sẽ đề cập trong sáu chương tiếp theo, với việc các mô hình ngày càng được thương mại hóa, phát triển mô hình thường là phần dễ dàng hơn. Phần khó nằm ở kỹ thuật đặc trưng, xử lý dữ liệu, đánh giá mô hình, phát hiện dịch chuyển dữ liệu, học liên tục, v.v.

15 Matthias Boehm, Alexandre V. Evfimievski, Niketan Pansare, và Berthold Reinwald, 'Declarative Machine Learning—A Classification of Basic Properties and Types,' arXiv, 19 tháng 5, 2016, https://oreil.ly/OvW07.

|

## NoSQL

Mô hình dữ liệu quan hệ đã có thể tổng quát hóa cho rất nhiều trường hợp sử dụng, từ thương mại điện tử đến tài chính và mạng xã hội. Tuy nhiên, đối với một số trường hợp sử dụng nhất định, mô hình này có thể bị hạn chế. Ví dụ, nó yêu cầu dữ liệu của bạn tuân theo một lược đồ nghiêm ngặt, và việc quản lý lược đồ rất khó khăn. Trong một cuộc khảo sát của Couchbase vào năm 2014, sự thất vọng với việc quản lý lược đồ là lý do số 1 cho việc áp dụng cơ sở dữ liệu phi quan hệ của họ. 16 Cũng có thể khó viết và thực thi các truy vấn SQL cho các ứng dụng chuyên biệt.

Phong trào mới nhất chống lại mô hình dữ liệu quan hệ là NoSQL. Ban đầu được bắt đầu như một hashtag cho một buổi gặp mặt để thảo luận về các cơ sở dữ liệu phi quan hệ, NoSQL sau này được diễn giải lại là Not Only SQL (Không chỉ SQL), 17 vì nhiều hệ thống dữ liệu NoSQL cũng hỗ trợ các mô hình quan hệ. Hai loại mô hình phi quan hệ chính là mô hình tài liệu (document model) và mô hình đồ thị (graph model). Mô hình tài liệu nhắm đến các trường hợp sử dụng mà dữ liệu đi kèm trong các tài liệu tự chứa và mối quan hệ giữa một tài liệu và tài liệu khác là hiếm. Mô hình đồ thị đi theo hướng ngược lại, nhắm đến các trường hợp sử dụng mà mối quan hệ giữa các mục dữ liệu là phổ biến và quan trọng. Chúng ta sẽ xem xét từng trong hai mô hình này, bắt đầu với mô hình tài liệu.

## Mô hình tài liệu

Mô hình tài liệu được xây dựng xung quanh khái niệm "tài liệu". Một tài liệu thường là một chuỗi liên tục duy nhất, được mã hóa dưới dạng JSON, XML hoặc định dạng nhị phân như BSON (Binary JSON). Tất cả các tài liệu trong cơ sở dữ liệu tài liệu được giả định là được mã hóa theo cùng một định dạng. Mỗi tài liệu có một khóa duy nhất đại diện cho tài liệu đó, có thể được sử dụng để truy xuất nó.

Một tập hợp các tài liệu có thể được coi là tương tự như một bảng trong cơ sở dữ liệu quan hệ, và một tài liệu tương tự như một hàng. Trên thực tế, bạn có thể chuyển đổi một quan hệ thành một tập hợp các tài liệu theo cách đó. Ví dụ, bạn có thể chuyển đổi dữ liệu sách trong Bảng 3-3 và 3-4 thành ba tài liệu JSON như được hiển thị trong Ví dụ 3-1, 3-2 và 3-3. Tuy nhiên, một tập hợp các tài liệu linh hoạt hơn nhiều so với một bảng. Tất cả các hàng trong một bảng phải tuân theo cùng một lược đồ (ví dụ: có cùng trình tự các cột), trong khi các tài liệu trong cùng một tập hợp có thể có các lược đồ hoàn toàn khác nhau.

16 James Phillips, 'Surprises in Our NoSQL Adoption Survey,' Couchbase, 16 tháng 12, 2014, https://oreil.ly/ueyEX.

17 Martin Kleppmann, Designing Data-Intensive Applications (Sebastopol, CA: O'Reilly, 2017).

## Ví dụ 3-1. Tài liệu 1: harry\_potter.json

```
{
    "Title" : "Harry Potter",
    "Author" : "J .K. Rowling",
    "Publisher" : "Banana Press",
    "Country" : "UK",
    "Sold as" : [
        {
            "Format" : "Paperback",
            "Price" : "$20"
        },
        {
            "Format" : "E-book",
            "Price" : "$10"
        }
    ]
}
```
## Ví dụ 3-2. Tài liệu 2: sherlock_holmes.json
```
{
    "Title" : "Sherlock Holmes",
    "Author" : "Conan Doyle",
    "Publisher" : "Guava Press",
    "Country" : "US",
    "Sold as" : [
        {
            "Format" : "Paperback",
            "Price" : "$30"
        },
        {
            "Format" : "E-book",
            "Price" : "$15"
        }
    ]
}
```
## Ví dụ 3-3. Tài liệu 3: the_hobbit.json
```
{
    "Title" : "The Hobbit",
    "Author" : "J.R.R. Tolkien",
    "Publisher" : "Banana Press",
    "Country" : "UK",
    "Sold as" : [
        {
            "Format" : "Paperback",
            "Price" : "$30"
        },
    ]
}
```

Bởi vì mô hình tài liệu không bắt buộc một lược đồ, nó thường được gọi là không có lược đồ (schemaless). Điều này gây hiểu lầm vì, như đã thảo luận trước đó, dữ liệu được lưu trữ trong tài liệu sẽ được đọc sau. Ứng dụng đọc tài liệu thường giả định một số loại cấu trúc của tài liệu. Cơ sở dữ liệu tài liệu chỉ chuyển trách nhiệm giả định cấu trúc từ ứng dụng ghi dữ liệu sang ứng dụng đọc dữ liệu.

Mô hình tài liệu có tính cục bộ tốt hơn mô hình quan hệ. Hãy xem xét ví dụ dữ liệu sách trong Bảng 3-3 và 3-4, trong đó thông tin về một cuốn sách được phân tán trên cả bảng Sách và bảng Nhà xuất bản (và có thể cả bảng Định dạng). Để truy xuất thông tin về một cuốn sách, bạn sẽ phải truy vấn nhiều bảng.

|

Trong mô hình tài liệu, tất cả thông tin về một cuốn sách có thể được lưu trữ trong một tài liệu, giúp việc truy xuất dễ dàng hơn nhiều.

Tuy nhiên, so với mô hình quan hệ, việc thực thi các phép nối (join) giữa các tài liệu khó khăn và kém hiệu quả hơn so với giữa các bảng. Ví dụ, nếu bạn muốn tìm tất cả các cuốn sách có giá dưới 25 đô la, bạn sẽ phải đọc tất cả các tài liệu, trích xuất giá, so sánh chúng với 25 đô la và trả về tất cả các tài liệu chứa các cuốn sách có giá dưới 25 đô la.

Do những điểm mạnh khác nhau của mô hình dữ liệu tài liệu và quan hệ, việc sử dụng cả hai mô hình cho các nhiệm vụ khác nhau trong cùng một hệ thống cơ sở dữ liệu là phổ biến. Ngày càng có nhiều hệ thống cơ sở dữ liệu, chẳng hạn như PostgreSQL và MySQL, hỗ trợ cả hai mô hình này.

## Mô hình đồ thị

Mô hình đồ thị được xây dựng xung quanh khái niệm "đồ thị". Một đồ thị bao gồm các nút (nodes) và các cạnh (edges), trong đó các cạnh biểu thị mối quan hệ giữa các nút. Một cơ sở dữ liệu sử dụng cấu trúc đồ thị để lưu trữ dữ liệu của nó được gọi là cơ sở dữ liệu đồ thị (graph database). Nếu trong các cơ sở dữ liệu tài liệu, nội dung của mỗi tài liệu là ưu tiên, thì trong các cơ sở dữ liệu đồ thị, các mối quan hệ giữa các mục dữ liệu là ưu tiên và quan trọng.

Bởi vì các mối quan hệ được mô hình hóa một cách rõ ràng trong các mô hình đồ thị, nên việc truy xuất dữ liệu dựa trên các mối quan hệ sẽ nhanh hơn. Hãy xem xét một ví dụ về cơ sở dữ liệu đồ thị trong Hình 3-5. Dữ liệu từ ví dụ này có thể đến từ một mạng xã hội đơn giản. Trong đồ thị này, các nút có thể thuộc các loại dữ liệu khác nhau: người, thành phố, quốc gia, công ty, v.v.

Hình 3-5. Một ví dụ về cơ sở dữ liệu đồ thị đơn giản

![Ảnh](output_content/DMLS_artifacts/image_000023_bc6130c11892150f5709c1199224b120ce59e2931f022519475d9da826a95282.png)

Hãy tưởng tượng bạn muốn tìm tất cả những người sinh ra ở Hoa Kỳ. Với đồ thị này, bạn có thể bắt đầu từ nút USA và duyệt qua đồ thị theo các cạnh 'within' và 'born\_in' để tìm tất cả các nút thuộc loại 'person'. Bây giờ, hãy tưởng tượng rằng thay vì sử dụng mô hình đồ thị để biểu diễn dữ liệu này, chúng ta sử dụng mô hình quan hệ. Sẽ không có cách nào dễ dàng để viết một truy vấn SQL để tìm tất cả những người sinh ra ở Hoa Kỳ,

đặc biệt là khi có một số lượng bước nhảy không xác định giữa `country` và `person` – có ba bước nhảy giữa Zhenzhong Xu và USA trong khi chỉ có hai bước nhảy giữa Chloe He và USA. Tương tự, sẽ không có cách nào dễ dàng cho loại truy vấn này với cơ sở dữ liệu tài liệu.

Nhiều truy vấn dễ dàng thực hiện trong một mô hình dữ liệu lại khó khăn hơn trong một mô hình dữ liệu khác. Chọn đúng mô hình dữ liệu cho ứng dụng của bạn có thể làm cho cuộc sống của bạn dễ dàng hơn rất nhiều.

## Dữ liệu có cấu trúc so với Dữ liệu không có cấu trúc

Dữ liệu có cấu trúc tuân theo một mô hình dữ liệu được định nghĩa trước, còn được gọi là lược đồ dữ liệu. Ví dụ, mô hình dữ liệu có thể chỉ định rằng mỗi mục dữ liệu bao gồm hai giá trị: giá trị đầu tiên, 'tên', là một chuỗi có tối đa 50 ký tự, và giá trị thứ hai, 'tuổi', là một số nguyên 8 bit trong phạm vi từ 0 đến 200. Cấu trúc được định nghĩa trước giúp dữ liệu của bạn dễ phân tích hơn. Nếu bạn muốn biết độ tuổi trung bình của những người trong cơ sở dữ liệu, tất cả những gì bạn phải làm là trích xuất tất cả các giá trị tuổi và tính trung bình chúng.

Nhược điểm của dữ liệu có cấu trúc là bạn phải gắn dữ liệu của mình vào một lược đồ được định nghĩa trước. Nếu lược đồ của bạn thay đổi, bạn sẽ phải cập nhật lại tất cả dữ liệu của mình một cách hồi tố, thường gây ra các lỗi khó hiểu trong quá trình. Ví dụ, bạn chưa bao giờ lưu địa chỉ email của người dùng trước đây nhưng bây giờ bạn làm, vì vậy bạn phải cập nhật lại thông tin email cho tất cả người dùng trước đó. Một trong những lỗi kỳ lạ nhất mà một đồng nghiệp của tôi gặp phải là khi họ không thể sử dụng tuổi của người dùng với các giao dịch của họ nữa, và lược đồ dữ liệu của họ đã thay thế tất cả các tuổi null bằng 0, và mô hình ML của họ cho rằng các giao dịch được thực hiện bởi những người 0 tuổi. 18

Vì yêu cầu kinh doanh thay đổi theo thời gian, việc cam kết với một lược đồ dữ liệu được định nghĩa trước có thể trở nên quá hạn chế. Hoặc bạn có thể có dữ liệu từ nhiều nguồn dữ liệu nằm ngoài tầm kiểm soát của bạn và không thể làm cho chúng tuân theo cùng một lược đồ. Đây là lúc dữ liệu không có cấu trúc trở nên hấp dẫn. Dữ liệu không có cấu trúc không tuân thủ một lược đồ dữ liệu được định nghĩa trước. Nó thường là văn bản nhưng cũng có thể là số, ngày, hình ảnh, âm thanh, v.v. Ví dụ, một tệp nhật ký văn bản được tạo bởi mô hình ML của bạn là dữ liệu không có cấu trúc.

Mặc dù dữ liệu không có cấu trúc không tuân thủ một lược đồ, nó vẫn có thể chứa các mẫu nội tại giúp bạn trích xuất các cấu trúc. Ví dụ, văn bản sau đây là không có cấu trúc, nhưng bạn có thể nhận thấy mẫu rằng mỗi dòng chứa hai giá trị được phân tách bằng dấu phẩy, giá trị đầu tiên là văn bản và giá trị thứ hai là số. Tuy nhiên, không có gì đảm bảo rằng tất cả các dòng phải tuân theo định dạng này. Bạn có thể thêm một dòng mới vào văn bản đó ngay cả khi dòng đó không tuân theo định dạng này.

18 Trong ví dụ cụ thể này, thay thế các giá trị tuổi null bằng -1 đã giải quyết vấn đề.

```
Lisa, 43
Jack, 23
Huyen, 59
```

Dữ liệu không cấu trúc cũng cho phép các tùy chọn lưu trữ linh hoạt hơn. Ví dụ, nếu bộ lưu trữ của bạn tuân theo một lược đồ, bạn chỉ có thể lưu trữ dữ liệu tuân theo lược đồ đó. Nhưng nếu bộ lưu trữ của bạn không tuân theo một lược đồ, bạn có thể lưu trữ bất kỳ loại dữ liệu nào. Bạn có thể chuyển đổi tất cả dữ liệu của mình, bất kể loại và định dạng, thành các chuỗi byte và lưu trữ chúng cùng nhau.

Kho lưu trữ dữ liệu có cấu trúc được gọi là **kho dữ liệu (data warehouse)**. Kho lưu trữ dữ liệu không có cấu trúc được gọi là **hồ dữ liệu (data lake)**. Hồ dữ liệu thường được sử dụng để lưu trữ dữ liệu thô trước khi xử lý. Kho dữ liệu được sử dụng để lưu trữ dữ liệu đã được xử lý thành các định dạng sẵn sàng để sử dụng. Bảng 3-5 cho thấy tóm tắt các điểm khác biệt chính giữa dữ liệu có cấu trúc và không có cấu trúc.

Bảng 3-5. Các điểm khác biệt chính giữa dữ liệu có cấu trúc và không có cấu trúc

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

<div class="page-break"></div>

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

<div class="page-break"></div>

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

| Tôi thích | tốt | đồ ăn | Tôi thích | đồ ăn ngon | thích đồ ăn |
|----------|--------|--------|----------|-------------|-------------|
| 0 1      |      2 |      3 |        4 |           5 |           6 |

Kỹ thuật đặc trưng (feature engineering) yêu cầu kiến thức về các kỹ thuật chuyên biệt theo miền – trong trường hợp này, miền là xử lý ngôn ngữ tự nhiên (NLP) và ngôn ngữ gốc của văn bản. Đây thường là một quá trình lặp đi lặp lại và có thể dễ hỏng. Khi tôi áp dụng phương pháp này cho một trong những dự án NLP ban đầu của mình, tôi liên tục phải khởi động lại quá trình vì tôi quên áp dụng một kỹ thuật hoặc vì một kỹ thuật tôi sử dụng hoạt động kém hiệu quả và tôi phải hoàn tác nó.

Tuy nhiên, phần lớn những khó khăn này đã được giảm bớt kể từ sự phát triển của học sâu. Thay vì phải lo lắng về việc phân tích từ gốc (lemmatization), dấu câu, hoặc loại bỏ từ dừng (stopword removal), bạn có thể chỉ cần chia văn bản thô của mình thành các từ (tức là tokenization), tạo một từ vựng từ những từ đó, và chuyển đổi mỗi từ của bạn thành các vector một chiều (one-shot vectors) bằng cách sử dụng từ vựng này. Mô hình của bạn hy vọng sẽ học cách trích xuất các đặc trưng hữu ích từ điều này. Trong phương pháp mới này, phần lớn công việc kỹ thuật đặc trưng cho văn bản đã được tự động hóa. Tiến bộ tương tự cũng đã được thực hiện cho hình ảnh. Thay vì phải trích xuất các đặc trưng theo cách thủ công từ hình ảnh thô và đưa các đặc trưng đó vào mô hình ML của bạn, bạn có thể chỉ cần đưa trực tiếp hình ảnh thô vào mô hình học sâu của mình.

Tuy nhiên, một hệ thống ML có thể sẽ cần dữ liệu ngoài văn bản và hình ảnh. Ví dụ, khi phát hiện xem một bình luận có phải là spam hay không, ngoài văn bản trong chính bình luận đó, bạn có thể muốn sử dụng các thông tin khác về:

## Bình luận

Bình luận này có bao nhiêu lượt thích/không thích?

## Người dùng đã đăng bình luận này

Tài khoản này được tạo khi nào, họ đăng bài thường xuyên như thế nào, và họ có bao nhiêu lượt thích/không thích?

## Luồng bài đăng (thread) mà bình luận được đăng

Nó có bao nhiêu lượt xem? Các luồng bài đăng phổ biến thường thu hút nhiều spam hơn.

Có nhiều đặc trưng tiềm năng để sử dụng trong mô hình của bạn. Một số trong số đó được thể hiện trong Hình 5-2. Quá trình chọn thông tin nào để sử dụng và cách trích xuất thông tin này thành một định dạng mà mô hình ML của bạn có thể sử dụng được gọi là kỹ thuật đặc trưng. Đối với các tác vụ phức tạp như đề xuất video cho người dùng xem tiếp theo trên TikTok, số lượng đặc trưng được sử dụng có thể lên đến hàng triệu. Đối với các tác vụ chuyên biệt theo miền như dự đoán liệu một giao dịch có gian lận hay không, bạn có thể cần kiến thức chuyên môn về ngân hàng và gian lận để có thể đưa ra các đặc trưng hữu ích.

Hình 5-2. Một số đặc trưng có thể có về một bình luận, một luồng bài đăng hoặc một người dùng để đưa vào mô hình của bạn

![Image](output_content/DMLS_artifacts/image_000043_0b35f9d82020b81a2f940db0303a99870f7f174744baa651441ae60841768a2d.png)

## Các Thao Tác Kỹ Thuật Đặc Trưng Phổ Biến

Vì tầm quan trọng và sự phổ biến của kỹ thuật đặc trưng trong các dự án ML, đã có nhiều kỹ thuật được phát triển để tối ưu hóa quá trình này. Trong phần này, chúng ta sẽ thảo luận về một số thao tác quan trọng nhất mà bạn có thể muốn cân nhắc khi thiết kế các đặc trưng từ dữ liệu của mình. Chúng bao gồm xử lý các giá trị bị thiếu, chia tỷ lệ (scaling), rời rạc hóa (discretization), mã hóa các đặc trưng phân loại (categorical features), và tạo ra các đặc trưng chéo (cross features) kiểu cũ nhưng vẫn rất hiệu quả, cũng như các đặc trưng vị trí (positional features) mới hơn và thú vị. Danh sách này không hề toàn diện, nhưng nó bao gồm một số thao tác phổ biến và hữu ích nhất để cung cấp cho bạn một điểm khởi đầu tốt. Hãy cùng đi sâu vào!

## Xử Lý Các Giá Trị Bị Thiếu

Một trong những điều đầu tiên bạn có thể nhận thấy khi xử lý dữ liệu trong môi trường sản xuất là một số giá trị bị thiếu. Tuy nhiên, một điều mà nhiều kỹ sư ML mà tôi đã phỏng vấn không biết là không phải tất cả các loại giá trị bị thiếu đều giống nhau. 2 Để minh họa điểm này, hãy xem xét nhiệm vụ dự đoán liệu ai đó có mua nhà trong 12 tháng tới hay không. Một phần dữ liệu chúng ta có nằm trong Bảng 5-2.

2 Theo kinh nghiệm của tôi, việc một người xử lý tốt các giá trị bị thiếu cho một tập dữ liệu cụ thể trong các cuộc phỏng vấn có mối tương quan mạnh mẽ với hiệu suất của họ trong công việc hàng ngày.

Bảng 5-2. Dữ liệu ví dụ để dự đoán việc mua nhà trong 12 tháng tới

|   ID | Tuổi   | Giới tính | Thu nhập hàng năm | Tình trạng hôn nhân | Số con cái | Công việc | Mua?   |
|------|--------|----------|------------------|--------------------|--------------------|----------|--------|
|    1 |        | A        | 150,000          |                    | 1                  | Kỹ sư    | Không   |
|    2 | 27     | B        | 50,000           |                    |                    | Giáo viên | Không   |
|    3 |        | A        | 100,000          | Đã kết hôn         | 2                  |          | Có     |
|    4 | 40     | B        |                  |                    | 2                  | Kỹ sư    | Có     |
|    5 | 35     | B        |                  | Độc thân           | 0                  | Bác sĩ   | Có     |
|    6 |        | A        | 50,000           |                    | 0                  | Giáo viên | Không   |
|    7 | 33     | B        | 60,000           | Độc thân           |                    | Giáo viên | Không   |
|    8 | 20     | B        | 10,000           |                    |                    | Sinh viên | Không   |

Có ba loại giá trị bị thiếu. Tên gọi chính thức của các loại này hơi gây nhầm lẫn, vì vậy chúng ta sẽ đi vào các ví dụ chi tiết để giảm thiểu sự nhầm lẫn.

Bị thiếu không ngẫu nhiên (MNAR)

Đây là trường hợp lý do một giá trị bị thiếu là vì chính giá trị thực đó. Trong ví dụ này, chúng ta có thể nhận thấy rằng một số người trả lời không tiết lộ thu nhập của họ. Khi điều tra, có thể thấy rằng thu nhập của những người trả lời không báo cáo có xu hướng cao hơn so với những người có báo cáo. Các giá trị thu nhập bị thiếu vì những lý do liên quan đến chính các giá trị đó.

Bị thiếu ngẫu nhiên (MAR)

Đây là trường hợp lý do một giá trị bị thiếu không phải do chính giá trị đó, mà là do một biến quan sát khác. Trong ví dụ này, chúng ta có thể nhận thấy rằng các giá trị tuổi thường bị thiếu đối với những người trả lời thuộc giới tính 'A', điều này có thể là do những người thuộc giới tính A trong khảo sát này không thích tiết lộ tuổi của họ.

Bị thiếu hoàn toàn ngẫu nhiên (MCAR)

Đây là trường hợp không có bất kỳ mẫu hình nào trong việc giá trị bị thiếu. Trong ví dụ này, chúng ta có thể nghĩ rằng các giá trị bị thiếu trong cột 'Nghề nghiệp' có thể hoàn toàn ngẫu nhiên, không phải do chính nghề nghiệp đó và không phải do bất kỳ biến nào khác. Mọi người đôi khi chỉ quên điền giá trị đó mà không có lý do cụ thể. Tuy nhiên, loại thiếu này rất hiếm. Thường có những lý do tại sao một số giá trị bị thiếu, và bạn nên điều tra.

Khi gặp các giá trị bị thiếu, bạn có thể điền các giá trị bị thiếu bằng các giá trị nhất định (điền khuyết - imputation) hoặc loại bỏ các giá trị bị thiếu (xóa - deletion). Chúng ta sẽ xem xét cả hai.

## Xóa bỏ

Khi tôi hỏi các ứng viên về cách xử lý các giá trị bị thiếu trong các cuộc phỏng vấn, nhiều người có xu hướng thích xóa bỏ, không phải vì đó là một phương pháp tốt hơn, mà vì nó dễ thực hiện hơn.

Một cách để xóa bỏ là **xóa cột**: nếu một biến có quá nhiều giá trị bị thiếu, chỉ cần loại bỏ biến đó. Ví dụ, trong ví dụ trên, hơn 50% các giá trị cho biến 'Tình trạng hôn nhân' bị thiếu, vì vậy bạn có thể muốn loại bỏ biến này khỏi mô hình của mình. Hạn chế của phương pháp này là bạn có thể loại bỏ thông tin quan trọng và làm giảm độ chính xác của mô hình. Tình trạng hôn nhân có thể tương quan cao với việc mua nhà, vì các cặp vợ chồng có nhiều khả năng sở hữu nhà hơn so với người độc thân. 3

Một cách khác để xóa bỏ là **xóa hàng**: nếu một mẫu có (các) giá trị bị thiếu, chỉ cần loại bỏ mẫu đó. Phương pháp này có thể hoạt động khi các giá trị bị thiếu hoàn toàn ngẫu nhiên (MCAR) và số lượng ví dụ có giá trị bị thiếu là nhỏ, chẳng hạn dưới 0,1%. Bạn không muốn thực hiện xóa hàng nếu điều đó có nghĩa là 10% các mẫu dữ liệu của bạn bị loại bỏ.

Tuy nhiên, việc loại bỏ các hàng dữ liệu cũng có thể loại bỏ thông tin quan trọng mà mô hình của bạn cần để đưa ra dự đoán, đặc biệt nếu các giá trị bị thiếu không phải là ngẫu nhiên (MNAR). Ví dụ, bạn không muốn loại bỏ các mẫu của những người trả lời thuộc giới tính B với thu nhập bị thiếu vì việc thu nhập bị thiếu bản thân nó đã là thông tin (thu nhập bị thiếu có thể có nghĩa là thu nhập cao hơn, và do đó, có mối tương quan cao hơn với việc mua nhà) và có thể được sử dụng để đưa ra dự đoán.

Ngoài ra, việc loại bỏ các hàng dữ liệu có thể tạo ra sai lệch trong mô hình của bạn, đặc biệt nếu các giá trị bị thiếu là ngẫu nhiên (MAR). Ví dụ, nếu bạn loại bỏ tất cả các ví dụ bị thiếu giá trị tuổi trong dữ liệu ở Bảng 5-2, bạn sẽ loại bỏ tất cả những người trả lời thuộc giới tính A khỏi dữ liệu của mình, và mô hình của bạn sẽ không thể đưa ra dự đoán tốt cho những người trả lời thuộc giới tính A.

## Điền khuyết (Imputation)

Mặc dù việc xóa bỏ rất hấp dẫn vì dễ thực hiện, nhưng xóa dữ liệu có thể dẫn đến mất thông tin quan trọng và tạo ra sai lệch trong mô hình của bạn. Nếu bạn không muốn xóa các giá trị bị thiếu, bạn sẽ phải điền khuyết chúng, có nghĩa là 'điền chúng bằng các giá trị nhất định.' Quyết định 'các giá trị nhất định' nào để sử dụng là phần khó.

3 Rachel Bogardus Drew, '3 Facts About Marriage and Homeownership,' Joint Center for Housing Studies of Harvard University, 17 tháng 12 năm 2014, https://oreil.ly/MWxFp .

Một cách thực hành phổ biến là điền các giá trị bị thiếu bằng các giá trị mặc định của chúng. Ví dụ, nếu nghề nghiệp bị thiếu, bạn có thể điền vào bằng một chuỗi rỗng '' . Một cách thực hành phổ biến khác là điền các giá trị bị thiếu bằng giá trị trung bình (mean), trung vị (median) hoặc mode (giá trị phổ biến nhất). Ví dụ, nếu giá trị nhiệt độ bị thiếu đối với một mẫu dữ liệu có giá trị tháng là tháng Bảy, không phải là một ý tồi khi điền vào bằng nhiệt độ trung vị của tháng Bảy.

Cả hai cách thực hành đều hoạt động tốt trong nhiều trường hợp, nhưng đôi khi chúng có thể gây ra những lỗi khiến người ta phải đau đầu. Có lần, trong một dự án mà tôi đang hỗ trợ, chúng tôi phát hiện ra rằng mô hình đang cho ra kết quả vô nghĩa vì giao diện người dùng của ứng dụng không còn yêu cầu người dùng nhập tuổi của họ, do đó các giá trị tuổi bị thiếu, và mô hình đã điền chúng bằng 0. Nhưng mô hình chưa bao giờ thấy giá trị tuổi là 0 trong quá trình huấn luyện, vì vậy nó không thể đưa ra các dự đoán hợp lý.

Nói chung, bạn nên tránh điền các giá trị bị thiếu bằng các giá trị có thể có, chẳng hạn như điền số con cái bị thiếu bằng 0 – 0 là một giá trị có thể có cho số con cái. Điều này gây khó khăn trong việc phân biệt giữa những người bị thiếu thông tin và những người không có con.

Nhiều kỹ thuật có thể được sử dụng cùng lúc hoặc theo trình tự để xử lý các giá trị bị thiếu cho một tập dữ liệu cụ thể. Bất kể bạn sử dụng kỹ thuật nào, một điều chắc chắn là: không có cách hoàn hảo nào để xử lý các giá trị bị thiếu. Với việc xóa bỏ, bạn có nguy cơ mất thông tin quan trọng hoặc làm nổi bật các sai lệch. Với việc điền khuyết, bạn có nguy cơ tiêm sai lệch của riêng mình vào và thêm nhiễu vào dữ liệu của mình, hoặc tệ hơn là rò rỉ dữ liệu. Nếu bạn không biết rò rỉ dữ liệu là gì, đừng hoảng sợ, chúng ta sẽ đề cập đến nó trong phần 'Rò rỉ Dữ liệu' ở trang 135.

## Chia tỷ lệ (Scaling)

Hãy xem xét tác vụ dự đoán liệu ai đó sẽ mua nhà trong 12 tháng tới, và dữ liệu được trình bày trong Bảng 5-2. Các giá trị của biến Tuổi trong dữ liệu của chúng ta nằm trong khoảng từ 20 đến 40, trong khi các giá trị của biến Thu nhập hàng năm nằm trong khoảng từ 10.000 đến 150.000. Khi chúng ta nhập hai biến này vào một mô hình ML, nó sẽ không hiểu rằng 150.000 và 40 đại diện cho những điều khác nhau. Nó sẽ chỉ xem cả hai là các con số, và vì con số 150.000 lớn hơn nhiều so với 40, nó có thể gán cho nó tầm quan trọng cao hơn, bất kể biến nào thực sự hữu ích hơn để tạo ra dự đoán.

Trước khi đưa các đặc trưng vào mô hình, điều quan trọng là phải chia tỷ lệ chúng để nằm trong các phạm vi tương tự. Quá trình này được gọi là **chia tỷ lệ đặc trưng**. Đây là một trong những điều đơn giản nhất bạn có thể làm mà thường mang lại hiệu suất tăng đáng kể cho mô hình của bạn. Bỏ qua việc này có thể khiến mô hình của bạn đưa ra những dự đoán vô nghĩa, đặc biệt là với các thuật toán cổ điển như cây tăng cường gradient (gradient-boosted trees) và hồi quy logistic. 4

4 Việc chia tỷ lệ đặc trưng đã từng tăng hiệu suất mô hình của tôi lên gần 10%.

Một cách trực quan để chia tỷ lệ các đặc trưng của bạn là đưa chúng vào khoảng [0, 1]. Với một biến x, các giá trị của nó có thể được chia tỷ lệ lại để nằm trong khoảng này bằng công thức sau:

<!-- formula-not-decoded -->

Bạn có thể xác thực rằng nếu x là giá trị tối đa, giá trị đã chia tỷ lệ x' sẽ là 1. Nếu x là giá trị tối thiểu, giá trị đã chia tỷ lệ x' sẽ là 0.

Nếu bạn muốn đặc trưng của mình nằm trong một khoảng tùy ý [a, b] – theo kinh nghiệm, tôi thấy khoảng [-1, 1] hoạt động tốt hơn khoảng [0, 1] – bạn có thể sử dụng công thức sau:

<!-- formula-not-decoded -->

Chia tỷ lệ theo một khoảng tùy ý hoạt động tốt khi bạn không muốn đưa ra bất kỳ giả định nào về các biến của mình. Nếu bạn nghĩ rằng các biến của mình có thể tuân theo phân phối chuẩn, có thể hữu ích khi chuẩn hóa chúng để chúng có trung bình bằng 0 và phương sai đơn vị. Quá trình này được gọi là **chuẩn hóa (standardization)**:

<!-- formula-not-decoded -->

với x là giá trị trung bình của biến x, và σ là độ lệch chuẩn của nó.

Trong thực tế, các mô hình ML có xu hướng gặp khó khăn với các đặc trưng theo phân phối lệch (skewed distribution). Để giúp giảm thiểu độ lệch, một kỹ thuật thường được sử dụng là **biến đổi log**: áp dụng hàm log cho đặc trưng của bạn. Một ví dụ về cách biến đổi log có thể làm cho dữ liệu của bạn ít lệch hơn được thể hiện trong Hình 5-3. Mặc dù kỹ thuật này có thể mang lại lợi ích về hiệu suất trong nhiều trường hợp, nhưng nó không hoạt động cho tất cả các trường hợp, và bạn nên cẩn thận với phân tích được thực hiện trên dữ liệu đã biến đổi log thay vì dữ liệu gốc. 5

5 Changyong Feng, Hongyue Wang, Naiji Lu, Tian Chen, Hua He, Ying Lu, và Xin M. Tu, 'Log-Transformation and Its Implications for Data Analysis,' Shanghai Archives of Psychiatry 26, số 2 (tháng 4 năm 2014): 105-9, https://oreil.ly/hHJjt .

Hình 5-3. Trong nhiều trường hợp, biến đổi log có thể giúp giảm độ lệch của dữ liệu

![Image](output_content/DMLS_artifacts/image_000044_c142681530d086a974d62768d465c3fb000973cd8bfbf88b768742fca92e73b1.png)

Có hai điều quan trọng cần lưu ý về chia tỷ lệ. Một là đây là một nguồn phổ biến gây rò rỉ dữ liệu (điều này sẽ được đề cập chi tiết hơn trong phần 'Rò rỉ Dữ liệu' ở trang 135). Một điều khác là nó thường yêu cầu các thống kê toàn cục – bạn phải xem xét toàn bộ hoặc một tập con dữ liệu huấn luyện để tính toán giá trị min, max hoặc trung bình của nó. Trong quá trình suy luận (inference), bạn sử dụng lại các thống kê đã thu được trong quá trình huấn luyện để chia tỷ lệ dữ liệu mới. Nếu dữ liệu mới đã thay đổi đáng kể so với dữ liệu huấn luyện, các thống kê này sẽ không còn hữu ích lắm. Do đó, điều quan trọng là phải huấn luyện lại mô hình thường xuyên để tính đến những thay đổi này.

## Rời rạc hóa (Discretization)

Kỹ thuật này được đưa vào cuốn sách này để đảm bảo tính đầy đủ, mặc dù trong thực tế, tôi hiếm khi thấy rời rạc hóa hữu ích. Hãy tưởng tượng chúng ta đã xây dựng một mô hình với dữ liệu trong Bảng 5-2. Trong quá trình huấn luyện, mô hình của chúng ta đã thấy các giá trị thu nhập hàng năm là '150.000', '50.000', '100.000', v.v. Trong quá trình suy luận, mô hình của chúng ta gặp một ví dụ với thu nhập hàng năm là '9.000,50'.

Một cách trực quan, chúng ta biết rằng 9.000,50 đô la một năm không khác nhiều so với 10.000 đô la/năm, và chúng ta muốn mô hình của mình xử lý cả hai theo cùng một cách. Nhưng mô hình không biết điều đó. Mô hình của chúng ta chỉ biết rằng 9.000,50 khác với 10.000, và nó sẽ xử lý chúng khác nhau.

Rời rạc hóa là quá trình biến một đặc trưng liên tục thành một đặc trưng rời rạc. Quá trình này còn được gọi là lượng tử hóa (quantization) hoặc phân nhóm (binning). Điều này được thực hiện bằng cách tạo ra các nhóm (buckets) cho các giá trị đã cho. Đối với thu nhập hàng năm, bạn có thể muốn nhóm chúng thành ba nhóm như sau:

- Thu nhập thấp: dưới 35.000 đô la/năm
- Thu nhập trung bình: từ 35.000 đến 100.000 đô la/năm
- Thu nhập cao: trên 100.000 đô la/năm

Thay vì phải học vô số các mức thu nhập có thể có, mô hình của chúng ta có thể tập trung vào việc học chỉ ba loại, điều này là một tác vụ dễ học hơn nhiều. Kỹ thuật này được cho là hữu ích hơn với dữ liệu huấn luyện hạn chế.

Mặc dù, theo định nghĩa, rời rạc hóa dành cho các đặc trưng liên tục, nó cũng có thể được sử dụng cho các đặc trưng rời rạc. Biến tuổi là rời rạc, nhưng vẫn có thể hữu ích khi nhóm các giá trị thành các nhóm như sau:

- Dưới 18 tuổi
- Từ 18 đến 22 tuổi
- Từ 22 đến 30 tuổi
- Từ 30 đến 40 tuổi
- Từ 40 đến 65 tuổi
- Trên 65 tuổi

Hạn chế là việc phân loại này tạo ra sự gián đoạn tại các ranh giới danh mục – 34.999 đô la hiện được coi là hoàn toàn khác biệt so với 35.000 đô la, và 35.000 đô la lại được coi là giống với 100.000 đô la. Việc chọn các ranh giới danh mục có thể không hề dễ dàng. Bạn có thể thử vẽ biểu đồ tần suất (histograms) của các giá trị và chọn các ranh giới hợp lý. Nói chung, sự tỉnh táo, các phân vị cơ bản và đôi khi là kiến thức chuyên môn có thể hữu ích.

## Mã hóa các đặc trưng phân loại (Encoding Categorical Features)

Chúng ta đã nói về cách biến các đặc trưng liên tục thành đặc trưng phân loại. Trong phần này, chúng ta sẽ thảo luận về cách xử lý tốt nhất các đặc trưng phân loại.

Những người chưa từng làm việc với dữ liệu trong môi trường sản xuất có xu hướng cho rằng các danh mục là **tĩnh**, có nghĩa là các danh mục không thay đổi theo thời gian. Điều này đúng với nhiều danh mục. Ví dụ, các nhóm tuổi và nhóm thu nhập khó có thể thay đổi, và bạn biết chính xác có bao nhiêu danh mục từ trước. Xử lý các danh mục này rất đơn giản. Bạn chỉ cần gán cho mỗi danh mục một con số là xong.

Tuy nhiên, trong môi trường sản xuất, các danh mục thay đổi. Hãy tưởng tượng bạn đang xây dựng một hệ thống đề xuất để dự đoán sản phẩm mà người dùng có thể muốn mua từ Amazon. Một trong những đặc trưng bạn muốn sử dụng là nhãn hiệu sản phẩm. Khi xem xét dữ liệu lịch sử của Amazon, bạn nhận ra rằng có rất nhiều nhãn hiệu. Ngay cả vào năm 2019, đã có hơn hai triệu nhãn hiệu trên Amazon! 6

Số lượng nhãn hiệu rất lớn, nhưng bạn nghĩ: 'Tôi vẫn có thể xử lý được điều này.' Bạn mã hóa mỗi nhãn hiệu thành một con số, vì vậy bây giờ bạn có hai triệu con số, từ 0 đến 1.999.999, tương ứng với hai triệu nhãn hiệu. Mô hình của bạn hoạt động ngoạn mục trên tập kiểm tra lịch sử, và bạn được phê duyệt để thử nghiệm nó trên 1% lưu lượng truy cập hôm nay.

Trong môi trường sản xuất, mô hình của bạn gặp sự cố vì nó gặp một nhãn hiệu mà nó chưa từng thấy trước đây và do đó không thể mã hóa. Các nhãn hiệu mới gia nhập Amazon liên tục. Để giải quyết vấn đề này, bạn tạo một danh mục UNKNOWN với giá trị 2.000.000 để thu thập tất cả các nhãn hiệu mà mô hình của bạn chưa từng thấy trong quá trình huấn luyện.

Mô hình của bạn không còn gặp sự cố nữa, nhưng các nhà bán hàng của bạn phàn nàn rằng các nhãn hiệu mới của họ không nhận được bất kỳ lưu lượng truy cập nào. Đó là vì mô hình của bạn không thấy danh mục UNKNOWN trong tập huấn luyện, vì vậy nó chỉ không đề xuất bất kỳ sản phẩm nào của nhãn hiệu UNKNOWN. Bạn khắc phục điều này bằng cách chỉ mã hóa 99% nhãn hiệu phổ biến nhất và mã hóa 1% nhãn hiệu ít phổ biến hơn là UNKNOWN. Bằng cách này, ít nhất mô hình của bạn biết cách xử lý các nhãn hiệu UNKNOWN.

Mô hình của bạn dường như hoạt động tốt trong khoảng một giờ, sau đó tỷ lệ nhấp (click-through rate) trên các đề xuất sản phẩm giảm mạnh. Trong giờ qua, 20 nhãn hiệu mới đã tham gia trang web của bạn; một số trong số đó là các nhãn hiệu xa xỉ mới, một số là các nhãn hiệu nhái không rõ nguồn gốc, một số là các nhãn hiệu đã có tên tuổi. Tuy nhiên, mô hình của bạn đối xử với tất cả chúng theo cùng một cách như cách nó đối xử với các nhãn hiệu không phổ biến trong dữ liệu huấn luyện.

Đây không phải là một ví dụ cực đoan chỉ xảy ra nếu bạn làm việc tại Amazon. Vấn đề này xảy ra khá thường xuyên. Ví dụ, nếu bạn muốn dự đoán liệu một bình luận có phải là spam hay không, bạn có thể muốn sử dụng tài khoản đã đăng bình luận này làm một đặc trưng, và các tài khoản mới được tạo ra liên tục. Điều tương tự cũng xảy ra với các loại sản phẩm mới, tên miền trang web mới, nhà hàng mới, công ty mới, địa chỉ IP mới, v.v. Nếu bạn làm việc với bất kỳ thứ nào trong số đó, bạn sẽ phải đối phó với vấn đề này.

Tìm cách giải quyết vấn đề này hóa ra lại khó một cách đáng ngạc nhiên. Bạn không muốn đặt chúng vào một tập hợp các nhóm vì điều đó có thể thực sự khó khăn – làm thế nào bạn có thể nhóm các tài khoản người dùng mới vào các nhóm khác nhau?

Một giải pháp cho vấn đề này là **kỹ thuật băm (hashing trick)**, được phổ biến bởi gói Vowpal Wabbit do Microsoft phát triển. 7 Bản chất của kỹ thuật này là bạn sử dụng một hàm băm để tạo ra một giá trị băm của mỗi danh mục. Giá trị băm sẽ trở thành chỉ số của danh mục đó. Vì bạn có thể chỉ định không gian băm, bạn có thể cố định số lượng giá trị được mã hóa cho một đặc trưng từ trước, mà không cần biết sẽ có bao nhiêu danh mục. Ví dụ, nếu bạn chọn không gian băm 18 bit, tương ứng với 2^18 = 262.144 giá trị băm có thể có, tất cả các danh mục, ngay cả những danh mục mà mô hình của bạn chưa từng thấy trước đây, sẽ được mã hóa bằng một chỉ số từ 0 đến 262.143.

Một vấn đề với các hàm băm là **va chạm (collision)**: hai danh mục được gán cùng một chỉ số. Tuy nhiên, với nhiều hàm băm, các va chạm là ngẫu nhiên; các nhãn hiệu mới có thể chia sẻ một chỉ số với bất kỳ nhãn hiệu hiện có nào thay vì luôn chia sẻ một chỉ số với các nhãn hiệu không phổ biến, điều xảy ra khi chúng ta sử dụng danh mục UNKNOWN trước đó. Tác động của các đặc trưng băm va chạm, may mắn thay, không quá tệ. Trong nghiên cứu của Booking.com, ngay cả đối với 50% các đặc trưng va chạm, hiệu suất giảm chưa đến 0,5%, như được thể hiện trong Hình 5-4. 8

Hình 5-4. Tỷ lệ va chạm 50% chỉ khiến mất mát log (log loss) tăng ít hơn 0,5%. Nguồn: Lucas Bernardi

![Image](output_content/DMLS_artifacts/image_000045_ad2eaa0a7a97d827c226f1094a96f5575b659fec43c91156c590e628b1a031fb.png)

Bạn có thể chọn một không gian băm đủ lớn để giảm va chạm. Bạn cũng có thể chọn một hàm băm với các thuộc tính mà bạn muốn, chẳng hạn như một hàm băm nhạy vị trí (locality-sensitive hashing function) nơi các danh mục tương tự (như các trang web có tên tương tự) được băm thành các giá trị gần nhau.

8 Lucas Bernardi, 'Don't Be Tricked by the Hashing Trick,' Booking.com, 10 tháng 1 năm 2018, https://oreil.ly/VZmaY .

Vì nó là một kỹ thuật, nó thường được giới học thuật coi là "hacky" và bị loại khỏi các chương trình giảng dạy ML. Nhưng việc được áp dụng rộng rãi trong ngành là một minh chứng cho hiệu quả của kỹ thuật này. Nó rất cần thiết cho Vowpal Wabbit và là một phần của các frameworks như scikit-learn, TensorFlow và gensim. Nó có thể đặc biệt hữu ích trong các thiết lập học liên tục (continual learning) nơi mô hình của bạn học từ các ví dụ đến trong môi trường sản xuất. Chúng ta sẽ đề cập đến học liên tục trong Chương 9.

## Kết hợp đặc trưng (Feature Crossing)

Kết hợp đặc trưng là kỹ thuật kết hợp hai hoặc nhiều đặc trưng để tạo ra các đặc trưng mới. Kỹ thuật này hữu ích để mô hình hóa các mối quan hệ phi tuyến tính giữa các đặc trưng. Ví dụ, đối với nhiệm vụ dự đoán liệu ai đó có muốn mua nhà trong 12 tháng tới hay không, bạn nghi ngờ rằng có thể có mối quan hệ phi tuyến tính giữa tình trạng hôn nhân và số con, vì vậy bạn kết hợp chúng để tạo ra một đặc trưng mới 'hôn nhân và con cái' như trong Bảng 5-3.

Bảng 5-3. Ví dụ về cách hai đặc trưng có thể được kết hợp để tạo ra một đặc trưng mới

| Hôn nhân              | Độc thân   | Đã kết hôn | Độc thân   | Độc thân   | Đã kết hôn |
|-----------------------|------------|------------|------------|------------|------------|
| Con cái               | 0          | 2          | 1          | 0          | 1          |
| Hôn nhân và con cái   | Độc thân, 0 | Đã kết hôn, 2 | Độc thân, 1 | Độc thân, 0 | Đã kết hôn, 1 |

Vì kết hợp đặc trưng giúp mô hình hóa các mối quan hệ phi tuyến tính giữa các biến, nó rất cần thiết cho các mô hình không thể học hoặc kém trong việc học các mối quan hệ phi tuyến tính, chẳng hạn như hồi quy tuyến tính, hồi quy logistic và các mô hình dựa trên cây. Nó ít quan trọng hơn trong mạng nơ-ron, nhưng nó vẫn có thể hữu ích vì kết hợp đặc trưng rõ ràng đôi khi giúp mạng nơ-ron học các mối quan hệ phi tuyến tính nhanh hơn. DeepFM và xDeepFM là các họ mô hình đã tận dụng thành công các tương tác đặc trưng rõ ràng cho các hệ thống đề xuất và dự đoán tỷ lệ nhấp (click-through-rate). 9

Một lưu ý về kết hợp đặc trưng là nó có thể làm cho không gian đặc trưng của bạn bùng nổ. Hãy tưởng tượng đặc trưng A có 100 giá trị có thể có và đặc trưng B có 100 đặc trưng có thể có; việc kết hợp hai đặc trưng này sẽ dẫn đến một đặc trưng với 100 × 100 = 10.000 giá trị có thể có. Bạn sẽ cần nhiều dữ liệu hơn để các mô hình học tất cả các giá trị có thể có này. Một lưu ý khác là vì kết hợp đặc trưng làm tăng số lượng đặc trưng mà mô hình sử dụng, nó có thể khiến mô hình quá khớp (overfit) với dữ liệu huấn luyện.

9 Huifeng Guo, Ruiming Tang, Yunming Ye, Zhenguo Li, và Xiuqiang He, 'DeepFM: A FactorizationMachine Based Neural Network for CTR Prediction,' Kỷ yếu Hội nghị Quốc tế Chung về Trí tuệ Nhân tạo lần thứ 26 (IJCAI, 2017), https://oreil.ly/1Vs3v ; Jianxun Lian, Xiaohuan Zhou, Fuzheng Zhang, Zhongxia Chen, Xing Xie, và Guangzhong Sun, 'xDeepFM: Combining Explicit and Implicit Feature Interactions for Recommender Systems,' arXiv, 2018, https://oreil.ly/WFmFt .

## Nhúng vị trí rời rạc và liên tục (Discrete and Continuous Positional Embeddings)

Lần đầu tiên được giới thiệu với cộng đồng học sâu trong bài báo 'Attention Is All You Need' (Vaswani et al. 2017), nhúng vị trí đã trở thành một kỹ thuật kỹ thuật dữ liệu tiêu chuẩn cho nhiều ứng dụng trong cả thị giác máy tính và NLP. Chúng ta sẽ đi qua một ví dụ để chỉ ra lý do tại sao nhúng vị trí là cần thiết và cách thực hiện nó.

Hãy xem xét nhiệm vụ mô hình hóa ngôn ngữ, nơi bạn muốn dự đoán mã thông báo (token) tiếp theo (ví dụ: một từ, ký tự hoặc từ con) dựa trên chuỗi mã thông báo trước đó. Trong thực tế, độ dài chuỗi có thể lên đến 512, nếu không muốn nói là lớn hơn. Tuy nhiên, để đơn giản, chúng ta hãy sử dụng các từ làm mã thông báo của mình và sử dụng độ dài chuỗi là 8. Với một chuỗi 8 từ tùy ý, chẳng hạn như 'Sometimes all I really want to do is, ' chúng ta muốn dự đoán từ tiếp theo.

## Nhúng (Embeddings)

Nhúng là một vector đại diện cho một mảnh dữ liệu. Chúng ta gọi tập hợp tất cả các nhúng có thể được tạo bởi cùng một thuật toán cho một loại dữ liệu là 'không gian nhúng'. Tất cả các vector nhúng trong cùng một không gian đều có cùng kích thước.

Một trong những cách sử dụng phổ biến nhất của nhúng là nhúng từ (word embeddings), nơi bạn có thể biểu diễn mỗi từ bằng một vector. Tuy nhiên, nhúng cho các loại dữ liệu khác đang ngày càng phổ biến. Ví dụ, các giải pháp thương mại điện tử như Criteo và Coveo có nhúng cho sản phẩm. 10 Pinterest có nhúng cho hình ảnh, biểu đồ, truy vấn và thậm chí cả người dùng. 11 Với rất nhiều loại dữ liệu có nhúng, đã có rất nhiều sự quan tâm đến việc tạo ra các nhúng phổ quát cho dữ liệu đa phương thức (multimodal data).

Nếu chúng ta sử dụng mạng nơ-ron hồi quy (recurrent neural network), nó sẽ xử lý các từ theo thứ tự tuần tự, có nghĩa là thứ tự của các từ được ngầm định đưa vào. Tuy nhiên, nếu chúng ta sử dụng một mô hình như transformer, các từ được xử lý song song, vì vậy vị trí của các từ cần phải được đưa vào một cách rõ ràng để mô hình của chúng ta biết thứ tự của các từ này ('a dog bites a child' rất khác với 'a child bites a dog'). Chúng ta không muốn đưa các vị trí tuyệt đối, 0, 1, 2, …, 7, vào mô hình của mình vì theo kinh nghiệm, mạng nơ-ron không hoạt động tốt với các đầu vào không có phương sai đơn vị (đó là lý do tại sao chúng ta chia tỷ lệ các đặc trưng của mình, như đã thảo luận trước đó trong phần 'Chia tỷ lệ' ở trang 126).

10 Flavian Vasile, Elena Smirnova, và Alexis Conneau, 'Meta-Prod2Vec-Product Embeddings Using Side-Information for Recommendation,' arXiv, 25 tháng 7 năm 2016, https://oreil.ly/KDaEd ; 'Product Embeddings and Vectors,' Coveo, https://oreil.ly/ShaSY .

11 Andrew Zhai, 'Representation Learning for Recommender Systems,' 15 tháng 8 năm 2021, https://oreil.ly/OchiL .

Nếu chúng ta thay đổi tỷ lệ các vị trí từ 0 đến 1, thì 0, 1, 2, …, 7 sẽ trở thành 0, 0,143, 0,286, …, 1, sự khác biệt giữa hai vị trí sẽ quá nhỏ để mạng nơ-ron có thể học cách phân biệt.

Một cách để xử lý nhúng vị trí là đối xử với nó như cách chúng ta đối xử với nhúng từ. Với nhúng từ, chúng ta sử dụng một ma trận nhúng với kích thước từ vựng làm số cột, và mỗi cột là nhúng cho từ tại chỉ số của cột đó. Với nhúng vị trí, số cột là số vị trí. Trong trường hợp của chúng ta, vì chúng ta chỉ làm việc với kích thước chuỗi trước đó là 8, các vị trí đi từ 0 đến 7 (xem Hình 5-5).

Kích thước nhúng cho các vị trí thường giống với kích thước nhúng cho các từ để chúng có thể được cộng lại. Ví dụ, nhúng cho từ 'food' tại vị trí 0 là tổng của vector nhúng cho từ 'food' và vector nhúng cho vị trí 0. Đây là cách nhúng vị trí được triển khai trong BERT của Hugging Face tính đến tháng 8 năm 2021. Vì các nhúng thay đổi khi trọng số mô hình được cập nhật, chúng ta nói rằng các nhúng vị trí được học.

Hình 5-5. Một cách để nhúng vị trí là đối xử với chúng như cách bạn đối xử với nhúng từ

![Image](output_content/DMLS_artifacts/image_000046_9fcd552f071fbb9a38ec52a71e4cabc627100bd48d981319b04b3e48dc804ce0.png)

Nhúng vị trí cũng có thể được cố định. Nhúng cho mỗi vị trí vẫn là một vector với S phần tử (S là kích thước nhúng vị trí), nhưng mỗi phần tử được xác định trước bằng một hàm, thường là hàm sin và cosin. Trong bài báo Transformer gốc, nếu phần tử ở một chỉ số chẵn, hãy sử dụng sin. Nếu không, hãy sử dụng cosin. Xem Hình 5-6.

Hình 5-6. Ví dụ về nhúng vị trí cố định. H là chiều của các đầu ra được tạo bởi mô hình.

![Image](output_content/DMLS_artifacts/image_000047_1178faf5d36a252cb698f66e3c06a0a28e21e6b1d4a4606a2ce37a3039808651.png)

Nhúng vị trí cố định là một trường hợp đặc biệt của cái được gọi là các đặc trưng Fourier. Nếu các vị trí trong nhúng vị trí là rời rạc, các đặc trưng Fourier cũng có thể liên tục. Hãy xem xét nhiệm vụ liên quan đến biểu diễn các vật thể 3D, chẳng hạn như một ấm trà. Mỗi vị trí trên bề mặt của ấm trà được biểu diễn bằng một tọa độ ba chiều, là liên tục. Khi các vị trí liên tục, sẽ rất khó để xây dựng một ma trận nhúng với các chỉ số cột liên tục, nhưng các nhúng vị trí cố định sử dụng hàm sin và cosin vẫn hoạt động.

Sau đây là định dạng tổng quát cho vector nhúng tại tọa độ v, còn được gọi là các đặc trưng Fourier của tọa độ v. Các đặc trưng Fourier đã được chứng minh là cải thiện hiệu suất của mô hình đối với các tác vụ lấy tọa độ (hoặc vị trí) làm đầu vào. Nếu quan tâm, bạn có thể muốn đọc thêm về nó trong 'Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains' (Tancik et al. 2020).

<!-- formula-not-decoded -->

## Rò rỉ dữ liệu (Data Leakage)

Vào tháng 7 năm 2021, MIT Technology Review đã đăng một bài viết gây tranh cãi với tiêu đề 'Hàng trăm công cụ AI đã được xây dựng để phát hiện Covid. Không một công cụ nào giúp ích.' Các mô hình này được huấn luyện để dự đoán rủi ro COVID-19 từ các ảnh quét y tế. Bài viết đã liệt kê nhiều ví dụ về việc các mô hình ML hoạt động tốt trong quá trình đánh giá nhưng lại không thể sử dụng được trong môi trường sản xuất thực tế.

Trong một ví dụ, các nhà nghiên cứu đã huấn luyện mô hình của họ trên một hỗn hợp các ảnh quét được chụp khi bệnh nhân đang nằm và đứng. "Vì những bệnh nhân được quét khi nằm có nhiều khả năng bị bệnh nặng hơn, mô hình đã học cách dự đoán nguy cơ covid nghiêm trọng từ tư thế của một người."

Trong một số trường hợp khác, các mô hình "được phát hiện là chọn lọc theo phông chữ văn bản mà một số bệnh viện sử dụng để gắn nhãn ảnh quét. Kết quả là, phông chữ từ các bệnh viện có số ca bệnh nghiêm trọng hơn đã trở thành yếu tố dự đoán nguy cơ covid." 12

Cả hai đều là ví dụ về rò rỉ dữ liệu. Rò rỉ dữ liệu đề cập đến hiện tượng khi một dạng của nhãn 'rò rỉ' vào tập hợp các đặc trưng được sử dụng để đưa ra dự đoán, và thông tin tương tự này không có sẵn trong quá trình suy luận.

Rò rỉ dữ liệu là một thách thức vì thường thì việc rò rỉ không rõ ràng. Nó nguy hiểm vì nó có thể khiến mô hình của bạn thất bại một cách bất ngờ và ngoạn mục, ngay cả sau khi đã đánh giá và kiểm tra rộng rãi. Hãy cùng xem xét một ví dụ khác để minh họa rò rỉ dữ liệu là gì.

Giả sử bạn muốn xây dựng một mô hình ML để dự đoán liệu một ảnh CT phổi có cho thấy dấu hiệu ung thư hay không. Bạn lấy dữ liệu từ bệnh viện A, loại bỏ chẩn đoán của bác sĩ khỏi dữ liệu và huấn luyện mô hình của bạn. Nó hoạt động rất tốt trên dữ liệu kiểm tra từ bệnh viện A, nhưng kém trên dữ liệu từ bệnh viện B.

Sau khi điều tra kỹ lưỡng, bạn biết rằng tại bệnh viện A, khi các bác sĩ nghĩ rằng một bệnh nhân bị ung thư phổi, họ sẽ gửi bệnh nhân đó đến một máy quét tiên tiến hơn, máy này cho ra hình ảnh CT hơi khác một chút. Mô hình của bạn đã học cách dựa vào thông tin về máy quét được sử dụng để đưa ra dự đoán về việc liệu một hình ảnh quét có cho thấy dấu hiệu ung thư phổi hay không. Bệnh viện B gửi bệnh nhân đến các máy quét CT khác nhau một cách ngẫu nhiên, vì vậy mô hình của bạn không có thông tin để dựa vào. Chúng ta nói rằng các nhãn đã bị rò rỉ vào các đặc trưng trong quá trình huấn luyện.

Rò rỉ dữ liệu có thể xảy ra không chỉ với những người mới trong lĩnh vực này, mà còn xảy ra với một số nhà nghiên cứu có kinh nghiệm mà tôi ngưỡng mộ, và trong một trong những dự án của riêng tôi. Mặc dù rất phổ biến, rò rỉ dữ liệu hiếm khi được đề cập trong các chương trình giảng dạy ML.

## Câu chuyện cảnh báo: Rò rỉ dữ liệu trong cuộc thi Kaggle

Vào năm 2020, Đại học Liverpool đã phát động một cuộc thi Chuyển mạch ion (Ion Switching) trên Kaggle. Nhiệm vụ là xác định số lượng kênh ion mở tại mỗi thời điểm. Họ đã tổng hợp dữ liệu kiểm tra từ dữ liệu huấn luyện, và một số người đã có thể đảo ngược kỹ thuật và lấy được nhãn kiểm tra từ chỗ rò rỉ. 13 Hai đội chiến thắng trong cuộc thi này là hai đội đã có thể khai thác lỗ hổng, mặc dù họ có thể vẫn giành chiến thắng mà không khai thác lỗ hổng. 14

12 Will Douglas Heaven, 'Hundreds of AI Tools Have Been Built to Catch Covid. None of Them Helped,' MIT Technology Review, 30 tháng 7 năm 2021, https://oreil.ly/Ig1b1 .

13 Zidmie, 'The leak explained!' Kaggle, https://oreil.ly/1JgLj .

14 Addison Howard, 'Competition Recap-Congratulations to our Winners!' Kaggle, https://oreil.ly/wVUU4 .

## Các nguyên nhân phổ biến gây rò rỉ dữ liệu

Trong phần này, chúng ta sẽ xem xét một số nguyên nhân phổ biến gây rò rỉ dữ liệu và cách tránh chúng.

## Chia dữ liệu có tương quan thời gian một cách ngẫu nhiên thay vì theo thời gian

Khi tôi học ML ở trường đại học, tôi được dạy cách chia dữ liệu một cách ngẫu nhiên thành các tập huấn luyện, xác thực và kiểm tra. Đây cũng là cách dữ liệu thường được báo cáo là chia trong các bài nghiên cứu ML. Tuy nhiên, đây cũng là một nguyên nhân phổ biến gây rò rỉ dữ liệu.

Trong nhiều trường hợp, dữ liệu có tương quan thời gian, có nghĩa là thời điểm dữ liệu được tạo ra ảnh hưởng đến phân phối nhãn của nó. Đôi khi, mối tương quan là rõ ràng, như trong trường hợp giá cổ phiếu. Để đơn giản hóa, giá của các cổ phiếu tương tự có xu hướng di chuyển cùng nhau. Nếu 90% cổ phiếu công nghệ giảm hôm nay, rất có thể 10% cổ phiếu công nghệ còn lại cũng giảm. Khi xây dựng mô hình để dự đoán giá cổ phiếu trong tương lai, bạn muốn chia dữ liệu huấn luyện theo thời gian, chẳng hạn như huấn luyện mô hình của bạn trên dữ liệu từ sáu ngày đầu tiên và đánh giá nó trên dữ liệu từ ngày thứ bảy. Nếu bạn chia dữ liệu một cách ngẫu nhiên, giá từ ngày thứ bảy sẽ được bao gồm trong tập huấn luyện của bạn và rò rỉ vào mô hình của bạn tình trạng thị trường vào ngày đó. Chúng ta nói rằng thông tin từ tương lai đã bị rò rỉ vào quá trình huấn luyện.

Tuy nhiên, trong nhiều trường hợp, mối tương quan không rõ ràng. Hãy xem xét tác vụ dự đoán liệu ai đó sẽ nhấp vào một đề xuất bài hát. Việc ai đó có nghe một bài hát hay không không chỉ phụ thuộc vào sở thích âm nhạc của họ mà còn phụ thuộc vào xu hướng âm nhạc chung trong ngày đó. Nếu một nghệ sĩ qua đời vào một ngày, mọi người sẽ có nhiều khả năng nghe nghệ sĩ đó hơn. Bằng cách bao gồm các mẫu từ một ngày nhất định trong tập huấn luyện, thông tin về xu hướng âm nhạc của ngày đó sẽ được truyền vào mô hình của bạn, giúp nó dễ dàng đưa ra dự đoán về các mẫu khác trong cùng ngày đó.

Để ngăn thông tin trong tương lai rò rỉ vào quá trình huấn luyện và cho phép mô hình gian lận trong quá trình đánh giá, hãy chia dữ liệu của bạn theo thời gian, thay vì chia ngẫu nhiên, bất cứ khi nào có thể. Ví dụ, nếu bạn có dữ liệu từ năm tuần, hãy sử dụng bốn tuần đầu tiên cho tập huấn luyện, sau đó chia ngẫu nhiên tuần 5 thành các tập xác thực và kiểm tra như trong Hình 5-7.

Hình 5-7. Chia dữ liệu theo thời gian để ngăn thông tin trong tương lai rò rỉ vào quá trình huấn luyện

![Image](output_content/DMLS_artifacts/image_000048_29e290f9fa3fce0f9fa7506d83ddce48da40b588931bf24c97a68d34d049d432.png)

## Chia tỷ lệ trước khi chia tách

Như đã thảo luận trong phần 'Chia tỷ lệ' ở trang 126, việc chia tỷ lệ các đặc trưng của bạn là rất quan trọng. Chia tỷ lệ đòi hỏi các thống kê toàn cục – ví dụ: giá trị trung bình, phương sai – của dữ liệu của bạn. Một lỗi phổ biến là sử dụng toàn bộ dữ liệu huấn luyện để tạo ra các thống kê toàn cục trước khi chia nó thành các tập con khác nhau, làm rò rỉ giá trị trung bình và phương sai của các mẫu kiểm tra vào quá trình huấn luyện, cho phép mô hình điều chỉnh các dự đoán của nó cho các mẫu kiểm tra. Thông tin này không có sẵn trong môi trường sản xuất, vì vậy hiệu suất của mô hình có thể sẽ giảm sút.

Để tránh loại rò rỉ này, luôn chia dữ liệu của bạn trước khi chia tỷ lệ, sau đó sử dụng các thống kê từ tập huấn luyện để chia tỷ lệ tất cả các tập con. Một số người thậm chí còn đề xuất rằng chúng ta nên chia dữ liệu của mình trước bất kỳ phân tích dữ liệu thăm dò và xử lý dữ liệu nào, để chúng ta không vô tình thu thập thông tin về tập kiểm tra.

## Điền dữ liệu bị thiếu bằng thống kê từ tập kiểm tra

Một cách phổ biến để xử lý các giá trị bị thiếu của một đặc trưng là điền (input) chúng bằng giá trị trung bình hoặc trung vị của tất cả các giá trị hiện có. Rò rỉ có thể xảy ra nếu giá trị trung bình hoặc trung vị được tính toán bằng cách sử dụng toàn bộ dữ liệu thay vì chỉ tập huấn luyện. Loại rò rỉ này tương tự như loại rò rỉ do chia tỷ lệ, và nó có thể được ngăn chặn bằng cách chỉ sử dụng thống kê từ tập huấn luyện để điền vào các giá trị bị thiếu trong tất cả các tập con.

## Xử lý kém việc trùng lặp dữ liệu trước khi chia tách

Nếu bạn có các bản sao hoặc gần như bản sao trong dữ liệu của mình, việc không xóa chúng trước khi chia dữ liệu có thể khiến cùng một mẫu xuất hiện trong cả tập huấn luyện và tập xác thực/kiểm tra. Trùng lặp dữ liệu khá phổ biến trong ngành và cũng đã được tìm thấy trong các tập dữ liệu nghiên cứu phổ biến. Ví dụ, CIFAR-10 và CIFAR-100 là hai tập dữ liệu phổ biến được sử dụng cho nghiên cứu thị giác máy tính. Chúng được phát hành vào năm 2009, nhưng mãi đến năm 2019, Barz và Denzler mới phát hiện ra rằng 3,3% và 10% hình ảnh từ các tập kiểm tra của tập dữ liệu CIFAR-10 và CIFAR-100 có các bản sao trong tập huấn luyện. 15

Trùng lặp dữ liệu có thể do quá trình thu thập dữ liệu hoặc hợp nhất các nguồn dữ liệu khác nhau. Một bài báo trên tạp chí Nature năm 2021 đã liệt kê trùng lặp dữ liệu là một cạm bẫy phổ biến khi sử dụng ML để phát hiện COVID-19, điều này xảy ra vì 'một tập dữ liệu kết hợp một số tập dữ liệu khác mà không nhận ra rằng một trong các tập dữ liệu thành phần đã chứa một thành phần khác.' 16 Trùng lặp dữ liệu cũng có thể xảy ra do xử lý dữ liệu – ví dụ, lấy mẫu quá mức (oversampling) có thể dẫn đến việc trùng lặp một số ví dụ nhất định.

Để tránh điều này, luôn kiểm tra các bản sao trước khi chia tách và cả sau khi chia tách để đảm bảo. Nếu bạn lấy mẫu quá mức dữ liệu của mình, hãy thực hiện sau khi chia tách.

## Rò rỉ nhóm (Group leakage)

Một nhóm các ví dụ có nhãn tương quan mạnh mẽ nhưng lại được chia thành các tập con khác nhau. Ví dụ, một bệnh nhân có thể có hai ảnh CT phổi cách nhau một tuần, có khả năng có cùng nhãn về việc chúng có chứa dấu hiệu ung thư phổi hay không, nhưng một trong số đó nằm trong tập huấn luyện và cái thứ hai nằm trong tập kiểm tra. Loại rò rỉ này phổ biến đối với các tác vụ phát hiện mục tiêu có chứa ảnh của cùng một vật thể được chụp cách nhau mili giây – một số trong số chúng nằm trong tập huấn luyện trong khi những cái khác nằm trong tập kiểm tra. Rất khó tránh loại rò rỉ dữ liệu này nếu không hiểu cách dữ liệu của bạn được tạo ra.

15 Björn Barz và Joachim Denzler, 'Do We Train on Test Data? Purging CIFAR of Near-Duplicates,' Journal of Imaging 6, số 6 (2020): 41.

16 Michael Roberts, Derek Driggs, Matthew Thorpe, Julian Gilbey, Michael Yeung, Stephan Ursprung, Angelica I. Aviles-Rivero, et al. 'Common Pitfalls and Recommendations for Using Machine Learning to Detect and Prognosticate for COVID-19 Using Chest Radiographs and CT Scans,' Nature Machine Intelligence 3 (2021): 199-217, https://oreil.ly/TzbKJ .

## Rò rỉ từ quá trình tạo dữ liệu

Ví dụ trước đó về việc thông tin về việc ảnh CT có cho thấy dấu hiệu ung thư phổi hay không bị rò rỉ thông qua máy quét là một ví dụ về loại rò rỉ này. Phát hiện loại rò rỉ dữ liệu này đòi hỏi sự hiểu biết sâu sắc về cách dữ liệu được thu thập. Ví dụ, sẽ rất khó để tìm ra rằng hiệu suất kém của mô hình tại bệnh viện B là do quy trình máy quét khác biệt của họ nếu bạn không biết về các máy quét khác nhau hoặc các quy trình tại hai bệnh viện là khác nhau.

Không có cách nào chắc chắn để tránh loại rò rỉ này, nhưng bạn có thể giảm thiểu rủi ro bằng cách theo dõi nguồn gốc dữ liệu của mình và hiểu cách nó được thu thập và xử lý. Chuẩn hóa dữ liệu của bạn để dữ liệu từ các nguồn khác nhau có thể có cùng giá trị trung bình và phương sai. Nếu các máy quét CT khác nhau xuất ra hình ảnh với độ phân giải khác nhau, việc chuẩn hóa tất cả các hình ảnh để có cùng độ phân giải sẽ khiến mô hình khó biết hình ảnh nào từ máy quét nào. Và đừng quên kết hợp các chuyên gia về lĩnh vực này, những người có thể có nhiều ngữ cảnh hơn về cách dữ liệu được thu thập và sử dụng, vào quá trình thiết kế ML!

## Phát hiện rò rỉ dữ liệu

Rò rỉ dữ liệu có thể xảy ra trong nhiều bước, từ tạo, thu thập, lấy mẫu, chia tách và xử lý dữ liệu đến kỹ thuật đặc trưng. Điều quan trọng là phải giám sát rò rỉ dữ liệu trong toàn bộ vòng đời của một dự án ML.

Đo lường sức mạnh dự đoán của mỗi đặc trưng hoặc một tập hợp các đặc trưng đối với biến mục tiêu (nhãn). Nếu một đặc trưng có mối tương quan cao bất thường, hãy điều tra cách đặc trưng này được tạo ra và liệu mối tương quan đó có hợp lý hay không. Có thể hai đặc trưng độc lập không chứa rò rỉ, nhưng hai đặc trưng kết hợp có thể chứa rò rỉ. Ví dụ, khi xây dựng một mô hình để dự đoán một nhân viên sẽ ở lại công ty bao lâu, ngày bắt đầu và ngày kết thúc riêng rẽ không cho chúng ta nhiều thông tin về thời gian làm việc của họ, nhưng cả hai cùng nhau có thể cung cấp thông tin đó.

Thực hiện các nghiên cứu loại bỏ (ablation studies) để đo lường mức độ quan trọng của một đặc trưng hoặc một tập hợp các đặc trưng đối với mô hình của bạn. Nếu việc loại bỏ một đặc trưng khiến hiệu suất của mô hình suy giảm đáng kể, hãy điều tra tại sao đặc trưng đó lại quan trọng đến vậy. Nếu bạn có một số lượng lớn đặc trưng, chẳng hạn một nghìn đặc trưng, việc thực hiện các nghiên cứu loại bỏ trên mọi tổ hợp có thể không khả thi, nhưng vẫn có thể hữu ích khi thỉnh thoảng thực hiện các nghiên cứu loại bỏ với một tập con các đặc trưng mà bạn nghi ngờ nhất. Đây là một ví dụ khác về cách kiến thức chuyên môn có thể hữu ích trong kỹ thuật đặc trưng. Các nghiên cứu loại bỏ có thể được chạy ngoại tuyến theo lịch trình của riêng bạn, vì vậy bạn có thể tận dụng máy móc của mình trong thời gian ngừng hoạt động cho mục đích này.

Hãy theo dõi các đặc trưng mới được thêm vào mô hình của bạn. Nếu việc thêm một đặc trưng mới cải thiện đáng kể hiệu suất của mô hình, thì đặc trưng đó thực sự tốt hoặc đặc trưng đó chỉ chứa thông tin rò rỉ về các nhãn.

Hãy rất cẩn thận mỗi khi bạn nhìn vào tập kiểm tra. Nếu bạn sử dụng tập kiểm tra theo bất kỳ cách nào khác ngoài việc báo cáo hiệu suất cuối cùng của mô hình, cho dù để đưa ra ý tưởng cho các đặc trưng mới hay để điều chỉnh các siêu tham số (hyperparameters), bạn có nguy cơ rò rỉ thông tin từ tương lai vào quá trình huấn luyện của mình.

## Kỹ thuật đặc trưng tốt

Nói chung, việc thêm nhiều đặc trưng hơn sẽ dẫn đến hiệu suất mô hình tốt hơn. Theo kinh nghiệm của tôi, danh sách các đặc trưng được sử dụng cho một mô hình trong môi trường sản xuất chỉ tăng lên theo thời gian. Tuy nhiên, nhiều đặc trưng không phải lúc nào cũng có nghĩa là hiệu suất mô hình tốt hơn. Có quá nhiều đặc trưng có thể gây hại trong cả quá trình huấn luyện và phục vụ mô hình của bạn vì những lý do sau:

- Bạn càng có nhiều đặc trưng, càng có nhiều cơ hội rò rỉ dữ liệu.
- Quá nhiều đặc trưng có thể gây quá khớp (overfitting).
- Quá nhiều đặc trưng có thể làm tăng bộ nhớ cần thiết để phục vụ một mô hình, điều này, đến lượt nó, có thể yêu cầu bạn sử dụng một máy/phiên bản đắt tiền hơn để phục vụ mô hình của bạn.
- Quá nhiều đặc trưng có thể làm tăng độ trễ suy luận (inference latency) khi dự đoán trực tuyến, đặc biệt nếu bạn cần trích xuất các đặc trưng này từ dữ liệu thô để dự đoán trực tuyến. Chúng ta sẽ đi sâu hơn vào dự đoán trực tuyến trong Chương 7.
- Các đặc trưng vô dụng trở thành nợ kỹ thuật (technical debts). Bất cứ khi nào đường dẫn dữ liệu của bạn thay đổi, tất cả các đặc trưng bị ảnh hưởng cần được điều chỉnh tương ứng. Ví dụ, nếu một ngày nào đó ứng dụng của bạn quyết định không còn lấy thông tin về tuổi người dùng nữa, tất cả các đặc trưng sử dụng tuổi người dùng cần được cập nhật.

Về lý thuyết, nếu một đặc trưng không giúp mô hình đưa ra dự đoán tốt, các kỹ thuật điều hòa (regularization) như điều hòa L1 (L1 regularization) sẽ giảm trọng số của đặc trưng đó xuống 0. Tuy nhiên, trong thực tế, việc loại bỏ các đặc trưng không còn hữu ích (và thậm chí có thể gây hại) có thể giúp mô hình học nhanh hơn, ưu tiên các đặc trưng tốt.

Bạn có thể lưu trữ các đặc trưng đã bị loại bỏ để thêm lại sau. Bạn cũng có thể chỉ lưu trữ các định nghĩa đặc trưng chung để tái sử dụng và chia sẻ giữa các nhóm trong một tổ chức. Khi nói về quản lý định nghĩa đặc trưng, một số người có thể nghĩ đến các cửa hàng đặc trưng (feature stores) như là giải pháp. Tuy nhiên, không phải tất cả các cửa hàng đặc trưng đều quản lý định nghĩa đặc trưng. Chúng ta sẽ thảo luận thêm về các cửa hàng đặc trưng trong Chương 10.

Có hai yếu tố bạn có thể muốn xem xét khi đánh giá liệu một đặc trưng có tốt cho một mô hình hay không: tầm quan trọng đối với mô hình và khả năng khái quát hóa cho dữ liệu chưa từng thấy.

## Mức độ quan trọng của đặc trưng (Feature Importance)

Có nhiều phương pháp khác nhau để đo lường mức độ quan trọng của một đặc trưng. Nếu bạn sử dụng thuật toán ML cổ điển như cây tăng cường gradient (boosted gradient trees), cách dễ nhất để đo lường mức độ quan trọng của các đặc trưng của bạn là sử dụng các hàm quan trọng đặc trưng tích hợp được triển khai bởi XGBoost. 17 Đối với các phương pháp không phụ thuộc vào mô hình, bạn có thể muốn tìm hiểu SHAP (SHapley Additive exPlanations). 18 InterpretML là một gói mã nguồn mở tuyệt vời tận dụng mức độ quan trọng của đặc trưng để giúp bạn hiểu cách mô hình của bạn đưa ra dự đoán.

Thuật toán chính xác để đo lường mức độ quan trọng của đặc trưng rất phức tạp, nhưng một cách trực quan, mức độ quan trọng của một đặc trưng đối với một mô hình được đo bằng mức độ hiệu suất của mô hình đó suy giảm nếu đặc trưng đó hoặc một tập hợp các đặc trưng chứa đặc trưng đó bị loại bỏ khỏi mô hình. SHAP rất tuyệt vời vì nó không chỉ đo lường mức độ quan trọng của một đặc trưng đối với toàn bộ mô hình mà còn đo lường đóng góp của mỗi đặc trưng vào một dự đoán cụ thể của mô hình. Hình 5-8 và 5-9 cho thấy SHAP có thể giúp bạn hiểu đóng góp của mỗi đặc trưng vào các dự đoán của mô hình như thế nào.

17 Với hàm XGBoost `get_score`.

18 Một gói Python mã nguồn mở tuyệt vời để tính toán SHAP có thể được tìm thấy trên GitHub.

Hình 5-8. Mức độ đóng góp của mỗi đặc trưng vào một dự đoán đơn lẻ của mô hình, được đo bằng SHAP. Giá trị LSTAT = 4,98 đóng góp nhiều nhất vào dự đoán cụ thể này. Nguồn: Scott Lundberg 19

![Image](output_content/DMLS_artifacts/image_000049_5bd1de07a1a49f56adec37be85f3151eb41862e4e7de4ff799bf0f499048767f.png)

Hình 5-9. Mức độ đóng góp của mỗi đặc trưng vào một mô hình, được đo bằng SHAP. Đặc trưng LSTAT có tầm quan trọng cao nhất. Nguồn: Scott Lundberg

![Image](output_content/DMLS_artifacts/image_000050_681c314ebf3a3e69e6e012a8031fa1387f6349f6e36138d3b6d16ca36db02b36.png)

19 Scott Lundberg, SHAP (SHapley Additive exPlanations), kho lưu trữ GitHub, truy cập lần cuối năm 2021, https://oreil.ly/c8qqE .

Thường thì, một số lượng nhỏ các đặc trưng chiếm một phần lớn tầm quan trọng đặc trưng của mô hình. Khi đo lường tầm quan trọng của đặc trưng cho một mô hình dự đoán tỷ lệ nhấp (click-through rate), nhóm quảng cáo tại Facebook đã phát hiện ra rằng 10 đặc trưng hàng đầu chịu trách nhiệm cho khoảng một nửa tổng tầm quan trọng đặc trưng của mô hình, trong khi 300 đặc trưng cuối cùng đóng góp ít hơn 1% tầm quan trọng đặc trưng, như được thể hiện trong Hình 5-10. 20

Hình 5-10. Tăng cường tầm quan trọng của đặc trưng. Trục X tương ứng với số lượng đặc trưng. Tầm quan trọng của đặc trưng theo thang log. Nguồn: He et al.

![Image](output_content/DMLS_artifacts/image_000051_bcde450ed0d6144579194e1bca1700d63098aad48b43e8313328f0cabfba44d7.png)

Không chỉ tốt cho việc chọn các đặc trưng phù hợp, các kỹ thuật quan trọng của đặc trưng còn rất hữu ích cho khả năng giải thích (interpretability) vì chúng giúp bạn hiểu cách mô hình của mình hoạt động bên trong.

## Khả năng khái quát hóa của đặc trưng (Feature Generalization)

Vì mục tiêu của một mô hình ML là đưa ra dự đoán chính xác trên dữ liệu chưa từng thấy, các đặc trưng được sử dụng cho mô hình nên khái quát hóa tốt cho dữ liệu chưa từng thấy. Không phải tất cả các đặc trưng đều khái quát hóa như nhau. Ví dụ, đối với nhiệm vụ dự đoán liệu một bình luận có phải là spam hay không, mã định danh của mỗi bình luận hoàn toàn không khái quát hóa được và không nên được sử dụng làm đặc trưng cho mô hình. Tuy nhiên, mã định danh của người dùng đăng bình luận, chẳng hạn như tên người dùng, vẫn có thể hữu ích cho mô hình để đưa ra dự đoán.

20 Xinran He, Junfeng Pan, Ou Jin, Tianbing Xu, Bo Liu, Tao Xu, Yanxin Shi, và cộng sự, 'Practical Lessons from Predicting Clicks on Ads at Facebook,' trong ADKDD '14: Kỷ yếu Hội thảo Quốc tế lần thứ 8 về Khai thác Dữ liệu cho Quảng cáo Trực tuyến (tháng 8 năm 2014): 1-9, https://oreil.ly/dHXeC .

Việc đo lường khả năng khái quát hóa của đặc trưng ít khoa học hơn nhiều so với việc đo lường mức độ quan trọng của đặc trưng, và nó đòi hỏi cả trực giác và kiến thức chuyên môn ngoài kiến thức thống kê. Nhìn chung, có hai khía cạnh bạn có thể muốn xem xét liên quan đến khả năng khái quát hóa: độ bao phủ của đặc trưng và phân phối các giá trị đặc trưng.

**Độ bao phủ** là tỷ lệ phần trăm các mẫu có giá trị cho đặc trưng này trong dữ liệu – vì vậy càng ít giá trị bị thiếu, độ bao phủ càng cao. Một quy tắc thô là nếu đặc trưng này xuất hiện trong một tỷ lệ rất nhỏ dữ liệu của bạn, nó sẽ không có khả năng khái quát hóa tốt. Ví dụ, nếu bạn muốn xây dựng một mô hình để dự đoán liệu ai đó sẽ mua nhà trong 12 tháng tới và bạn nghĩ rằng số con của một người sẽ là một đặc trưng tốt, nhưng bạn chỉ có thể lấy thông tin này cho 1% dữ liệu của mình, đặc trưng này có thể không hữu ích lắm.

Quy tắc thô này là vì một số đặc trưng vẫn có thể hữu ích ngay cả khi chúng bị thiếu trong hầu hết dữ liệu của bạn. Điều này đặc biệt đúng khi các giá trị bị thiếu không ngẫu nhiên, có nghĩa là việc có đặc trưng đó hay không có thể là một dấu hiệu mạnh mẽ về giá trị của nó. Ví dụ, nếu một đặc trưng chỉ xuất hiện trong 1% dữ liệu của bạn, nhưng 99% các ví dụ có đặc trưng này có nhãn DƯƠNG TÍNH, đặc trưng này hữu ích và bạn nên sử dụng nó.

Độ bao phủ của một đặc trưng có thể khác nhau rất nhiều giữa các lát cắt dữ liệu khác nhau và thậm chí trong cùng một lát cắt dữ liệu theo thời gian. Nếu độ bao phủ của một đặc trưng khác nhau nhiều giữa tập huấn luyện và tập kiểm tra (chẳng hạn như nó xuất hiện trong 90% các ví dụ trong tập huấn luyện nhưng chỉ trong 20% các ví dụ trong tập kiểm tra), đây là dấu hiệu cho thấy tập huấn luyện và tập kiểm tra của bạn không đến từ cùng một phân phối. Bạn có thể muốn điều tra xem cách bạn chia dữ liệu có hợp lý hay không và liệu đặc trưng này có phải là nguyên nhân gây rò rỉ dữ liệu hay không.

Đối với các giá trị đặc trưng có mặt, bạn có thể muốn xem xét phân phối của chúng. Nếu tập hợp các giá trị xuất hiện trong dữ liệu đã thấy (chẳng hạn như tập huấn luyện) không trùng lặp với tập hợp các giá trị xuất hiện trong dữ liệu chưa thấy (chẳng hạn như tập kiểm tra), đặc trưng này thậm chí có thể làm giảm hiệu suất của mô hình của bạn.

Một ví dụ cụ thể, hãy tưởng tượng bạn muốn xây dựng một mô hình để ước tính thời gian cần thiết cho một chuyến taxi cụ thể. Bạn huấn luyện lại mô hình này hàng tuần và bạn muốn sử dụng dữ liệu từ sáu ngày trước để dự đoán ETA (thời gian đến dự kiến) cho hôm nay. Một trong các đặc trưng là NGÀY_TRONG_TUẦN, mà bạn nghĩ là hữu ích vì giao thông vào các ngày trong tuần thường tệ hơn so với cuối tuần. Đặc trưng này có độ bao phủ 100%, vì nó có mặt trong mọi đặc trưng. Tuy nhiên, trong tập huấn luyện, các giá trị cho đặc trưng này là từ Thứ Hai đến Thứ Bảy, trong khi trong tập kiểm tra, giá trị cho đặc trưng này là Chủ Nhật. Nếu bạn bao gồm đặc trưng này vào mô hình của mình mà không có một lược đồ thông minh để mã hóa các ngày, nó sẽ không khái quát hóa được cho tập kiểm tra và có thể làm hại hiệu suất của mô hình.

Mặt khác, GIỜ_TRONG_NGÀY là một đặc trưng tuyệt vời, vì thời gian trong ngày cũng ảnh hưởng đến giao thông, và phạm vi giá trị cho đặc trưng này trong tập huấn luyện trùng lặp với tập kiểm tra 100%.

Khi xem xét khả năng khái quát hóa của một đặc trưng, có một sự đánh đổi giữa khả năng khái quát hóa và tính đặc thù. Bạn có thể nhận ra rằng giao thông trong một giờ chỉ thay đổi tùy thuộc vào việc giờ đó có phải là giờ cao điểm hay không. Vì vậy, bạn tạo ra đặc trưng LÀ_GIỜ_CAO_ĐIỂM và đặt nó thành 1 nếu giờ đó nằm trong khoảng từ 7 giờ sáng đến 9 giờ sáng hoặc từ 4 giờ chiều đến 6 giờ chiều. LÀ_GIỜ_CAO_ĐIỂM có khả năng khái quát hóa cao hơn nhưng ít đặc thù hơn so với GIỜ_TRONG_NGÀY. Sử dụng LÀ_GIỜ_CAO_ĐIỂM mà không có GIỜ_TRONG_NGÀY có thể khiến mô hình mất thông tin quan trọng về giờ.

## Tóm tắt

Vì sự thành công của các hệ thống ML ngày nay vẫn phụ thuộc vào các đặc trưng của chúng, điều quan trọng đối với các tổ chức quan tâm đến việc sử dụng ML trong sản xuất là phải đầu tư thời gian và công sức vào kỹ thuật đặc trưng.

Làm thế nào để tạo ra các đặc trưng tốt là một câu hỏi phức tạp mà không có câu trả lời nào chắc chắn. Cách tốt nhất để học là thông qua kinh nghiệm: thử các đặc trưng khác nhau và quan sát cách chúng ảnh hưởng đến hiệu suất của mô hình. Cũng có thể học hỏi từ các chuyên gia. Tôi thấy cực kỳ hữu ích khi đọc về cách các đội chiến thắng trong các cuộc thi Kaggle thiết kế đặc trưng của họ để tìm hiểu thêm về các kỹ thuật và những cân nhắc mà họ đã trải qua.

Kỹ thuật đặc trưng thường liên quan đến kiến thức chuyên môn, và các chuyên gia có thể không phải lúc nào cũng là kỹ sư, vì vậy điều quan trọng là phải thiết kế quy trình làm việc của bạn theo cách cho phép những người không phải kỹ sư đóng góp vào quá trình này.

Dưới đây là tóm tắt các thực hành tốt nhất cho kỹ thuật đặc trưng:

- Chia dữ liệu theo thời gian thành các tập huấn luyện/xác thực/kiểm tra thay vì thực hiện ngẫu nhiên.
- Nếu bạn lấy mẫu quá mức dữ liệu của mình, hãy thực hiện sau khi chia tách.
- Chia tỷ lệ và chuẩn hóa dữ liệu của bạn sau khi chia tách để tránh rò rỉ dữ liệu.
- Chỉ sử dụng thống kê từ tập huấn luyện, thay vì toàn bộ dữ liệu, để chia tỷ lệ các đặc trưng của bạn và xử lý các giá trị bị thiếu.
- Hiểu cách dữ liệu của bạn được tạo ra, thu thập và xử lý. Tham gia các chuyên gia miền nếu có thể.
- Theo dõi nguồn gốc dữ liệu của bạn.
- Hiểu mức độ quan trọng của đặc trưng đối với mô hình của bạn.
- Sử dụng các đặc trưng có khả năng khái quát hóa tốt.
- Loại bỏ các đặc trưng không còn hữu ích khỏi mô hình của bạn.

Với một tập hợp các đặc trưng tốt, chúng ta sẽ chuyển sang phần tiếp theo của quy trình làm việc: huấn luyện mô hình ML. Trước khi chuyển sang, tôi chỉ muốn nhắc lại rằng việc chuyển sang mô hình hóa không có nghĩa là chúng ta đã hoàn thành việc xử lý dữ liệu hoặc kỹ thuật đặc trưng. Chúng ta không bao giờ hoàn thành với dữ liệu và đặc trưng. Trong hầu hết các dự án ML thực tế, quá trình thu thập dữ liệu và kỹ thuật đặc trưng vẫn tiếp diễn miễn là mô hình của bạn còn trong môi trường sản xuất. Chúng ta cần sử dụng dữ liệu mới, đến liên tục để cải thiện mô hình, điều mà chúng ta sẽ đề cập trong Chương 9.

<div class="page-break"></div>

## CHƯƠNG 6 Phát triển Mô hình và Đánh giá Ngoại tuyến

Trong Chương 4, chúng ta đã thảo luận về cách tạo dữ liệu huấn luyện cho mô hình của bạn, và trong Chương 5, chúng ta đã thảo luận về cách kỹ thuật các đặc trưng từ dữ liệu huấn luyện đó. Với tập hợp đặc trưng ban đầu, chúng ta sẽ chuyển sang phần thuật toán ML của hệ thống ML. Đối với tôi, đây luôn là bước thú vị nhất, vì nó cho phép tôi thử nghiệm với các thuật toán và kỹ thuật khác nhau, ngay cả những kỹ thuật mới nhất. Đây cũng là bước đầu tiên mà tôi có thể thấy tất cả công sức tôi đã bỏ ra vào dữ liệu và kỹ thuật đặc trưng được chuyển đổi thành một hệ thống mà đầu ra (dự đoán) của nó tôi có thể sử dụng để đánh giá sự thành công của nỗ lực của mình.

Để xây dựng một mô hình ML, trước tiên chúng ta cần chọn mô hình ML để xây dựng. Có rất nhiều thuật toán ML ngoài kia, với nhiều thuật toán đang được phát triển tích cực hơn. Chương này bắt đầu với sáu lời khuyên để chọn thuật toán tốt nhất cho tác vụ của bạn.

Phần tiếp theo thảo luận về các khía cạnh khác nhau của phát triển mô hình, chẳng hạn như gỡ lỗi, theo dõi và lập phiên bản thử nghiệm, huấn luyện phân tán và AutoML.

Phát triển mô hình là một quá trình lặp đi lặp lại. Sau mỗi lần lặp, bạn sẽ muốn so sánh hiệu suất của mô hình với hiệu suất của nó trong các lần lặp trước và đánh giá mức độ phù hợp của lần lặp này cho môi trường sản xuất. Phần cuối cùng của chương này dành riêng cho cách đánh giá mô hình của bạn trước khi triển khai nó vào môi trường sản xuất, bao gồm một loạt các kỹ thuật đánh giá bao gồm kiểm tra nhiễu loạn (perturbation tests), kiểm tra bất biến (invariance tests), hiệu chuẩn mô hình (model calibration) và đánh giá dựa trên slide.

Tôi hy vọng rằng hầu hết độc giả đã hiểu biết về các thuật toán ML phổ biến như mô hình tuyến tính, cây quyết định, k-láng giềng gần nhất, và các loại mạng nơ-ron khác nhau. Chương này sẽ thảo luận về các kỹ thuật xung quanh các thuật toán này nhưng sẽ không đi sâu vào chi tiết về cách chúng hoạt động. Vì chương này liên quan đến các thuật toán ML, nó yêu cầu nhiều kiến thức ML hơn các chương khác. Nếu bạn không quen thuộc với chúng, tôi khuyên bạn nên tham gia một khóa học trực tuyến hoặc đọc một cuốn sách về thuật toán ML trước khi đọc chương này. Độc giả muốn ôn lại nhanh các khái niệm ML cơ bản có thể thấy phần 'Tổng quan ML cơ bản' trong kho lưu trữ GitHub của cuốn sách hữu ích.

## Phát triển và Huấn luyện Mô hình

Trong phần này, chúng ta sẽ thảo luận về các khía cạnh cần thiết để giúp bạn phát triển và huấn luyện mô hình của mình, bao gồm cách đánh giá các mô hình ML khác nhau cho vấn đề của bạn, tạo các tập hợp mô hình (ensembles of models), theo dõi và lập phiên bản thử nghiệm, và huấn luyện phân tán, điều cần thiết cho quy mô mà các mô hình ngày nay thường được huấn luyện. Chúng ta sẽ kết thúc phần này với chủ đề nâng cao hơn về AutoML - sử dụng ML để tự động chọn một mô hình tốt nhất cho vấn đề của bạn.

## Đánh giá các mô hình ML

Có nhiều giải pháp khả thi cho bất kỳ vấn đề nào. Với một nhiệm vụ có thể tận dụng ML trong giải pháp của nó, bạn có thể tự hỏi mình nên sử dụng thuật toán ML nào cho nó. Ví dụ, bạn có nên bắt đầu với hồi quy logistic, một thuật toán mà bạn đã quen thuộc? Hay bạn nên thử một mô hình mới lạ được cho là hiện đại nhất cho vấn đề của bạn? Một đồng nghiệp cấp cao hơn đã đề cập rằng cây tăng cường gradient (gradient-boosted trees) luôn hiệu quả với cô ấy cho nhiệm vụ này trong quá khứ – bạn có nên nghe lời khuyên của cô ấy không?

Nếu bạn có thời gian và sức mạnh tính toán không giới hạn, điều hợp lý nên làm là thử tất cả các giải pháp có thể và xem giải pháp nào tốt nhất cho bạn. Tuy nhiên, thời gian và sức mạnh tính toán là những nguồn lực hạn chế, và bạn phải có chiến lược về những mô hình bạn chọn.

Khi nói về các thuật toán ML, nhiều người nghĩ về các thuật toán ML cổ điển so với mạng nơ-ron. Có rất nhiều sự quan tâm và đưa tin của giới truyền thông về mạng nơ-ron, đặc biệt là học sâu, điều này dễ hiểu vì hầu hết các tiến bộ AI trong thập kỷ qua đều xảy ra do mạng nơ-ron trở nên lớn hơn và sâu hơn.

Những mối quan tâm và đưa tin này có thể tạo ấn tượng rằng học sâu đang thay thế các thuật toán ML cổ điển. Tuy nhiên, mặc dù học sâu đang tìm thấy nhiều trường hợp sử dụng trong môi trường sản xuất, các thuật toán ML cổ điển sẽ không biến mất. Nhiều hệ thống đề xuất vẫn dựa vào lọc cộng tác (collaborative filtering) và phân tích nhân tố ma trận (matrix factorization). Các thuật toán dựa trên cây, bao gồm cây tăng cường gradient, vẫn là nền tảng cho nhiều tác vụ phân loại với các yêu cầu độ trễ nghiêm ngặt.

Ngay cả trong các ứng dụng nơi mạng nơ-ron được triển khai, các thuật toán ML cổ điển vẫn được sử dụng song song. Ví dụ, mạng nơ-ron và cây quyết định có thể được sử dụng cùng nhau trong một tập hợp. Một mô hình phân cụm k-means có thể được sử dụng để trích xuất các đặc trưng để đưa vào mạng nơ-ron. Ngược lại, một mạng nơ-ron đã được huấn luyện trước (như BERT hoặc GPT-3) có thể được sử dụng để tạo ra các nhúng (embeddings) để đưa vào một mô hình hồi quy logistic.

Khi lựa chọn một mô hình cho vấn đề của bạn, điều quan trọng là không chỉ xem xét hiệu suất của mô hình, được đo bằng các chỉ số như độ chính xác (accuracy), điểm F1 (F1 score) và mất mát log (log loss), mà còn các thuộc tính khác của nó, chẳng hạn như lượng dữ liệu, tính toán và thời gian cần thiết để huấn luyện, độ trễ suy luận (inference latency) của nó và khả năng giải thích (interpretability). Ví dụ, một mô hình hồi quy logistic đơn giản có thể có độ chính xác thấp hơn so với một mạng nơ-ron phức tạp, nhưng nó yêu cầu ít dữ liệu được gắn nhãn hơn để bắt đầu, nó huấn luyện nhanh hơn nhiều, triển khai dễ dàng hơn nhiều và cũng dễ giải thích hơn nhiều lý do tại sao nó đưa ra những dự đoán nhất định.

So sánh các thuật toán ML nằm ngoài phạm vi của cuốn sách này. Cho dù một so sánh tốt đến đâu, nó sẽ trở nên lỗi thời ngay khi các thuật toán mới ra đời. Quay lại năm 2016, LSTM-RNNs rất thịnh hành và là xương sống của kiến trúc seq2seq (Sequence-to-Sequence) đã thúc đẩy nhiều tác vụ NLP từ dịch máy đến tóm tắt văn bản đến phân loại văn bản. Tuy nhiên, chỉ hai năm sau đó, kiến trúc hồi quy đã phần lớn được thay thế bằng kiến trúc transformer cho các tác vụ NLP.

Để hiểu các thuật toán khác nhau, cách tốt nhất là trang bị cho mình kiến thức ML cơ bản và chạy thử nghiệm với các thuật toán bạn quan tâm. Để cập nhật với rất nhiều kỹ thuật và mô hình ML mới, tôi thấy hữu ích khi theo dõi các xu hướng tại các hội nghị ML lớn như NeurIPS, ICLR và ICML, cũng như theo dõi các nhà nghiên cứu có công trình có tỷ lệ tín hiệu-nhiễu (signal-to-noise ratio) cao trên Twitter.

## Sáu lời khuyên để lựa chọn mô hình

Không đi vào chi tiết cụ thể của các thuật toán khác nhau, đây là sáu lời khuyên có thể giúp bạn quyết định nên làm việc với thuật toán ML nào tiếp theo.

**Tránh cái bẫy "hiện đại nhất".** Trong khi giúp các công ty cũng như những sinh viên mới tốt nghiệp bắt đầu với ML, tôi thường phải dành một lượng thời gian đáng kể để hướng họ tránh việc nhảy thẳng vào các mô hình hiện đại nhất. Tôi có thể hiểu tại sao mọi người lại muốn các mô hình hiện đại nhất. Nhiều người tin rằng những mô hình này sẽ là giải pháp tốt nhất cho vấn đề của họ – tại sao phải thử một giải pháp cũ nếu bạn tin rằng có một giải pháp mới hơn và vượt trội hơn tồn tại? Nhiều lãnh đạo doanh nghiệp cũng muốn sử dụng các mô hình hiện đại nhất vì họ muốn làm cho doanh nghiệp của mình trông có vẻ tiên tiến. Các nhà phát triển cũng có thể hào hứng hơn khi được thử nghiệm với các mô hình mới so với việc bị mắc kẹt với những điều cũ rích lặp đi lặp lại.

Các nhà nghiên cứu thường chỉ đánh giá các mô hình trong môi trường học thuật, có nghĩa là một mô hình được coi là hiện đại nhất thường có nghĩa là nó **hoạt động tốt hơn các mô hình hiện có trên một số tập dữ liệu tĩnh**. Nó không có nghĩa là mô hình này sẽ đủ nhanh hoặc đủ rẻ để bạn triển khai. Nó thậm chí không có nghĩa là mô hình này sẽ hoạt động tốt hơn các mô hình khác trên dữ liệu của bạn.

Mặc dù việc cập nhật các công nghệ mới và đánh giá chúng cho doanh nghiệp của bạn là rất cần thiết, điều quan trọng nhất cần làm khi giải quyết một vấn đề là tìm ra các giải pháp có thể giải quyết vấn đề đó. Nếu có một giải pháp có thể giải quyết vấn đề của bạn mà rẻ hơn và đơn giản hơn nhiều so với các mô hình hiện đại nhất, hãy sử dụng giải pháp đơn giản hơn.

**Bắt đầu với các mô hình đơn giản nhất.** Zen of Python tuyên bố rằng 'đơn giản tốt hơn phức tạp,' và nguyên tắc này cũng áp dụng cho ML. Sự đơn giản phục vụ ba mục đích. Thứ nhất, các mô hình đơn giản hơn dễ triển khai hơn, và việc triển khai mô hình của bạn sớm cho phép bạn xác nhận rằng đường dẫn dự đoán của bạn nhất quán với đường dẫn huấn luyện của bạn. Thứ hai, bắt đầu với một cái gì đó đơn giản và thêm các thành phần phức tạp hơn từng bước giúp dễ hiểu mô hình của bạn và gỡ lỗi nó. Thứ ba, mô hình đơn giản nhất đóng vai trò là một đường cơ sở để bạn có thể so sánh các mô hình phức tạp hơn của mình.

Các mô hình đơn giản nhất không phải lúc nào cũng giống như các mô hình ít tốn công sức nhất. Ví dụ, các mô hình BERT được huấn luyện trước rất phức tạp, nhưng chúng yêu cầu ít công sức để bắt đầu, đặc biệt nếu bạn sử dụng một triển khai sẵn có như trong Transformer của Hugging Face. Trong trường hợp này, việc sử dụng giải pháp phức tạp không phải là một ý tồi, vì cộng đồng xung quanh giải pháp này đã phát triển đủ để giúp bạn vượt qua mọi vấn đề bạn có thể gặp phải. Tuy nhiên, bạn vẫn có thể muốn thử nghiệm với các giải pháp đơn giản hơn để đảm bảo rằng BERT được huấn luyện trước thực sự tốt hơn các giải pháp đơn giản đó cho vấn đề của bạn. BERT được huấn luyện trước có thể tốn ít công sức để bắt đầu, nhưng có thể tốn nhiều công sức để cải thiện. Trong khi đó, nếu bạn bắt đầu với một mô hình đơn giản hơn, sẽ có rất nhiều chỗ để bạn cải thiện mô hình của mình.

**Tránh các thiên vị của con người trong việc lựa chọn mô hình.** Hãy tưởng tượng một kỹ sư trong nhóm của bạn được giao nhiệm vụ đánh giá mô hình nào tốt hơn cho vấn đề của bạn: cây tăng cường gradient hay mô hình BERT được huấn luyện trước. Sau hai tuần, kỹ sư này thông báo rằng mô hình BERT tốt nhất vượt trội hơn cây tăng cường gradient tốt nhất 5%. Nhóm của bạn quyết định chọn mô hình BERT được huấn luyện trước.

Tuy nhiên, vài tháng sau, một kỹ sư dày dặn kinh nghiệm gia nhập nhóm của bạn. Cô ấy quyết định xem xét lại cây tăng cường gradient và phát hiện ra rằng lần này, cây tăng cường gradient tốt nhất vượt trội hơn mô hình BERT được huấn luyện trước mà bạn hiện đang có trong môi trường sản xuất. Chuyện gì đã xảy ra?

Có rất nhiều thiên vị của con người trong việc đánh giá mô hình. Một phần của quá trình đánh giá kiến trúc ML là thử nghiệm với các đặc trưng khác nhau và các bộ siêu tham số khác nhau để tìm ra mô hình tốt nhất của kiến trúc đó. Nếu một kỹ sư hào hứng hơn về một kiến trúc, họ có thể sẽ dành nhiều thời gian hơn để thử nghiệm với nó, điều này có thể dẫn đến các mô hình hoạt động tốt hơn cho kiến trúc đó.

Khi so sánh các kiến trúc khác nhau, điều quan trọng là phải so sánh chúng trong các thiết lập tương đương. Nếu bạn chạy 100 thử nghiệm cho một kiến trúc, thì không công bằng khi chỉ chạy một vài thử nghiệm cho kiến trúc bạn đang đánh giá đối với nó. Bạn có thể cần chạy 100 thử nghiệm cho kiến trúc kia nữa.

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


## Đường cơ sở của con người

Trong nhiều trường hợp, mục tiêu của ML là tự động hóa những công việc mà lẽ ra con người phải làm, vì vậy việc biết mô hình của bạn hoạt động như thế nào so với các chuyên gia con người là rất hữu ích. Ví dụ, nếu bạn làm việc trên một hệ thống xe tự lái, điều quan trọng là phải đo lường tiến độ của hệ thống so với tài xế con người, bởi vì nếu không

bạn có thể sẽ không bao giờ thuyết phục được người dùng tin tưởng vào hệ thống này. Ngay cả khi hệ thống của bạn không nhằm mục đích thay thế chuyên gia con người mà chỉ để hỗ trợ họ cải thiện năng suất, thì việc biết hệ thống này sẽ hữu ích cho con người trong những trường hợp nào vẫn rất quan trọng.

Giải pháp hiện có

Trong nhiều trường hợp, các hệ thống ML được thiết kế để thay thế các giải pháp hiện có, có thể là logic nghiệp vụ với rất nhiều câu lệnh if/else hoặc các giải pháp của bên thứ ba. Điều quan trọng là phải so sánh mô hình mới của bạn với các giải pháp hiện có này. Mô hình ML của bạn không phải lúc nào cũng phải tốt hơn các giải pháp hiện có mới hữu ích. Một mô hình có hiệu suất kém hơn một chút vẫn có thể hữu ích nếu nó dễ sử dụng hoặc rẻ hơn nhiều.

Khi đánh giá một mô hình, điều quan trọng là phải phân biệt giữa 'một hệ thống tốt' và 'một hệ thống hữu ích'. Một hệ thống tốt không nhất thiết phải hữu ích, và một hệ thống kém không nhất thiết phải vô dụng. Một phương tiện tự lái có thể tốt nếu nó là một cải tiến đáng kể so với các hệ thống tự lái trước đây, nhưng nó có thể không hữu ích nếu nó không hoạt động ít nhất tốt bằng tài xế con người. Trong một số trường hợp, ngay cả khi một hệ thống ML lái xe tốt hơn một người bình thường, mọi người vẫn có thể không tin tưởng nó, điều này khiến nó không hữu ích. Mặt khác, một hệ thống dự đoán từ tiếp theo mà người dùng sẽ nhập trên điện thoại của họ có thể bị coi là kém nếu nó tệ hơn nhiều so với người bản xứ. Tuy nhiên, nó vẫn có thể hữu ích nếu các dự đoán của nó có thể giúp người dùng nhập nhanh hơn trong một số trường hợp.

## Phương pháp đánh giá

Trong môi trường học thuật, khi đánh giá các mô hình ML, mọi người có xu hướng tập trung vào các chỉ số hiệu suất của chúng. Tuy nhiên, trong môi trường sản xuất, chúng ta cũng muốn mô hình của mình phải mạnh mẽ, công bằng, được hiệu chỉnh và nhìn chung là có ý nghĩa. Chúng tôi sẽ giới thiệu một số phương pháp đánh giá giúp đo lường các đặc tính này của mô hình.

## Kiểm tra nhiễu loạn

Một nhóm sinh viên của tôi muốn xây dựng một ứng dụng để dự đoán liệu ai đó có mắc COVID-19 thông qua tiếng ho của họ hay không. Mô hình tốt nhất của họ hoạt động rất tốt trên dữ liệu huấn luyện, bao gồm các đoạn ho dài hai giây được thu thập bởi bệnh viện. Tuy nhiên, khi họ triển khai nó cho người dùng thực tế, các dự đoán của mô hình này gần như là ngẫu nhiên.

Một trong những lý do là tiếng ho của người dùng thực tế chứa nhiều tiếng ồn so với tiếng ho được thu thập trong bệnh viện. Các bản ghi của người dùng có thể chứa nhạc nền hoặc tiếng nói chuyện gần đó. Microphones họ sử dụng có chất lượng khác nhau. Họ có thể bắt đầu ghi âm tiếng ho ngay khi chức năng ghi âm được bật hoặc đợi một phần giây.

Lý tưởng nhất, các đầu vào được sử dụng để phát triển mô hình của bạn phải tương tự như các đầu vào mà mô hình của bạn sẽ phải làm việc trong môi trường sản xuất, nhưng điều này không thể thực hiện được trong nhiều trường hợp. Điều này

đặc biệt đúng khi việc thu thập dữ liệu tốn kém hoặc khó khăn và dữ liệu tốt nhất bạn có thể truy cập để huấn luyện vẫn rất khác so với dữ liệu thực tế của bạn. Các đầu vào mà mô hình của bạn phải làm việc trong môi trường sản xuất thường bị nhiễu loạn so với các đầu vào trong quá trình phát triển. 41 Mô hình hoạt động tốt nhất trên dữ liệu huấn luyện không nhất thiết là mô hình hoạt động tốt nhất trên dữ liệu nhiễu loạn.

Để có cảm nhận về mức độ hoạt động của mô hình với dữ liệu nhiễu loạn, bạn có thể thực hiện những thay đổi nhỏ đối với các tập dữ liệu thử nghiệm của mình để xem những thay đổi này ảnh hưởng đến hiệu suất của mô hình như thế nào. Đối với nhiệm vụ dự đoán liệu ai đó có mắc COVID-19 từ tiếng ho của họ hay không, bạn có thể ngẫu nhiên thêm một số tiếng ồn nền hoặc ngẫu nhiên cắt các đoạn thử nghiệm để mô phỏng sự biến động trong các bản ghi của người dùng. Bạn có thể muốn chọn mô hình hoạt động tốt nhất trên dữ liệu bị nhiễu loạn thay vì mô hình hoạt động tốt nhất trên dữ liệu sạch.

Mô hình của bạn càng nhạy cảm với tiếng ồn, việc duy trì nó càng khó khăn, vì nếu hành vi của người dùng chỉ thay đổi một chút, chẳng hạn như họ thay đổi điện thoại, hiệu suất của mô hình của bạn có thể suy giảm. Nó cũng làm cho mô hình của bạn dễ bị tấn công đối kháng.

## Kiểm tra bất biến

Một nghiên cứu của Berkeley phát hiện ra rằng từ năm 2008 đến 2015, 1,3 triệu người da đen và Latinh đủ điều kiện tín dụng đã bị từ chối đơn xin thế chấp vì chủng tộc của họ. 42 Khi các nhà nghiên cứu sử dụng thu nhập và điểm tín dụng của các đơn xin bị từ chối nhưng xóa các đặc điểm nhận dạng chủng tộc, các đơn xin đã được chấp nhận.

Một số thay đổi đối với đầu vào không nên dẫn đến thay đổi đầu ra. Trong trường hợp trên, những thay đổi đối với thông tin chủng tộc không nên ảnh hưởng đến kết quả thế chấp. Tương tự, những thay đổi đối với tên của người nộp đơn không nên ảnh hưởng đến kết quả sàng lọc hồ sơ của họ, cũng như giới tính của một người không nên ảnh hưởng đến mức lương họ nên được trả. Nếu những điều này xảy ra, có những thiên vị trong mô hình của bạn, điều này có thể khiến nó không thể sử dụng được bất kể hiệu suất của nó tốt đến đâu.

Để tránh những thiên vị này, một giải pháp là thực hiện quy trình tương tự đã giúp các nhà nghiên cứu Berkeley khám phá ra các thiên vị: giữ nguyên đầu vào nhưng thay đổi thông tin nhạy cảm để xem liệu đầu ra có thay đổi hay không. Tốt hơn, bạn nên loại trừ thông tin nhạy cảm khỏi các đặc trưng được sử dụng để huấn luyện mô hình ngay từ đầu. 43

41 Các ví dụ khác về dữ liệu nhiễu bao gồm hình ảnh với ánh sáng khác nhau hoặc văn bản có lỗi chính tả ngẫu nhiên hoặc sửa đổi văn bản có chủ ý như gõ 'long' thành 'loooooong.'

42 Khristopher J. Brooks, 'Disparity in Home Lending Costs Minorities Millions, Researchers Find,' CBS News, 15 tháng 11 năm 2019, https://oreil.ly/TMPVl.

43 Việc loại trừ thông tin nhạy cảm khỏi quy trình huấn luyện mô hình cũng có thể là bắt buộc theo luật.

## Kiểm tra kỳ vọng theo hướng

Tuy nhiên, một số thay đổi đối với đầu vào sẽ gây ra những thay đổi có thể dự đoán được trong đầu ra. Ví dụ, khi phát triển một mô hình để dự đoán giá nhà ở, việc giữ nguyên tất cả các đặc điểm nhưng tăng kích thước lô đất không nên làm giảm giá dự đoán, và việc giảm diện tích sử dụng không nên làm tăng giá. Nếu đầu ra thay đổi theo hướng ngược lại với dự kiến, mô hình của bạn có thể không học được điều đúng đắn và bạn cần phải điều tra thêm trước khi triển khai nó.

## Hiệu chỉnh mô hình

Hiệu chỉnh mô hình là một khái niệm tinh tế nhưng cực kỳ quan trọng cần nắm bắt. Hãy tưởng tượng rằng ai đó đưa ra dự đoán rằng một điều gì đó sẽ xảy ra với xác suất 70%. Dự đoán này có nghĩa là trong tất cả những lần dự đoán này được đưa ra, kết quả dự đoán khớp với kết quả thực tế 70% số lần. Nếu một mô hình dự đoán rằng đội A sẽ đánh bại đội B với xác suất 70%, và trong số 1.000 lần hai đội này thi đấu với nhau, đội A chỉ thắng 60% số lần, thì chúng ta nói rằng mô hình này chưa được hiệu chỉnh. Một mô hình được hiệu chỉnh sẽ dự đoán rằng đội A thắng với xác suất 60%.

Hiệu chỉnh mô hình thường bị các chuyên gia ML bỏ qua, nhưng nó là một trong những thuộc tính quan trọng nhất của bất kỳ hệ thống dự đoán nào. Trích lời Nate Silver trong cuốn sách *The Signal and the Noise* của ông, hiệu chỉnh là 'một trong những bài kiểm tra quan trọng nhất của một dự báo – tôi sẽ tranh luận rằng nó là bài kiểm tra quan trọng nhất.'

Chúng ta sẽ đi qua hai ví dụ để minh họa tại sao hiệu chỉnh mô hình lại quan trọng. Thứ nhất, hãy xem xét nhiệm vụ xây dựng một hệ thống gợi ý để gợi ý những bộ phim mà người dùng có thể sẽ xem tiếp theo. Giả sử người dùng A xem phim lãng mạn 80% thời gian và phim hài 20% thời gian. Nếu hệ thống gợi ý của bạn chỉ hiển thị chính xác những bộ phim mà A có khả năng xem nhất, các gợi ý sẽ chỉ bao gồm phim lãng mạn vì A có nhiều khả năng xem phim lãng mạn hơn bất kỳ loại phim nào khác. Bạn có thể muốn một hệ thống được hiệu chỉnh tốt hơn mà các gợi ý của nó mang tính đại diện cho thói quen xem thực tế của người dùng. Trong trường hợp này, chúng nên bao gồm 80% phim lãng mạn và 20% phim hài. 44

Thứ hai, hãy xem xét nhiệm vụ xây dựng một mô hình để dự đoán khả năng người dùng sẽ nhấp vào một quảng cáo là bao nhiêu. Để đơn giản, hãy tưởng tượng rằng chỉ có hai quảng cáo, quảng cáo A và quảng cáo B. Mô hình của bạn dự đoán rằng người dùng này sẽ nhấp vào quảng cáo A với xác suất 10% và vào quảng cáo B với xác suất 8%. Bạn không cần mô hình của mình phải được hiệu chỉnh để xếp hạng quảng cáo A cao hơn quảng cáo B. Tuy nhiên, nếu bạn muốn dự đoán số lượt nhấp mà quảng cáo của bạn sẽ nhận được, bạn sẽ cần mô hình của mình phải được hiệu chỉnh. Nếu mô hình của bạn dự đoán rằng người dùng sẽ nhấp vào quảng cáo A với xác suất 10% nhưng trên thực tế quảng cáo đó chỉ được nhấp vào

44 Để biết thêm thông tin về các gợi ý được hiệu chỉnh, hãy xem bài báo 'Calibrated Recommendations' của Harald Steck vào năm 2018 dựa trên công việc của ông tại Netflix.

5% số lần, số lượt nhấp ước tính của bạn sẽ bị sai lệch rất nhiều. Nếu bạn có một mô hình khác đưa ra xếp hạng tương tự nhưng được hiệu chỉnh tốt hơn, bạn có thể muốn xem xét mô hình được hiệu chỉnh tốt hơn.

Để đo lường hiệu chỉnh của mô hình, một phương pháp đơn giản là đếm: bạn đếm số lần mô hình của bạn xuất ra xác suất X và tần suất Y của dự đoán đó trở thành sự thật, và vẽ đồ thị X so với Y. Đồ thị cho một mô hình được hiệu chỉnh hoàn hảo sẽ có X bằng Y tại tất cả các điểm dữ liệu. Trong scikit-learn, bạn có thể vẽ đường cong hiệu chỉnh của một bộ phân loại nhị phân bằng phương thức `sklearn.calibration.calibration_curve`, như được hiển thị trong Hình 6-11.

Hình 6-11. Các đường cong hiệu chỉnh của các mô hình khác nhau trên một tác vụ thử nghiệm. Mô hình hồi quy logistic là mô hình được hiệu chỉnh tốt nhất vì nó trực tiếp tối ưu hóa hàm mất logistic. Nguồn: scikit-learn

![Image](output_content/DMLS_artifacts/image_000063_2f4f67ff6218353102fd07ff22cb87b09287ebac798c2ecd17d8f12fab17ffc1.png)

Để hiệu chỉnh mô hình của bạn, một phương pháp phổ biến là Platt scaling, được triển khai trong scikit-learn bằng `sklearn.calibration.CalibratedClassifierCV`. Một triển khai mã nguồn mở tốt khác của Geoff Pleiss có thể được tìm thấy trên GitHub. Đối với độc giả muốn tìm hiểu thêm về tầm quan trọng của hiệu chỉnh mô hình và cách hiệu chỉnh mạng thần kinh, Lee Richardson và Taylor Pospisil có một bài đăng blog xuất sắc dựa trên công việc của họ tại Google.

## Đo lường độ tin cậy

Đo lường độ tin cậy có thể được coi là một cách để suy nghĩ về ngưỡng hữu ích cho từng dự đoán riêng lẻ. Việc hiển thị bừa bãi tất cả các dự đoán của mô hình cho người dùng, ngay cả những dự đoán mà mô hình không chắc chắn, tốt nhất có thể gây khó chịu và khiến người dùng mất lòng tin vào hệ thống, chẳng hạn như một hệ thống phát hiện hoạt động trên đồng hồ thông minh của bạn nghĩ rằng bạn đang chạy mặc dù bạn chỉ đi bộ hơi nhanh. Tệ nhất, nó có thể gây ra những hậu quả thảm khốc, chẳng hạn như một thuật toán cảnh sát dự đoán gắn cờ một người vô tội là một tội phạm tiềm năng.

Nếu bạn chỉ muốn hiển thị những dự đoán mà mô hình của bạn chắc chắn, làm thế nào để bạn đo lường sự chắc chắn đó? Ngưỡng chắc chắn nào thì các dự đoán nên được hiển thị? Bạn muốn làm gì với những dự đoán dưới ngưỡng đó – loại bỏ chúng, nhờ con người can thiệp, hay yêu cầu thêm thông tin từ người dùng?

Trong khi hầu hết các chỉ số khác đo lường hiệu suất của hệ thống trung bình, đo lường độ tin cậy là một chỉ số cho từng mẫu riêng lẻ. Đo lường cấp hệ thống hữu ích để có được cảm nhận về hiệu suất tổng thể, nhưng các chỉ số cấp mẫu rất quan trọng khi bạn quan tâm đến hiệu suất của hệ thống trên từng mẫu.

## Đánh giá dựa trên phân khúc

Phân khúc có nghĩa là chia dữ liệu của bạn thành các tập con và xem xét hiệu suất của mô hình trên từng tập con một cách riêng biệt. Một sai lầm phổ biến mà tôi đã thấy ở nhiều công ty là họ quá tập trung vào các chỉ số tổng thể thô như F1 tổng thể hoặc độ chính xác trên toàn bộ dữ liệu và không đủ vào các chỉ số dựa trên phân khúc. Điều này có thể dẫn đến hai vấn đề.

Một là mô hình của họ hoạt động khác nhau trên các phân khúc dữ liệu khác nhau trong khi mô hình nên hoạt động như nhau. Ví dụ, dữ liệu của họ có hai nhóm con, một nhóm đa số và một nhóm thiểu số, và nhóm đa số chiếm 90% dữ liệu:

-   Mô hình A đạt độ chính xác 98% trên nhóm đa số nhưng chỉ 80% trên nhóm thiểu số, điều này có nghĩa là độ chính xác tổng thể của nó là 96,2%.
-   Mô hình B đạt độ chính xác 95% trên nhóm đa số và 95% trên nhóm thiểu số, điều này có nghĩa là độ chính xác tổng thể của nó là 95%.

Hai mô hình này được so sánh trong Bảng 6-3. Bạn sẽ chọn mô hình nào?

Bảng 6-3. Hiệu suất của hai mô hình trên các nhóm con đa số và thiểu số

|         | Độ chính xác nhóm đa số | Độ chính xác nhóm thiểu số | Độ chính xác tổng thể |
|---------|---------------------|---------------------|--------------------|
| Mô hình A | 98%                 | 80%                 | 96,2%              |
| Mô hình B | 95%                 | 95%                 | 95%                |

Nếu một công ty chỉ tập trung vào các chỉ số tổng thể, họ có thể chọn mô hình A. Họ có thể rất hài lòng với độ chính xác cao của mô hình này cho đến một ngày, người dùng cuối của họ phát hiện ra rằng mô hình này có thành kiến ​​chống lại nhóm thiểu số vì nhóm thiểu số tình cờ tương ứng với một nhóm nhân khẩu học bị đại diện dưới mức. 45 Việc tập trung vào hiệu suất tổng thể không chỉ gây hại vì khả năng bị công chúng phản đối, mà còn vì nó khiến công ty không nhìn thấy những tiềm năng cải thiện mô hình lớn. Nếu công ty nhìn thấy hiệu suất dựa trên phân khúc của hai mô hình, họ có thể theo các chiến lược khác nhau. Ví dụ, họ có thể quyết định cải thiện hiệu suất của mô hình A trên nhóm thiểu số, điều này dẫn đến việc cải thiện hiệu suất tổng thể của mô hình này. Hoặc họ có thể giữ nguyên cả hai mô hình nhưng giờ đây có thêm thông tin để đưa ra quyết định tốt hơn về việc triển khai mô hình nào.

Một vấn đề khác là mô hình của họ hoạt động như nhau trên các phân khúc dữ liệu khác nhau khi mô hình nên hoạt động khác nhau. Một số tập con dữ liệu quan trọng hơn. Ví dụ, khi bạn xây dựng một mô hình dự đoán tỷ lệ rời bỏ của người dùng (dự đoán khi nào người dùng sẽ hủy đăng ký hoặc dịch vụ), người dùng trả phí quan trọng hơn người dùng không trả phí. Tập trung vào hiệu suất tổng thể của mô hình có thể làm giảm hiệu suất của nó trên các phân khúc quan trọng này.

Một lý do hấp dẫn và dường như phản trực giác tại sao đánh giá dựa trên phân khúc lại quan trọng là nghịch lý Simpson, một hiện tượng mà một xu hướng xuất hiện trong một số nhóm dữ liệu nhưng lại biến mất hoặc đảo ngược khi các nhóm được kết hợp. Điều này có nghĩa là mô hình B có thể hoạt động tốt hơn mô hình A trên tất cả dữ liệu tổng hợp, nhưng mô hình A lại hoạt động tốt hơn mô hình B trên từng nhóm con riêng biệt. Hãy xem xét hiệu suất của mô hình A và mô hình B trên nhóm A và nhóm B như được hiển thị trong Bảng 6-4. Mô hình A vượt trội hơn mô hình B cho cả nhóm A và B, nhưng khi kết hợp lại, mô hình B lại vượt trội hơn mô hình A.

Bảng 6-4. Một ví dụ về nghịch lý Simpson a

|         | Nhóm A        | Nhóm B        | Tổng thể      |
|---------|---------------|---------------|---------------|
| Mô hình A | 93% (81/87)   | 73% (192/263) | 78% (273/350) |
| Mô hình B | 87% (234/270) | 69% (55/80)   | 83% (289/350) |

a Số liệu từ nghiên cứu điều trị sỏi thận của Charig et al. năm 1986: C. R. Charig, D. R. Webb, S. R. Payne, và J. E. Wickham, 'Comparison of Treatment of Renal Calculi by Open Surgery, Percutaneous Nephrolithotomy, and Extracorporeal Shockwave Lithotripsy,' British Medical Journal (Clinical Research Edition) 292, no. 6524 (tháng 3 năm 1986): 879-82, https://oreil.ly/X8oWr.

45 Maggie Zhang, 'Google Photos Tags Two African-Americans As Gorillas Through Facial Recognition Software,' Forbes, 1 tháng 7 năm 2015, https://oreil.ly/VYG2j.

Nghịch lý Simpson phổ biến hơn bạn nghĩ. Năm 1973, thống kê tuyển sinh sau đại học của Berkeley cho thấy tỷ lệ nhập học của nam giới cao hơn nhiều so với nữ giới, điều này khiến mọi người nghi ngờ có sự thiên vị chống lại phụ nữ. Tuy nhiên, khi xem xét kỹ hơn từng khoa, người ta thấy rằng tỷ lệ nhập học của nữ giới thực tế cao hơn nam giới ở bốn trong sáu khoa, 46 như thể hiện trong Bảng 6-5.

Bảng 6-5. Dữ liệu tuyển sinh sau đại học của Berkeley năm 1973 a

| Khoa         | Tổng số ứng viên | Được nhận | Ứng viên nam | Được nhận | Ứng viên nữ | Được nhận |
|--------------|------------------|------------|------------------|------------|--------------------|------------|
| A            | 933              | 64%        | 825              | 62%        | 108                | 82%        |
| B            | 585              | 63%        | 560              | 63%        | 25                 | 68%        |
| C            | 918              | 35%        | 325              | 37%        | 593                | 34%        |
| D            | 792              | 34%        | 417              | 33%        | 375                | 35%        |
| E            | 584              | 25%        | 191              | 28%        | 393                | 24%        |
| F            | 714              | 6%         | 373              | 6%         | 341                | 7%         |
| Tổng cộng    | 12.763           | 41%        | 8.442            | 44%        | 4.321              | 35%        |

a Dữ liệu từ Bickel et al. (1975)

Bất kể bạn có thực sự gặp phải nghịch lý này hay không, điểm mấu chốt ở đây là việc tổng hợp có thể che giấu và mâu thuẫn với các tình huống thực tế. Để đưa ra các quyết định sáng suốt về việc chọn mô hình nào, chúng ta cần tính đến hiệu suất của nó không chỉ trên toàn bộ dữ liệu, mà còn trên từng phân khúc riêng lẻ. Đánh giá dựa trên phân khúc có thể cung cấp cho bạn những hiểu biết sâu sắc để cải thiện hiệu suất mô hình của bạn cả tổng thể và trên dữ liệu quan trọng, đồng thời giúp phát hiện các thiên vị tiềm ẩn. Nó cũng có thể giúp tiết lộ các vấn đề không liên quan đến ML. Có lần, nhóm của chúng tôi phát hiện ra rằng mô hình của chúng tôi hoạt động rất tốt tổng thể nhưng lại rất kém trên lưu lượng truy cập từ người dùng di động. Sau khi điều tra, chúng tôi nhận ra rằng đó là do một nút bị ẩn một nửa trên màn hình nhỏ (ví dụ: màn hình điện thoại).

Ngay cả khi bạn không nghĩ rằng các phân khúc quan trọng, việc hiểu cách mô hình của bạn hoạt động một cách chi tiết hơn có thể mang lại cho bạn sự tự tin vào mô hình của mình để thuyết phục các bên liên quan khác, như sếp hoặc khách hàng của bạn, tin tưởng vào các mô hình ML của bạn.

Để theo dõi hiệu suất của mô hình trên các phân khúc quan trọng, trước tiên bạn cần biết các phân khúc quan trọng của mình là gì. Bạn có thể tự hỏi làm thế nào để khám phá các phân khúc quan trọng trong dữ liệu của mình. Việc phân khúc, thật không may, vẫn mang tính nghệ thuật nhiều hơn khoa học, đòi hỏi sự khám phá và phân tích dữ liệu chuyên sâu. Dưới đây là ba phương pháp chính:

46 P. J. Bickel, E. A. Hammel, and J. W. O'Connell, 'Sex Bias in Graduate Admissions: Data from Berkeley,' Science 187 (1975): 398-404, https://oreil.ly/TeR7E.

Dựa trên kinh nghiệm

Phân khúc dữ liệu của bạn bằng cách sử dụng kiến thức miền mà bạn có về dữ liệu và nhiệm vụ đang thực hiện. Ví dụ, khi làm việc với lưu lượng truy cập web, bạn có thể muốn phân khúc dữ liệu của mình theo các chiều như di động so với máy tính để bàn, loại trình duyệt và vị trí. Người dùng di động có thể có hành vi rất khác so với người dùng máy tính để bàn. Tương tự, người dùng internet ở các vị trí địa lý khác nhau có thể có những kỳ vọng khác nhau về giao diện của một trang web. 47

Phân tích lỗi

Kiểm tra thủ công các ví dụ bị phân loại sai và tìm ra các mẫu trong số chúng. Chúng tôi đã phát hiện ra vấn đề của mô hình với người dùng di động khi chúng tôi thấy rằng hầu hết các ví dụ bị phân loại sai đều đến từ người dùng di động.

Bộ tìm phân khúc

Đã có nghiên cứu để hệ thống hóa quy trình tìm kiếm các phân khúc, bao gồm 'Slice Finder: Automated Data Slicing for Model Validation' của Chung et al. vào năm 2019 và được đề cập trong 'Subgroup Discovery Algorithms: A Survey and Empirical Evaluation' của Sumyea Helal (2016). Quy trình thường bắt đầu bằng việc tạo ra các ứng viên phân khúc bằng các thuật toán như tìm kiếm chùm, phân cụm hoặc cây quyết định, sau đó loại bỏ các ứng viên phân khúc rõ ràng là không tốt, và sau đó xếp hạng các ứng viên còn lại.

Hãy nhớ rằng một khi bạn đã khám phá ra các phân khúc quan trọng này, bạn sẽ cần đủ dữ liệu được gắn nhãn chính xác cho mỗi phân khúc này để đánh giá. Chất lượng đánh giá của bạn chỉ tốt bằng chất lượng dữ liệu đánh giá của bạn.

## Tóm tắt

Trong chương này, chúng ta đã đề cập đến phần thuật toán ML của các hệ thống ML, mà nhiều chuyên gia ML coi là phần thú vị nhất của vòng đời dự án ML. Với các mô hình ban đầu, chúng ta có thể biến tất cả công sức của mình trong kỹ thuật dữ liệu và đặc trưng thành hiện thực (dưới dạng các dự đoán), và cuối cùng có thể đánh giá giả thuyết của mình (nghĩa là chúng ta có thể dự đoán đầu ra dựa trên đầu vào).

Chúng ta bắt đầu với cách chọn các mô hình ML phù hợp nhất cho các nhiệm vụ của mình. Thay vì đi sâu vào ưu và nhược điểm của từng kiến trúc mô hình riêng lẻ – điều này là một nỗ lực vô ích do sự gia tăng của các mô hình hiện có – chương này đã phác thảo các khía cạnh bạn cần xem xét để đưa ra quyết định sáng suốt về mô hình nào là tốt nhất cho các mục tiêu, ràng buộc và yêu cầu của bạn.

47 Đối với độc giả quan tâm đến việc tìm hiểu thêm về thiết kế UX trên các nền văn hóa, Jenny Shen có một bài viết tuyệt vời.

Chúng tôi sau đó tiếp tục đề cập đến các khía cạnh khác nhau của phát triển mô hình. Chúng tôi đã đề cập không chỉ các mô hình riêng lẻ mà còn cả các tập hợp mô hình, một kỹ thuật được sử dụng rộng rãi trong các cuộc thi và nghiên cứu kiểu bảng xếp hạng.

Trong giai đoạn phát triển mô hình, bạn có thể thử nghiệm với nhiều mô hình khác nhau. Việc theo dõi và quản lý phiên bản chuyên sâu của nhiều thử nghiệm của bạn thường được đồng ý là quan trọng, nhưng nhiều kỹ sư ML vẫn bỏ qua nó vì làm điều đó có thể cảm thấy như một việc vặt. Do đó, việc có các công cụ và cơ sở hạ tầng phù hợp để tự động hóa quy trình theo dõi và quản lý phiên bản là rất cần thiết. Chúng ta sẽ đề cập đến các công cụ và cơ sở hạ tầng cho sản xuất ML trong Chương 10.

Khi các mô hình ngày nay ngày càng lớn hơn và tiêu thụ nhiều dữ liệu hơn, huấn luyện phân tán đang trở thành một kỹ năng thiết yếu đối với các nhà phát triển mô hình ML, và chúng tôi đã thảo luận về các kỹ thuật song song bao gồm song song dữ liệu, song song mô hình và song song đường ống. Làm cho mô hình của bạn hoạt động trên một hệ thống phân tán lớn, như hệ thống chạy các mô hình với hàng trăm triệu, nếu không phải hàng tỷ, tham số, có thể là một thách thức và đòi hỏi chuyên môn kỹ thuật hệ thống chuyên biệt.

Chúng tôi kết thúc chương bằng cách trình bày cách đánh giá các mô hình của bạn để chọn mô hình tốt nhất để triển khai. Các chỉ số đánh giá không có nhiều ý nghĩa trừ khi bạn có một đường cơ sở để so sánh, và chúng tôi đã đề cập đến các loại đường cơ sở khác nhau mà bạn có thể muốn xem xét để đánh giá. Chúng tôi cũng đã đề cập đến một loạt các kỹ thuật đánh giá cần thiết để kiểm tra tính hợp lý của mô hình của bạn trước khi đánh giá thêm mô hình của bạn trong môi trường sản xuất.

Thông thường, dù cho việc đánh giá ngoại tuyến một mô hình có tốt đến đâu, bạn vẫn không thể chắc chắn về hiệu suất của mô hình đó trong môi trường sản xuất cho đến khi mô hình đó được triển khai. Trong chương tiếp theo, chúng ta sẽ xem xét cách triển khai một mô hình.

<div class="page-break"></div>

## CHƯƠNG 7 Triển khai mô hình và dịch vụ dự đoán

Trong các Chương 4 đến 6, chúng ta đã thảo luận về các cân nhắc để phát triển một mô hình ML, từ việc tạo dữ liệu huấn luyện, trích xuất đặc trưng và phát triển mô hình đến việc xây dựng các chỉ số để đánh giá mô hình này. Những cân nhắc này cấu thành logic của mô hình – các hướng dẫn về cách đi từ dữ liệu thô đến một mô hình ML, như được thể hiện trong Hình 7-1. Phát triển logic này đòi hỏi cả kiến thức ML và chuyên môn về lĩnh vực. Ở nhiều công ty, đây là phần của quy trình được thực hiện bởi các nhóm ML hoặc khoa học dữ liệu.

Hình 7-1. Các khía cạnh khác nhau tạo nên logic mô hình ML

![Image](output_content/DMLS_artifacts/image_000064_8866580a53b693c6fc8d9b7f533029265f32684b455f9e05532dfbb4edb8ef88.png)

Trong chương này, chúng ta sẽ thảo luận về một phần khác trong quy trình lặp lại: triển khai mô hình của bạn. 'Triển khai' là một thuật ngữ lỏng lẻo thường có nghĩa là làm cho mô hình của bạn chạy và có thể truy cập được. Trong quá trình phát triển mô hình, mô hình của bạn thường chạy trong một

môi trường phát triển. 1 Để được triển khai, mô hình của bạn sẽ phải rời khỏi môi trường phát triển. Mô hình của bạn có thể được triển khai đến môi trường thử nghiệm để kiểm tra hoặc đến môi trường sản xuất để người dùng cuối sử dụng. Trong chương này, chúng tôi tập trung vào việc triển khai mô hình đến môi trường sản xuất.

Trước khi chúng ta đi tiếp, tôi muốn nhấn mạnh rằng sản xuất là một dải phổ. Đối với một số nhóm, sản xuất có nghĩa là tạo ra các biểu đồ đẹp trong sổ tay để trình bày cho nhóm kinh doanh. Đối với các nhóm khác, sản xuất có nghĩa là giữ cho các mô hình của bạn luôn hoạt động cho hàng triệu người dùng mỗi ngày. Nếu công việc của bạn nằm trong trường hợp đầu tiên, môi trường sản xuất của bạn tương tự như môi trường phát triển, và chương này ít liên quan đến bạn. Nếu công việc của bạn gần với trường hợp thứ hai hơn, hãy đọc tiếp.

Tôi từng đọc ở đâu đó trên internet: triển khai rất dễ nếu bạn bỏ qua tất cả những phần khó. Nếu bạn muốn triển khai một mô hình để bạn bè chơi, tất cả những gì bạn phải làm là gói hàm dự đoán của bạn trong một điểm cuối yêu cầu POST bằng Flask hoặc FastAPI, đặt các phụ thuộc mà hàm dự đoán này cần để chạy vào một container, 2 và đẩy mô hình của bạn và container liên quan của nó lên một dịch vụ đám mây như AWS hoặc GCP để hiển thị điểm cuối:

```
# Example of how to use FastAPI to turn your predict function # into a POST endpoint @app.route('/predict', methods=['POST']) def predict(): X = request.get_json()['X'] y = MODEL.predict(X).tolist() return json.dumps({'y': y}), 200
```

Bạn có thể sử dụng điểm cuối được hiển thị này cho các ứng dụng hạ nguồn: ví dụ, khi một ứng dụng nhận được yêu cầu dự đoán từ người dùng, yêu cầu này được gửi đến điểm cuối được hiển thị, điểm cuối này trả về một dự đoán. Nếu bạn quen thuộc với các công cụ cần thiết, bạn có thể có một triển khai chức năng trong một giờ. Các sinh viên của tôi, sau một khóa học 10 tuần, đều có thể triển khai một ứng dụng ML làm dự án cuối cùng của họ mặc dù ít người có kinh nghiệm triển khai trước đây. 3

Những phần khó bao gồm việc làm cho mô hình của bạn có sẵn cho hàng triệu người dùng với độ trễ tính bằng mili giây và thời gian hoạt động 99%, thiết lập cơ sở hạ tầng để người phù hợp có thể được thông báo ngay lập tức khi có sự cố, tìm ra lỗi gì, và triển khai các bản cập nhật một cách liền mạch để khắc phục lỗi đó.

1 Chúng ta sẽ đề cập chi tiết môi trường phát triển trong Chương 10.

2 Chúng ta sẽ tìm hiểu sâu hơn về các container trong Chương 9.

3 CS 329S: Thiết kế hệ thống học máy tại Stanford; bạn có thể xem các bản demo dự án trên YouTube.

|

Ở nhiều công ty, trách nhiệm triển khai mô hình thuộc về chính những người đã phát triển các mô hình đó. Ở nhiều công ty khác, một khi mô hình đã sẵn sàng để triển khai, nó sẽ được xuất ra và bàn giao cho một nhóm khác để triển khai. Tuy nhiên, sự phân tách trách nhiệm này có thể gây ra chi phí giao tiếp cao giữa các nhóm và làm chậm quá trình cập nhật mô hình của bạn. Nó cũng có thể gây khó khăn cho việc gỡ lỗi nếu có sự cố. Chúng ta sẽ thảo luận thêm về cấu trúc nhóm trong Chương 11.

![Image](output_content/DMLS_artifacts/image_000065_c9d83111a5913311a1b9128aca37cc4ad6ea2ba62beebaded4d3a78ebf639023.png)

Xuất mô hình có nghĩa là chuyển đổi mô hình này sang một định dạng có thể được sử dụng bởi một ứng dụng khác. Một số người gọi quá trình này là 'tuần tự hóa'. 4 Có hai phần của mô hình mà bạn có thể xuất: định nghĩa mô hình và giá trị tham số của mô hình. Định nghĩa mô hình xác định cấu trúc của mô hình của bạn, chẳng hạn như có bao nhiêu lớp ẩn và bao nhiêu đơn vị trong mỗi lớp. Các giá trị tham số cung cấp các giá trị cho các đơn vị và lớp này. Thông thường, hai phần này được xuất cùng nhau.

Trong TensorFlow 2, bạn có thể sử dụng `tf.keras.Model.save()` để xuất mô hình của mình sang định dạng SavedModel của TensorFlow. Trong PyTorch, bạn có thể sử dụng `torch.onnx.export()` để xuất mô hình của mình sang định dạng ONNX.

Bất kể công việc của bạn có liên quan đến việc triển khai mô hình ML hay không, việc nhận thức về cách các mô hình của bạn được sử dụng có thể giúp bạn hiểu được các ràng buộc của chúng và giúp bạn điều chỉnh chúng theo mục đích của chúng.

Trong chương này, chúng ta sẽ bắt đầu với một số lầm tưởng phổ biến về triển khai ML mà tôi thường nghe từ những người chưa từng triển khai mô hình ML. Sau đó, chúng ta sẽ thảo luận về hai cách chính mà mô hình tạo và cung cấp các dự đoán cho người dùng: dự đoán trực tuyến (online prediction) và dự đoán theo lô (batch prediction). Quá trình tạo dự đoán được gọi là suy luận (inference).

Chúng ta sẽ tiếp tục với việc tính toán để tạo dự đoán nên được thực hiện ở đâu: trên thiết bị (còn được gọi là biên) và đám mây. Cách mô hình cung cấp và tính toán các dự đoán ảnh hưởng đến cách nó nên được thiết kế, cơ sở hạ tầng mà nó yêu cầu và hành vi mà người dùng gặp phải.

4 Xem thảo luận về 'tuần tự hóa dữ liệu' trong phần 'Định dạng dữ liệu' ở trang 53.

Nếu bạn xuất thân từ môi trường học thuật, một số chủ đề được thảo luận trong chương này có thể nằm ngoài vùng thoải mái của bạn. Nếu một thuật ngữ không quen thuộc xuất hiện, hãy dành một chút thời gian để tìm hiểu. Nếu một phần trở nên quá dày đặc, đừng ngần ngại bỏ qua. Chương này được sắp xếp theo mô-đun, vì vậy việc bỏ qua một phần không nên ảnh hưởng đến sự hiểu biết của bạn về một phần khác.

## Những lầm tưởng về triển khai học máy

Như đã thảo luận trong Chương 1, việc triển khai một mô hình ML có thể rất khác so với việc triển khai một chương trình phần mềm truyền thống. Sự khác biệt này có thể khiến những người chưa từng triển khai mô hình trước đây hoặc sợ hãi quá trình này hoặc đánh giá thấp thời gian và công sức cần thiết. Trong phần này, chúng ta sẽ làm sáng tỏ một số lầm tưởng phổ biến về quá trình triển khai, điều này hy vọng sẽ giúp bạn có một tâm lý tốt để bắt đầu quá trình. Phần này sẽ hữu ích nhất cho những người có ít hoặc không có kinh nghiệm triển khai.

## Lầm tưởng 1: Bạn chỉ triển khai một hoặc hai mô hình ML cùng một lúc

Khi làm các dự án học thuật, tôi được khuyên nên chọn một vấn đề nhỏ để tập trung vào, điều này thường dẫn đến một mô hình duy nhất. Nhiều người từ môi trường học thuật mà tôi đã nói chuyện cũng có xu hướng nghĩ về sản xuất ML trong bối cảnh một mô hình duy nhất. Do đó, cơ sở hạ tầng mà họ hình dung không hoạt động cho các ứng dụng thực tế, bởi vì nó chỉ có thể hỗ trợ một hoặc hai mô hình.

Trên thực tế, các công ty có rất nhiều mô hình ML. Một ứng dụng có thể có nhiều tính năng khác nhau, và mỗi tính năng có thể yêu cầu mô hình riêng của nó. Hãy xem xét một ứng dụng gọi xe như Uber. Nó cần một mô hình để dự đoán từng yếu tố sau: nhu cầu đi xe, sự sẵn có của tài xế, thời gian đến dự kiến, giá động, giao dịch gian lận, tỷ lệ rời bỏ khách hàng, và nhiều hơn nữa. Ngoài ra, nếu ứng dụng này hoạt động ở 20 quốc gia, cho đến khi bạn có thể có các mô hình tổng quát trên các hồ sơ người dùng, văn hóa và ngôn ngữ khác nhau, mỗi quốc gia sẽ cần bộ mô hình riêng của nó. Vì vậy, với 20 quốc gia và 10 mô hình cho mỗi quốc gia, bạn đã có 200 mô hình. Hình 7-2 cho thấy một loạt các nhiệm vụ tận dụng ML tại Netflix.

Hình 7-2. Các nhiệm vụ khác nhau tận dụng ML tại Netflix. Nguồn: Ville Tuulos 5

![Image](output_content/DMLS_artifacts/image_000066_ab7f5458f376401fafd8abc3c282bb6a54e8041b56a2ab5cd0d02977ecc22b46.png)

Thực tế, Uber có hàng ngàn mô hình đang hoạt động. 6 Bất cứ lúc nào, Google có hàng ngàn mô hình đang huấn luyện đồng thời với hàng trăm tỷ tham số. 7 Booking.com có hơn 150 mô hình. 8 Một nghiên cứu năm 2021 của Algorithmia cho thấy rằng trong số các tổ chức có hơn 25.000 nhân viên, 41% có hơn 100 mô hình đang hoạt động. 9

## Lầm tưởng 2: Nếu chúng ta không làm gì, hiệu suất mô hình vẫn giữ nguyên

Phần mềm không lão hóa như rượu vang hảo hạng. Nó lão hóa kém. Hiện tượng mà một chương trình phần mềm suy giảm theo thời gian ngay cả khi dường như không có gì thay đổi được gọi là 'phần mềm mục nát' hoặc 'hỏng bit'.

5 Ville Tuulos, 'Human-Centric Machine Learning Infrastructure @Netflix,' InfoQ, 2018, video, 49:11, https://oreil.ly/j4Hfx.

6 Wayne Cunningham, 'Science at Uber: Powering Machine Learning at Uber,' Uber Engineering Blog, 10 tháng 9 năm 2019, https://oreil.ly/WfaCF.

7 Daniel Papasian và Todd Underwood, 'OpML '20—How ML Breaks: A Decade of Outages for One Large ML Pipeline,' Google, 2020, video, 19:06, https://oreil.ly/HjQm0.

8 Lucas Bernardi, Themistoklis Mavridis, và Pablo Estevez, '150 Successful Machine Learning Models: 6 Lessons Learned at Booking.com,' KDD '19: Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining (tháng 7 năm 2019): 1743–51, https://oreil.ly/Ea1Ke.

9 '2021 Enterprise Trends in Machine Learning,' Algorithmia, https://oreil.ly/9kdcw.

|

Các hệ thống ML không miễn nhiễm với điều đó. Hơn nữa, các hệ thống ML còn phải chịu đựng cái gọi là sự thay đổi phân phối dữ liệu (data distribution shifts), khi phân phối dữ liệu mà mô hình của bạn gặp phải trong môi trường sản xuất khác với phân phối dữ liệu mà nó đã được huấn luyện. 10 Do đó, một mô hình ML có xu hướng hoạt động tốt nhất ngay sau khi huấn luyện và suy giảm theo thời gian.

## Lầm tưởng 3: Bạn sẽ không cần cập nhật mô hình của mình nhiều đến vậy

Mọi người có xu hướng hỏi tôi: 'Tôi nên cập nhật mô hình của mình bao lâu một lần?' Đó là câu hỏi sai. Câu hỏi đúng phải là: 'Tôi có thể cập nhật mô hình của mình bao lâu một lần?'

Vì hiệu suất của mô hình suy giảm theo thời gian, chúng ta muốn cập nhật nó càng nhanh càng tốt. Đây là một lĩnh vực của ML mà chúng ta nên học hỏi từ các phương pháp hay nhất hiện có của DevOps. Ngay từ năm 2015, mọi người đã liên tục đẩy các bản cập nhật cho hệ thống của họ. Etsy triển khai 50 lần/ngày, Netflix hàng ngàn lần mỗi ngày, AWS cứ 11,7 giây một lần. 11

Trong khi nhiều công ty vẫn chỉ cập nhật mô hình của họ mỗi tháng một lần, hoặc thậm chí mỗi quý một lần, chu kỳ lặp lại để cập nhật một số mô hình ML của Weibo là 10 phút. 12 Tôi đã nghe những con số tương tự ở các công ty như Alibaba và ByteDance (công ty đứng sau TikTok).

Theo lời của Josh Wills, cựu kỹ sư nhân viên tại Google và giám đốc kỹ thuật dữ liệu tại Slack, 'Chúng tôi luôn cố gắng đưa các mô hình mới vào sản xuất nhanh nhất có thể.' 13

Chúng ta sẽ thảo luận thêm về tần suất huấn luyện lại mô hình của bạn trong Chương 9.

## Lầm tưởng 4: Hầu hết các kỹ sư ML không cần lo lắng về quy mô

'Quy mô' có nghĩa là gì thay đổi tùy theo ứng dụng, nhưng các ví dụ bao gồm một hệ thống phục vụ hàng trăm truy vấn mỗi giây hoặc hàng triệu người dùng mỗi tháng.

Bạn có thể lập luận rằng, nếu vậy, chỉ một số ít công ty cần lo lắng về điều đó. Chỉ có một Google, một Facebook, một Amazon. Điều đó đúng, nhưng một số ít các công ty lớn lại sử dụng phần lớn lực lượng lao động kỹ sư phần mềm. Theo Khảo sát nhà phát triển Stack Overflow 2019, hơn một nửa số người được hỏi làm việc cho một công ty có ít nhất 100 nhân viên (xem Hình 7-3). Đây không phải là một mối tương quan hoàn hảo, nhưng một công ty có 100 nhân viên có khả năng phục vụ một số lượng người dùng hợp lý.

10 Chúng ta sẽ thảo luận thêm về sự thay đổi phân phối dữ liệu trong Chương 8.

11 Christopher Null, '10 Companies Killing It at DevOps,' TechBeacon, 2015, https://oreil.ly/JvNwu.

12 Qian Yu, 'Machine Learning with Flink in Weibo,' QCon 2019, video, 17:57, https://oreil.ly/RcTMv.

13 Josh Wills, 'Instrumentation, Observability and Monitoring of Machine Learning Models,' InfoQ 2019, https://oreil.ly/5Ot5m.

Hình 7-3. Phân bố quy mô các công ty nơi các kỹ sư phần mềm làm việc. Nguồn: Chuyển thể từ hình ảnh của Stack Overflow 14

![Image](output_content/DMLS_artifacts/image_000067_d1fa94b42a3573d280cd1fa9928a6366044781652d3fee6ca3de9f65af7d9de0.png)

Tôi không thể tìm thấy một khảo sát dành riêng cho các vai trò liên quan đến ML, vì vậy tôi đã hỏi trên Twitter và tìm thấy kết quả tương tự. Điều này có nghĩa là nếu bạn đang tìm kiếm một công việc liên quan đến ML trong ngành, bạn có thể sẽ làm việc cho một công ty có ít nhất 100 nhân viên, mà các ứng dụng ML của họ có khả năng cần được mở rộng. Về mặt thống kê, một kỹ sư ML nên quan tâm đến quy mô.

## Dự đoán theo lô so với Dự đoán trực tuyến

Một quyết định cơ bản mà bạn sẽ phải đưa ra, điều này sẽ ảnh hưởng đến cả người dùng cuối và các nhà phát triển làm việc trên hệ thống của bạn, là cách hệ thống tạo và cung cấp các dự đoán cho người dùng cuối: trực tuyến hay theo lô. Các thuật ngữ xung quanh dự đoán theo lô và trực tuyến vẫn khá khó hiểu do thiếu các thực tiễn chuẩn hóa trong ngành. Tôi sẽ cố gắng hết sức để giải thích các sắc thái của mỗi thuật ngữ trong phần này. Nếu bạn thấy bất kỳ thuật ngữ nào được đề cập ở đây quá khó hiểu, đừng ngần ngại bỏ qua chúng. Nếu bạn quên mọi thứ khác, có ba chế độ dự đoán chính mà tôi hy vọng bạn sẽ nhớ:

-   Dự đoán theo lô, chỉ sử dụng các đặc trưng theo lô.
-   Dự đoán trực tuyến chỉ sử dụng các đặc trưng theo lô (ví dụ: các embedding được tính toán trước).
-   Dự đoán trực tuyến sử dụng cả đặc trưng theo lô và đặc trưng dòng dữ liệu. Điều này còn được gọi là dự đoán dòng dữ liệu.

14 'Developer Survey Results,' Stack Overflow, 2019, https://oreil.ly/guYIq.

Dự đoán trực tuyến là khi các dự đoán được tạo ra và trả về ngay khi các yêu cầu dự đoán này đến. Ví dụ, bạn nhập một câu tiếng Anh vào Google Translate và nhận lại bản dịch tiếng Pháp của nó ngay lập tức. Dự đoán trực tuyến còn được gọi là dự đoán theo yêu cầu. Theo truyền thống, khi thực hiện dự đoán trực tuyến, các yêu cầu được gửi đến dịch vụ dự đoán thông qua các API RESTful (ví dụ: yêu cầu HTTP – xem 'Truyền dữ liệu qua các dịch vụ' ở trang 73). Khi các yêu cầu dự đoán được gửi qua các yêu cầu HTTP, dự đoán trực tuyến còn được gọi là dự đoán đồng bộ: các dự đoán được tạo ra đồng bộ với các yêu cầu.

Dự đoán theo lô là khi các dự đoán được tạo định kỳ hoặc bất cứ khi nào được kích hoạt. Các dự đoán được lưu trữ ở đâu đó, chẳng hạn như trong các bảng SQL hoặc cơ sở dữ liệu trong bộ nhớ, và được truy xuất khi cần. Ví dụ, Netflix có thể tạo các đề xuất phim cho tất cả người dùng của mình cứ sau bốn giờ, và các đề xuất đã được tính toán trước đó sẽ được lấy và hiển thị cho người dùng khi họ đăng nhập vào Netflix. Dự đoán theo lô còn được gọi là dự đoán không đồng bộ: các dự đoán được tạo ra không đồng bộ với các yêu cầu.

![Image](output_content/DMLS_artifacts/image_000068_7a105d04a83c1098fd5ba69cd732ac6fd046a2147fac6f3ee1a524c6f51580fc.png)

## Sự nhầm lẫn thuật ngữ

Các thuật ngữ 'dự đoán trực tuyến' và 'dự đoán theo lô' có thể gây nhầm lẫn. Cả hai đều có thể đưa ra dự đoán cho nhiều mẫu (theo lô) hoặc từng mẫu một. Để tránh sự nhầm lẫn này, mọi người đôi khi thích các thuật ngữ 'dự đoán đồng bộ' và 'dự đoán không đồng bộ'. Tuy nhiên, sự phân biệt này cũng không hoàn hảo, bởi vì khi dự đoán trực tuyến tận dụng một phương tiện truyền tải thời gian thực để gửi yêu cầu dự đoán đến mô hình của bạn, các yêu cầu và dự đoán về mặt kỹ thuật là không đồng bộ.

Hình 7-4 cho thấy kiến trúc đơn giản hóa cho dự đoán theo lô, và Hình 7-5 cho thấy phiên bản đơn giản hóa của dự đoán trực tuyến chỉ sử dụng các đặc trưng theo lô. Chúng ta sẽ xem xét ý nghĩa của việc chỉ sử dụng các đặc trưng theo lô tiếp theo.

Hình 7-4. Kiến trúc đơn giản hóa cho dự đoán theo lô

![Image](output_content/DMLS_artifacts/image_000069_5a320fd1b52f2f1aaf5ea67415b3b70eac610fd62ab62da4a7384f17dd567c3c.png)

Hình 7-5. Kiến trúc đơn giản hóa cho dự đoán trực tuyến chỉ sử dụng các đặc trưng theo lô

![Image](output_content/DMLS_artifacts/image_000070_7a5a63842d658615d4dfbcd406f2546b500bfb6c5b4c038c3d57c1d81d7dfa49.png)

Như đã thảo luận trong Chương 3, các đặc trưng được tính toán từ dữ liệu lịch sử, chẳng hạn như dữ liệu trong cơ sở dữ liệu và kho dữ liệu, là các đặc trưng theo lô. Các đặc trưng được tính toán từ dữ liệu luồng – dữ liệu trong các phương tiện truyền tải thời gian thực – là các đặc trưng luồng. Trong dự đoán theo lô, chỉ các đặc trưng theo lô được sử dụng. Tuy nhiên, trong dự đoán trực tuyến, có thể sử dụng cả đặc trưng theo lô và đặc trưng luồng. Ví dụ, sau khi người dùng đặt hàng trên DoorDash, họ có thể cần các đặc trưng sau để ước tính thời gian giao hàng:

## Các đặc trưng theo lô

Thời gian chuẩn bị trung bình của nhà hàng này trong quá khứ

## Các đặc trưng dòng dữ liệu

Trong 10 phút qua, họ có bao nhiêu đơn hàng khác và có bao nhiêu người giao hàng sẵn sàng

![Image](output_content/DMLS_artifacts/image_000071_f6c95567efe149f9eb0a07deb436a73e03b8720f6ebdd4de84f514a6d60c099c.png)

## Đặc trưng dòng dữ liệu so với Đặc trưng trực tuyến

Tôi đã nghe các thuật ngữ 'đặc trưng dòng dữ liệu' và 'đặc trưng trực tuyến' được sử dụng thay thế cho nhau. Chúng thực ra khác nhau. Đặc trưng trực tuyến tổng quát hơn, vì chúng đề cập đến bất kỳ đặc trưng nào được sử dụng để dự đoán trực tuyến, bao gồm các đặc trưng theo lô được lưu trữ trong bộ nhớ.

Một loại đặc trưng theo lô rất phổ biến được sử dụng cho dự đoán trực tuyến, đặc biệt là các đề xuất dựa trên phiên, là các embedding của mục. Các embedding của mục thường được tính toán trước theo lô và được lấy ra bất cứ khi nào chúng được yêu cầu cho dự đoán trực tuyến. Trong trường hợp này, các embedding có thể được coi là đặc trưng trực tuyến nhưng không phải là đặc trưng dòng dữ liệu.

Đặc trưng dòng dữ liệu chỉ đề cập đến các đặc trưng được tính toán từ dữ liệu dòng dữ liệu.

Một kiến trúc đơn giản hóa cho dự đoán trực tuyến sử dụng cả đặc trưng luồng và đặc trưng theo lô được thể hiện trong Hình 7-6. Một số công ty gọi loại dự đoán này là 'dự đoán luồng' để phân biệt nó với loại dự đoán trực tuyến không sử dụng đặc trưng luồng.

Hình 7-6. Kiến trúc đơn giản hóa cho dự đoán trực tuyến sử dụng cả đặc trưng theo lô và đặc trưng dòng dữ liệu

![Image](output_content/DMLS_artifacts/image_000072_8c8c0fa6306760375ea8d5c012ccdbfe1f49544ff353b2c6a3bcd6cde959581e.png)

Tuy nhiên, dự đoán trực tuyến và dự đoán theo lô không nhất thiết phải loại trừ lẫn nhau. Một giải pháp lai là bạn tính toán trước các dự đoán cho các truy vấn phổ biến, sau đó tạo dự đoán trực tuyến cho các truy vấn ít phổ biến hơn. Bảng 7-1 tóm tắt các điểm chính cần xem xét đối với dự đoán trực tuyến và dự đoán theo lô.

Bảng 7-1. Một số khác biệt chính giữa dự đoán theo lô và dự đoán trực tuyến

|               | Dự đoán theo lô (không đồng bộ)                                                         | Dự đoán trực tuyến (đồng bộ)                                                               |
|---------------|-----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| Tần suất      | Định kỳ, ví dụ: cứ bốn giờ một lần                                                         | Ngay khi các yêu cầu đến                                                                   |
| Hữu ích cho   | Xử lý dữ liệu tích lũy khi bạn không cần kết quả ngay lập tức (như hệ thống khuyến nghị) | Khi cần dự đoán ngay khi một mẫu dữ liệu được tạo ra (như phát hiện gian lận)            |
| Tối ưu hóa cho | Thông lượng cao                                                                        | Độ trễ thấp                                                                                |

Trong nhiều ứng dụng, dự đoán trực tuyến và dự đoán theo lô được sử dụng song song cho các trường hợp sử dụng khác nhau. Ví dụ, các ứng dụng đặt đồ ăn như DoorDash và UberEats sử dụng dự đoán theo lô để tạo các đề xuất nhà hàng – sẽ mất quá nhiều thời gian để tạo các đề xuất này trực tuyến vì có rất nhiều nhà hàng. Tuy nhiên, một khi bạn nhấp vào một nhà hàng, các đề xuất món ăn được tạo ra bằng cách sử dụng dự đoán trực tuyến.

Nhiều người tin rằng dự đoán trực tuyến kém hiệu quả hơn, cả về chi phí và hiệu suất, so với dự đoán theo lô vì bạn có thể không thể nhóm các đầu vào lại với nhau và tận dụng các kỹ thuật vector hóa hoặc các kỹ thuật tối ưu hóa khác. Điều này không nhất thiết đúng, như chúng ta đã thảo luận trong phần 'Xử lý theo lô so với Xử lý dòng dữ liệu' ở trang 78.

Ngoài ra, với dự đoán trực tuyến, bạn không cần phải tạo dự đoán cho những người dùng không truy cập trang web của bạn. Hãy tưởng tượng bạn điều hành một ứng dụng mà chỉ 2% người dùng đăng nhập hàng ngày – ví dụ, vào năm 2020, Grubhub có 31 triệu người dùng và 622.000 đơn hàng hàng ngày. 15 Nếu bạn tạo dự đoán cho mọi người dùng mỗi ngày, việc tính toán được sử dụng để tạo 98% dự đoán của bạn sẽ bị lãng phí.

## Từ Dự đoán theo lô đến Dự đoán trực tuyến

Đối với những người đến với ML từ nền tảng học thuật, cách tự nhiên hơn để phục vụ dự đoán có lẽ là trực tuyến. Bạn cung cấp cho mô hình của mình một đầu vào và nó tạo ra một dự đoán ngay khi nhận được đầu vào đó. Đây có lẽ là cách hầu hết mọi người tương tác với các mô hình của họ trong khi tạo mẫu. Điều này cũng có thể dễ dàng hơn đối với hầu hết các công ty khi lần đầu tiên triển khai một mô hình. Bạn xuất mô hình của mình, tải mô hình đã xuất lên Amazon SageMaker hoặc Google App Engine và nhận lại một điểm cuối được hiển thị. 16 Giờ đây, nếu bạn gửi một yêu cầu chứa một đầu vào đến điểm cuối đó, nó sẽ gửi lại một dự đoán được tạo trên đầu vào đó.

Một vấn đề với dự đoán trực tuyến là mô hình của bạn có thể mất quá nhiều thời gian để tạo ra dự đoán. Thay vì tạo dự đoán ngay khi chúng đến, nếu bạn tính toán trước các dự đoán và lưu trữ chúng trong cơ sở dữ liệu của mình, và truy xuất chúng khi các yêu cầu đến thì sao? Đây chính xác là những gì dự đoán theo lô làm. Với phương pháp này, bạn có thể tạo dự đoán cho nhiều đầu vào cùng một lúc, tận dụng các kỹ thuật phân tán để xử lý một lượng lớn mẫu một cách hiệu quả.

15 David Curry, 'Grubhub Revenue and Usage Statistics (2022),' Business of Apps, 11 tháng 1 năm 2022, https://oreil.ly/jX43M; 'Average Number of Grubhub Orders per Day Worldwide from 2011 to 2020,' Statista, https://oreil.ly/Tu9fm.

16 URL của điểm truy cập cho một dịch vụ, trong trường hợp này là dịch vụ dự đoán của mô hình ML của bạn.

Vì các dự đoán đã được tính toán trước, bạn không phải lo lắng về việc mô hình của bạn sẽ mất bao lâu để tạo ra dự đoán. Vì lý do này, dự đoán theo lô cũng có thể được coi là một thủ thuật để giảm độ trễ suy luận của các mô hình phức tạp hơn – thời gian để truy xuất một dự đoán thường ít hơn thời gian để tạo ra nó.

Dự đoán theo lô tốt khi bạn muốn tạo ra nhiều dự đoán và không cần kết quả ngay lập tức. Bạn không phải sử dụng tất cả các dự đoán đã tạo. Ví dụ, bạn có thể dự đoán cho tất cả khách hàng về khả năng họ mua một sản phẩm mới và tiếp cận 10% hàng đầu.

Tuy nhiên, vấn đề với dự đoán theo lô là nó làm cho mô hình của bạn kém nhạy bén hơn với các thay đổi ưu tiên của người dùng. Hạn chế này có thể được thấy ngay cả ở các công ty tiến bộ về công nghệ hơn như Netflix. Giả sử bạn đã xem nhiều phim kinh dị gần đây, vì vậy khi bạn lần đầu đăng nhập vào Netflix, phim kinh dị chiếm ưu thế trong các đề xuất. Nhưng hôm nay bạn cảm thấy tươi sáng, vì vậy bạn tìm kiếm 'hài kịch' và bắt đầu duyệt danh mục hài kịch. Netflix nên học hỏi và hiển thị cho bạn nhiều phim hài hơn trong danh sách đề xuất của họ, phải không? Tại thời điểm viết cuốn sách này, nó không thể cập nhật danh sách cho đến khi lô đề xuất tiếp theo được tạo, nhưng tôi không nghi ngờ gì rằng hạn chế này sẽ được giải quyết trong tương lai gần.

Một vấn đề khác với dự đoán theo lô là bạn cần biết trước những yêu cầu nào để tạo dự đoán. Trong trường hợp đề xuất phim cho người dùng, bạn biết trước cần tạo đề xuất cho bao nhiêu người dùng. 17 Tuy nhiên, đối với các trường hợp bạn có các truy vấn không thể đoán trước – nếu bạn có một hệ thống để dịch từ tiếng Anh sang tiếng Pháp, có thể không thể dự đoán mọi văn bản tiếng Anh có thể được dịch – bạn cần sử dụng dự đoán trực tuyến để tạo dự đoán khi các yêu cầu đến.

Trong ví dụ về Netflix, dự đoán theo lô gây ra sự bất tiện nhỏ (liên quan chặt chẽ đến sự tương tác và giữ chân người dùng), chứ không phải những lỗi thảm khốc. Có nhiều ứng dụng mà dự đoán theo lô sẽ dẫn đến những lỗi thảm khốc hoặc đơn giản là không hoạt động. Các ví dụ mà dự đoán trực tuyến rất quan trọng bao gồm giao dịch tần suất cao, xe tự lái, trợ lý giọng nói, mở khóa điện thoại bằng khuôn mặt hoặc vân tay, phát hiện ngã cho người cao tuổi và phát hiện gian lận. Việc có thể phát hiện một giao dịch gian lận xảy ra ba giờ trước vẫn tốt hơn là không phát hiện được gì, nhưng việc có thể phát hiện nó trong thời gian thực có thể ngăn chặn giao dịch gian lận đó xảy ra.

17 Nếu một người dùng mới tham gia, bạn có thể cung cấp cho họ một số đề xuất chung.

Dự đoán theo lô là một giải pháp thay thế khi dự đoán trực tuyến không đủ rẻ hoặc không đủ nhanh. Tại sao phải tạo ra một triệu dự đoán trước và lo lắng về việc lưu trữ và truy xuất chúng nếu bạn có thể tạo từng dự đoán khi cần với cùng chi phí và cùng tốc độ?

Khi phần cứng ngày càng được tùy chỉnh và mạnh mẽ hơn, và các kỹ thuật tốt hơn đang được phát triển để cho phép dự đoán trực tuyến nhanh hơn, rẻ hơn, dự đoán trực tuyến có thể trở thành mặc định.

Trong những năm gần đây, các công ty đã đầu tư đáng kể để chuyển từ dự đoán theo lô sang dự đoán trực tuyến. Để vượt qua thách thức về độ trễ của dự đoán trực tuyến, hai thành phần được yêu cầu:

-   Một đường ống (gần) thời gian thực có thể hoạt động với dữ liệu đến, trích xuất các đặc trưng dòng (nếu cần), đưa chúng vào mô hình và trả về dự đoán trong thời gian gần thực. Một đường ống dòng với phương tiện truyền tải thời gian thực và một công cụ tính toán dòng có thể giúp thực hiện điều đó.
-   Một mô hình có thể tạo dự đoán với tốc độ chấp nhận được đối với người dùng cuối của nó. Đối với hầu hết các ứng dụng tiêu dùng, điều này có nghĩa là mili giây.

Chúng ta đã thảo luận về xử lý dòng dữ liệu trong Chương 3. Chúng ta sẽ tiếp tục thảo luận về việc hợp nhất đường ống dòng với đường ống theo lô trong phần tiếp theo. Sau đó, chúng ta sẽ thảo luận về cách tăng tốc suy luận trong phần 'Tối ưu hóa mô hình' ở trang 216.

## Hợp nhất đường ống theo lô và đường ống dòng dữ liệu

Dự đoán theo lô phần lớn là sản phẩm của các hệ thống cũ. Trong thập kỷ qua, xử lý dữ liệu lớn đã bị chi phối bởi các hệ thống theo lô như MapReduce và Spark, cho phép chúng ta xử lý định kỳ một lượng lớn dữ liệu một cách rất hiệu quả. Khi các công ty bắt đầu với ML, họ đã tận dụng các hệ thống theo lô hiện có của mình để đưa ra dự đoán. Khi các công ty này muốn sử dụng các đặc trưng luồng cho dự đoán trực tuyến của mình, họ cần xây dựng một đường ống luồng riêng biệt. Hãy cùng xem một ví dụ để làm rõ hơn điều này.

Hãy tưởng tượng bạn muốn xây dựng một mô hình để dự đoán thời gian đến cho một ứng dụng như Google Maps. Dự đoán được cập nhật liên tục khi chuyến đi của người dùng diễn ra. Một đặc trưng bạn có thể muốn sử dụng là tốc độ trung bình của tất cả các xe trên đường của bạn trong năm phút gần nhất. Để huấn luyện, bạn có thể sử dụng dữ liệu từ tháng trước. Để trích xuất đặc trưng này từ dữ liệu huấn luyện của bạn, bạn có thể muốn đặt tất cả dữ liệu của mình vào một khung dữ liệu để tính toán đặc trưng này cho nhiều mẫu huấn luyện cùng một lúc. Trong quá trình suy luận, đặc trưng này sẽ được tính toán liên tục trên một cửa sổ trượt. Điều này có nghĩa là trong quá trình huấn luyện, đặc trưng này được tính toán theo lô, trong khi trong quá trình suy luận, đặc trưng này được tính toán trong một quy trình luồng.

Việc có hai đường ống khác nhau để xử lý dữ liệu của bạn là nguyên nhân phổ biến gây ra lỗi trong sản xuất ML. Một nguyên nhân gây lỗi là khi những thay đổi trong một đường ống không được tái tạo chính xác trong đường ống kia, dẫn đến hai đường ống trích xuất hai tập hợp đặc trưng khác nhau. Điều này đặc biệt phổ biến nếu hai đường ống được duy trì bởi hai nhóm khác nhau, chẳng hạn như nhóm ML duy trì đường ống theo lô để huấn luyện trong khi nhóm triển khai duy trì đường ống dòng dữ liệu để suy luận, như được thể hiện trong Hình 7-7.

Hình 7-7. Việc có hai đường ống khác nhau cho huấn luyện và suy luận là một nguồn lỗi phổ biến cho ML trong sản xuất

![Image](output_content/DMLS_artifacts/image_000073_f9241ff91a3a1fc6f1e04d8e94689a3947a803f97bf5130d51692a1bf7a3f756.png)

Hình 7-8 cho thấy một đặc trưng chi tiết hơn nhưng cũng phức tạp hơn của đường ống dữ liệu cho các hệ thống ML thực hiện dự đoán trực tuyến. Phần tử được đóng khung có nhãn Research là những gì mọi người thường tiếp xúc trong môi trường học thuật.

Hình 7-8. Một đường ống dữ liệu cho các hệ thống ML thực hiện dự đoán trực tuyến

![Image](output_content/DMLS_artifacts/image_000074_3dcd24803aa290b977ca090bf41682a778ea3eddd5fc52c49b2103112f2bd05e.png)

Xây dựng cơ sở hạ tầng để hợp nhất xử lý dòng dữ liệu và xử lý theo lô đã trở thành một chủ đề phổ biến trong những năm gần đây đối với cộng đồng ML. Các công ty bao gồm Uber và Weibo đã thực hiện các cuộc đại tu cơ sở hạ tầng lớn để hợp nhất các đường ống xử lý theo lô và dòng dữ liệu của họ bằng cách sử dụng một bộ xử lý dòng dữ liệu như Apache Flink. 18 Một số công ty sử dụng kho đặc trưng để đảm bảo tính nhất quán giữa các đặc trưng theo lô được sử dụng trong quá trình huấn luyện và các đặc trưng dòng dữ liệu được sử dụng trong dự đoán. Chúng ta sẽ thảo luận về kho đặc trưng trong Chương 10.

18 Shuyi Chean và Fabian Hueske, 'Streaming SQL to Unify Batch & Stream Processing w/ Apache Flink @Uber,' InfoQ, https://oreil.ly/XoaNu; Yu, 'Machine Learning with Flink in Weibo.'

## Nén mô hình

Chúng ta đã nói về một đường ống dòng dữ liệu cho phép hệ thống ML trích xuất các đặc trưng dòng dữ liệu từ dữ liệu đến và đưa chúng vào mô hình ML trong thời gian (gần) thực. Tuy nhiên, việc có một đường ống (gần) thời gian thực là chưa đủ cho dự đoán trực tuyến. Trong phần tiếp theo, chúng ta sẽ thảo luận về các kỹ thuật suy luận nhanh cho các mô hình ML.

Nếu mô hình bạn muốn triển khai mất quá nhiều thời gian để tạo ra dự đoán, có ba phương pháp chính để giảm độ trễ suy luận của nó: làm cho nó suy luận nhanh hơn, làm cho mô hình nhỏ hơn hoặc làm cho phần cứng nơi nó được triển khai chạy nhanh hơn.

Quá trình làm cho mô hình nhỏ hơn được gọi là nén mô hình, và quá trình làm cho nó suy luận nhanh hơn được gọi là tối ưu hóa suy luận. Ban đầu, nén mô hình là để làm cho các mô hình phù hợp với các thiết bị biên. Tuy nhiên, việc làm cho mô hình nhỏ hơn thường làm cho chúng chạy nhanh hơn.

Chúng ta sẽ thảo luận về tối ưu hóa suy luận trong phần 'Tối ưu hóa mô hình' ở trang 216, và chúng ta sẽ thảo luận về bối cảnh của các phần cứng phụ trợ đang được phát triển đặc biệt để chạy các mô hình ML nhanh hơn trong phần 'ML trên đám mây và trên biên' ở trang 212. Ở đây, chúng ta sẽ thảo luận về nén mô hình.

Số lượng bài báo nghiên cứu về nén mô hình đang tăng lên. Các tiện ích có sẵn cũng đang phát triển. Tính đến tháng 4 năm 2022, Awesome Open Source có một danh sách '168 dự án mã nguồn mở nén mô hình hàng đầu', và danh sách đó đang tiếp tục tăng. Mặc dù có nhiều kỹ thuật mới đang được phát triển, bốn loại kỹ thuật mà bạn có thể thường gặp nhất là tối ưu hóa hạng thấp (low-rank optimization), chưng cất kiến thức (knowledge distillation), cắt tỉa (pruning), và lượng tử hóa (quantization). Độc giả quan tâm đến một đánh giá toàn diện có thể muốn xem 'Survey of Model Compression and Acceleration for Deep Neural Networks' của Cheng et al., được cập nhật vào năm 2020. 19

## Phân tích hạng thấp

Ý tưởng chính đằng sau phân tích hạng thấp là thay thế các tensor có chiều cao bằng các tensor có chiều thấp hơn. 20 Một loại phân tích hạng thấp là các bộ lọc tích chập nhỏ gọn, trong đó các bộ lọc tích chập quá tham số (có quá nhiều tham số) được thay thế bằng các khối nhỏ gọn để vừa giảm số lượng tham số vừa tăng tốc độ.

19 Yu Cheng, Duo Wang, Pan Zhou, và Tao Zhang, 'A Survey of Model Compression and Acceleration for Deep Neural Networks,' arXiv, 14 tháng 6 năm 2020, https://oreil.ly/1eMho.

20 Max Jaderberg, Andrea Vedaldi, và Andrew Zisserman, 'Speeding up Convolutional Neural Networks with Low Rank Expansions,' arXiv, 15 tháng 5 năm 2014, https://oreil.ly/4Vf4s.

Ví dụ, bằng cách sử dụng một số chiến lược bao gồm thay thế phép tích chập 3 × 3 bằng phép tích chập 1 × 1, SqueezeNets đạt được độ chính xác ngang với AlexNet trên ImageNet với số tham số ít hơn 50 lần. 21

Tương tự, MobileNets phân tách phép tích chập tiêu chuẩn có kích thước K × K × C thành một phép tích chập theo chiều sâu (depthwise convolution) (K × K × 1) và một phép tích chập theo điểm (pointwise convolution) (1 × 1 × C), với K là kích thước nhân và C là số kênh. Điều này có nghĩa là mỗi phép tích chập mới chỉ sử dụng K 2 + C thay vì K 2 C tham số. Nếu K = 3, điều này có nghĩa là giảm số lượng tham số từ tám đến chín lần (xem Hình 7-9). 22

Hình 7-9. Các bộ lọc tích chập nhỏ gọn trong MobileNets. Các bộ lọc tích chập tiêu chuẩn trong (a) được thay thế bằng phép tích chập theo chiều sâu trong (b) và phép tích chập theo điểm trong (c) để xây dựng một bộ lọc tách biệt theo chiều sâu. Nguồn: Chuyển thể từ hình ảnh của Howard et al.

![Image](output_content/DMLS_artifacts/image_000075_c42f9d4934c90a511353bdd6767cecea0429bcf96c87b12b74cb33ba7e9b6ee1.png)

Phương pháp này đã được sử dụng để phát triển các mô hình nhỏ hơn với khả năng tăng tốc đáng kể so với các mô hình tiêu chuẩn. Tuy nhiên, nó có xu hướng đặc thù cho một số loại mô hình nhất định (ví dụ, các bộ lọc tích chập nhỏ gọn đặc thù cho các mạng thần kinh tích chập) và đòi hỏi nhiều kiến thức về kiến trúc để thiết kế, do đó chưa được áp dụng rộng rãi cho nhiều trường hợp sử dụng.

21 Forrest N. Iandola, Song Han, Matthew W. Moskewicz, Khalid Ashraf, William J. Dally, và Kurt Keutzer, 'SqueezeNet: AlexNet-Level Accuracy with 50x Fewer Parameters and <0.5MB Model Size,' arXiv, 4 tháng 11 năm 2016, https://oreil.ly/xs3mi.

22 Andrew G. Howard, Menglong Zhu, Bo Chen, Dmitry Kalenichenko, Weijun Wang, Tobias Weyand, Marco Andreetto, và Hartwig Adam, 'MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications,' arXiv, 17 tháng 4 năm 2017, https://oreil.ly/T84fD.

## Chưng cất tri thức

Chưng cất tri thức là một phương pháp trong đó một mô hình nhỏ (học sinh) được huấn luyện để bắt chước một mô hình lớn hơn hoặc tập hợp các mô hình (giáo viên). Mô hình nhỏ hơn là thứ bạn sẽ triển khai. Mặc dù mô hình học sinh thường được huấn luyện sau khi một giáo viên được huấn luyện trước, cả hai cũng có thể được huấn luyện cùng một lúc. 23 Một ví dụ về mạng được chưng cất được sử dụng trong sản xuất là DistilBERT, làm giảm kích thước của mô hình BERT 40% trong khi vẫn giữ được 97% khả năng hiểu ngôn ngữ và nhanh hơn 60%. 24

Ưu điểm của phương pháp này là nó có thể hoạt động bất kể sự khác biệt về kiến trúc giữa mạng giáo viên và mạng học sinh. Ví dụ, bạn có thể có một cây rừng ngẫu nhiên làm học sinh và một transformer làm giáo viên. Nhược điểm của phương pháp này là nó phụ thuộc rất nhiều vào sự sẵn có của mạng giáo viên. Nếu bạn sử dụng một mô hình đã được huấn luyện trước làm mô hình giáo viên, việc huấn luyện mạng học sinh sẽ yêu cầu ít dữ liệu hơn và có thể nhanh hơn. Tuy nhiên, nếu bạn không có giáo viên nào, bạn sẽ phải huấn luyện mạng giáo viên trước khi huấn luyện mạng học sinh, và việc huấn luyện mạng giáo viên sẽ yêu cầu nhiều dữ liệu hơn và mất nhiều thời gian hơn để huấn luyện. Phương pháp này cũng nhạy cảm với các ứng dụng và kiến trúc mô hình, và do đó chưa được sử dụng rộng rãi trong sản xuất.

## Cắt tỉa

Cắt tỉa là một phương pháp ban đầu được sử dụng cho cây quyết định, nơi bạn loại bỏ các phần của cây không quan trọng và dư thừa cho việc phân loại. 25 Khi mạng thần kinh ngày càng được áp dụng rộng rãi, mọi người bắt đầu nhận ra rằng mạng thần kinh bị tham số hóa quá mức và bắt đầu tìm cách giảm tải công việc do các tham số thừa gây ra.

Cắt tỉa, trong bối cảnh mạng thần kinh, có hai ý nghĩa. Một là loại bỏ toàn bộ các nút của mạng thần kinh, điều này có nghĩa là thay đổi kiến trúc và giảm số lượng tham số của nó. Ý nghĩa phổ biến hơn là tìm các tham số ít hữu ích nhất cho dự đoán và đặt chúng về 0. Trong trường hợp này, cắt tỉa không làm giảm tổng số tham số, mà chỉ giảm số lượng tham số khác 0. Kiến trúc của mạng thần kinh vẫn giữ nguyên. Điều này giúp giảm kích thước của mô hình vì cắt tỉa làm cho mạng thần kinh thưa hơn, và kiến trúc thưa có xu hướng yêu cầu ít không gian lưu trữ hơn cấu trúc dày đặc. Các thí nghiệm cho thấy các kỹ thuật cắt tỉa có thể giảm số lượng tham số khác 0 của các mạng đã được huấn luyện hơn 90%, giảm yêu cầu lưu trữ và cải thiện hiệu suất tính toán của suy luận mà không ảnh hưởng đến độ chính xác tổng thể. 26 Trong Chương 11, chúng ta sẽ thảo luận về cách cắt tỉa có thể đưa ra các thiên vị vào mô hình của bạn.

Mặc dù nói chung mọi người đồng ý rằng cắt tỉa có hiệu quả, 27 đã có nhiều cuộc thảo luận về giá trị thực sự của cắt tỉa. Liu et al. lập luận rằng giá trị chính của cắt tỉa không nằm ở 'trọng số quan trọng' kế thừa mà nằm ở chính kiến trúc đã được cắt tỉa. 28 Trong một số trường hợp, cắt tỉa có thể hữu ích như một mô hình tìm kiếm kiến trúc, và kiến trúc đã được cắt tỉa nên được huấn luyện lại từ đầu như một mô hình dày đặc. Tuy nhiên, Zhu et al. đã chỉ ra rằng mô hình thưa lớn sau khi cắt tỉa hoạt động tốt hơn mô hình dày đặc được huấn luyện lại. 29

23 Geoffrey Hinton, Oriol Vinyals, và Jeff Dean, 'Distilling the Knowledge in a Neural Network,' arXiv, 9 tháng 3 năm 2015, https://oreil.ly/OJEPW.

24 Victor Sanh, Lysandre Debut, Julien Chaumond, và Thomas Wolf, 'DistilBERT, a Distilled Version of BERT: Smaller, Faster, Cheaper and Lighter,' arXiv, 2 tháng 10 năm 2019, https://oreil.ly/mQWBv.

25 Do đó có tên gọi 'cắt tỉa.'

26 Jonathan Frankle và Michael Carbin, 'The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks,' ICLR 2019, https://oreil.ly/ychdl.

27 Davis Blalock, Jose Javier Gonzalez Ortiz, Jonathan Frankle, và John Guttag, 'What Is the State of Neural Network Pruning?' arXiv, 6 tháng 3 năm 2020, https://oreil.ly/VQsC3.

28 Zhuang Liu, Mingjie Sun, Tinghui Zhou, Gao Huang, và Trevor Darrell, 'Rethinking the Value of Network Pruning,' arXiv, 5 tháng 3 năm 2019, https://oreil.ly/mB4IZ.

29 Michael Zhu và Suyog Gupta, 'To Prune, or Not to Prune: Exploring the Efficacy of Pruning for Model Compression,' arXiv, 13 tháng 11 năm 2017, https://oreil.ly/KBRjy.

## Lượng tử hóa

Lượng tử hóa là phương pháp nén mô hình tổng quát và được sử dụng phổ biến nhất. Nó đơn giản để thực hiện và tổng quát hóa trên các nhiệm vụ và kiến trúc.

Lượng tử hóa làm giảm kích thước mô hình bằng cách sử dụng ít bit hơn để biểu diễn các tham số của nó. Theo mặc định, hầu hết các gói phần mềm sử dụng 32 bit để biểu diễn một số dấu phẩy động (single precision floating point). Nếu một mô hình có 100M tham số và mỗi tham số yêu cầu 32 bit để lưu trữ, nó sẽ chiếm 400 MB. Nếu chúng ta sử dụng 16 bit để biểu diễn một số, chúng ta sẽ giảm một nửa dung lượng bộ nhớ. Sử dụng 16 bit để biểu diễn một số dấu phẩy động được gọi là độ chính xác một nửa (half precision).

Thay vì sử dụng số thực, bạn có thể có một mô hình hoàn toàn bằng số nguyên; mỗi số nguyên chỉ cần 8 bit để biểu diễn. Phương pháp này còn được gọi là 'dấu chấm cố định'. Trong trường hợp cực đoan, một số đã cố gắng biểu diễn mỗi trọng số bằng 1 bit (mạng thần kinh trọng số nhị phân), ví dụ: BinaryConnect và XNOR-Net. 30 Các tác giả của bài báo XNOR-Net đã tách ra thành Xnor.ai, một công ty khởi nghiệp tập trung vào nén mô hình. Đầu năm 2020, công ty này đã được Apple mua lại với giá được báo cáo là 200 triệu USD. 31

20 Matthieu Courbariaux, Yoshua Bengio, và Jean-Pierre David, 'BinaryConnect: Training Deep Neural Networks with Binary Weights During Propagations,' arXiv, 2 tháng 11 năm 2015, https://oreil.ly/Fwp2G; Mohammad Rastegari, Vicente Ordonez, Joseph Redmon, và Ali Farhadi, 'XNOR-Net: ImageNet Classification Using Binary Convolutional Neural Networks,' arXiv, 2 tháng 8 năm 2016, https://oreil.ly/gr3Ay.

21 Alan Boyle, Taylor Soper, và Todd Bishop, 'Exclusive: Apple Acquires Xnor.ai, Edge AI Spin-out from Paul Allen's AI2, for Price in $200M Range,' GeekWire, 15 tháng 1 năm 2020, https://oreil.ly/HgaxC.

Lượng tử hóa không chỉ giảm dung lượng bộ nhớ mà còn cải thiện tốc độ tính toán. Thứ nhất, nó cho phép chúng ta tăng kích thước lô. Thứ hai, độ chính xác thấp hơn giúp tăng tốc tính toán, điều này tiếp tục giảm thời gian huấn luyện và độ trễ suy luận. Hãy xem xét phép cộng hai số. Nếu chúng ta thực hiện phép cộng từng bit một, và mỗi bit mất x nanô giây, thì sẽ mất 32x nanô giây cho số 32 bit nhưng chỉ 16x nanô giây cho số 16 bit.

Có những hạn chế đối với lượng tử hóa. Giảm số bit để biểu diễn các số của bạn có nghĩa là bạn có thể biểu diễn một phạm vi giá trị nhỏ hơn. Đối với các giá trị nằm ngoài phạm vi đó, bạn sẽ phải làm tròn chúng và/hoặc chia tỷ lệ chúng để nằm trong phạm vi. Làm tròn số dẫn đến lỗi làm tròn, và các lỗi làm tròn nhỏ có thể dẫn đến những thay đổi lớn về hiệu suất. Bạn cũng có nguy cơ làm tròn/chia tỷ lệ các số của mình thành quá nhỏ/quá lớn và khiến chúng trở thành 0. Việc làm tròn và chia tỷ lệ hiệu quả không phải là điều tầm thường để triển khai ở cấp thấp, nhưng may mắn thay, các framework lớn đã tích hợp sẵn tính năng này.

Lượng tử hóa có thể xảy ra trong quá trình huấn luyện (huấn luyện nhận biết lượng tử hóa), 32 nơi các mô hình được huấn luyện với độ chính xác thấp hơn, hoặc sau huấn luyện, nơi các mô hình được huấn luyện với độ chính xác dấu phẩy động đơn và sau đó được lượng tử hóa để suy luận. Sử dụng lượng tử hóa trong quá trình huấn luyện có nghĩa là bạn có thể sử dụng ít bộ nhớ hơn cho mỗi tham số, điều này cho phép bạn huấn luyện các mô hình lớn hơn trên cùng một phần cứng.

Gần đây, việc huấn luyện với độ chính xác thấp ngày càng trở nên phổ biến, với sự hỗ trợ từ hầu hết các phần cứng huấn luyện hiện đại. NVIDIA đã giới thiệu Tensor Cores, các đơn vị xử lý hỗ trợ huấn luyện với độ chính xác hỗn hợp. 33 Google TPUs (bộ xử lý tensor) cũng hỗ trợ huấn luyện với Bfloat16 (Định dạng dấu phẩy động Brain 16 bit), mà công ty gọi là 'bí quyết để đạt hiệu suất cao trên Cloud TPUs'. 34 Huấn luyện với dấu chấm cố định chưa phổ biến bằng nhưng đã đạt được nhiều kết quả đầy hứa hẹn. 35

Suy luận với dấu chấm cố định đã trở thành một tiêu chuẩn trong ngành. Một số thiết bị biên chỉ hỗ trợ suy luận với dấu chấm cố định. Hầu hết các framework phổ biến cho suy luận ML trên thiết bị – TensorFlow Lite của Google, PyTorch Mobile của Facebook, TensorRT của NVIDIA – cung cấp tính năng lượng tử hóa sau huấn luyện miễn phí chỉ với vài dòng mã.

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

<div class="page-break"></div>

## CHƯƠNG 8 Thay đổi phân phối dữ liệu và Giám sát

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

## Phát hiện sự dịch chuyển phân phối dữ liệu

Sự dịch chuyển phân phối dữ liệu chỉ trở thành vấn đề nếu chúng khiến hiệu suất mô hình của bạn suy giảm. Vì vậy, ý tưởng đầu tiên có thể là giám sát các chỉ số liên quan đến độ chính xác của mô hình – độ chính xác, điểm F1, độ thu hồi, AUC-ROC, v.v. – trong môi trường sản xuất để xem liệu chúng có thay đổi hay không. 'Thay đổi' ở đây thường có nghĩa là 'giảm', nhưng nếu độ chính xác của mô hình của tôi đột nhiên tăng lên hoặc dao động đáng kể mà không có lý do nào tôi biết, tôi sẽ muốn điều tra.

Các chỉ số liên quan đến độ chính xác hoạt động bằng cách so sánh các dự đoán của mô hình với nhãn sự thật cơ bản. 30 Trong quá trình phát triển mô hình, bạn có quyền truy cập vào các nhãn, nhưng trong môi trường sản xuất, bạn không phải lúc nào cũng có quyền truy cập vào các nhãn, và ngay cả khi có, các nhãn sẽ bị chậm trễ, như đã thảo luận trong phần 'Nhãn tự nhiên' ở trang 91. Việc có quyền truy cập vào các nhãn trong một khoảng thời gian hợp lý sẽ giúp bạn rất nhiều trong việc cung cấp khả năng hiển thị về hiệu suất mô hình của bạn.

29 Nếu bạn sử dụng mạng thần kinh với softmax làm lớp cuối cùng cho nhiệm vụ phân loại của mình, thì chiều của lớp softmax này là [số\_đơn\_vị\_ẩn × số\_lớp]. Khi số lớp thay đổi, số lượng tham số trong lớp softmax của bạn cũng thay đổi.

30 Bạn không cần nhãn sự thật cơ bản nếu bạn sử dụng phương pháp học không giám sát, nhưng phần lớn các ứng dụng hiện nay đều là giám sát.

Khi các nhãn sự thật cơ bản không có sẵn hoặc bị chậm trễ quá mức để có thể hữu ích, chúng ta có thể giám sát các phân phối khác có liên quan. Các phân phối có liên quan là phân phối đầu vào P(X), phân phối nhãn P(Y), và các phân phối có điều kiện P(X|Y) và P(Y|X).

Mặc dù chúng ta không cần biết nhãn sự thật cơ bản Y để giám sát phân phối đầu vào, việc giám sát phân phối nhãn và cả hai phân phối có điều kiện đều yêu cầu biết Y. Trong nghiên cứu, đã có những nỗ lực để hiểu và phát hiện các dịch chuyển nhãn mà không cần nhãn từ phân phối mục tiêu. Một nỗ lực như vậy là Ước tính dịch chuyển hộp đen (Black Box Shift Estimation) của Lipton et al. (2018). Tuy nhiên, trong công nghiệp, hầu hết các phương pháp phát hiện dịch chuyển tập trung vào việc phát hiện các thay đổi trong phân phối đầu vào, đặc biệt là phân phối của các đặc trưng, như chúng ta sẽ thảo luận chi tiết trong chương này.

## Các phương pháp thống kê

Trong công nghiệp, một phương pháp đơn giản mà nhiều công ty sử dụng để phát hiện xem hai phân phối có giống nhau hay không là so sánh các thống kê của chúng như min, max, mean, median, variance, các quantile khác nhau (chẳng hạn như quantile thứ 5, 25, 75 hoặc 95), skewness, kurtosis, v.v. Ví dụ, bạn có thể tính toán median và variance của các giá trị của một đặc trưng trong quá trình suy luận và so sánh chúng với các chỉ số được tính toán trong quá trình huấn luyện. Tính đến tháng 10 năm 2021, ngay cả các công cụ kiểm định dữ liệu tích hợp của TensorFlow Extended cũng chỉ sử dụng các thống kê tóm tắt để phát hiện sự lệch giữa dữ liệu huấn luyện và dữ liệu phục vụ cũng như các dịch chuyển giữa các ngày khác nhau của dữ liệu huấn luyện. Đây là một khởi đầu tốt, nhưng các chỉ số này còn lâu mới đủ. 31 Mean, median và variance chỉ hữu ích với các phân phối mà mean/median/variance là các tóm tắt hữu ích. Nếu các chỉ số đó khác biệt đáng kể, phân phối suy luận có thể đã dịch chuyển so với phân phối huấn luyện. Tuy nhiên, nếu các chỉ số đó tương tự, không có gì đảm bảo rằng không có sự dịch chuyển nào.

Một giải pháp tinh vi hơn là sử dụng kiểm định giả thuyết hai mẫu, viết tắt là kiểm định hai mẫu. Đây là một kiểm định để xác định xem sự khác biệt giữa hai quần thể (hai tập dữ liệu) có ý nghĩa thống kê hay không. Nếu sự khác biệt có ý nghĩa thống kê, thì xác suất rằng sự khác biệt là một sự dao động ngẫu nhiên do biến động lấy mẫu là rất thấp, và do đó, sự khác biệt được gây ra bởi thực tế là hai quần thể này đến từ hai phân phối riêng biệt. Nếu bạn coi dữ liệu từ hôm qua là quần thể nguồn và dữ liệu từ hôm nay là quần thể mục tiêu và chúng khác biệt về mặt thống kê, thì có khả năng phân phối dữ liệu cơ bản đã dịch chuyển giữa hôm qua và hôm nay.

31 Hamel Husain đã có một bài giảng tuyệt vời về lý do tại sao phát hiện độ lệch của TensorFlow Extended lại tệ đến vậy cho CS 329S: Thiết kế hệ thống học máy (Stanford, 2022). Bạn có thể tìm video trên YouTube.

Một lưu ý là chỉ vì sự khác biệt có ý nghĩa thống kê không có nghĩa là nó quan trọng trên thực tế. Tuy nhiên, một kinh nghiệm tốt là nếu bạn có thể phát hiện sự khác biệt từ một mẫu tương đối nhỏ, thì đó có thể là một sự khác biệt nghiêm trọng. Nếu cần một số lượng lớn mẫu để phát hiện, thì sự khác biệt có lẽ không đáng lo ngại.

Một kiểm định hai mẫu cơ bản là kiểm định Kolmogorov-Smirnov, còn được gọi là kiểm định K-S hoặc KS. 32 Đây là một kiểm định thống kê phi tham số, có nghĩa là nó không yêu cầu bất kỳ tham số nào của phân phối cơ bản để hoạt động. Nó không đưa ra bất kỳ giả định nào về phân phối cơ bản, có nghĩa là nó có thể hoạt động cho bất kỳ phân phối nào. Tuy nhiên, một nhược điểm lớn của kiểm định KS là nó chỉ có thể được sử dụng cho dữ liệu một chiều. Nếu các dự đoán và nhãn của mô hình của bạn là một chiều (số vô hướng), thì kiểm định KS hữu ích để phát hiện sự dịch chuyển nhãn hoặc dự đoán. Tuy nhiên, nó sẽ không hoạt động cho dữ liệu đa chiều, và các đặc trưng thường là đa chiều. 33 Kiểm định KS cũng có thể tốn kém và tạo ra quá nhiều cảnh báo dương tính giả. 34

Một kiểm định khác là Least-Squares Density Difference, một thuật toán dựa trên phương pháp ước tính sai số mật độ bình phương tối thiểu. 35 Ngoài ra còn có MMD, Maximum Mean Discrepancy (Gretton et al. 2012), một kỹ thuật dựa trên hạt nhân để kiểm định hai mẫu đa biến và biến thể của nó là Learned Kernel MMD (Liu et al. 2020). MMD phổ biến trong nghiên cứu, nhưng tại thời điểm viết cuốn sách này, tôi không biết bất kỳ công ty nào đang sử dụng nó trong công nghiệp. Alibi Detect là một gói mã nguồn mở tuyệt vời với việc triển khai nhiều thuật toán phát hiện dịch chuyển, như thể hiện trong Hình 8-2.

Bởi vì các kiểm định hai mẫu thường hoạt động tốt hơn trên dữ liệu chiều thấp hơn là dữ liệu chiều cao, nên rất khuyến khích bạn giảm chiều dữ liệu của mình trước khi thực hiện kiểm định hai mẫu trên đó. 36

32 I. M. Chakravarti, R. G. Laha, và J. Roy, Handbook of Methods of Applied Statistics, tập 1, Techniques of Computation, Descriptive Methods, and Statistical Inference (New York: Wiley, 1967).

33 Eric Feigelson và G. Jogesh Babu, 'Cẩn thận với kiểm định Kolmogorov-Smirnov!' Trung tâm Thống kê thiên văn, Đại học Penn State, https://oreil.ly/7AHcT.

34 Eric Breck, Marty Zinkevich, Neoklis Polyzotis, Steven Whang, và Sudip Roy, 'Kiểm định dữ liệu cho học máy,' Proceedings of SysML, 2019, https://oreil.ly/xoneh.

35 Li Bu, Cesare Alippi, và Dongbin Zhao, ' Một kiểm định phát hiện thay đổi không cần pdf dựa trên ước tính sai số mật độ,' IEEE Transactions on Neural Networks and Learning Systems 29, số 2 (Tháng 2 năm 2018): 324-34, https://oreil.ly/RD8Uy. Các tác giả khẳng định rằng phương pháp này hoạt động trên đầu vào đa chiều.

36 Stephan Rabanser, Stephan Günnemann, và Zachary C. Lipton, 'Thất bại lớn: Một nghiên cứu thực nghiệm về các phương pháp phát hiện dịch chuyển tập dữ liệu,' arXiv, ngày 29 tháng 10 năm 2018, https://oreil.ly/HxAwV.

Hình 8-2. Một số thuật toán phát hiện dịch chuyển được triển khai bởi Alibi Detect. Nguồn: Ảnh chụp màn hình từ kho lưu trữ GitHub của dự án

![Image](output_content/DMLS_artifacts/image_000084_20cd17427d7d1c749a1358e0e6fa56341061679f5e047a28c2376e9a0dfe1e45.png)

## Các khung thời gian để phát hiện dịch chuyển

Không phải tất cả các loại dịch chuyển đều giống nhau—một số khó phát hiện hơn những loại khác. Ví dụ, các dịch chuyển xảy ra ở các tốc độ khác nhau, và những thay đổi đột ngột dễ phát hiện hơn những thay đổi chậm, dần dần. 37 Các dịch chuyển cũng có thể xảy ra trên hai chiều: không gian hoặc thời gian. Dịch chuyển không gian là những dịch chuyển xảy ra trên các điểm truy cập, chẳng hạn như ứng dụng của bạn có một nhóm người dùng mới hoặc ứng dụng của bạn hiện được phục vụ trên một loại thiết bị khác. Dịch chuyển thời gian là những dịch chuyển xảy ra theo thời gian. Để phát hiện dịch chuyển thời gian, một cách tiếp cận phổ biến là coi dữ liệu đầu vào cho các ứng dụng ML là dữ liệu chuỗi thời gian. 38

37 Manuel Baena-García, José del Campo-Ávila, Raúl Fidalgo, Albert Bifet, Ricard Gavaldà, và Rafael MoralesBueno, 'Phương pháp phát hiện dịch chuyển sớm,' 2006, https://oreil.ly/Dnv0s.

38 Nandini Ramanan, Rasool Tahmasbi, Marjorie Sayer, Deokwoo Jung, Shalini Hemachandran, và Claudionor Nunes Coelho Jr., 'Phát hiện dịch chuyển thời gian thực trên dữ liệu chuỗi thời gian,' arXiv, ngày 12 tháng 10 năm 2021, https://oreil.ly/xmdqW.

Khi xử lý dịch chuyển thời gian, khung thời gian của dữ liệu chúng ta xem xét ảnh hưởng đến các dịch chuyển mà chúng ta có thể phát hiện. Nếu dữ liệu của bạn có chu kỳ hàng tuần, thì khung thời gian dưới một tuần sẽ không phát hiện được chu kỳ đó. Xem xét dữ liệu trong Hình 8-3. Nếu chúng ta sử dụng dữ liệu từ ngày 9 đến ngày 14 làm phân phối nguồn, thì ngày 15 trông giống như một sự dịch chuyển. Tuy nhiên, nếu chúng ta sử dụng dữ liệu từ ngày 1 đến ngày 14 làm phân phối nguồn, thì tất cả các điểm dữ liệu từ ngày 15 có khả năng được tạo ra bởi cùng phân phối đó. Như minh họa bởi ví dụ này, việc phát hiện dịch chuyển thời gian rất khó khi các dịch chuyển bị nhiễu bởi sự biến động theo mùa.

Hình 8-3. Việc một phân phối có bị dịch chuyển theo thời gian hay không phụ thuộc vào khung thời gian được chỉ định

![Image](output_content/DMLS_artifacts/image_000085_493527603dffcaf1985312ed1eebcb5aa5e1fbfb8593f530ab18681693f84703.png)

Khi tính toán các số liệu thống kê chạy theo thời gian, điều quan trọng là phải phân biệt giữa số liệu thống kê tích lũy và số liệu thống kê trượt. Số liệu thống kê trượt được tính toán trong một khung thời gian duy nhất, ví dụ, một giờ. Số liệu thống kê tích lũy được cập nhật liên tục với nhiều dữ liệu hơn. Điều này có nghĩa là, đối với đầu mỗi khung thời gian, độ chính xác trượt được đặt lại, trong khi độ chính xác trượt tích lũy thì không. Bởi vì số liệu thống kê tích lũy chứa thông tin từ các khung thời gian trước, chúng có thể che giấu những gì xảy ra trong một khung thời gian cụ thể. Hình 8-4 cho thấy một ví dụ về cách độ chính xác tích lũy có thể che giấu sự sụt giảm đột ngột về độ chính xác giữa giờ 16 và 18.

Hình 8-4. Độ chính xác tích lũy che giấu sự sụt giảm đột ngột về độ chính xác giữa giờ 16 và 18. Nguồn: Chỉnh sửa từ hình ảnh của MadeWithML

![Image](output_content/DMLS_artifacts/image_000086_bbd2da764ea41f7ed802219f550673e0b4e967b0680f0d882e822bade0fa535f.png)

Làm việc với dữ liệu trong không gian thời gian làm mọi thứ phức tạp hơn rất nhiều, đòi hỏi kiến thức về các kỹ thuật phân tích chuỗi thời gian như phân rã chuỗi thời gian, nằm ngoài phạm vi của cuốn sách này. Đối với những độc giả quan tâm đến phân rã chuỗi thời gian, đội ngũ kỹ sư của Lyft có một nghiên cứu điển hình tuyệt vời về cách họ phân rã dữ liệu chuỗi thời gian của mình để đối phó với tính thời vụ của thị trường.

Tính đến hôm nay, nhiều công ty sử dụng phân phối dữ liệu huấn luyện làm phân phối cơ sở và giám sát phân phối dữ liệu sản xuất ở một mức độ chi tiết nhất định, chẳng hạn như hàng giờ và hàng ngày. 39 Khung thời gian càng ngắn, bạn sẽ càng có thể phát hiện các thay đổi trong phân phối dữ liệu của mình nhanh hơn. Tuy nhiên, khung thời gian quá ngắn có thể dẫn đến các cảnh báo dịch chuyển sai, như ví dụ trong Hình 8-3.

Một số nền tảng, đặc biệt là những nền tảng xử lý phân tích dữ liệu thời gian thực như giám sát, cung cấp một hoạt động hợp nhất cho phép hợp nhất các số liệu thống kê từ các khung thời gian ngắn hơn để tạo ra các số liệu thống kê cho các khung thời gian lớn hơn. Ví dụ, bạn có thể tính toán các số liệu thống kê dữ liệu mà bạn quan tâm hàng giờ, sau đó hợp nhất các khối số liệu thống kê hàng giờ này thành các khung nhìn hàng ngày.

Các nền tảng giám sát tiên tiến hơn thậm chí còn thử tính năng phân tích nguyên nhân gốc (RCA) tự động phân tích các số liệu thống kê trên các kích thước khung thời gian khác nhau để phát hiện chính xác khung thời gian nơi xảy ra thay đổi dữ liệu. 40

39 Tôi đang nghiên cứu một giải pháp có thể xử lý mức độ chi tiết phút.

40 Cảm ơn Goku Mohandas đã chia sẻ mẹo này trên máy chủ Discord của MLOps.

## Giải quyết các dịch chuyển phân phối dữ liệu

Cách các công ty giải quyết các dịch chuyển dữ liệu phụ thuộc vào mức độ tinh vi của thiết lập cơ sở hạ tầng ML của họ. Ở một thái cực, chúng ta có các công ty mới bắt đầu với ML và vẫn đang nỗ lực đưa các mô hình ML vào sản xuất, vì vậy họ có thể chưa đạt đến điểm mà các dịch chuyển dữ liệu gây ra thảm họa cho họ. Tuy nhiên, tại một thời điểm nào đó trong tương lai – có thể ba tháng, có thể sáu tháng – họ có thể nhận ra rằng các mô hình đã triển khai ban đầu của họ đã xuống cấp đến mức gây hại nhiều hơn lợi. Khi đó, họ sẽ cần điều chỉnh các mô hình của mình cho phù hợp với các phân phối đã dịch chuyển hoặc thay thế chúng bằng các giải pháp khác.

Đồng thời, nhiều công ty cho rằng dịch chuyển dữ liệu là không thể tránh khỏi, vì vậy họ định kỳ huấn luyện lại mô hình của mình – mỗi tháng một lần, mỗi tuần một lần hoặc mỗi ngày một lần – bất kể mức độ dịch chuyển. Cách xác định tần suất tối ưu để huấn luyện lại mô hình là một quyết định quan trọng mà nhiều công ty vẫn xác định dựa trên cảm tính thay vì dữ liệu thực nghiệm. 41 Chúng ta sẽ thảo luận thêm về tần suất huấn luyện lại trong Chương 9.

Để làm cho một mô hình hoạt động với phân phối mới trong sản xuất, có ba cách tiếp cận chính. Cách thứ nhất là cách tiếp cận hiện đang thống trị nghiên cứu: huấn luyện mô hình bằng cách sử dụng các tập dữ liệu khổng lồ. Hy vọng ở đây là nếu tập dữ liệu huấn luyện đủ lớn, mô hình sẽ có thể học được một phân phối toàn diện đến mức bất kỳ điểm dữ liệu nào mà mô hình gặp phải trong sản xuất rất có thể sẽ đến từ phân phối này.

Cách tiếp cận thứ hai, ít phổ biến hơn trong nghiên cứu, là điều chỉnh một mô hình đã huấn luyện cho một phân phối mục tiêu mà không yêu cầu nhãn mới. Zhang et al. (2013) đã sử dụng các giải thích nhân quả cùng với việc nhúng hạt nhân của các phân phối có điều kiện và biên để hiệu chỉnh các dự đoán của mô hình cho cả dịch chuyển biến độc lập và dịch chuyển nhãn mà không sử dụng nhãn từ phân phối mục tiêu. 42 Tương tự, Zhao et al. (2020) đã đề xuất học biểu diễn bất biến miền: một kỹ thuật thích nghi miền không giám sát có thể học các biểu diễn dữ liệu bất biến đối với các phân phối thay đổi. 43 Tuy nhiên, lĩnh vực nghiên cứu này đang bị bỏ ngỏ nhiều và chưa được áp dụng rộng rãi trong công nghiệp. 44

41 Như Han-chung Lee, một người xem xét sớm, đã chỉ ra, điều này cũng là do các công ty nhỏ hơn không có đủ dữ liệu về mô hình của họ. Khi bạn không có nhiều dữ liệu, tốt hơn nên có một chế độ dựa trên thời gian hơn là điều chỉnh quá mức chế độ của bạn cho dữ liệu không đủ.

42 Kun Zhang, Bernhard Schölkopf, Krikamol Muandet, và Zhikun Wang, 'Domain Adaptation under Target and Conditional Shift,' Proceedings of the 30th International Conference on Machine Learning (2013), https://oreil.ly/C123l.

43 Han Zhao, Remi Tachet Des Combes, Kun Zhang, và Geoffrey Gordon, 'On Learning Invariant Representations for Domain Adaptation,' Proceedings of Machine Learning Research 97 (2019): 7523-32, https://oreil.ly/W78hH.

44 Zachary C. Lipton, Yu-Xiang Wang, và Alex Smola, 'Detecting and Correcting for Label Shift with Black Box Predictors,' arXiv, ngày 12 tháng 2 năm 2018, https://oreil.ly/zKSlj.

Cách tiếp cận thứ ba là điều thường được thực hiện trong ngành hiện nay: huấn luyện lại mô hình của bạn bằng cách sử dụng dữ liệu đã gắn nhãn từ phân phối mục tiêu. Tuy nhiên, việc huấn luyện lại mô hình của bạn không đơn giản. Huấn luyện lại có thể có nghĩa là huấn luyện lại mô hình của bạn từ đầu trên cả dữ liệu cũ và dữ liệu mới hoặc tiếp tục huấn luyện mô hình hiện có trên dữ liệu mới. Cách tiếp cận sau cũng được gọi là tinh chỉnh (fine-tuning).

Nếu bạn muốn huấn luyện lại mô hình của mình, có hai câu hỏi. Thứ nhất, liệu có nên huấn luyện mô hình từ đầu (huấn luyện lại không trạng thái) hay tiếp tục huấn luyện từ điểm kiểm tra cuối cùng (huấn luyện có trạng thái). Thứ hai, sử dụng dữ liệu nào: dữ liệu từ 24 giờ qua, tuần trước, 6 tháng qua, hay từ thời điểm dữ liệu bắt đầu dịch chuyển. Bạn có thể cần chạy các thử nghiệm để tìm ra chiến lược huấn luyện lại nào phù hợp nhất với mình. 45

Trong cuốn sách này, chúng tôi sử dụng 'huấn luyện lại' để chỉ cả huấn luyện từ đầu và tinh chỉnh. Chúng tôi sẽ thảo luận thêm về chiến lược huấn luyện lại trong chương tiếp theo.

Độc giả quen thuộc với tài liệu về dịch chuyển dữ liệu có thể thường thấy dịch chuyển dữ liệu được nhắc đến cùng với thích nghi miền (domain adaptation) và học chuyển giao (transfer learning). Nếu bạn coi một phân phối là một miền, thì câu hỏi về cách điều chỉnh mô hình của bạn cho các phân phối mới cũng tương tự như câu hỏi về cách điều chỉnh mô hình của bạn cho các miền khác nhau.

Tương tự, nếu bạn coi việc học một phân phối chung P(X, Y) là một nhiệm vụ, thì việc thích nghi một mô hình được huấn luyện trên một phân phối chung cho một phân phối chung khác có thể được coi là một dạng học chuyển giao. Như đã thảo luận trong Chương 4, học chuyển giao đề cập đến nhóm các phương pháp trong đó một mô hình được phát triển cho một nhiệm vụ được tái sử dụng làm điểm khởi đầu cho một mô hình trên nhiệm vụ thứ hai. Sự khác biệt là với học chuyển giao, bạn không huấn luyện lại mô hình cơ sở từ đầu cho nhiệm vụ thứ hai. Tuy nhiên, để điều chỉnh mô hình của bạn cho một phân phối mới, bạn có thể cần phải huấn luyện lại mô hình của mình từ đầu.

Giải quyết các dịch chuyển phân phối dữ liệu không nhất thiết phải bắt đầu sau khi các dịch chuyển đã xảy ra. Có thể thiết kế hệ thống của bạn để nó mạnh mẽ hơn trước các dịch chuyển. Một hệ thống sử dụng nhiều đặc trưng, và các đặc trưng khác nhau dịch chuyển ở các tốc độ khác nhau. Hãy tưởng tượng bạn đang xây dựng một mô hình để dự đoán liệu người dùng có tải xuống một ứng dụng hay không. Bạn có thể bị cám dỗ sử dụng thứ hạng của ứng dụng đó trên cửa hàng ứng dụng làm một đặc trưng vì các ứng dụng có thứ hạng cao hơn có xu hướng được tải xuống nhiều hơn. Tuy nhiên, thứ hạng ứng dụng thay đổi rất nhanh chóng. Thay vào đó, bạn có thể muốn phân loại thứ hạng của mỗi ứng dụng thành các danh mục chung như top 10, từ 11 đến 100, từ 101 đến 1.000, từ 1.001 đến 10.000, v.v. Đồng thời, các danh mục của ứng dụng có thể thay đổi ít thường xuyên hơn, nhưng chúng có thể có ít sức mạnh hơn để dự đoán liệu người dùng có tải xuống ứng dụng đó hay không. Khi chọn các đặc trưng cho mô hình của mình, bạn có thể muốn xem xét sự đánh đổi giữa hiệu suất và sự ổn định của một đặc trưng: một đặc trưng có thể rất tốt cho độ chính xác nhưng lại nhanh chóng suy giảm, buộc bạn phải huấn luyện mô hình của mình thường xuyên hơn.

45 Một số nhà cung cấp dịch vụ giám sát tuyên bố rằng các giải pháp của họ không chỉ có thể phát hiện khi nào mô hình của bạn cần được huấn luyện lại, mà còn cả dữ liệu nào để huấn luyện lại. Tôi chưa thể xác minh tính hợp lệ của những tuyên bố này.

Bạn cũng có thể muốn thiết kế hệ thống của mình để giúp nó dễ dàng thích nghi với các thay đổi hơn. Ví dụ, giá nhà ở có thể thay đổi nhanh hơn nhiều ở các thành phố lớn như San Francisco so với ở nông thôn Arizona, vì vậy một mô hình dự đoán giá nhà phục vụ nông thôn Arizona có thể cần được cập nhật ít thường xuyên hơn một mô hình phục vụ San Francisco. Nếu bạn sử dụng cùng một mô hình để phục vụ cả hai thị trường, bạn sẽ phải sử dụng dữ liệu từ cả hai thị trường để cập nhật mô hình của mình theo tốc độ mà San Francisco yêu cầu. Tuy nhiên, nếu bạn sử dụng một mô hình riêng cho mỗi thị trường, bạn có thể cập nhật từng mô hình khi cần thiết.

Trước khi chuyển sang phần tiếp theo, tôi muốn nhắc lại rằng không phải tất cả sự suy giảm hiệu suất của mô hình trong sản xuất đều đòi hỏi các giải pháp ML. Nhiều lỗi ML ngày nay vẫn do lỗi của con người gây ra. Nếu lỗi mô hình của bạn do lỗi của con người gây ra, trước tiên bạn cần tìm những lỗi đó để khắc phục chúng. Phát hiện dịch chuyển dữ liệu đã khó, nhưng xác định nguyên nhân gây ra dịch chuyển còn khó hơn.

## Giám sát và khả năng quan sát

Khi ngành công nghiệp nhận ra rằng nhiều điều có thể sai với hệ thống ML, nhiều công ty bắt đầu đầu tư vào giám sát và khả năng quan sát cho các hệ thống ML của họ trong sản xuất.

Giám sát và khả năng quan sát đôi khi được sử dụng thay thế cho nhau, nhưng chúng khác nhau. Giám sát đề cập đến hành động theo dõi, đo lường và ghi nhật ký các chỉ số khác nhau có thể giúp chúng ta xác định khi nào có điều gì đó không ổn. Khả năng quan sát có nghĩa là thiết lập hệ thống của chúng ta theo cách cung cấp cho chúng ta khả năng hiển thị vào hệ thống để giúp chúng ta điều tra xem điều gì đã sai. Quá trình thiết lập hệ thống của chúng ta theo cách này cũng được gọi là 'công cụ đo lường'. Ví dụ về công cụ đo lường là thêm bộ đếm thời gian vào các hàm của bạn, đếm NaNs trong các đặc trưng của bạn, theo dõi cách đầu vào được biến đổi qua các hệ thống của bạn, ghi nhật ký các sự kiện bất thường như đầu vào dài bất thường, v.v. Khả năng quan sát là một phần của giám sát. Nếu không có một mức độ khả năng quan sát nhất định, giám sát là không thể.

Giám sát là tất cả về các chỉ số. Vì hệ thống ML là hệ thống phần mềm, loại chỉ số đầu tiên bạn cần giám sát là các chỉ số vận hành. Các chỉ số này được thiết kế để truyền tải trạng thái sức khỏe của hệ thống của bạn. Chúng thường được chia thành ba cấp độ: mạng mà hệ thống chạy trên đó, máy mà hệ thống chạy trên đó và ứng dụng mà hệ thống chạy. Ví dụ về các chỉ số này là độ trễ; thông lượng; số lượng yêu cầu dự đoán mà mô hình của bạn nhận được trong phút, giờ, ngày qua; tỷ lệ phần trăm các yêu cầu trả về mã 2xx; sử dụng CPU/GPU; sử dụng bộ nhớ; v.v. Dù mô hình ML của bạn có tốt đến đâu, nếu hệ thống bị hỏng, bạn sẽ không được hưởng lợi từ nó.

Hãy xem một ví dụ. Một trong những đặc điểm quan trọng nhất của một hệ thống phần mềm trong sản xuất là tính khả dụng – tần suất hệ thống có sẵn để cung cấp hiệu suất hợp lý cho người dùng. Đặc điểm này được đo bằng thời gian hoạt động (uptime), tỷ lệ phần trăm thời gian hệ thống hoạt động. Các điều kiện để xác định xem một hệ thống có hoạt động hay không được định nghĩa trong các mục tiêu mức dịch vụ (SLO) hoặc thỏa thuận mức dịch vụ (SLA). Ví dụ, một SLA có thể quy định rằng dịch vụ được coi là hoạt động nếu nó có độ trễ trung bình dưới 200 ms và độ trễ ở phân vị thứ 99 dưới 2 giây.

Một nhà cung cấp dịch vụ có thể đưa ra một SLA quy định đảm bảo thời gian hoạt động của họ, chẳng hạn như 99,99% thời gian, và nếu đảm bảo này không được đáp ứng, họ sẽ hoàn tiền lại cho khách hàng. Ví dụ, tính đến tháng 10 năm 2021, dịch vụ AWS EC2 cung cấp tỷ lệ thời gian hoạt động hàng tháng ít nhất 99,99% (bốn số 9), và nếu tỷ lệ thời gian hoạt động hàng tháng thấp hơn mức đó, họ sẽ hoàn trả cho bạn một khoản tín dụng dịch vụ cho các khoản thanh toán EC2 trong tương lai. 46 Thời gian hoạt động hàng tháng 99,99% có nghĩa là dịch vụ chỉ được phép ngừng hoạt động hơn 4 phút một tháng, và 99,999% có nghĩa là chỉ 26 giây một tháng!

Tuy nhiên, đối với hệ thống ML, sức khỏe hệ thống vượt ra ngoài thời gian hoạt động của hệ thống. Nếu hệ thống ML của bạn hoạt động nhưng các dự đoán của nó là rác rưởi, người dùng của bạn sẽ không hài lòng. Một loại chỉ số khác mà bạn muốn giám sát là các chỉ số đặc thù ML cho bạn biết trạng thái sức khỏe của các mô hình ML của bạn.

## Các chỉ số đặc thù ML

Trong các chỉ số đặc thù ML, thường có bốn "vật phẩm" (artifacts) cần giám sát: các chỉ số liên quan đến độ chính xác của mô hình, các dự đoán, các đặc trưng và các đầu vào thô. Đây là các "vật phẩm" được tạo ra ở bốn giai đoạn khác nhau của một quy trình hệ thống ML, như được thể hiện trong Hình 8-5. "Vật phẩm" càng sâu trong quy trình, nó càng trải qua nhiều biến đổi, điều này làm cho một thay đổi trong "vật phẩm" đó càng có khả năng được gây ra bởi lỗi trong một trong những biến đổi đó. Tuy nhiên, "vật phẩm" càng trải qua nhiều biến đổi, nó càng trở nên có cấu trúc hơn và càng gần với các chỉ số mà bạn thực sự quan tâm, điều này giúp việc giám sát dễ dàng hơn. Chúng ta sẽ xem xét chi tiết từng "vật phẩm" này trong các phần sau.

Hình 8-5. Một vật phẩm càng trải qua nhiều biến đổi, những thay đổi của nó càng có khả năng do lỗi trong một trong những biến đổi đó gây ra

![Image](output_content/DMLS_artifacts/image_000087_942412c0e30d9ab23fd6d884d2460c3a7d5b726a4c25c3bfcd094309164f468f.png)

46 ' Thỏa thuận cấp độ dịch vụ điện toán Amazon,' Amazon Web Services, cập nhật lần cuối ngày 24 tháng 8 năm 2021, https://oreil.ly/5bjx9.

## Giám sát các chỉ số liên quan đến độ chính xác

Nếu hệ thống của bạn nhận được bất kỳ loại phản hồi nào từ người dùng cho các dự đoán mà nó đưa ra—nhấp chuột, ẩn, mua hàng, upvote, downvote, yêu thích, đánh dấu, chia sẻ, v.v.—bạn chắc chắn nên ghi nhật ký và theo dõi nó. Một số phản hồi có thể được sử dụng để suy ra nhãn tự nhiên, sau đó có thể được sử dụng để tính toán các chỉ số liên quan đến độ chính xác của mô hình của bạn. Các chỉ số liên quan đến độ chính xác là các chỉ số trực tiếp nhất giúp bạn quyết định liệu hiệu suất của mô hình có bị suy giảm hay không.

Ngay cả khi phản hồi không thể được sử dụng để suy ra nhãn tự nhiên trực tiếp, nó có thể được sử dụng để phát hiện những thay đổi trong hiệu suất của mô hình ML của bạn. Ví dụ, khi bạn đang xây dựng một hệ thống để đề xuất video tiếp theo cho người dùng xem trên YouTube, bạn muốn theo dõi không chỉ việc người dùng nhấp vào video được đề xuất (tỷ lệ nhấp), mà còn cả thời lượng người dùng dành cho video đó và liệu họ có xem hết video đó không (tỷ lệ hoàn thành). Nếu, theo thời gian, tỷ lệ nhấp vẫn giữ nguyên nhưng tỷ lệ hoàn thành giảm, điều đó có thể có nghĩa là hệ thống đề xuất của bạn đang trở nên tệ hơn. 47

Cũng có thể thiết kế hệ thống của bạn để bạn có thể thu thập phản hồi của người dùng. Ví dụ, Google Dịch có tùy chọn cho người dùng đánh giá tích cực hoặc tiêu cực một bản dịch, như thể hiện trong Hình 8-6. Nếu số lượt đánh giá tiêu cực mà hệ thống nhận được đột ngột tăng lên, có thể có vấn đề. Những lượt đánh giá tiêu cực này cũng có thể được sử dụng để hướng dẫn quá trình gắn nhãn, chẳng hạn như yêu cầu các chuyên gia con người tạo ra các bản dịch mới cho các mẫu có lượt đánh giá tiêu cực, để huấn luyện phiên bản tiếp theo của mô hình của họ.

Hình 8-6. Google Dịch cho phép người dùng đánh giá tích cực hoặc tiêu cực một bản dịch. Những phiếu bầu này sẽ được sử dụng để đánh giá chất lượng mô hình dịch của họ cũng như hướng dẫn quá trình gắn nhãn.

![Image](output_content/DMLS_artifacts/image_000088_3f22f55f9f737471aa7efdcac80bf9da00f336bf753979dfc928fd17e2ddecfd.png)

## Giám sát dự đoán

Dự đoán là vật phẩm phổ biến nhất để giám sát. Nếu đó là một nhiệm vụ hồi quy, mỗi dự đoán là một giá trị liên tục (ví dụ: giá dự đoán của một ngôi nhà), và nếu đó là một nhiệm vụ phân loại, mỗi dự đoán là một giá trị rời rạc tương ứng với hạng mục được dự đoán. Vì mỗi dự đoán thường chỉ là một con số (chiều thấp),

47 Hãy cẩn thận khi sử dụng tỷ lệ hoàn thành làm chỉ số để tối ưu hóa, vì nó có thể thiên vị hệ thống đề xuất của bạn đối với các video ngắn.

các dự đoán rất dễ hình dung, và các thống kê tóm tắt của chúng rất dễ tính toán và giải thích.

Bạn có thể giám sát các dự đoán để tìm sự dịch chuyển phân phối. Bởi vì các dự đoán có chiều thấp, việc tính toán các kiểm định hai mẫu để phát hiện xem phân phối dự đoán có bị dịch chuyển hay không cũng dễ dàng hơn. Sự dịch chuyển phân phối dự đoán cũng là một thước đo gián tiếp cho sự dịch chuyển phân phối đầu vào. Giả sử rằng hàm ánh xạ từ đầu vào đến đầu ra không thay đổi—các trọng số và bias của mô hình của bạn không thay đổi—thì một thay đổi trong phân phối dự đoán thường cho thấy một thay đổi trong phân phối đầu vào cơ bản.

Bạn cũng có thể giám sát các dự đoán để tìm bất kỳ điều kỳ lạ nào đang xảy ra, chẳng hạn như dự đoán một số lượng False bất thường liên tiếp. Có thể có một sự chậm trễ dài giữa các dự đoán và nhãn thực tế, như đã thảo luận trong phần 'Nhãn tự nhiên' ở trang 91. Những thay đổi trong các chỉ số liên quan đến độ chính xác có thể không rõ ràng trong nhiều ngày hoặc nhiều tuần, trong khi một mô hình dự đoán tất cả False trong 10 phút có thể được phát hiện ngay lập tức.

## Giám sát các đặc trưng

Các giải pháp giám sát ML trong ngành tập trung vào việc theo dõi các thay đổi trong các đặc trưng, cả các đặc trưng mà mô hình sử dụng làm đầu vào và các biến đổi trung gian từ đầu vào thô thành các đặc trưng cuối cùng. Giám sát đặc trưng hấp dẫn vì so với dữ liệu đầu vào thô, các đặc trưng được cấu trúc tốt theo một lược đồ được xác định trước. Bước đầu tiên của giám sát đặc trưng là xác thực đặc trưng: đảm bảo rằng các đặc trưng của bạn tuân theo một lược đồ mong đợi. Các lược đồ mong đợi thường được tạo từ dữ liệu huấn luyện hoặc từ lẽ thường. Nếu những kỳ vọng này bị vi phạm trong sản xuất, có thể có một sự dịch chuyển trong phân phối cơ bản. Ví dụ, đây là một số điều bạn có thể kiểm tra cho một đặc trưng nhất định:

- Nếu các giá trị min, max, hoặc median của một đặc trưng nằm trong một phạm vi chấp nhận được
- Nếu các giá trị của một đặc trưng thỏa mãn một định dạng biểu thức chính quy
- Nếu tất cả các giá trị của một đặc trưng thuộc về một tập hợp được xác định trước
- Nếu các giá trị của một đặc trưng luôn lớn hơn các giá trị của một đặc trưng khác

Bởi vì các đặc trưng thường được tổ chức thành các bảng—mỗi cột đại diện cho một đặc trưng và mỗi hàng đại diện cho một mẫu dữ liệu—xác thực đặc trưng còn được gọi là kiểm thử bảng hoặc xác thực bảng. Một số người gọi chúng là kiểm thử đơn vị cho dữ liệu. Có nhiều thư viện mã nguồn mở giúp bạn thực hiện xác thực đặc trưng cơ bản, và hai thư viện phổ biến nhất là Great Expectations và Deequ, của AWS. Hình 8-7 cho thấy một số chức năng xác thực đặc trưng tích hợp của Great Expectations và một ví dụ về cách sử dụng chúng.

Hình 8-7. Một số chức năng xác thực đặc trưng tích hợp của Great Expectations và một ví dụ về cách sử dụng chúng. Nguồn: Chỉnh sửa từ nội dung trong kho lưu trữ GitHub của Great Expectations

![Image](output_content/DMLS_artifacts/image_000089_bf2e4caafff2d5c4c959688ff8a3229c8322c6b2ac1334e28583a9b1242b8bd6.png)

Ngoài việc xác thực đặc trưng cơ bản, bạn cũng có thể sử dụng kiểm định hai mẫu để phát hiện xem phân phối cơ bản của một đặc trưng hoặc một tập hợp các đặc trưng có bị dịch chuyển hay không. Vì một đặc trưng hoặc một tập hợp các đặc trưng có thể có chiều cao, bạn có thể cần giảm chiều của chúng trước khi thực hiện kiểm định, điều này có thể làm cho kiểm định kém hiệu quả hơn.

Có bốn mối quan tâm chính khi thực hiện giám sát đặc trưng:

Một công ty có thể có hàng trăm mô hình trong sản xuất, và mỗi mô hình sử dụng hàng trăm, nếu không phải hàng nghìn, đặc trưng.

Ngay cả một việc đơn giản như tính toán thống kê tóm tắt cho tất cả các đặc trưng này mỗi giờ cũng có thể tốn kém, không chỉ về tài nguyên tính toán mà còn cả bộ nhớ sử dụng. Theo dõi, tức là, liên tục tính toán, quá nhiều chỉ số cũng có thể làm chậm hệ thống của bạn và tăng cả độ trễ mà người dùng của bạn trải nghiệm và thời gian bạn mất để phát hiện các bất thường trong hệ thống của bạn.

Mặc dù việc theo dõi các đặc trưng hữu ích cho mục đích gỡ lỗi, nhưng nó không mấy hữu ích cho việc phát hiện sự suy giảm hiệu suất mô hình.

Về lý thuyết, một dịch chuyển phân phối nhỏ có thể gây ra lỗi thảm khốc, nhưng trên thực tế, những thay đổi nhỏ của từng đặc trưng có thể không gây hại đến hiệu suất của mô hình chút nào. Phân phối đặc trưng dịch chuyển liên tục, và hầu hết những thay đổi này đều lành tính. 48 Nếu bạn muốn được cảnh báo mỗi khi một đặc trưng có vẻ đã dịch chuyển, bạn có thể sớm bị choáng ngợp bởi các cảnh báo và nhận ra rằng hầu hết các cảnh báo này là dương tính giả. Điều này có thể gây ra hiện tượng gọi là 'mệt mỏi cảnh báo' (alert fatigue) khi nhóm giám sát ngừng chú ý đến các cảnh báo vì chúng quá thường xuyên. Vấn đề giám sát đặc trưng trở thành vấn đề cố gắng quyết định dịch chuyển đặc trưng nào là quan trọng và dịch chuyển nào không.

Việc trích xuất đặc trưng thường được thực hiện qua nhiều bước (chẳng hạn như điền giá trị thiếu và chuẩn hóa), sử dụng nhiều thư viện (chẳng hạn như pandas, Spark), trên nhiều dịch vụ (chẳng hạn như BigQuery hoặc Snowflake).

Bạn có thể có một cơ sở dữ liệu quan hệ làm đầu vào cho quá trình trích xuất đặc trưng và một mảng NumPy làm đầu ra. Ngay cả khi bạn phát hiện một thay đổi có hại trong một đặc trưng, có thể không thể phát hiện xem thay đổi này là do sự thay đổi trong phân phối đầu vào cơ bản hay do lỗi trong một trong nhiều bước xử lý.

Lược đồ mà các đặc trưng của bạn tuân theo có thể thay đổi theo thời gian.

Nếu bạn không có cách nào để phiên bản hóa lược đồ của mình và ánh xạ từng đặc trưng của bạn với lược đồ mong đợi của nó, nguyên nhân của cảnh báo được báo cáo có thể do lược đồ không khớp chứ không phải do sự thay đổi trong dữ liệu.

Những mối quan tâm này không phải là để bác bỏ tầm quan trọng của việc giám sát đặc trưng; những thay đổi trong không gian đặc trưng là một nguồn tín hiệu hữu ích để hiểu tình trạng của hệ thống ML của bạn. Hy vọng rằng, việc suy nghĩ về những mối quan tâm này có thể giúp bạn chọn một giải pháp giám sát đặc trưng phù hợp với mình.

## Giám sát đầu vào thô

Như đã thảo luận trong phần trước, một thay đổi trong các đặc trưng có thể do các vấn đề trong các bước xử lý chứ không phải do các thay đổi trong dữ liệu. Điều gì sẽ xảy ra nếu chúng ta giám sát các đầu vào thô trước khi chúng được xử lý? Dữ liệu đầu vào thô có thể không dễ giám sát hơn, vì nó có thể đến từ nhiều nguồn khác nhau theo các định dạng khác nhau, tuân theo nhiều cấu trúc khác nhau. Cách nhiều quy trình làm việc ML được thiết lập ngày nay cũng khiến các kỹ sư ML không thể truy cập trực tiếp vào dữ liệu đầu vào thô, vì dữ liệu đầu vào thô thường được quản lý bởi một nhóm nền tảng dữ liệu, những người xử lý và di chuyển dữ liệu đến một vị trí như một kho dữ liệu, và các kỹ sư ML chỉ có thể truy vấn dữ liệu từ kho dữ liệu đó nơi dữ liệu đã được xử lý một phần. Do đó, việc giám sát đầu vào thô thường là trách nhiệm của nhóm nền tảng dữ liệu, không phải nhóm khoa học dữ liệu hoặc ML. Do đó, nó nằm ngoài phạm vi của cuốn sách này.

48 Rabanser, Günnemann, và Lipton, 'Thất bại lớn.'

Cho đến nay, chúng ta đã thảo luận về các loại chỉ số khác nhau cần giám sát, từ các chỉ số vận hành thường được sử dụng cho các hệ thống phần mềm đến các chỉ số đặc thù ML giúp bạn theo dõi tình trạng của các mô hình ML của mình. Trong phần tiếp theo, chúng ta sẽ thảo luận về hộp công cụ mà bạn có thể sử dụng để hỗ trợ giám sát chỉ số.

## Hộp công cụ giám sát

Đo lường, theo dõi và diễn giải các chỉ số cho các hệ thống phức tạp là một nhiệm vụ không hề đơn giản, và các kỹ sư dựa vào một bộ công cụ để giúp họ thực hiện điều đó. Ngành công nghiệp thường coi các chỉ số, nhật ký và dấu vết là ba trụ cột của giám sát. Tuy nhiên, tôi thấy sự phân biệt của chúng không rõ ràng. Chúng dường như được tạo ra từ góc độ của những người phát triển hệ thống giám sát: dấu vết là một dạng nhật ký và các chỉ số có thể được tính toán từ nhật ký. Trong phần này, tôi muốn tập trung vào bộ công cụ từ góc độ của người dùng hệ thống giám sát: nhật ký, bảng điều khiển và cảnh báo.

## Nhật ký

Các hệ thống phần mềm truyền thống dựa vào nhật ký để ghi lại các sự kiện được tạo ra trong thời gian chạy. Một sự kiện là bất cứ điều gì có thể gây tò mò cho các nhà phát triển hệ thống, tại thời điểm sự kiện xảy ra hoặc sau này cho mục đích gỡ lỗi và phân tích. Ví dụ về các sự kiện là khi một container khởi động, lượng bộ nhớ nó chiếm, khi một hàm được gọi, khi hàm đó kết thúc chạy, các hàm khác mà hàm này gọi, đầu vào và đầu ra của hàm đó, v.v. Ngoài ra, đừng quên ghi lại các sự cố, dấu vết ngăn xếp, mã lỗi và nhiều hơn nữa. Theo lời của Ian Malpass tại Etsy, 'Nếu nó di chuyển, chúng tôi theo dõi nó.' 49 Họ cũng theo dõi những thứ chưa thay đổi, phòng khi chúng sẽ di chuyển sau này.

Số lượng nhật ký có thể tăng lên rất lớn rất nhanh chóng. Ví dụ, trở lại năm 2019, ứng dụng hẹn hò Badoo đã xử lý 20 tỷ sự kiện mỗi ngày. 50 Khi có điều gì đó không ổn, bạn sẽ cần truy vấn nhật ký của mình để tìm chuỗi các sự kiện đã gây ra nó, một quá trình có thể giống như tìm kim trong đống rơm.

Trong những ngày đầu triển khai phần mềm, một ứng dụng có thể là một dịch vụ duy nhất. Khi có điều gì đó xảy ra, bạn biết điều đó xảy ra ở đâu. Nhưng ngày nay, một hệ thống có thể bao gồm nhiều thành phần khác nhau: containers, schedulers, microservices, polyglot persistence, mesh routing, ephemeral auto-scaling instances, serverless Lambda functions. Một yêu cầu có thể thực hiện 20-30 bước nhảy từ khi nó được gửi cho đến khi nhận được phản hồi. Phần khó khăn có thể không phải là phát hiện khi nào có điều gì đó xảy ra, mà là vấn đề ở đâu. 51

49 Ian Malpass, 'Đo lường bất cứ thứ gì, Đo lường mọi thứ,' Code as Craft, ngày 15 tháng 2 năm 2011, https://oreil.ly/3KF1K.

50 Andrew Morgan, 'Kỹ thuật dữ liệu tại Badoo: Xử lý 20 tỷ sự kiện mỗi ngày,' InfoQ, ngày 9 tháng 8 năm 2019, https://oreil.ly/qnnuV.

51 Charity Majors, 'Khả năng quan sát—Một hồi tưởng 3 năm,' The New Stack, ngày 6 tháng 8 năm 2019, https://oreil.ly/Logby.

Khi chúng ta ghi lại một sự kiện, chúng ta muốn làm cho việc tìm kiếm nó sau này trở nên dễ dàng nhất có thể. Thực hành này với kiến trúc microservice được gọi là truy vết phân tán. Chúng ta muốn cung cấp cho mỗi tiến trình một ID duy nhất để khi có điều gì đó không ổn, thông báo lỗi (hy vọng) sẽ chứa ID đó. Điều này cho phép chúng ta tìm kiếm các thông báo nhật ký liên quan đến nó. Chúng ta cũng muốn ghi lại với mỗi sự kiện tất cả các siêu dữ liệu cần thiết: thời gian xảy ra, dịch vụ nơi nó xảy ra, hàm được gọi, người dùng liên quan đến tiến trình (nếu có), v.v.

Vì nhật ký đã trở nên quá lớn và khó quản lý, đã có nhiều công cụ được phát triển để giúp các công ty quản lý và phân tích nhật ký. Thị trường quản lý nhật ký ước tính trị giá 2,3 tỷ USD vào năm 2021, và dự kiến sẽ tăng lên 4,1 tỷ USD vào năm 2026. 52

Phân tích hàng tỷ sự kiện được ghi nhật ký thủ công là vô ích, vì vậy nhiều công ty sử dụng ML để phân tích nhật ký. Một trường hợp sử dụng ML trong phân tích nhật ký là phát hiện bất thường: để phát hiện các sự kiện bất thường trong hệ thống của bạn. Một mô hình tinh vi hơn thậm chí có thể phân loại từng sự kiện theo mức độ ưu tiên của nó như bình thường, bất thường, ngoại lệ, lỗi và nghiêm trọng.

Một trường hợp sử dụng khác của ML trong phân tích nhật ký là khi một dịch vụ thất bại, có thể hữu ích khi biết xác suất các dịch vụ liên quan bị ảnh hưởng. Điều này có thể đặc biệt hữu ích khi hệ thống bị tấn công mạng.

Nhiều công ty xử lý nhật ký theo quy trình hàng loạt. Trong kịch bản này, bạn thu thập một số lượng lớn nhật ký, sau đó định kỳ truy vấn chúng để tìm các sự kiện cụ thể bằng SQL hoặc xử lý chúng bằng một quy trình hàng loạt như trong một cụm Spark, Hadoop hoặc Hive. Điều này làm cho việc xử lý nhật ký hiệu quả vì bạn có thể tận dụng các quy trình phân tán và MapReduce để tăng thông lượng xử lý của mình. Tuy nhiên, vì bạn xử lý nhật ký định kỳ, bạn chỉ có thể phát hiện các vấn đề định kỳ.

Để phát hiện các bất thường trong nhật ký của bạn ngay khi chúng xảy ra, bạn muốn xử lý các sự kiện của mình ngay khi chúng được ghi nhật ký. Điều này làm cho việc xử lý nhật ký trở thành một vấn đề xử lý luồng. 53 Bạn có thể sử dụng vận chuyển thời gian thực như Kafka hoặc Amazon Kinesis để vận chuyển các sự kiện ngay khi chúng được ghi nhật ký. Để tìm kiếm các sự kiện có đặc điểm cụ thể trong thời gian thực, bạn có thể tận dụng một công cụ SQL luồng như KSQL hoặc Flink SQL.

52 'Quy mô thị trường quản lý nhật ký, thị phần và dự báo thị trường toàn cầu đến năm 2026,' MarketsandMarkets, 2021, https://oreil.ly/q0xgh.

53 Đối với những độc giả không quen thuộc với xử lý luồng, vui lòng tham khảo phần 'Xử lý hàng loạt so với xử lý luồng' ở trang 78.

## Bảng điều khiển

Một bức tranh đáng giá ngàn lời nói. Một loạt các con số có thể không có ý nghĩa gì đối với bạn, nhưng việc trực quan hóa chúng trên một biểu đồ có thể tiết lộ các mối quan hệ giữa các con số này. Các bảng điều khiển để trực quan hóa các chỉ số rất quan trọng cho việc giám sát.

Một công dụng khác của bảng điều khiển là làm cho việc giám sát trở nên dễ tiếp cận đối với những người không phải kỹ sư. Giám sát không chỉ dành cho các nhà phát triển hệ thống, mà còn dành cho các bên liên quan không thuộc kỹ thuật bao gồm quản lý sản phẩm và nhà phát triển kinh doanh.

Mặc dù biểu đồ có thể giúp ích rất nhiều trong việc hiểu các chỉ số, nhưng chúng không đủ. Bạn vẫn cần kinh nghiệm và kiến thức thống kê. Hãy xem xét hai biểu đồ trong Hình 8-8. Điều duy nhất rõ ràng từ những biểu đồ này là mất mát dao động rất nhiều. Nếu có sự dịch chuyển phân phối trong bất kỳ biểu đồ nào trong số hai biểu đồ này, tôi không thể nói được. Dễ dàng hơn khi vẽ một biểu đồ để vẽ một đường ngoằn ngoèo hơn là hiểu ý nghĩa của đường ngoằn ngoèo này.

Hình 8-8. Biểu đồ hữu ích để hiểu các con số, nhưng chúng không đủ

![Image](output_content/DMLS_artifacts/image_000090_0101d65bcd2c3a3fb16a69ee61f6f86a8ec3624e3c50257e90fdd80335a2028e.png)

Các chỉ số quá mức trên bảng điều khiển cũng có thể phản tác dụng, một hiện tượng được gọi là 'dashboard rot' (bảng điều khiển mục nát). Điều quan trọng là phải chọn đúng chỉ số hoặc trừu tượng hóa các chỉ số cấp thấp hơn để tính toán các tín hiệu cấp cao hơn có ý nghĩa hơn cho các tác vụ cụ thể của bạn.

## Cảnh báo

Khi hệ thống giám sát của chúng ta phát hiện điều gì đó đáng ngờ, cần thiết phải cảnh báo đúng người về điều đó. Một cảnh báo bao gồm ba thành phần sau:

Một chính sách cảnh báo

Điều này mô tả điều kiện cho một cảnh báo. Bạn có thể muốn tạo một cảnh báo khi một chỉ số vượt quá ngưỡng, tùy chọn trong một khoảng thời gian nhất định. Ví dụ, bạn có thể muốn được thông báo khi độ chính xác của mô hình dưới 90% hoặc độ trễ phản hồi HTTP cao hơn một giây trong ít nhất 10 phút.

Các kênh thông báo

Những kênh này mô tả ai sẽ được thông báo khi điều kiện được đáp ứng. Các cảnh báo sẽ được hiển thị trong dịch vụ giám sát mà bạn sử dụng, chẳng hạn như Amazon CloudWatch hoặc GCP Cloud Monitoring, nhưng bạn cũng muốn thông báo cho những người có trách nhiệm khi họ không sử dụng các dịch vụ giám sát này. Ví dụ, bạn có thể cấu hình cảnh báo của mình được gửi đến một địa chỉ email như mlops-monitoring@ [tên miền email công ty của bạn], hoặc đăng lên một kênh Slack như #mlops-monitoring hoặc đến PagerDuty.

Mô tả cảnh báo

Điều này giúp người được cảnh báo hiểu điều gì đang xảy ra. Mô tả phải càng chi tiết càng tốt, chẳng hạn như:

## Độ chính xác mô hình đề xuất dưới 90%

${timestamp}: Cảnh báo này bắt nguồn từ dịch vụ ${service-name}

Tùy thuộc vào đối tượng của cảnh báo, thường cần phải làm cho cảnh báo có thể thực hiện được bằng cách cung cấp hướng dẫn giảm thiểu hoặc một runbook (sổ tay vận hành), một bộ sưu tập các quy trình và hoạt động thường xuyên có thể giúp xử lý cảnh báo.

Mệt mỏi cảnh báo là một hiện tượng có thật, như đã thảo luận trước đó trong chương này. Mệt mỏi cảnh báo có thể gây nản lòng – không ai thích bị đánh thức giữa đêm vì một việc nằm ngoài trách nhiệm của họ. Nó cũng nguy hiểm – việc tiếp xúc với các cảnh báo tầm thường có thể khiến mọi người mất cảnh giác với các cảnh báo quan trọng. Điều quan trọng là phải đặt ra các điều kiện có ý nghĩa để chỉ gửi các cảnh báo quan trọng.

## Khả năng quan sát

Kể từ giữa những năm 2010, ngành công nghiệp đã bắt đầu sử dụng thuật ngữ 'khả năng quan sát' thay vì 'giám sát'. Giám sát không đưa ra bất kỳ giả định nào về mối quan hệ giữa trạng thái nội bộ của hệ thống và đầu ra của nó. Bạn giám sát các đầu ra bên ngoài của hệ thống để tìm ra khi có điều gì đó không ổn bên trong hệ thống—không có gì đảm bảo rằng các đầu ra bên ngoài sẽ giúp bạn tìm ra điều gì đã sai.

Trong những ngày đầu triển khai phần mềm, các hệ thống phần mềm đủ đơn giản để việc giám sát các đầu ra bên ngoài là đủ cho việc bảo trì phần mềm. Một hệ thống thường chỉ bao gồm một vài thành phần, và một nhóm thường có quyền kiểm soát toàn bộ codebase. Nếu có điều gì đó không ổn, có thể thực hiện các thay đổi đối với hệ thống để kiểm tra và tìm ra điều gì đã sai.

Tuy nhiên, các hệ thống phần mềm đã phát triển phức tạp hơn đáng kể trong thập kỷ qua. Ngày nay, một hệ thống phần mềm bao gồm nhiều thành phần. Nhiều thành phần trong số này là các dịch vụ được điều hành bởi các công ty khác — tất cả các dịch vụ đám mây gốc — điều này có nghĩa là một nhóm thậm chí không có quyền kiểm soát bên trong tất cả các thành phần của hệ thống của họ. Khi có điều gì đó không ổn, một nhóm không còn có thể chỉ đơn giản tháo rời hệ thống của họ để tìm ra. Nhóm phải dựa vào các đầu ra bên ngoài của hệ thống của họ để tìm hiểu những gì đang diễn ra bên trong.

Khả năng quan sát là một thuật ngữ được sử dụng để giải quyết thách thức này. Đây là một khái niệm được rút ra từ lý thuyết điều khiển, và nó đề cập đến việc mang lại 'khả năng hiển thị tốt hơn trong việc hiểu hành vi phức tạp của phần mềm bằng cách sử dụng [đầu ra] thu thập từ hệ thống trong thời gian chạy.' 54

## Đo từ xa (Telemetry)

Các đầu ra của hệ thống được thu thập trong thời gian chạy cũng được gọi là telemetry. Telemetry là một thuật ngữ khác đã xuất hiện trong ngành giám sát phần mềm trong thập kỷ qua. Từ 'telemetry' xuất phát từ gốc Hy Lạp tele, có nghĩa là 'từ xa,' và metron, có nghĩa là 'đo lường.' Vì vậy, telemetry về cơ bản có nghĩa là 'đo lường từ xa.' Trong ngữ cảnh giám sát, nó đề cập đến các nhật ký và chỉ số được thu thập từ các thành phần từ xa như dịch vụ đám mây hoặc ứng dụng chạy trên thiết bị của khách hàng.

Nói cách khác, khả năng quan sát đưa ra một giả định mạnh mẽ hơn so với giám sát truyền thống: rằng trạng thái nội bộ của một hệ thống có thể được suy ra từ kiến thức về các đầu ra bên ngoài của nó. Trạng thái nội bộ có thể là trạng thái hiện tại, chẳng hạn như 'sử dụng GPU ngay bây giờ,' và trạng thái lịch sử, chẳng hạn như 'sử dụng GPU trung bình trong ngày qua.'

Khi có điều gì đó không ổn với một hệ thống có khả năng quan sát, chúng ta sẽ có thể tìm ra điều gì đã sai bằng cách xem xét nhật ký và chỉ số của hệ thống mà không cần gửi mã mới đến hệ thống. Khả năng quan sát là về việc trang bị hệ thống của bạn theo cách để đảm bảo rằng đủ thông tin về thời gian chạy của hệ thống được thu thập và phân tích.

54 Suman Karumuri, Franco Solleza, Stan Zdonik, và Nesime Tatbul, 'Hướng tới quản lý dữ liệu khả năng quan sát ở quy mô,' ACM SIGMOD Record 49, số 4 (Tháng 12 năm 2020): 18-23, https://oreil.ly/oS5hn.

Giám sát xoay quanh các chỉ số, và các chỉ số thường được tổng hợp. Khả năng quan sát cho phép các chỉ số chi tiết hơn, để bạn có thể biết không chỉ khi hiệu suất của mô hình bị suy giảm mà còn cả loại đầu vào nào hoặc nhóm người dùng nào hoặc trong khoảng thời gian nào mô hình bị suy giảm. Ví dụ, bạn phải có khả năng truy vấn nhật ký của mình để trả lời các câu hỏi như: 'hiển thị cho tôi tất cả người dùng mà mô hình A đã trả về các dự đoán sai trong giờ qua, được nhóm theo mã zip của họ' hoặc 'hiển thị cho tôi các yêu cầu ngoại lai trong 10 phút qua' hoặc 'hiển thị cho tôi tất cả các đầu ra trung gian của đầu vào này thông qua hệ thống.' Để đạt được điều này, bạn cần đã ghi nhật ký các đầu ra của hệ thống bằng các thẻ và các từ khóa nhận dạng khác để cho phép các đầu ra này sau đó được cắt và chia theo các chiều dữ liệu khác nhau của bạn.

Trong ML, khả năng quan sát bao gồm cả khả năng giải thích (interpretability). Khả năng giải thích giúp chúng ta hiểu cách một mô hình ML hoạt động, và khả năng quan sát giúp chúng ta hiểu cách toàn bộ hệ thống ML, bao gồm cả mô hình ML, hoạt động. Ví dụ, khi hiệu suất của một mô hình bị suy giảm trong giờ qua, việc có thể giải thích đặc trưng nào đóng góp nhiều nhất vào tất cả các dự đoán sai được đưa ra trong giờ qua sẽ giúp tìm ra điều gì đã sai với hệ thống và cách khắc phục nó. 55

Trong phần này, chúng ta đã thảo luận nhiều khía cạnh của việc giám sát, từ dữ liệu cần giám sát và các chỉ số cần theo dõi đến các công cụ khác nhau để giám sát và khả năng quan sát. Mặc dù giám sát là một khái niệm mạnh mẽ, nhưng nó vốn dĩ thụ động. Bạn chờ một sự dịch chuyển xảy ra để phát hiện nó. Giám sát giúp phát hiện vấn đề mà không khắc phục nó. Trong phần tiếp theo, chúng ta sẽ giới thiệu học liên tục, một mô hình có thể chủ động giúp bạn cập nhật mô hình của mình để giải quyết các dịch chuyển.

## Tóm tắt

Đây có lẽ là chương thử thách nhất đối với tôi khi viết cuốn sách này. Lý do là mặc dù tầm quan trọng của việc hiểu cách thức và lý do hệ thống ML thất bại trong sản xuất, tài liệu xung quanh vấn đề này còn hạn chế. Chúng ta thường nghĩ rằng nghiên cứu đi trước sản xuất, nhưng đây là một lĩnh vực của ML mà nghiên cứu vẫn đang cố gắng bắt kịp sản xuất.

Để hiểu về các lỗi của hệ thống ML, chúng tôi đã phân biệt giữa hai loại lỗi: lỗi hệ thống phần mềm (những lỗi cũng xảy ra với các hệ thống không phải ML) và lỗi đặc thù ML. Mặc dù phần lớn các lỗi ML ngày nay không đặc thù ML, nhưng khi các công cụ và cơ sở hạ tầng xung quanh MLOps trưởng thành, điều này có thể thay đổi.

Chúng ta đã thảo luận về ba nguyên nhân chính gây ra lỗi đặc thù ML: dữ liệu sản xuất khác với dữ liệu huấn luyện, các trường hợp biên và vòng lặp phản hồi thoái hóa. Hai nguyên nhân đầu tiên liên quan đến dữ liệu, trong khi nguyên nhân cuối cùng liên quan đến thiết kế hệ thống vì nó xảy ra khi đầu ra của hệ thống ảnh hưởng đến đầu vào của chính hệ thống đó.

55 Xem phần 'Tầm quan trọng của đặc trưng' ở trang 142.

Chúng ta đã tập trung vào một thất bại đã thu hút nhiều sự chú ý trong những năm gần đây: sự dịch chuyển phân phối dữ liệu. Chúng ta đã xem xét ba loại dịch chuyển: dịch chuyển biến độc lập (covariate shift), dịch chuyển nhãn (label shift) và dịch chuyển khái niệm (concept drift). Mặc dù nghiên cứu về dịch chuyển phân phối là một lĩnh vực phụ đang phát triển của nghiên cứu ML, cộng đồng nghiên cứu vẫn chưa tìm thấy một câu chuyện chuẩn. Các bài báo khác nhau gọi cùng một hiện tượng bằng những tên khác nhau. Nhiều nghiên cứu vẫn dựa trên giả định rằng chúng ta biết trước phân phối sẽ dịch chuyển như thế nào hoặc có các nhãn cho dữ liệu từ cả phân phối nguồn và phân phối mục tiêu. Tuy nhiên, trên thực tế, chúng ta không biết dữ liệu tương lai sẽ như thế nào, và việc lấy nhãn cho dữ liệu mới có thể tốn kém, chậm hoặc đơn giản là không khả thi.

Để có thể phát hiện các dịch chuyển, chúng ta cần giám sát các hệ thống đã triển khai của mình. Giám sát là một tập hợp các thực hành quan trọng đối với bất kỳ hệ thống kỹ thuật phần mềm nào trong sản xuất, không chỉ ML, và đây là một lĩnh vực của ML mà chúng ta nên học hỏi càng nhiều càng tốt từ thế giới DevOps.

Giám sát là tất cả về các chỉ số. Chúng ta đã thảo luận về các chỉ số khác nhau cần giám sát: các chỉ số vận hành – các chỉ số nên được giám sát với bất kỳ hệ thống phần mềm nào như độ trễ, thông lượng và sử dụng CPU – và các chỉ số đặc thù ML. Giám sát có thể được áp dụng cho các chỉ số liên quan đến độ chính xác, các dự đoán, các đặc trưng và/hoặc các đầu vào thô.

Giám sát khó khăn vì ngay cả khi việc tính toán các chỉ số là rẻ, việc hiểu các chỉ số không hề đơn giản. Dễ dàng xây dựng bảng điều khiển để hiển thị biểu đồ, nhưng khó khăn hơn nhiều để hiểu một biểu đồ có ý nghĩa gì, liệu nó có cho thấy dấu hiệu dịch chuyển hay không, và nếu có dịch chuyển, liệu nó có phải do thay đổi phân phối dữ liệu cơ bản hay do lỗi trong quy trình. Cần có sự hiểu biết về thống kê để hiểu được các con số và biểu đồ.

Phát hiện sự suy giảm hiệu suất mô hình trong sản xuất là bước đầu tiên. Bước tiếp theo là cách điều chỉnh hệ thống của chúng ta để thích ứng với môi trường thay đổi, mà chúng ta sẽ thảo luận trong chương tiếp theo.

<div class="page-break"></div>

## CHƯƠNG 9 Học liên tục và Kiểm thử trong sản xuất

Trong Chương 8, chúng ta đã thảo luận về nhiều cách mà hệ thống ML có thể thất bại trong sản xuất. Chúng ta đã tập trung vào một vấn đề đặc biệt nan giải đã tạo ra nhiều cuộc thảo luận giữa các nhà nghiên cứu và thực tiễn: sự dịch chuyển phân phối dữ liệu. Chúng ta cũng đã thảo luận về nhiều kỹ thuật và công cụ giám sát để phát hiện sự dịch chuyển phân phối dữ liệu.

Chương này là phần tiếp nối của cuộc thảo luận này: làm thế nào chúng ta điều chỉnh mô hình của mình để thích nghi với sự dịch chuyển phân phối dữ liệu? Câu trả lời là bằng cách cập nhật liên tục các mô hình ML của chúng ta. Chúng ta sẽ bắt đầu với cuộc thảo luận về học liên tục là gì và những thách thức của nó – tiết lộ: học liên tục chủ yếu là một vấn đề về cơ sở hạ tầng. Sau đó, chúng ta sẽ đưa ra một kế hoạch bốn giai đoạn để biến học liên tục thành hiện thực.

Sau khi bạn đã thiết lập cơ sở hạ tầng để cho phép bạn cập nhật mô hình của mình thường xuyên như mong muốn, bạn có thể muốn xem xét câu hỏi mà hầu hết mọi kỹ sư ML tôi gặp đều hỏi: 'Tôi nên huấn luyện lại mô hình của mình thường xuyên như thế nào?' Câu hỏi này là trọng tâm của phần tiếp theo của cuốn sách.

Nếu mô hình được huấn luyện lại để thích nghi với môi trường thay đổi, việc đánh giá nó trên một tập kiểm thử tĩnh là không đủ. Chúng ta sẽ đề cập đến một khái niệm có vẻ đáng sợ nhưng cần thiết: kiểm thử trong sản xuất. Quá trình này là một cách để kiểm thử hệ thống của bạn với dữ liệu thực tế trong sản xuất để đảm bảo rằng mô hình đã cập nhật của bạn thực sự hoạt động mà không gây ra hậu quả thảm khốc.

Các chủ đề trong chương này và chương trước có mối liên hệ chặt chẽ. Kiểm thử trong sản xuất bổ sung cho giám sát. Nếu giám sát có nghĩa là thụ động theo dõi đầu ra của bất kỳ mô hình nào đang được sử dụng, thì kiểm thử trong sản xuất có nghĩa là chủ động chọn mô hình nào để tạo ra đầu ra để chúng ta có thể đánh giá nó. Mục tiêu của cả giám sát và kiểm thử trong sản xuất là hiểu hiệu suất của mô hình và tìm ra khi nào cần cập nhật nó. Mục tiêu của học liên tục là tự động hóa việc cập nhật một cách an toàn và hiệu quả. Tất cả các khái niệm này cho phép chúng ta thiết kế một hệ thống ML có thể bảo trì và thích nghi với các môi trường thay đổi.

Đây là chương mà tôi hào hứng nhất khi viết, và tôi hy vọng rằng tôi cũng có thể khiến bạn hào hứng về nó!

## Học liên tục

Khi nghe 'học liên tục,' nhiều người nghĩ đến mô hình huấn luyện trong đó một mô hình tự cập nhật với mỗi mẫu đến trong sản xuất. Rất ít công ty thực sự làm điều đó. Thứ nhất, nếu mô hình của bạn là một mạng thần kinh, việc học với mỗi mẫu đến khiến nó dễ bị quên thảm khốc. Quên thảm khốc đề cập đến xu hướng của một mạng thần kinh quên hoàn toàn và đột ngột thông tin đã học trước đó khi học thông tin mới. 1

Thứ hai, nó có thể làm cho việc huấn luyện tốn kém hơn – hầu hết các backends phần cứng ngày nay được thiết kế để xử lý hàng loạt, vì vậy việc xử lý chỉ một mẫu tại một thời điểm gây lãng phí lớn sức mạnh tính toán và không thể khai thác song song dữ liệu.

Các công ty áp dụng học liên tục trong sản xuất cập nhật mô hình của họ theo các lô nhỏ (micro-batches). Ví dụ, họ có thể cập nhật mô hình hiện có sau mỗi 512 hoặc 1.024 ví dụ – số lượng ví dụ tối ưu trong mỗi lô nhỏ phụ thuộc vào nhiệm vụ.

Mô hình đã cập nhật không nên được triển khai cho đến khi nó được đánh giá. Điều này có nghĩa là bạn không nên thay đổi trực tiếp mô hình hiện có. Thay vào đó, bạn tạo một bản sao của mô hình hiện có và cập nhật bản sao này trên dữ liệu mới, và chỉ thay thế mô hình hiện có bằng bản sao đã cập nhật nếu bản sao đã cập nhật chứng tỏ là tốt hơn. Mô hình hiện có được gọi là mô hình vô địch (champion model), và bản sao đã cập nhật là mô hình thách thức (challenger). Quá trình này được thể hiện trong Hình 9-1. Đây là một sự đơn giản hóa quá mức của quá trình vì mục đích hiểu. Trong thực tế, một công ty có thể có nhiều mô hình thách thức cùng một lúc, và việc xử lý mô hình thách thức thất bại phức tạp hơn nhiều so với việc chỉ đơn giản loại bỏ nó.

1 Joan Serrà, Dídac Surís, Marius Miron, và Alexandros Karatzoglou, 'Vượt qua sự quên thảm khốc với sự chú ý cứng rắn đến nhiệm vụ,' arXiv, ngày 4 tháng 1 năm 2018, https://oreil.ly/P95EZ.

Hình 9-1. Một sự đơn giản hóa về cách học liên tục có thể hoạt động trong sản xuất. Trên thực tế, quá trình xử lý mô hình thách thức thất bại phức tạp hơn nhiều so với việc chỉ đơn giản loại bỏ nó.

![Image](output_content/DMLS_artifacts/image_000091_18fac73e8c2834fb184d6a959cef97369647a216efff29c1f89d8f202204c2fb.png)

Tuy nhiên, thuật ngữ 'học liên tục' khiến mọi người hình dung việc cập nhật mô hình rất thường xuyên, chẳng hạn như cứ 5 hoặc 10 phút một lần. Nhiều người cho rằng hầu hết các công ty không cần cập nhật mô hình của họ thường xuyên như vậy vì hai lý do. Thứ nhất, họ không có đủ lưu lượng truy cập (tức là không đủ dữ liệu mới) để lịch trình huấn luyện lại đó có ý nghĩa. Thứ hai, mô hình của họ không suy giảm nhanh đến vậy. Tôi đồng ý với họ. Nếu việc thay đổi lịch trình huấn luyện lại từ một tuần xuống một ngày không mang lại lợi ích gì và gây ra nhiều chi phí phát sinh hơn, thì không cần phải làm điều đó.

## Huấn luyện lại không trạng thái so với Huấn luyện có trạng thái

Tuy nhiên, học liên tục không phải là về tần suất huấn luyện lại, mà là về cách mô hình được huấn luyện lại. Hầu hết các công ty thực hiện huấn luyện lại không trạng thái—mô hình được huấn luyện từ đầu mỗi lần. Học liên tục có nghĩa là cũng cho phép huấn luyện có trạng thái—mô hình tiếp tục huấn luyện trên dữ liệu mới. 2 Huấn luyện có trạng thái còn được gọi là tinh chỉnh (fine-tuning) hoặc học tăng trưởng (incremental learning). Sự khác biệt giữa huấn luyện lại không trạng thái và huấn luyện có trạng thái được thể hiện trong Hình 9-2.

2 Đó là 'huấn luyện có trạng thái' (stateful training) thay vì 'huấn luyện lại có trạng thái' (stateful retraining) vì ở đây không có 'tái' (re-) huấn luyện. Mô hình tiếp tục huấn luyện từ trạng thái cuối cùng.

Hình 9-2. Huấn luyện lại không trạng thái so với huấn luyện có trạng thái

![Image](output_content/DMLS_artifacts/image_000092_c8bc84ca252e61a9e7ddc2b88361eb62257079bac27f2fd72e90a86434a460ef.png)

Huấn luyện có trạng thái cho phép bạn cập nhật mô hình của mình với ít dữ liệu hơn. Huấn luyện một mô hình từ đầu thường đòi hỏi nhiều dữ liệu hơn đáng kể so với việc tinh chỉnh cùng một mô hình. Ví dụ, nếu bạn huấn luyện lại mô hình của mình từ đầu, bạn có thể cần sử dụng tất cả dữ liệu từ ba tháng qua. Tuy nhiên, nếu bạn tinh chỉnh mô hình của mình từ điểm kiểm tra của ngày hôm qua, bạn chỉ cần sử dụng dữ liệu từ ngày qua.

Grubhub nhận thấy rằng huấn luyện có trạng thái cho phép mô hình của họ hội tụ nhanh hơn và yêu cầu ít tài nguyên tính toán hơn nhiều. Chuyển từ huấn luyện lại không trạng thái hàng ngày sang huấn luyện có trạng thái hàng ngày đã giảm chi phí tính toán huấn luyện của họ 45 lần và tăng tỷ lệ mua hàng của họ lên 20%. 3

Một thuộc tính tuyệt vời thường bị bỏ qua là với huấn luyện có trạng thái, có thể tránh hoàn toàn việc lưu trữ dữ liệu. Trong huấn luyện lại không trạng thái truyền thống, một mẫu dữ liệu có thể được sử dụng lại trong nhiều lần lặp huấn luyện của một mô hình, điều này có nghĩa là dữ liệu cần được lưu trữ. Điều này không phải lúc nào cũng khả thi, đặc biệt đối với dữ liệu có yêu cầu bảo mật nghiêm ngặt. Trong mô hình huấn luyện có trạng thái, mỗi lần cập nhật mô hình chỉ được huấn luyện bằng dữ liệu mới, vì vậy một mẫu dữ liệu chỉ được sử dụng một lần để huấn luyện, như thể hiện trong Hình 9-2. Điều này có nghĩa là có thể huấn luyện mô hình của bạn mà không cần lưu trữ dữ liệu vào bộ nhớ vĩnh viễn, điều này giúp loại bỏ nhiều lo ngại về quyền riêng tư dữ liệu. Tuy nhiên, điều này bị bỏ qua vì thực tiễn 'hãy theo dõi mọi thứ' ngày nay vẫn khiến nhiều công ty miễn cưỡng vứt bỏ dữ liệu.

3 Alex Egg, 'Học trực tuyến cho đề xuất tại Grubhub,' arXiv, ngày 15 tháng 7 năm 2021, https://oreil.ly/FBBUw.

Huấn luyện có trạng thái không có nghĩa là không huấn luyện từ đầu. Các công ty đã sử dụng huấn luyện có trạng thái thành công nhất cũng thỉnh thoảng huấn luyện mô hình của họ từ đầu trên một lượng lớn dữ liệu để hiệu chỉnh nó. Ngoài ra, họ cũng có thể huấn luyện mô hình của họ từ đầu song song với huấn luyện có trạng thái và sau đó kết hợp cả hai mô hình đã cập nhật bằng các kỹ thuật như máy chủ tham số (parameter server). 4

Một khi cơ sở hạ tầng của bạn được thiết lập để cho phép cả huấn luyện lại không trạng thái và huấn luyện có trạng thái, tần suất huấn luyện chỉ là một nút vặn. Bạn có thể cập nhật mô hình của mình mỗi giờ một lần, mỗi ngày một lần hoặc bất cứ khi nào phát hiện dịch chuyển phân phối. Cách tìm lịch trình huấn luyện lại tối ưu sẽ được thảo luận trong phần 'Tần suất cập nhật mô hình' ở trang 279.

Học liên tục là về việc thiết lập cơ sở hạ tầng theo cách cho phép bạn, một nhà khoa học dữ liệu hoặc kỹ sư ML, cập nhật mô hình của mình bất cứ khi nào cần, dù là từ đầu hay tinh chỉnh, và triển khai bản cập nhật này một cách nhanh chóng.

Bạn có thể tự hỏi: huấn luyện có trạng thái nghe có vẻ hay, nhưng điều này hoạt động như thế nào nếu tôi muốn thêm một đặc trưng mới hoặc một lớp khác vào mô hình của mình? Để trả lời điều này, chúng ta phải phân biệt hai loại cập nhật mô hình:

## Lặp mô hình (Model iteration)

Một đặc trưng mới được thêm vào kiến trúc mô hình hiện có hoặc kiến trúc mô hình được thay đổi.

## Lặp dữ liệu (Data iteration)

Kiến trúc mô hình và các đặc trưng vẫn giữ nguyên, nhưng bạn làm mới mô hình này bằng dữ liệu mới.

Tính đến hôm nay, huấn luyện có trạng thái chủ yếu được áp dụng cho lặp dữ liệu, vì việc thay đổi kiến trúc mô hình hoặc thêm một đặc trưng mới vẫn yêu cầu huấn luyện mô hình kết quả từ đầu. Đã có nghiên cứu cho thấy có thể bỏ qua việc huấn luyện từ đầu cho lặp mô hình bằng cách sử dụng các kỹ thuật như chuyển giao kiến thức (knowledge transfer) (Google, 2015) và phẫu thuật mô hình (model surgery) (OpenAI, 2019). Theo OpenAI, 'Phẫu thuật chuyển các trọng số đã huấn luyện từ mạng này sang mạng khác sau một quá trình lựa chọn để xác định những phần nào của mô hình không thay đổi và những phần nào phải được khởi tạo lại.' 5 Một số phòng thí nghiệm nghiên cứu lớn đã thử nghiệm điều này; tuy nhiên, tôi không biết về bất kỳ kết quả rõ ràng nào trong ngành.

4 Mu Li, Li Zhou, Zichao Yang, Aaron Li, Fei Xia, David G. Andersen, và Alexander Smola, 'Máy chủ tham số cho học máy phân tán' (Hội thảo NIPS về Học lớn, Lake Tahoe, CA, 2013), https://oreil.ly/xMmru.

5 Jonathan Raiman, Susan Zhang, và Christy Dennison, 'Phẫu thuật mạng thần kinh với tập hợp,' arXiv, ngày 13 tháng 12 năm 2019, https://oreil.ly/SU0F1.

## Sự mơ hồ về thuật ngữ

Tôi sử dụng thuật ngữ 'học liên tục' (continual learning) thay vì 'học trực tuyến' (online learning) vì khi tôi nói 'học trực tuyến,' mọi người thường nghĩ đến giáo dục trực tuyến. Nếu bạn nhập 'online learning' vào Google, các kết quả hàng đầu có thể sẽ là về các khóa học trực tuyến.

Một số người sử dụng 'học trực tuyến' để chỉ một thiết lập cụ thể trong đó một mô hình học từ mỗi mẫu mới đến. Trong thiết lập này, học liên tục là một sự tổng quát hóa của học trực tuyến.

Tôi cũng dùng thuật ngữ 'học liên tục' thay vì 'học liên tục' (continuous learning). Học liên tục đề cập đến chế độ trong đó mô hình của bạn học liên tục với mỗi mẫu đến, trong khi với học liên tục, việc học được thực hiện theo chuỗi các lô hoặc các lô nhỏ.

Học liên tục đôi khi được dùng để chỉ việc phân phối liên tục ML, có liên quan chặt chẽ đến học liên tục vì cả hai đều giúp các công ty tăng tốc chu kỳ lặp của mô hình ML. Tuy nhiên, sự khác biệt là 'học liên tục,' khi được sử dụng theo nghĩa này, là từ góc độ DevOps về việc thiết lập quy trình cho phân phối liên tục, trong khi 'học liên tục' là từ góc độ ML.

Do sự mơ hồ của thuật ngữ 'continuous learning,' tôi hy vọng rằng cộng đồng có thể tránh hoàn toàn thuật ngữ này.

## Tại sao lại là Học liên tục?

Chúng ta đã thảo luận rằng học liên tục là về việc thiết lập cơ sở hạ tầng để bạn có thể cập nhật mô hình và triển khai những thay đổi này nhanh chóng như mong muốn. Nhưng tại sao bạn lại cần khả năng cập nhật mô hình của mình nhanh chóng như vậy?

Trường hợp sử dụng đầu tiên của học liên tục là chống lại các dịch chuyển phân phối dữ liệu, đặc biệt là khi các dịch chuyển xảy ra đột ngột. Hãy tưởng tượng bạn đang xây dựng một mô hình để xác định giá cho dịch vụ gọi xe như Lyft. 6 Trong lịch sử, nhu cầu đi lại vào tối thứ Năm tại khu vực cụ thể này là thấp, vì vậy mô hình dự đoán giá đi lại thấp, điều này làm giảm sức hấp dẫn của việc tài xế ra đường. Tuy nhiên, vào tối thứ Năm này, có một sự kiện lớn trong khu vực, và đột nhiên nhu cầu đi lại tăng vọt. Nếu mô hình của bạn không thể phản ứng đủ nhanh với sự thay đổi này bằng cách tăng dự đoán giá và huy động thêm tài xế đến khu vực đó, hành khách sẽ phải chờ đợi lâu để có xe, điều này gây ra trải nghiệm người dùng tiêu cực. Họ thậm chí có thể chuyển sang đối thủ cạnh tranh, điều này khiến bạn mất doanh thu.

Một trường hợp sử dụng khác của học liên tục là để thích nghi với các sự kiện hiếm gặp. Hãy tưởng tượng bạn làm việc cho một trang web thương mại điện tử như Amazon. Black Friday là một sự kiện mua sắm quan trọng chỉ xảy ra mỗi năm một lần. Không có cách nào bạn có thể thu thập đủ dữ liệu lịch sử để mô hình của bạn có thể đưa ra dự đoán chính xác về cách khách hàng của bạn sẽ hành xử trong suốt Black Friday năm nay. Để cải thiện hiệu suất, mô hình của bạn nên học suốt cả ngày với dữ liệu mới. Năm 2019, Alibaba đã mua lại Data Artisans, nhóm dẫn đầu phát triển framework xử lý luồng Apache Flink, với giá 103 triệu đô la để nhóm này có thể giúp họ điều chỉnh Flink cho các trường hợp sử dụng ML. 7 Trường hợp sử dụng hàng đầu của họ là đưa ra các đề xuất tốt hơn vào Ngày Độc thân, một dịp mua sắm ở Trung Quốc tương tự như Black Friday ở Mỹ.

Một thách thức lớn đối với sản xuất ML ngày nay mà học liên tục có thể giúp vượt qua là vấn đề khởi động lạnh liên tục. Vấn đề khởi động lạnh phát sinh khi mô hình của bạn phải đưa ra dự đoán cho một người dùng mới mà không có bất kỳ dữ liệu lịch sử nào. Ví dụ, để đề xuất cho người dùng những bộ phim họ có thể muốn xem tiếp theo, một hệ thống đề xuất thường cần biết người dùng đó đã xem gì trước đây. Nhưng nếu người dùng đó là mới, bạn sẽ không có lịch sử xem của họ và sẽ phải tạo ra một cái gì đó chung chung cho họ, ví dụ: những bộ phim phổ biến nhất trên trang web của bạn ngay bây giờ. 8

Khởi động lạnh liên tục là một sự khái quát hóa của vấn đề khởi động lạnh, 9 vì nó có thể xảy ra không chỉ với người dùng mới mà còn với người dùng hiện có. Ví dụ, nó có thể xảy ra vì một người dùng hiện có chuyển từ máy tính xách tay sang điện thoại di động, và hành vi của họ trên điện thoại khác với hành vi của họ trên máy tính xách tay. Nó có thể xảy ra vì người dùng không đăng nhập – hầu hết các trang tin tức không yêu cầu độc giả đăng nhập để đọc.

Nó cũng có thể xảy ra khi người dùng truy cập một dịch vụ không thường xuyên đến mức bất kỳ dữ liệu lịch sử nào mà dịch vụ có về người dùng này đều đã lỗi thời. Ví dụ, hầu hết mọi người chỉ đặt khách sạn và chuyến bay vài lần một năm. Coveo, một công ty cung cấp công cụ tìm kiếm và hệ thống đề xuất cho các trang web thương mại điện tử, nhận thấy rằng việc một trang web thương mại điện tử có hơn 70% người mua hàng truy cập trang web của họ ít hơn ba lần một năm là điều phổ biến. 10

Nếu mô hình của bạn không thích nghi đủ nhanh, nó sẽ không thể đưa ra các đề xuất phù hợp, có liên quan cho những người dùng này cho đến lần cập nhật mô hình tiếp theo. Đến lúc đó, những người dùng này có thể đã rời khỏi dịch vụ vì họ không tìm thấy bất cứ điều gì liên quan đến họ.

6 Loại vấn đề này còn được gọi là 'định giá động.'

7 Jon Russell, 'Alibaba mua lại startup Big Data Đức Data Artisans với giá 103 triệu đô la,' TechCrunch, ngày 8 tháng 1 năm 2019, https://oreil.ly/4tf5c. Một người đánh giá sớm đã đề cập rằng cũng có thể mục tiêu chính của việc mua lại này là tăng dấu ấn mã nguồn mở của Alibaba, vốn rất nhỏ so với các ông lớn công nghệ khác.

8 Vấn đề cũng khó khăn không kém nếu bạn muốn mô hình của mình tìm ra khi nào nên đề xuất một bộ phim mới mà chưa ai xem và đưa ra phản hồi.

9 Lucas Bernardi, Jaap Kamps, Julia Kiseleva, và Melanie J. I. Müller, 'Vấn đề khởi động lạnh liên tục trong hệ thống đề xuất thương mại điện tử,' arXiv, ngày 5 tháng 8 năm 2015, https://oreil.ly/GWUyD.

10 Jacopo Tagliabue, Ciro Greco, Jean-Francis Roy, Bingqing Yu, Patrick John Chia, Federico Bianchi, và Giovanni Cassani, 'Thử thách dữ liệu Hội thảo Thương mại điện tử SIGIR 2021,' arXiv, ngày 19 tháng 4 năm 2021, https://oreil.ly/8QxmS.

Nếu chúng ta có thể làm cho các mô hình của mình thích nghi với từng người dùng trong phiên truy cập của họ, các mô hình sẽ có thể đưa ra các dự đoán chính xác, phù hợp cho người dùng ngay cả trong lần truy cập đầu tiên của họ. Ví dụ, TikTok đã áp dụng thành công học liên tục để điều chỉnh hệ thống đề xuất của họ cho từng người dùng chỉ trong vài phút. Bạn tải ứng dụng và, sau một vài video, các thuật toán của TikTok có thể dự đoán với độ chính xác cao video bạn muốn xem tiếp theo. 11 Tôi không nghĩ ai cũng nên cố gắng xây dựng một thứ gây nghiện như TikTok, nhưng nó là bằng chứng cho thấy học liên tục có thể mở khóa tiềm năng dự đoán mạnh mẽ.

'Tại sao học liên tục?' nên được diễn đạt lại là 'tại sao không học liên tục?' Học liên tục là một tập hợp con của học theo lô, vì nó cho phép bạn thực hiện mọi thứ mà học theo lô truyền thống có thể làm. Nhưng học liên tục cũng cho phép bạn mở khóa các trường hợp sử dụng mà học theo lô không thể.

Nếu học liên tục cần nỗ lực thiết lập và chi phí tương đương với học theo lô, thì không có lý do gì để không thực hiện học liên tục. Tại thời điểm viết cuốn sách này, vẫn còn nhiều thách thức trong việc thiết lập học liên tục, như chúng ta sẽ đi sâu vào trong phần tiếp theo. Tuy nhiên, các công cụ MLOps cho học liên tục đang trưởng thành, điều này có nghĩa là, một ngày không xa trong tương lai, việc thiết lập học liên tục có thể dễ dàng như học theo lô.

## Thách thức của Học liên tục

Mặc dù học liên tục có nhiều trường hợp sử dụng và nhiều công ty đã áp dụng nó với thành công lớn, học liên tục vẫn còn nhiều thách thức. Trong phần này, chúng ta sẽ thảo luận về ba thách thức chính: truy cập dữ liệu mới, đánh giá và thuật toán.

## Thách thức truy cập dữ liệu mới

Thách thức đầu tiên là thách thức để có được dữ liệu mới. Nếu bạn muốn cập nhật mô hình của mình mỗi giờ, bạn cần dữ liệu mới mỗi giờ. Hiện tại, nhiều công ty lấy dữ liệu huấn luyện mới từ kho dữ liệu của họ. Tốc độ mà bạn có thể lấy dữ liệu từ kho dữ liệu của mình phụ thuộc vào tốc độ dữ liệu này được đưa vào kho dữ liệu của bạn. Tốc độ có thể chậm, đặc biệt nếu dữ liệu đến từ nhiều nguồn. Một giải pháp thay thế là cho phép lấy dữ liệu trước khi nó được đưa vào kho dữ liệu, ví dụ: trực tiếp từ các phương tiện truyền tải thời gian thực như Kafka và Kinesis, những công cụ vận chuyển dữ liệu từ ứng dụng đến kho dữ liệu, 12 như được thể hiện trong Hình 9-3.

11 Catherine Wang, 'Tại sao TikTok khiến người dùng của nó ám ảnh đến vậy? Thuật toán AI đã khiến bạn nghiện,' Towards Data Science, ngày 7 tháng 6 năm 2020, https://oreil.ly/BDWf8.

12 Xem phần 'Truyền dữ liệu qua truyền tải thời gian thực' ở trang 74.

Hình 9-3. Lấy dữ liệu trực tiếp từ các phương tiện truyền tải thời gian thực, trước khi nó được lưu trữ vào kho dữ liệu, có thể cho phép bạn truy cập dữ liệu mới hơn

![Image](output_content/DMLS_artifacts/image_000093_a68abe7c7558c00b3ef7e94c7364b56ccf41f145ee3a69865f3f75afd3171f54.png)

Có thể lấy dữ liệu mới là chưa đủ. Nếu mô hình của bạn cần dữ liệu đã gắn nhãn để cập nhật, như hầu hết các mô hình ngày nay, dữ liệu này cũng sẽ cần được gắn nhãn. Trong nhiều ứng dụng, tốc độ mà một mô hình có thể được cập nhật bị giới hạn bởi tốc độ gắn nhãn dữ liệu.

Các ứng cử viên tốt nhất cho học liên tục là các nhiệm vụ mà bạn có thể nhận được nhãn tự nhiên với vòng lặp phản hồi ngắn. Ví dụ về các nhiệm vụ này là định giá động (dựa trên nhu cầu và khả dụng ước tính), ước tính thời gian đến, dự đoán giá cổ phiếu, dự đoán tỷ lệ nhấp quảng cáo, và các hệ thống đề xuất cho nội dung trực tuyến như tweet, bài hát, video ngắn, bài báo, v.v.

Tuy nhiên, những nhãn tự nhiên này thường không được tạo ra dưới dạng nhãn, mà là dưới dạng các hoạt động hành vi cần được trích xuất thành nhãn. Hãy cùng xem qua một ví dụ để làm rõ điều này. Nếu bạn điều hành một trang web thương mại điện tử, ứng dụng của bạn có thể ghi nhận rằng lúc 10:33 tối, người dùng A nhấp vào sản phẩm có ID 32345. Hệ thống của bạn cần xem lại nhật ký để xem liệu sản phẩm ID này đã từng được đề xuất cho người dùng này hay chưa, và nếu có, thì truy vấn nào đã thúc đẩy đề xuất này, để hệ thống của bạn có thể khớp truy vấn này với đề xuất này và gắn nhãn đề xuất này là một đề xuất tốt, như thể hiện trong Hình 9-4.

Hình 9-4. Một sự đơn giản hóa của quá trình trích xuất nhãn từ phản hồi của người dùng

![Image](output_content/DMLS_artifacts/image_000094_fa59735987eeddf8dcf9b74d99f80e0020e8fc1b2d51ae95f0ee69537adb3a62.png)

Quá trình xem lại nhật ký để trích xuất nhãn được gọi là tính toán nhãn. Nó có thể khá tốn kém nếu số lượng nhật ký lớn. Tính toán nhãn có thể được thực hiện bằng xử lý hàng loạt: ví dụ, chờ nhật ký được lưu vào kho dữ liệu trước khi chạy một tác vụ hàng loạt để trích xuất tất cả các nhãn từ nhật ký cùng một lúc. Tuy nhiên, như đã thảo luận trước đây, điều này có nghĩa là chúng ta sẽ cần chờ dữ liệu được lưu trước, sau đó chờ tác vụ hàng loạt tiếp theo chạy. Một cách tiếp cận nhanh hơn nhiều sẽ là tận dụng xử lý luồng để trích xuất nhãn trực tiếp từ các phương tiện truyền tải thời gian thực. 13

Nếu tốc độ lặp của mô hình của bạn bị hạn chế bởi tốc độ gắn nhãn, cũng có thể tăng tốc quá trình gắn nhãn bằng cách tận dụng các công cụ gắn nhãn có lập trình như Snorkel để tạo nhãn nhanh chóng với sự can thiệp tối thiểu của con người. Cũng có thể tận dụng nhãn từ cộng đồng để nhanh chóng chú thích dữ liệu mới.

Với việc các công cụ xung quanh xử lý luồng vẫn còn sơ khai, việc kiến trúc một cơ sở hạ tầng ưu tiên xử lý luồng hiệu quả để truy cập dữ liệu mới và trích xuất nhãn nhanh chóng từ các phương tiện truyền tải thời gian thực có thể tốn nhiều công sức kỹ thuật và chi phí. Tin tốt là các công cụ xung quanh xử lý luồng đang phát triển nhanh chóng. Confluent, nền tảng được xây dựng trên Kafka, là một công ty trị giá 16 tỷ USD tính đến tháng 10 năm 2021. Cuối năm 2020, Snowflake đã thành lập một nhóm tập trung vào xử lý luồng. 14 Tính đến tháng 9 năm 2021, Materialize đã huy động được 100 triệu USD để phát triển một cơ sở dữ liệu SQL xử lý luồng. 15 Khi các công cụ xung quanh xử lý luồng trưởng thành, việc các công ty phát triển một cơ sở hạ tầng ưu tiên xử lý luồng cho ML sẽ dễ dàng và rẻ hơn nhiều.

## Thách thức đánh giá

Thách thức lớn nhất của học liên tục không nằm ở việc viết một hàm để liên tục cập nhật mô hình của bạn – bạn có thể làm điều đó bằng cách viết một tập lệnh! Thách thức lớn nhất là đảm bảo rằng bản cập nhật này đủ tốt để được triển khai. Trong cuốn sách này, chúng ta đã thảo luận về cách các hệ thống ML gây ra những thất bại thảm khốc trong sản xuất, từ hàng triệu người thiểu số bị từ chối vay tiền một cách bất công, đến các tài xế quá tin tưởng vào chế độ tự lái bị tai nạn chết người. 16

Những rủi ro cho các thất bại thảm khốc sẽ gia tăng với học liên tục. Thứ nhất, bạn càng cập nhật mô hình thường xuyên, càng có nhiều cơ hội cho các bản cập nhật thất bại.

Thứ hai, học liên tục khiến mô hình của bạn dễ bị thao túng có phối hợp và tấn công đối kháng hơn. Bởi vì mô hình của bạn học trực tuyến từ

13 Xem phần 'Xử lý hàng loạt so với xử lý luồng' ở trang 78.

14 Tyler Akidau, 'Snowflake Streaming: Tuyển dụng ngay! Giúp thiết kế và xây dựng tương lai của Big Data và Xử lý luồng,' blog của Snowflake, ngày 26 tháng 10 năm 2020, https://oreil.ly/Knh2Y.

15 Arjun Narayan, 'Materialize huy động 60 triệu USD Series C, nâng tổng số tiền tài trợ lên hơn 100 triệu USD,' Materialize, ngày 30 tháng 9 năm 2021, https://oreil.ly/dqxRb.

16 Khristopher J. Brooks, 'Sự chênh lệch trong cho vay mua nhà khiến người thiểu số mất hàng triệu đô la, các nhà nghiên cứu phát hiện,' CBS News, ngày 15 tháng 11 năm 2019, https://oreil.ly/SpZ1N; Lee Brown, 'Tài xế Tesla chết trong vụ tai nạn đã đăng video lái xe mà không cầm vô lăng,' New York Post, ngày 16 tháng 5 năm 2021, https://oreil.ly/uku9S; 'Tài xế Tesla bị buộc tội trong vụ tai nạn liên quan đến chế độ tự lái khiến 2 người thiệt mạng,' NPR, ngày 18 tháng 1 năm 2022, https://oreil.ly/WWaRA.

dữ liệu thế giới thực, điều đó làm cho người dùng dễ dàng đưa dữ liệu độc hại để lừa mô hình học những điều sai trái hơn. Năm 2016, Microsoft đã phát hành Tay, một chatbot có khả năng học hỏi thông qua 'trò chuyện thoải mái và vui vẻ' trên Twitter. Ngay sau khi Tay ra mắt, những kẻ troll đã tweet những lời lẽ phân biệt chủng tộc và phân biệt giới tính cho bot. Bot này nhanh chóng bắt đầu đăng những tweet gây tranh cãi và xúc phạm, khiến Microsoft phải đóng cửa bot sau 16 giờ ra mắt. 17

Để tránh những sự cố tương tự hoặc tồi tệ hơn, điều cốt yếu là phải kiểm thử kỹ lưỡng từng bản cập nhật mô hình của bạn để đảm bảo hiệu suất và độ an toàn của nó trước khi triển khai các bản cập nhật đó cho một đối tượng rộng hơn. Chúng ta đã thảo luận về đánh giá mô hình ngoại tuyến trong Chương 6, và sẽ thảo luận về đánh giá trực tuyến (kiểm thử trong sản xuất) trong chương này.

17 Nick Statt, 'Microsoft buộc phải đóng cửa bot AI Tay sau khi nó trở thành kẻ phân biệt chủng tộc,' The Verge, ngày 24 tháng 3 năm 2016, https://oreil.ly/kC07d.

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

<div class="page-break"></div>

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

Môi trường phát triển nên được thiết lập để chứa tất cả các công cụ có thể giúp các kỹ sư thực hiện công việc của họ dễ dàng hơn. Nó cũng nên bao gồm các công cụ để kiểm soát phiên bản. Tính đến thời điểm viết bài này, các công ty sử dụng một bộ công cụ *ad hoc* để kiểm soát phiên bản quy trình làm việc ML của họ, chẳng hạn như Git để kiểm soát phiên bản mã, DVC để kiểm soát phiên bản dữ liệu, Weights &amp; Biases hoặc Comet.ml để theo dõi các thử nghiệm trong quá trình phát triển và MLflow để theo dõi các *artifact* của mô hình khi triển khai chúng. Claypot AI đang phát triển một nền tảng có thể giúp bạn kiểm soát phiên bản và theo dõi tất cả các quy trình làm việc ML của mình tại một nơi. Kiểm soát phiên bản rất quan trọng đối với bất kỳ dự án kỹ thuật phần mềm nào, nhưng lại càng quan trọng hơn đối với các dự án ML vì số lượng lớn các yếu tố bạn có thể thay đổi (mã, tham số, bản thân dữ liệu, v.v.) và nhu cầu theo dõi các lần chạy trước đó để tái tạo sau này. Chúng ta đã đề cập điều này trong phần 'Theo dõi và Kiểm soát Phiên bản Thử nghiệm' ở trang 162.

Môi trường phát triển cũng nên được thiết lập với một bộ kiểm thử CI/CD để kiểm thử mã của bạn trước khi đẩy nó lên môi trường *staging* hoặc *production*. Ví dụ về các công cụ để điều phối bộ kiểm thử CI/CD của bạn là GitHub Actions và CircleCI. Vì CI/CD là một vấn đề kỹ thuật phần mềm, nên nó nằm ngoài phạm vi của cuốn sách này.

Trong phần này, chúng ta sẽ tập trung vào nơi các kỹ sư viết mã: IDE.

## IDE

IDE là trình soạn thảo nơi bạn viết mã của mình. IDE có xu hướng hỗ trợ nhiều ngôn ngữ lập trình. IDE có thể là ứng dụng gốc như VS Code hoặc Vim. IDE có thể dựa trên trình duyệt, nghĩa là chúng chạy trong trình duyệt, chẳng hạn như AWS Cloud9.

22 Ville Tuulos, *Effective Data Science Infrastructure* (Manning, 2022).

Nhiều nhà khoa học dữ liệu viết mã không chỉ trong IDE mà còn trong các *notebook* như Jupyter Notebooks và Google Colab. 23 *Notebook* không chỉ là nơi để viết mã. Bạn có thể bao gồm các *artifact* tùy ý như hình ảnh, biểu đồ, dữ liệu dưới dạng bảng đẹp mắt, v.v., điều này làm cho *notebook* rất hữu ích cho việc phân tích dữ liệu khám phá và phân tích kết quả huấn luyện mô hình.

*Notebook* có một thuộc tính hay: chúng có trạng thái—chúng có thể giữ lại trạng thái sau các lần chạy. Nếu chương trình của bạn thất bại giữa chừng, bạn có thể chạy lại từ bước thất bại thay vì phải chạy chương trình từ đầu. Điều này đặc biệt hữu ích khi bạn phải xử lý các tập dữ liệu lớn có thể mất nhiều thời gian để tải. Với *notebook*, bạn chỉ cần tải dữ liệu một lần—*notebook* có thể giữ dữ liệu này trong bộ nhớ—thay vì phải tải nó mỗi khi bạn muốn chạy mã của mình. Như thể hiện trong Hình 10-5, nếu mã của bạn thất bại ở bước 4 trong một *notebook*, bạn sẽ chỉ cần chạy lại bước 4 thay vì từ đầu chương trình của mình.

Hình 10-5. Trong Jupyter Notebooks, nếu bước 4 thất bại, bạn chỉ cần chạy lại bước 4, thay vì phải chạy lại các bước từ 1 đến 4.

![Image](output_content/DMLS_artifacts/image_000104_018ec30cf672fea0ab322d44e7b1af2be34dfe20902cb1178552cceb5726160c.png)

Lưu ý rằng tính trạng thái này có thể là một con dao hai lưỡi, vì nó cho phép bạn thực thi các *cell* của mình không theo thứ tự. Ví dụ, trong một *script* thông thường, *cell* 4 phải chạy sau *cell* 3 và *cell* 3 phải chạy sau *cell* 2. Tuy nhiên, trong *notebook*, bạn có thể chạy *cell* 2, 3, rồi 4 hoặc *cell* 4, 3, rồi 2. Điều này làm cho việc tái tạo *notebook* khó hơn trừ khi *notebook* của bạn đi kèm với hướng dẫn về thứ tự chạy các *cell*. Khó khăn này được thể hiện trong một câu nói đùa của Chris Albon (xem Hình 10-6).

23 Kể từ khi viết cuốn sách này, Google Colab thậm chí còn cung cấp GPU miễn phí cho người dùng của họ.

Hình 10-6. Tính trạng thái của *notebook* cho phép bạn thực thi các *cell* không theo thứ tự, gây khó khăn cho việc tái tạo một *notebook*.

![Image](output_content/DMLS_artifacts/image_000105_d5640d3d00302e47ec767bea96cc2d98e1abb22e3216da13d6fb5671a15ebbfc.png)

Vì *notebook* rất hữu ích cho việc khám phá và thử nghiệm dữ liệu, chúng đã trở thành một công cụ không thể thiếu đối với các nhà khoa học dữ liệu và ML. Một số công ty đã biến *notebook* thành trung tâm của cơ sở hạ tầng khoa học dữ liệu của họ. Trong bài viết kinh điển của họ, 'Beyond Interactive: Notebook Innovation at Netflix,' Netflix đã đưa vào một danh sách các công cụ cơ sở hạ tầng có thể được sử dụng để làm cho *notebook* trở nên mạnh mẽ hơn nữa. 24 Danh sách bao gồm:

## Papermill

Để tạo nhiều *notebook* với các bộ tham số khác nhau—chẳng hạn như khi bạn muốn chạy các thử nghiệm khác nhau với các bộ tham số khác nhau và thực thi chúng đồng thời. Nó cũng có thể giúp tóm tắt các số liệu từ một bộ sưu tập các *notebook*.

## Commuter

Một trung tâm *notebook* để xem, tìm và chia sẻ *notebook* trong một tổ chức.

24 Michelle Ufford, M. Pacer, Matthew Seal, và Kyle Kelley, 'Beyond Interactive: Notebook Innovation at Netflix,' *Netflix Technology Blog*, ngày 16 tháng 8 năm 2018, https://oreil.ly/EHvAe.

Một dự án thú vị khác nhằm cải thiện trải nghiệm *notebook* là nbdev, một thư viện trên Jupyter Notebooks khuyến khích bạn viết tài liệu và kiểm thử cùng một nơi.

## Tiêu chuẩn hóa Môi trường Phát triển

Điều đầu tiên về môi trường phát triển là nó nên được tiêu chuẩn hóa, nếu không phải toàn công ty thì ít nhất là toàn đội. Chúng ta sẽ cùng nghe một câu chuyện để hiểu ý nghĩa của việc tiêu chuẩn hóa môi trường phát triển và tại sao điều đó lại cần thiết.

Những ngày đầu thành lập *startup*, mỗi chúng tôi làm việc trên máy tính riêng của mình. Chúng tôi có một tệp *bash* mà một thành viên mới trong nhóm có thể chạy để tạo một môi trường ảo mới—trong trường hợp của chúng tôi, chúng tôi sử dụng conda cho môi trường ảo—và cài đặt các gói cần thiết để chạy mã của chúng tôi. Danh sách các gói cần thiết là tệp *requirements.txt* cũ tốt mà chúng tôi tiếp tục thêm vào khi bắt đầu sử dụng một gói mới. Đôi khi, một trong chúng tôi lười biếng và chỉ thêm tên gói (ví dụ: `torch`) mà không chỉ định phiên bản của gói đó là gì (ví dụ: `torch==1.10.0+cpu`). Thỉnh thoảng, một *pull request* mới chạy tốt trên máy tính của tôi nhưng không chạy trên máy tính của đồng nghiệp khác, 25 và chúng tôi thường nhanh chóng nhận ra rằng đó là do chúng tôi sử dụng các phiên bản khác nhau của cùng một gói. Chúng tôi quyết định luôn chỉ định tên gói cùng với phiên bản gói khi thêm một gói mới vào *requirements.txt*, và điều đó đã loại bỏ rất nhiều rắc rối không cần thiết.

Một ngày nọ, chúng tôi gặp phải một lỗi kỳ lạ chỉ xảy ra trong một số lần chạy chứ không phải tất cả. Tôi yêu cầu đồng nghiệp của mình xem xét, nhưng anh ấy không thể tái tạo lỗi. Tôi nói với anh ấy rằng lỗi chỉ xảy ra một số lần, vì vậy anh ấy có thể phải chạy mã khoảng 20 lần để chắc chắn. Anh ấy chạy mã 20 lần và vẫn không tìm thấy gì. Chúng tôi so sánh các gói của mình và mọi thứ đều khớp. Sau vài giờ bực bội đến rứt tóc, chúng tôi phát hiện ra rằng đó là một vấn đề đồng thời chỉ xảy ra với Python phiên bản 3.8 trở về trước. Tôi dùng Python 3.8 và đồng nghiệp của tôi dùng Python 3.9, nên anh ấy không thấy lỗi. Chúng tôi quyết định để mọi người đều dùng cùng một phiên bản Python, và điều đó đã loại bỏ thêm một số rắc rối.

Sau đó, một ngày nọ, đồng nghiệp của tôi có một chiếc máy tính xách tay mới. Đó là một chiếc MacBook với chip M1 mới vào thời điểm đó. Anh ấy đã cố gắng làm theo các bước thiết lập của chúng tôi trên chiếc máy tính xách tay mới này nhưng gặp khó khăn. Đó là vì chip M1 còn mới, và một số công cụ chúng tôi sử dụng, bao gồm Docker, vẫn chưa hoạt động tốt với chip M1. Sau khi thấy anh ấy vật lộn với việc thiết lập môi trường cả ngày, chúng tôi quyết định chuyển sang môi trường phát triển đám mây. Điều này có nghĩa là chúng tôi vẫn tiêu chuẩn hóa môi trường ảo và các công cụ, gói, nhưng bây giờ mọi người cũng sử dụng môi trường ảo và các công cụ, gói trên cùng một loại máy, được cung cấp bởi nhà cung cấp đám mây.

25 Đối với những người chưa biết, một *pull request* mới có thể được hiểu là một đoạn mã mới được thêm vào *codebase*.

Khi sử dụng môi trường phát triển đám mây, bạn có thể sử dụng môi trường phát triển đám mây cũng đi kèm với một IDE đám mây như AWS Cloud9 (không có *notebook* tích hợp sẵn) và Amazon SageMaker Studio (đi kèm với JupyterLab được lưu trữ). Tính đến thời điểm viết cuốn sách này, Amazon SageMaker Studio dường như được sử dụng rộng rãi hơn Cloud9. Tuy nhiên, hầu hết các kỹ sư mà tôi biết sử dụng IDE đám mây đều làm vậy bằng cách cài đặt IDE mà họ chọn, như Vim, trên các *instance* đám mây của họ.

Một lựa chọn phổ biến hơn nhiều là sử dụng môi trường phát triển đám mây với IDE cục bộ. Ví dụ, bạn có thể sử dụng VS Code được cài đặt trên máy tính của mình và kết nối IDE cục bộ với môi trường đám mây bằng một giao thức bảo mật như Secure Shell (SSH).

Trong khi nói chung mọi người đều đồng ý rằng các công cụ và gói nên được tiêu chuẩn hóa, một số công ty lại ngần ngại tiêu chuẩn hóa IDE. Các kỹ sư có thể có tình cảm gắn bó với IDE, và một số đã nỗ lực rất nhiều để bảo vệ IDE yêu thích của họ, 26 vì vậy sẽ khó để buộc mọi người sử dụng cùng một IDE. Tuy nhiên, qua nhiều năm, một số IDE đã trở nên phổ biến nhất. Trong số đó, VS Code là một lựa chọn tốt vì nó cho phép tích hợp dễ dàng với các *instance* phát triển đám mây.

Tại *startup* của chúng tôi, chúng tôi đã chọn GitHub Codespaces làm môi trường phát triển đám mây của mình, nhưng một *instance* AWS EC2 hoặc GCP mà bạn có thể SSH vào cũng là một lựa chọn tốt. Trước khi chuyển sang môi trường đám mây, giống như nhiều công ty khác, chúng tôi lo lắng về chi phí—điều gì sẽ xảy ra nếu chúng tôi quên tắt các *instance* khi không sử dụng và chúng tiếp tục tính tiền cho chúng tôi? Tuy nhiên, nỗi lo này đã biến mất vì hai lý do. Thứ nhất, các công cụ như GitHub Codespaces tự động tắt *instance* của bạn sau 30 phút không hoạt động. Thứ hai, một số *instance* khá rẻ. Ví dụ, một *instance* AWS với 4 vCPU và 8 GB bộ nhớ có giá khoảng 0.1$/giờ, tức là khoảng 73$/tháng nếu bạn không bao giờ tắt nó. Vì thời gian kỹ sư đắt đỏ, nếu một môi trường phát triển đám mây có thể giúp bạn tiết kiệm vài giờ thời gian kỹ sư mỗi tháng, thì điều đó đáng giá đối với nhiều công ty.

Chuyển từ môi trường phát triển cục bộ sang môi trường phát triển đám mây có nhiều lợi ích khác. Thứ nhất, nó làm cho việc hỗ trợ IT dễ dàng hơn rất nhiều—hãy tưởng tượng phải hỗ trợ 1.000 máy cục bộ khác nhau thay vì chỉ phải hỗ trợ một loại *instance* đám mây duy nhất. Thứ hai, nó tiện lợi cho làm việc từ xa—bạn chỉ cần SSH vào môi trường phát triển của mình bất cứ nơi nào bạn đi từ bất kỳ máy tính nào. Thứ ba, môi trường phát triển đám mây có thể giúp tăng cường bảo mật. Ví dụ, nếu máy tính xách tay của một nhân viên bị đánh cắp, bạn có thể chỉ cần thu hồi quyền truy cập vào các *instance* đám mây từ máy tính xách tay đó để ngăn kẻ trộm truy cập vào *codebase* và thông tin độc quyền của bạn. Tất nhiên, một số công ty có thể không thể chuyển sang môi trường phát triển đám mây cũng vì lý do bảo mật. Ví dụ, họ không được phép có mã hoặc dữ liệu của họ trên đám mây.

26 Xem *editor war*, cuộc tranh luận gay gắt kéo dài hàng thập kỷ về Vim đấu với Emacs.

Lợi ích thứ tư, mà tôi cho rằng là lợi ích lớn nhất đối với các công ty thực hiện sản xuất trên đám mây, là việc có môi trường phát triển của bạn trên đám mây giúp giảm khoảng cách giữa môi trường phát triển và môi trường sản xuất. Nếu môi trường sản xuất của bạn nằm trên đám mây, việc đưa môi trường phát triển của bạn lên đám mây là điều tự nhiên.

Đôi khi, một công ty phải chuyển môi trường phát triển của mình lên đám mây không chỉ vì lợi ích mà còn do sự cần thiết. Đối với các trường hợp sử dụng mà dữ liệu không thể tải xuống hoặc lưu trữ trên máy cục bộ, cách duy nhất để truy cập nó là thông qua một *notebook* trên đám mây (SageMaker Studio) có thể đọc dữ liệu từ S3, với điều kiện nó có quyền thích hợp.

Tất nhiên, môi trường phát triển đám mây có thể không phù hợp với mọi công ty do chi phí, bảo mật hoặc các mối lo ngại khác. Việc thiết lập môi trường phát triển đám mây cũng đòi hỏi một số khoản đầu tư ban đầu, và bạn có thể cần đào tạo các nhà khoa học dữ liệu của mình về vệ sinh đám mây, bao gồm thiết lập kết nối an toàn với đám mây, tuân thủ bảo mật hoặc tránh lãng phí sử dụng đám mây. Tuy nhiên, việc tiêu chuẩn hóa môi trường phát triển có thể làm cho cuộc sống của các nhà khoa học dữ liệu của bạn dễ dàng hơn và giúp bạn tiết kiệm tiền về lâu dài.

## Từ Dev đến Prod: Containers

Trong quá trình phát triển, bạn thường làm việc với một số lượng máy hoặc *instance* cố định (thường là một) vì khối lượng công việc của bạn không dao động nhiều—mô hình của bạn không đột nhiên thay đổi từ việc phục vụ chỉ 1.000 yêu cầu một giờ thành 1 triệu yêu cầu một giờ.

Mặt khác, một dịch vụ sản xuất có thể được trải rộng trên nhiều *instance*. Số lượng *instance* thay đổi theo thời gian tùy thuộc vào khối lượng công việc đến, điều này đôi khi không thể đoán trước. Ví dụ, một người nổi tiếng *tweet* về ứng dụng non trẻ của bạn và đột nhiên lưu lượng truy cập của bạn tăng gấp 10 lần. Bạn sẽ phải bật các *instance* mới khi cần, và các *instance* này sẽ cần được thiết lập với các công cụ và gói cần thiết để thực thi khối lượng công việc của bạn.

Trước đây, bạn sẽ phải tự khởi tạo và tắt các *instance*, nhưng hầu hết các nhà cung cấp đám mây công cộng đã xử lý phần tự động mở rộng. Tuy nhiên, bạn vẫn phải lo lắng về việc thiết lập các *instance* mới.

Khi bạn làm việc nhất quán với cùng một *instance*, bạn có thể cài đặt các phần phụ thuộc một lần và sử dụng chúng bất cứ khi nào bạn sử dụng *instance* này. Trong sản xuất, nếu bạn tự động phân bổ các *instance* khi cần, môi trường của bạn vốn dĩ là không trạng thái. Khi một *instance* mới được phân bổ cho khối lượng công việc của bạn, bạn sẽ cần cài đặt các phần phụ thuộc bằng cách sử dụng danh sách các hướng dẫn được xác định trước.

Một câu hỏi nảy sinh: làm thế nào để bạn tạo lại một môi trường trên bất kỳ *instance* mới nào? Công nghệ *container*—trong đó Docker là phổ biến nhất—được thiết kế để trả lời câu hỏi này. Với Docker, bạn tạo một Dockerfile với các hướng dẫn từng bước về cách tạo lại một môi trường mà mô hình của bạn có thể chạy: cài đặt gói này, tải xuống mô hình được huấn luyện trước này, đặt biến môi trường, điều hướng vào một thư mục, v.v. Những hướng dẫn này cho phép phần cứng ở bất cứ đâu chạy mã của bạn.

Hai khái niệm chính trong Docker là *image* và *container*. Chạy tất cả các hướng dẫn trong một Dockerfile sẽ tạo ra một *Docker image*. Nếu bạn chạy *Docker image* này, bạn sẽ nhận được một *Docker container*. Bạn có thể coi Dockerfile là công thức để tạo ra một khuôn mẫu, đó là một *Docker image*. Từ khuôn mẫu này, bạn có thể tạo ra nhiều *instance* đang chạy; mỗi *instance* là một *Docker container*.

Bạn có thể xây dựng một *Docker image* từ đầu hoặc từ một *Docker image* khác. Ví dụ, NVIDIA có thể cung cấp một *Docker image* chứa TensorFlow và tất cả các thư viện cần thiết để tối ưu hóa TensorFlow cho GPU. Nếu bạn muốn xây dựng một ứng dụng chạy TensorFlow trên GPU, không phải là một ý tồi khi sử dụng *Docker image* này làm cơ sở và cài đặt các phần phụ thuộc dành riêng cho ứng dụng của bạn trên *image* cơ sở này.

Một *container registry* là nơi bạn có thể chia sẻ một *Docker image* hoặc tìm một *image* do người khác tạo để chia sẻ công khai hoặc chỉ với những người trong tổ chức của họ. Các *container registry* phổ biến bao gồm Docker Hub và AWS ECR (Elastic Container Registry).

Đây là một ví dụ về một Dockerfile đơn giản chạy các hướng dẫn sau. Ví dụ này để chỉ ra cách Dockerfile hoạt động nói chung, và có thể không thực thi được.

1.  Tải xuống *image* cơ sở PyTorch mới nhất.
2.  Clone kho lưu trữ *apex* của NVIDIA trên GitHub, điều hướng đến thư mục *apex* mới tạo và cài đặt *apex*.
3.  Đặt *fancy-nlp-project* làm thư mục làm việc.
4.  Clone kho lưu trữ *transformers* của Hugging Face trên GitHub, điều hướng đến thư mục *transformers* mới tạo và cài đặt *transformers*.

```
FROM pytorch/pytorch:latest RUN git clone https://github.com/NVIDIA/apex RUN cd apex && \ python3 setup.py install && \ pip install -v --no-cache-dir --global-option="--cpp_ext" \ --global-option="--cuda_ext" ./ WORKDIR /fancy-nlp-project RUN git clone https://github.com/huggingface/transformers.git && \ cd transformers && \ python3 -m pip install --no-cache-dir.
```

Nếu ứng dụng của bạn làm bất cứ điều gì thú vị, bạn có thể sẽ cần nhiều hơn một *container*. Hãy xem xét trường hợp dự án của bạn bao gồm mã *featurizing* chạy nhanh nhưng yêu cầu nhiều bộ nhớ, và mã huấn luyện mô hình chạy chậm nhưng yêu cầu ít bộ nhớ hơn. Nếu bạn chạy cả hai phần mã trên cùng một *instance* GPU, bạn sẽ cần các *instance* GPU có bộ nhớ cao, điều này có thể rất tốn kém. Thay vào đó, bạn có thể chạy mã *featurizing* của mình trên các *instance* CPU và mã huấn luyện mô hình trên các *instance* GPU. Điều này có nghĩa là bạn sẽ cần một *container* để *featurizing* và một *container* khác để huấn luyện.

Các *container* khác nhau cũng có thể cần thiết khi các bước khác nhau trong *pipeline* của bạn có các phụ thuộc xung đột, chẳng hạn như mã *featurizer* của bạn yêu cầu NumPy 0.8 nhưng mô hình của bạn yêu cầu NumPy 1.0.

Nếu bạn có 100 *microservice* và mỗi *microservice* yêu cầu *container* riêng, bạn có thể có 100 *container* chạy cùng lúc. Việc tự động xây dựng, chạy, phân bổ tài nguyên và dừng 100 *container* có thể là một công việc đau đớn. Một công cụ giúp bạn quản lý nhiều *container* được gọi là điều phối *container* (*container orchestration*). Docker Compose là một bộ điều phối *container* nhẹ có thể quản lý các *container* trên một *host* duy nhất.

Tuy nhiên, mỗi *container* của bạn có thể chạy trên *host* riêng của nó, và đây là nơi Docker Compose đạt đến giới hạn. Kubernetes (K8s) là một công cụ chính xác cho điều đó. K8s tạo một mạng lưới để các *container* giao tiếp và chia sẻ tài nguyên. Nó có thể giúp bạn khởi tạo các *container* trên nhiều *instance* hơn khi bạn cần nhiều điện toán/bộ nhớ hơn cũng như tắt các *container* khi bạn không cần chúng nữa, và nó giúp duy trì tính sẵn sàng cao cho hệ thống của bạn.

K8s là một trong những công nghệ phát triển nhanh nhất trong những năm 2010. Kể từ khi ra đời vào năm 2014, nó đã trở nên phổ biến trong các hệ thống sản xuất ngày nay. Jeremy Jordan có một phần giới thiệu tuyệt vời về K8s dành cho độc giả quan tâm muốn tìm hiểu thêm. Tuy nhiên, K8s không phải là công cụ thân thiện nhất với các nhà khoa học dữ liệu, và đã có nhiều cuộc thảo luận về cách chuyển khối lượng công việc khoa học dữ liệu ra khỏi nó. 27 Chúng ta sẽ đi sâu hơn vào K8s trong phần tiếp theo.

27 Chip Huyen, 'Why Data Scientists Shouldn't Need to Know Kubernetes,' ngày 13 tháng 9 năm 2021, https://huyenchip.com/2021/09/13/data-science-infrastructure.html; Neil Conway and David Hershey, 'Data Scientists Don't Care About Kubernetes,' Determined AI, ngày 30 tháng 11 năm 2020, https://oreil.ly/FFDQW; I Am Developer on Twitter (@iamdevloper): 'I barely understand my own feelings how am I supposed to understand kubernetes,' ngày 26 tháng 6 năm 2021, https://oreil.ly/T2eQE.

## Quản lý tài nguyên

Trong thế giới tiền đám mây (và ngay cả ngày nay ở các công ty tự duy trì trung tâm dữ liệu riêng), lưu trữ và điện toán là hữu hạn. Quản lý tài nguyên lúc bấy giờ tập trung vào cách tận dụng tối đa các tài nguyên hạn chế. Tăng tài nguyên cho một ứng dụng có thể có nghĩa là giảm tài nguyên cho các ứng dụng khác, và logic phức tạp được yêu cầu để tối đa hóa việc sử dụng tài nguyên, ngay cả khi điều đó có nghĩa là yêu cầu nhiều thời gian kỹ thuật hơn.

Tuy nhiên, trong thế giới đám mây nơi tài nguyên lưu trữ và điện toán linh hoạt hơn nhiều, mối quan tâm đã chuyển từ cách tối đa hóa việc sử dụng tài nguyên sang cách sử dụng tài nguyên một cách tiết kiệm chi phí. Thêm nhiều tài nguyên vào một ứng dụng không có nghĩa là giảm tài nguyên cho các ứng dụng khác, điều này đơn giản hóa đáng kể thách thức phân bổ. Nhiều công ty chấp nhận thêm nhiều tài nguyên vào một ứng dụng miễn là chi phí tăng thêm được biện minh bởi lợi nhuận, ví dụ: doanh thu tăng thêm hoặc tiết kiệm thời gian kỹ thuật.

Trong phần lớn thế giới, nơi thời gian của kỹ sư có giá trị hơn thời gian điện toán, các công ty chấp nhận sử dụng nhiều tài nguyên hơn nếu điều này có nghĩa là nó có thể giúp các kỹ sư của họ trở nên năng suất hơn. Điều này có nghĩa là có thể hợp lý khi các công ty đầu tư vào việc tự động hóa khối lượng công việc của họ, điều này có thể làm cho việc sử dụng tài nguyên kém hiệu quả hơn so với việc lập kế hoạch khối lượng công việc thủ công, nhưng giải phóng các kỹ sư của họ để tập trung vào công việc có lợi nhuận cao hơn. Thông thường, nếu một vấn đề có thể được giải quyết bằng cách sử dụng nhiều tài nguyên phi con người hơn (ví dụ: dùng nhiều điện toán hơn) hoặc sử dụng nhiều tài nguyên con người hơn (ví dụ: yêu cầu nhiều thời gian kỹ thuật hơn để thiết kế lại), giải pháp đầu tiên có thể được ưu tiên.

Trong phần này, chúng ta sẽ thảo luận về cách quản lý tài nguyên cho các quy trình làm việc ML. Chúng ta sẽ tập trung vào các tài nguyên dựa trên đám mây; tuy nhiên, các ý tưởng được thảo luận cũng có thể áp dụng cho các trung tâm dữ liệu riêng.

## Cron, Schedulers, và Orchestrators

Có hai đặc điểm chính của các quy trình làm việc ML ảnh hưởng đến việc quản lý tài nguyên của chúng: tính lặp lại và các phụ thuộc.

Trong cuốn sách này, chúng ta đã thảo luận chi tiết về cách phát triển hệ thống ML là một quá trình lặp đi lặp lại. Tương tự, khối lượng công việc ML hiếm khi là các hoạt động một lần mà là thứ gì đó lặp đi lặp lại. Ví dụ, bạn có thể huấn luyện một mô hình mỗi tuần hoặc tạo một lô dự đoán mới cứ sau bốn giờ. Các quy trình lặp đi lặp lại này có thể được lên lịch và điều phối để chạy trơn tru và tiết kiệm chi phí bằng cách sử dụng các tài nguyên có sẵn.

Lên lịch các công việc lặp lại để chạy vào các thời điểm cố định chính xác là những gì *cron* làm. Đây cũng là tất cả những gì *cron* làm: chạy một *script* vào một thời điểm định trước và cho bạn biết liệu công việc thành công hay thất bại. Nó không quan tâm đến các phụ thuộc giữa các công việc mà nó chạy—bạn có thể chạy công việc A sau công việc B với *cron* nhưng bạn không thể lên lịch bất cứ thứ gì phức tạp như chạy B nếu A thành công và chạy C nếu A thất bại.

Điều này dẫn chúng ta đến đặc điểm thứ hai: các phụ thuộc. Các bước trong một quy trình làm việc ML có thể có mối quan hệ phụ thuộc phức tạp với nhau. Ví dụ, một quy trình làm việc ML có thể bao gồm các bước sau:

1.  Lấy dữ liệu tuần trước từ các kho dữ liệu.
2.  Trích xuất *feature* từ dữ liệu đã lấy này.
3.  Huấn luyện hai mô hình, A và B, trên các *feature* đã trích xuất.
4.  So sánh A và B trên tập kiểm thử.
5.  Triển khai A nếu A tốt hơn; ngược lại triển khai B.

Mỗi bước phụ thuộc vào sự thành công của bước trước đó. Bước 5 là điều chúng ta gọi là phụ thuộc có điều kiện: hành động cho bước này phụ thuộc vào kết quả của bước trước đó. Thứ tự thực thi và các phụ thuộc giữa các bước này có thể được biểu diễn bằng một đồ thị, như thể hiện trong Hình 10-7.

Hình 10-7. Một đồ thị thể hiện thứ tự thực thi của một quy trình làm việc ML đơn giản, về cơ bản là một DAG (đồ thị có hướng không chu trình).

![Image](output_content/DMLS_artifacts/image_000106_0c0aa43fa07cae9687fe2c5ec934dc827e572c0ba779917552f4afd05dfe8a0d.png)

Nhiều độc giả có thể nhận ra rằng Hình 10-7 là một DAG: đồ thị có hướng không chu trình (*directed acyclic graph*). Nó phải có hướng để thể hiện các phụ thuộc giữa các bước. Nó không thể chứa chu trình bởi vì, nếu có, công việc sẽ tiếp tục chạy mãi mãi. DAG là một cách phổ biến để biểu diễn các quy trình điện toán nói chung, không chỉ các quy trình làm việc ML. Hầu hết các công cụ quản lý quy trình làm việc yêu cầu bạn chỉ định quy trình làm việc của mình dưới dạng DAG.

*Scheduler* là các chương trình *cron* có thể xử lý các phụ thuộc. Nó lấy DAG của một quy trình làm việc và lên lịch từng bước một cách phù hợp. Bạn thậm chí có thể lên lịch để bắt đầu một công việc dựa trên một *trigger* dựa trên sự kiện, ví dụ: bắt đầu một công việc bất cứ khi nào một sự kiện X xảy ra. *Scheduler* cũng cho phép bạn chỉ định những việc cần làm nếu một công việc thất bại hoặc thành công, ví dụ: nếu nó thất bại, sẽ thử lại bao nhiêu lần trước khi từ bỏ.

*Scheduler* có xu hướng tận dụng hàng đợi để theo dõi các công việc. Các công việc có thể được xếp hàng, ưu tiên và phân bổ tài nguyên cần thiết để thực thi. Điều này có nghĩa là *scheduler* cần phải biết các tài nguyên có sẵn và các tài nguyên cần thiết để chạy mỗi công việc—các tài nguyên cần thiết được chỉ định dưới dạng tùy chọn khi bạn lên lịch một công việc hoặc được *scheduler* ước tính. Ví dụ, nếu một công việc yêu cầu 8 GB bộ nhớ và hai CPU, *scheduler* cần tìm trong số các tài nguyên mà nó quản lý một *instance* có 8 GB bộ nhớ và hai CPU và đợi cho đến khi *instance* không thực thi các công việc khác để chạy công việc này trên *instance*.

Dưới đây là một ví dụ về cách lên lịch một công việc với *scheduler* phổ biến Slurm, nơi bạn chỉ định tên công việc, thời gian công việc cần được thực thi, và lượng bộ nhớ và CPU được phân bổ cho công việc:

<!-- formula-not-decoded -->

Các *scheduler* cũng nên tối ưu hóa việc sử dụng tài nguyên vì chúng có thông tin về các tài nguyên có sẵn, các công việc cần chạy và các tài nguyên cần thiết cho mỗi công việc. Tuy nhiên, số lượng tài nguyên do người dùng chỉ định không phải lúc nào cũng chính xác. Ví dụ, tôi có thể ước tính, và do đó chỉ định, rằng một công việc cần 4 GB bộ nhớ, nhưng công việc này chỉ cần 3 GB bộ nhớ hoặc cần 4 GB bộ nhớ ở mức cao nhất và chỉ 1-2 GB bộ nhớ vào thời điểm khác. Các *scheduler* tinh vi như Borg của Google ước tính số lượng tài nguyên mà một công việc thực sự cần và thu hồi các tài nguyên không sử dụng cho các công việc khác, 28 tối ưu hóa hơn nữa việc sử dụng tài nguyên.

Thiết kế một *scheduler* đa năng là khó, vì *scheduler* này sẽ cần có khả năng quản lý gần như bất kỳ số lượng máy và quy trình làm việc đồng thời nào. Nếu *scheduler* của bạn bị hỏng, mọi quy trình làm việc mà *scheduler* này chạm tới sẽ bị gián đoạn.

28 Abhishek Verma, Luis Pedrosa, Madhukar Korupolu, David Oppenheimer, Eric Tune, và John Wilkes, 'Large-Scale Cluster Management at Google with Borg,' *EuroSys '15: Proceedings of the Tenth European Conference on Computer Systems* (tháng 4 năm 2015): 18, https://oreil.ly/9TeTM.

Nếu các *scheduler* quan tâm đến *khi nào* chạy các công việc và *những tài nguyên nào* cần thiết để chạy các công việc đó, thì các *orchestrator* quan tâm đến *nơi nào* để lấy các tài nguyên đó. Các *scheduler* xử lý các trừu tượng kiểu công việc như DAG, hàng đợi ưu tiên, hạn ngạch cấp người dùng (tức là số lượng *instance* tối đa mà một người dùng có thể sử dụng tại một thời điểm nhất định), v.v. Các *orchestrator* xử lý các trừu tượng cấp thấp hơn như máy, *instance*, *cluster*, phân nhóm cấp dịch vụ, nhân rộng, v.v. Nếu *orchestrator* nhận thấy có nhiều công việc hơn số lượng *instance* có sẵn, nó có thể tăng số lượng *instance* trong nhóm *instance* có sẵn. Chúng ta nói rằng nó 'cấp phát' thêm máy tính để xử lý khối lượng công việc. Các *scheduler* thường được sử dụng cho các công việc định kỳ, trong khi các *orchestrator* thường được sử dụng cho các dịch vụ nơi bạn có một *server* chạy dài hạn để phản hồi các yêu cầu.

*Orchestrator* nổi tiếng nhất hiện nay không nghi ngờ gì là Kubernetes, bộ điều phối *container* mà chúng ta đã thảo luận trong phần 'Từ Dev đến Prod: Containers' ở trang 308. K8s có thể được sử dụng *on-prem* (ngay cả trên máy tính xách tay của bạn thông qua minikube). Tuy nhiên, tôi chưa từng gặp ai thích tự thiết lập *cluster* K8s của riêng mình, vì vậy hầu hết các công ty sử dụng K8s như một dịch vụ được *host* và quản lý bởi các nhà cung cấp đám mây của họ, chẳng hạn như Elastic Kubernetes Service (EKS) của AWS hoặc Google Kubernetes Engine (GKE).

Nhiều người sử dụng *scheduler* và *orchestrator* thay thế cho nhau bởi vì *scheduler* thường chạy trên *orchestrator*. Các *scheduler* như Slurm và Borg của Google có một số khả năng điều phối, và các *orchestrator* như HashiCorp Nomad và K8s đi kèm với một số khả năng lên lịch. Nhưng bạn có thể có các *scheduler* và *orchestrator* riêng biệt, chẳng hạn như chạy *job scheduler* của Spark trên Kubernetes hoặc *scheduler* AWS Batch trên EKS. Các *orchestrator* như HashiCorp Nomad và các *orchestrator* chuyên biệt cho khoa học dữ liệu bao gồm Airflow, Argo, Prefect, và Dagster có *scheduler* riêng của chúng.

## Quản lý Quy trình làm việc Khoa học Dữ liệu

Chúng ta đã thảo luận về sự khác biệt giữa các *scheduler* và *orchestrator* và cách chúng có thể được sử dụng để thực thi các quy trình làm việc nói chung. Độc giả quen thuộc với các công cụ quản lý quy trình làm việc đặc biệt dành cho khoa học dữ liệu như Airflow, Argo, Prefect, Kubeflow, Metaflow, v.v. có thể tự hỏi chúng phù hợp ở đâu trong cuộc thảo luận về *scheduler* so với *orchestrator* này. Chúng ta sẽ đi sâu vào chủ đề này ở đây.

Ở dạng đơn giản nhất, các công cụ quản lý quy trình làm việc quản lý các quy trình làm việc. Chúng thường cho phép bạn chỉ định quy trình làm việc của mình dưới dạng DAG, tương tự như hình 10-7. Một quy trình làm việc có thể bao gồm một bước *featurizing*, một bước huấn luyện mô hình và một bước đánh giá. Các quy trình làm việc có thể được định nghĩa bằng mã (Python) hoặc tệp cấu hình (YAML). Mỗi bước trong một quy trình làm việc được gọi là một *task*.

Hầu hết tất cả các công cụ quản lý quy trình làm việc đều đi kèm với một số *scheduler*, và do đó, bạn có thể coi chúng là các *scheduler* mà thay vì tập trung vào các công việc riêng lẻ, lại tập trung vào toàn bộ quy trình làm việc. Một khi một quy trình làm việc được định nghĩa, *scheduler* cơ bản thường hoạt động với một *orchestrator* để phân bổ tài nguyên để chạy quy trình làm việc, như thể hiện trong Hình 10-8.

Hình 10-8. Sau khi một quy trình làm việc được định nghĩa, các *task* trong quy trình làm việc này được lên lịch và điều phối.

![Image](output_content/DMLS_artifacts/image_000107_37b470267833b1e81ba4be19c2d1d54065aa819bf5ecf419f9a0af11f848e99c.png)

Có rất nhiều bài viết trực tuyến so sánh các công cụ quản lý quy trình làm việc khoa học dữ liệu khác nhau. Trong phần này, chúng ta sẽ xem xét năm công cụ phổ biến nhất: Airflow, Argo, Prefect, Kubeflow và Metaflow. Phần này không nhằm mục đích so sánh toàn diện các công cụ đó, mà là để cung cấp cho bạn ý tưởng về các tính năng khác nhau mà một công cụ quản lý quy trình làm việc có thể cần.

Ban đầu được phát triển tại Airbnb và phát hành vào năm 2014, Airflow là một trong những bộ điều phối quy trình làm việc sớm nhất. Đây là một *task scheduler* tuyệt vời đi kèm với một thư viện *operator* khổng lồ giúp dễ dàng sử dụng Airflow với các nhà cung cấp đám mây, cơ sở dữ liệu, tùy chọn lưu trữ khác nhau, v.v. Airflow là một nhà vô địch của nguyên tắc 'cấu hình dưới dạng mã' (*configuration as code*). Những người tạo ra nó tin rằng các quy trình làm việc dữ liệu phức tạp và nên được định nghĩa bằng mã (Python) thay vì YAML hoặc ngôn ngữ khai báo khác. Dưới đây là một ví dụ về quy trình làm việc của Airflow, được lấy từ kho lưu trữ GitHub của nền tảng:

```
from datetime import datetime, timedelta from airflow import DAG from airflow.operators.bash import BashOperator from airflow.providers.docker.operators.docker import DockerOperator dag = DAG( 'docker_sample', default_args={'retries': 1}, schedule_interval=timedelta(minutes=10), start_date=datetime(2021, 1, 1), catchup=False, ) t1 = BashOperator(task_id='print_date', bash_command='date', dag=dag) t2 = BashOperator(task_id='sleep', bash_command='sleep 5', retries=3, dag=dag) t3 = DockerOperator( docker_url='tcp://localhost:2375', # Set your docker URL command='/bin/sleep 30', image='centos:latest',
```

|

```
network_mode='bridge', task_id='docker_op_tester', dag=dag, ) t4 = BashOperator( task_id='print_hello', bash_command='echo "hello world!!!"', dag=dag ) t1 >> t2 t1 >> t3 t3 >> t4
```

Tuy nhiên, vì Airflow được tạo ra sớm hơn hầu hết các công cụ khác, nó không có công cụ nào để học hỏi và gặp phải nhiều nhược điểm, như đã thảo luận chi tiết trong một bài đăng trên blog của Uber Engineering. Ở đây, chúng ta sẽ chỉ xem xét ba điểm để bạn có ý tưởng.

Thứ nhất, Airflow là *monolithic* (nguyên khối), nghĩa là nó đóng gói toàn bộ quy trình làm việc vào một *container*. Nếu hai bước khác nhau trong quy trình làm việc của bạn có các yêu cầu khác nhau, về lý thuyết, bạn có thể tạo các *container* khác nhau cho chúng bằng DockerOperator của Airflow, nhưng việc này không dễ dàng như vậy.

Thứ hai, các DAG của Airflow không được tham số hóa, nghĩa là bạn không thể truyền tham số vào các quy trình làm việc của mình. Vì vậy, nếu bạn muốn chạy cùng một mô hình với các tốc độ học khác nhau, bạn sẽ phải tạo các quy trình làm việc khác nhau.

Thứ ba, các DAG của Airflow là tĩnh, nghĩa là nó không thể tự động tạo các bước mới trong thời gian chạy khi cần. Hãy tưởng tượng bạn đang đọc từ một cơ sở dữ liệu và bạn muốn tạo một bước để xử lý từng bản ghi trong cơ sở dữ liệu (ví dụ: để đưa ra dự đoán), nhưng bạn không biết trước có bao nhiêu bản ghi trong cơ sở dữ liệu. Airflow sẽ không thể xử lý điều đó.

Thế hệ tiếp theo của các bộ điều phối quy trình làm việc (Argo, Prefect) được tạo ra để giải quyết các nhược điểm khác nhau của Airflow.

CEO của Prefect, Jeremiah Lowin, là một người đóng góp cốt lõi của Airflow. Chiến dịch tiếp thị ban đầu của họ đã tạo ra sự so sánh gay gắt giữa Prefect và Airflow. Các quy trình làm việc của Prefect được tham số hóa và động, một cải tiến lớn so với Airflow. Nó cũng tuân theo nguyên tắc 'cấu hình dưới dạng mã' nên các quy trình làm việc được định nghĩa bằng Python.

Tuy nhiên, giống như Airflow, các bước được *container hóa* không phải là ưu tiên hàng đầu của Prefect. Bạn có thể chạy mỗi bước trong một *container*, nhưng bạn vẫn phải xử lý các Dockerfile và đăng ký *docker* của mình với các quy trình làm việc trong Prefect.

Argo giải quyết vấn đề *container*. Mọi bước trong một quy trình làm việc của Argo đều chạy trong *container* riêng. Tuy nhiên, các quy trình làm việc của Argo được định nghĩa bằng YAML, điều này cho phép bạn

|

định nghĩa từng bước và các yêu cầu của nó trong cùng một tệp. Đoạn mã dưới đây, được lấy từ kho lưu trữ GitHub của Argo, minh họa cách tạo một quy trình làm việc để mô phỏng việc tung đồng xu:

```
apiVersion : argoproj.io/v1alpha1 kind : Workflow metadata : generateName : coinflipannotations : workflows.argoproj.io/description : | This is an example of coin flip defined as a sequence of conditional steps. You can also run it in Python: https://couler-proj.github.io/couler/examples/#coin-flip spec : entrypoint : coinflip templates : -name : coinflip steps : - -name : flip-coin template : flip-coin - -name : heads template : heads when : "{{steps.flip-coin.outputs.result}} == heads" -name : tails template : tails when : "{{steps.flip-coin.outputs.result}} == tails" -name : flip-coin script : image : python:alpine3.6 command : [python] source : | import random result = "heads" if random.randint(0,1) == 0 else "tails" print(result) -name : heads container : image : alpine:3.6 command : [sh, -c] args : ["echo \"it was heads\""] -name : tails container : image : alpine:3.6 command : [sh, -c] args : ["echo \"it was tails\""]
```

|

Nhược điểm chính của Argo, ngoài các tệp YAML lộn xộn, là nó chỉ có thể chạy trên các *cluster* K8s, chỉ có sẵn trong môi trường sản xuất. Nếu bạn muốn kiểm thử cùng một quy trình làm việc cục bộ, bạn sẽ phải sử dụng minikube để mô phỏng một K8s trên máy tính xách tay của mình, điều này có thể trở nên lộn xộn.

Hãy đến với Kubeflow và Metaflow, hai công cụ nhằm mục đích giúp bạn chạy quy trình làm việc trong cả môi trường phát triển và sản xuất bằng cách trừu tượng hóa mã *boilerplate* cơ sở hạ tầng thường cần thiết để chạy Airflow hoặc Argo. Chúng hứa hẹn sẽ cung cấp cho các nhà khoa học dữ liệu quyền truy cập vào toàn bộ sức mạnh điện toán của môi trường sản xuất từ các *notebook* cục bộ, điều này cho phép các nhà khoa học dữ liệu sử dụng cùng một mã trong cả môi trường phát triển và sản xuất.

Mặc dù cả hai công cụ đều có một số khả năng lên lịch, nhưng chúng được thiết kế để sử dụng với một *scheduler* và *orchestrator* đích thực. Một thành phần của Kubeflow là Kubeflow Pipelines, được xây dựng trên Argo, và nó được thiết kế để sử dụng trên K8s. Metaflow có thể được sử dụng với AWS Batch hoặc K8s.

Cả hai công cụ đều được tham số hóa hoàn toàn và động. Hiện tại, Kubeflow là công cụ phổ biến hơn. Tuy nhiên, theo ý kiến của tôi, từ góc độ trải nghiệm người dùng, Metaflow vượt trội hơn. Trong Kubeflow, mặc dù bạn có thể định nghĩa quy trình làm việc của mình bằng Python, bạn vẫn phải viết một Dockerfile và một tệp YAML để chỉ định các thông số kỹ thuật của từng thành phần (ví dụ: xử lý dữ liệu, huấn luyện, triển khai) trước khi bạn có thể kết hợp chúng lại trong một quy trình làm việc Python. Về cơ bản, Kubeflow giúp bạn trừu tượng hóa mã *boilerplate* của các công cụ khác bằng cách buộc bạn phải viết mã *boilerplate* của Kubeflow.

Trong Metaflow, bạn có thể sử dụng *decorator* Python `@conda` để chỉ định các yêu cầu cho mỗi bước—các thư viện cần thiết, yêu cầu về bộ nhớ và điện toán—và Metaflow sẽ tự động tạo một *container* với tất cả các yêu cầu này để thực thi bước đó. Bạn tiết kiệm được việc phải tạo Dockerfile hoặc tệp YAML.

Metaflow cho phép bạn làm việc liền mạch với cả môi trường phát triển và sản xuất từ cùng một *notebook*/*script*. Bạn có thể chạy các thử nghiệm với các tập dữ liệu nhỏ trên máy cục bộ, và khi bạn sẵn sàng chạy với tập dữ liệu lớn trên đám mây, chỉ cần thêm *decorator* `@batch` để thực thi nó trên AWS Batch. Bạn thậm chí có thể chạy các bước khác nhau trong cùng một quy trình làm việc trong các môi trường khác nhau. Ví dụ, nếu một bước yêu cầu ít bộ nhớ, nó có thể chạy trên máy cục bộ của bạn. Nhưng nếu bước tiếp theo yêu cầu nhiều bộ nhớ, bạn chỉ cần thêm `@batch` để thực thi nó trên đám mây.

```
# Ví dụ: phác thảo hệ thống đề xuất sử dụng tập hợp hai mô hình. # Mô hình A sẽ được chạy trên máy cục bộ của bạn và mô hình B sẽ được chạy trên AWS. class RecSysFlow (FlowSpec): @step def start(self): self.data = load_data() self.next(self.fitA, self.fitB)
```

```
# fitA yêu cầu một phiên bản NumPy khác so với fitB @conda(libraries={"scikit-learn":"0.21.1", "numpy":"1.13.0"}) @step def fitA(self): self.model = fit(self.data, model="A") self.next(self.ensemble) @conda(libraries={"numpy":"0.9.8"}) # Yêu cầu 2 GPU với bộ nhớ 16GB @batch(gpu=2, memory=16000) @step def fitB(self): self.model = fit(self.data, model="B") self.next(self.ensemble) @step def ensemble(self, inputs): self.outputs = ( (inputs.fitA.model.predict(self.data) + inputs.fitB.model.predict(self.data)) / 2 for input in inputs ) self.next(self.end) def end(self): print (self.outputs)
```

## Nền tảng ML

Người quản lý nhóm nền tảng ML tại một công ty *streaming* lớn đã kể cho tôi nghe câu chuyện về cách nhóm của anh ấy được thành lập. Ban đầu anh ấy gia nhập công ty để làm việc trên các hệ thống đề xuất của họ. Để triển khai các hệ thống đề xuất của mình, họ cần xây dựng các công cụ như quản lý *feature*, quản lý mô hình, giám sát, v.v. Năm ngoái, công ty của anh ấy nhận ra rằng các công cụ tương tự này có thể được sử dụng bởi các ứng dụng ML khác, không chỉ các hệ thống đề xuất. Họ đã thành lập một nhóm mới, nhóm nền tảng ML, với mục tiêu cung cấp cơ sở hạ tầng chung cho các ứng dụng ML. Vì nhóm hệ thống đề xuất có công cụ trưởng thành nhất, các công cụ của họ đã được các nhóm khác áp dụng, và một số thành viên từ nhóm hệ thống đề xuất đã được yêu cầu tham gia nhóm nền tảng ML mới.

Câu chuyện này đại diện cho một xu hướng ngày càng tăng kể từ đầu năm 2020. Khi mỗi công ty tìm thấy cách sử dụng ML trong ngày càng nhiều ứng dụng, sẽ có nhiều lợi ích hơn khi tận dụng cùng một bộ công cụ cho nhiều ứng dụng thay vì hỗ trợ một bộ công cụ riêng biệt cho mỗi ứng dụng. Bộ công cụ chung này để triển khai ML tạo nên nền tảng ML.

Vì nền tảng ML tương đối mới, nên những gì chính xác cấu thành một nền tảng ML khác nhau tùy thuộc vào từng công ty. Ngay cả trong cùng một công ty, đây cũng là một cuộc thảo luận đang diễn ra. Ở đây, tôi sẽ tập trung vào các thành phần mà tôi thường thấy nhất trong các nền tảng ML, bao gồm phát triển mô hình, kho mô hình và kho *feature*.

Việc đánh giá một công cụ cho mỗi danh mục này phụ thuộc vào trường hợp sử dụng của bạn. Tuy nhiên, đây là hai khía cạnh chung mà bạn có thể muốn ghi nhớ:

Liệu công cụ có hoạt động với nhà cung cấp đám mây của bạn hay cho phép bạn sử dụng nó trên trung tâm dữ liệu riêng của mình hay không

Bạn sẽ cần chạy và phục vụ các mô hình của mình từ một lớp điện toán, và thông thường các công cụ chỉ hỗ trợ tích hợp với một số ít nhà cung cấp đám mây. Không ai muốn phải áp dụng một nhà cung cấp đám mây mới cho một công cụ khác.

Liệu nó là mã nguồn mở hay một dịch vụ được quản lý

Nếu nó là mã nguồn mở, bạn có thể tự *host* nó và ít phải lo lắng hơn về bảo mật và quyền riêng tư dữ liệu. Tuy nhiên, việc tự *host* đòi hỏi thêm thời gian kỹ thuật để duy trì nó. Nếu đó là dịch vụ được quản lý, các mô hình của bạn và có thể một số dữ liệu của bạn sẽ nằm trên dịch vụ của nó, điều này có thể không phù hợp với một số quy định nhất định. Một số dịch vụ được quản lý hoạt động với các đám mây riêng ảo (*virtual private clouds*), cho phép bạn triển khai máy của mình trong các *cluster* đám mây riêng, giúp tuân thủ. Chúng ta sẽ thảo luận thêm về điều này trong phần 'Xây dựng hay Mua' ở trang 327.

Hãy bắt đầu với thành phần đầu tiên: triển khai mô hình.

## Triển khai Mô hình

Khi một mô hình đã được huấn luyện (và hy vọng đã được kiểm thử), bạn muốn khả năng dự đoán của nó có thể truy cập được đối với người dùng. Trong Chương 7, chúng ta đã nói chi tiết về cách một mô hình có thể phục vụ các dự đoán của nó: dự đoán trực tuyến hoặc dự đoán theo lô. Chúng ta cũng đã thảo luận về cách triển khai mô hình đơn giản nhất là đẩy mô hình và các phụ thuộc của nó đến một vị trí có thể truy cập trong sản xuất, sau đó phơi bày mô hình của bạn dưới dạng một *endpoint* cho người dùng của bạn. Nếu bạn thực hiện dự đoán trực tuyến, *endpoint* này sẽ kích hoạt mô hình của bạn để tạo ra một dự đoán. Nếu bạn thực hiện dự đoán theo lô, *endpoint* này sẽ tìm nạp một dự đoán đã được tính toán trước.

Một dịch vụ triển khai có thể giúp cả việc đẩy các mô hình và các phụ thuộc của chúng lên sản xuất và phơi bày các mô hình của bạn dưới dạng *endpoint*. Vì triển khai là trọng tâm, triển khai là thành phần trưởng thành nhất trong tất cả các thành phần nền tảng ML, và nhiều công cụ tồn tại cho việc này. Tất cả các nhà cung cấp đám mây lớn đều cung cấp các công cụ để triển khai: AWS với SageMaker, GCP với Vertex AI, Azure với Azure ML, Alibaba với Machine Learning Studio, v.v. Cũng có vô số *startup* cung cấp các công cụ triển khai mô hình như MLflow Models, Seldon, Cortex, Ray Serve, v.v.

Khi tìm hiểu về một công cụ triển khai, điều quan trọng là phải xem xét mức độ dễ dàng để thực hiện cả dự đoán trực tuyến và dự đoán theo lô với công cụ đó. Mặc dù thường khá đơn giản để thực hiện dự đoán trực tuyến ở quy mô nhỏ hơn với hầu hết các dịch vụ triển khai, nhưng việc thực hiện dự đoán theo lô thường phức tạp hơn. 29 Một số công cụ cho phép bạn nhóm các yêu cầu lại với nhau để dự đoán trực tuyến, điều này khác với dự đoán theo lô. Nhiều công ty có các *pipeline* triển khai riêng biệt cho dự đoán trực tuyến và dự đoán theo lô. Ví dụ, họ có thể sử dụng Seldon cho dự đoán trực tuyến nhưng tận dụng Databricks cho dự đoán theo lô.

Một vấn đề chưa được giải quyết với việc triển khai mô hình là làm thế nào để đảm bảo chất lượng của một mô hình trước khi nó được triển khai. Trong Chương 9, chúng ta đã nói về các kỹ thuật khác nhau để kiểm thử trong sản xuất như triển khai bóng (*shadow deployment*), phát hành *canary* (*canary release*), kiểm thử A/B, v.v. Khi chọn một dịch vụ triển khai, bạn có thể muốn kiểm tra xem dịch vụ này có giúp bạn dễ dàng thực hiện các kiểm thử mà bạn muốn hay không.

29 Khi thực hiện dự đoán trực tuyến ở quy mô nhỏ hơn, bạn chỉ cần gửi yêu cầu đến một *endpoint* với *payload* và nhận lại dự đoán. Dự đoán theo lô yêu cầu thiết lập các công việc theo lô và lưu trữ các dự đoán.

## Kho mô hình

Nhiều công ty bỏ qua các kho mô hình vì chúng nghe có vẻ đơn giản. Trong phần 'Triển khai Mô hình' ở trang 320, chúng ta đã nói về việc, để triển khai một mô hình, bạn phải đóng gói mô hình của mình và tải nó lên một vị trí có thể truy cập trong sản xuất. Kho mô hình gợi ý rằng nó lưu trữ các mô hình—bạn có thể làm như vậy bằng cách tải các mô hình của mình lên các kho lưu trữ như S3. Tuy nhiên, nó không hoàn toàn đơn giản như vậy. Hãy tưởng tượng bây giờ hiệu suất của mô hình của bạn giảm cho một nhóm đầu vào. Người được cảnh báo về vấn đề là một kỹ sư DevOps, người mà sau khi tìm hiểu vấn đề, quyết định rằng cô ấy cần thông báo cho nhà khoa học dữ liệu đã tạo ra mô hình này. Nhưng có thể có 20 nhà khoa học dữ liệu trong công ty; cô ấy nên *ping* ai?

Hãy tưởng tượng bây giờ nhà khoa học dữ liệu thích hợp được thêm vào. Nhà khoa học dữ liệu đầu tiên muốn tái tạo các vấn đề cục bộ. Cô ấy vẫn có *notebook* mà cô ấy đã sử dụng để tạo ra mô hình này và mô hình cuối cùng, vì vậy cô ấy bắt đầu *notebook* và sử dụng mô hình với các bộ đầu vào có vấn đề. Ngạc nhiên thay, các đầu ra mà mô hình tạo ra cục bộ khác với các đầu ra được tạo ra trong sản xuất. Nhiều thứ có thể đã gây ra sự khác biệt này; đây chỉ là một vài ví dụ:

-   Mô hình đang được sử dụng trong sản xuất hiện tại không phải là mô hình mà cô ấy có cục bộ. Có lẽ cô ấy đã tải nhầm tệp nhị phân mô hình lên sản xuất?
-   Mô hình đang được sử dụng trong sản xuất là chính xác, nhưng danh sách *feature* được sử dụng là sai. Có lẽ cô ấy đã quên xây dựng lại mã cục bộ trước khi đẩy nó lên sản xuất?

-   Mô hình đúng, danh sách *feature* đúng, nhưng mã *featurization* đã lỗi thời.
-   Mô hình đúng, danh sách *feature* đúng, mã *featurization* đúng, nhưng có điều gì đó không ổn với *pipeline* xử lý dữ liệu.

Mà không biết nguyên nhân của vấn đề, sẽ rất khó để khắc phục nó. Trong ví dụ đơn giản này, chúng ta giả định rằng nhà khoa học dữ liệu chịu trách nhiệm vẫn có quyền truy cập vào mã được sử dụng để tạo mô hình. Điều gì sẽ xảy ra nếu nhà khoa học dữ liệu đó không còn quyền truy cập vào *notebook* đó nữa, hoặc cô ấy đã nghỉ việc hoặc đang đi nghỉ?

Nhiều công ty đã nhận ra rằng chỉ lưu trữ mô hình trong bộ nhớ *blob* là không đủ. Để giúp gỡ lỗi và bảo trì, điều quan trọng là phải theo dõi càng nhiều thông tin liên quan đến mô hình càng tốt. Dưới đây là tám loại *artifact* mà bạn có thể muốn lưu trữ. Lưu ý rằng nhiều *artifact* được đề cập ở đây là thông tin nên được đưa vào thẻ mô hình (*model card*), như đã thảo luận trong phần 'Tạo thẻ mô hình' ở trang 351.

Định nghĩa mô hình

Đây là thông tin cần thiết để tạo hình dạng của mô hình, ví dụ: hàm mất mát mà nó sử dụng. Nếu đó là mạng nơ-ron, điều này bao gồm số lớp ẩn và số lượng tham số trong mỗi lớp.

Tham số mô hình

Đây là các giá trị thực tế của các tham số mô hình của bạn. Các giá trị này sau đó được kết hợp với hình dạng của mô hình để tạo lại một mô hình có thể được sử dụng để đưa ra dự đoán. Một số *framework* cho phép bạn xuất cả tham số và định nghĩa mô hình cùng nhau.

## Các hàm *Featurize* và *Predict*

Với một yêu cầu dự đoán, làm thế nào bạn trích xuất các *feature* và đưa các *feature* này vào mô hình để nhận lại một dự đoán? Các hàm *featurize* và *predict* cung cấp hướng dẫn để làm như vậy. Các hàm này thường được gói trong các *endpoint*.

## Phụ thuộc

Các phụ thuộc—ví dụ: phiên bản Python, gói Python—cần thiết để chạy mô hình của bạn thường được đóng gói cùng nhau trong một *container*.

Dữ liệu

Dữ liệu được sử dụng để huấn luyện mô hình này có thể là các con trỏ đến vị trí lưu trữ dữ liệu hoặc tên/phiên bản của dữ liệu của bạn. Nếu bạn sử dụng các công cụ như DVC để kiểm soát phiên bản dữ liệu của mình, đây có thể là *commit* DVC đã tạo ra dữ liệu.

Mã tạo mô hình

Đây là mã chỉ định cách mô hình của bạn được tạo, chẳng hạn như:

-   Các *framework* mà nó đã sử dụng
-   Cách nó được huấn luyện
-   Các chi tiết về cách tạo các bộ chia train/valid/test
-   Số lượng thử nghiệm đã chạy
-   Phạm vi *hyperparameter* đã xem xét
-   Bộ *hyperparameter* thực tế mà mô hình cuối cùng đã sử dụng

Rất thường xuyên, các nhà khoa học dữ liệu tạo mô hình bằng cách viết mã trong các *notebook*. Các công ty có *pipeline* trưởng thành hơn yêu cầu các nhà khoa học dữ liệu của họ *commit* mã tạo mô hình vào kho Git của họ trên GitHub hoặc GitLab. Tuy nhiên, ở nhiều công ty, quá trình này là *ad hoc*, và các nhà khoa học dữ liệu thậm chí không *check in* các *notebook* của họ. Nếu nhà khoa học dữ liệu chịu trách nhiệm về mô hình mất *notebook* hoặc nghỉ việc hoặc đi nghỉ, không có cách nào để ánh xạ một mô hình trong sản xuất với mã đã tạo ra nó để gỡ lỗi hoặc bảo trì.

*Artifact* thử nghiệm

Đây là các *artifact* được tạo ra trong quá trình phát triển mô hình, như đã thảo luận trong phần 'Theo dõi và Kiểm soát Phiên bản Thử nghiệm' ở trang 162. Các *artifact* này có thể là các đồ thị như đường cong mất mát. Các *artifact* này có thể là các số thô như hiệu suất của mô hình trên tập kiểm thử.

Thẻ

Điều này bao gồm các thẻ để giúp khám phá và lọc mô hình, chẳng hạn như chủ sở hữu (*owner*) (người hoặc nhóm sở hữu mô hình này) hoặc *task* (vấn đề kinh doanh mà mô hình này giải quyết, như phát hiện gian lận).

Hầu hết các công ty lưu trữ một tập con, nhưng không phải tất cả, các *artifact* này. Các *artifact* mà một công ty lưu trữ có thể không ở cùng một nơi mà bị phân tán. Ví dụ, các định nghĩa mô hình và tham số mô hình có thể nằm trong S3. Các *container* chứa các phụ thuộc có thể nằm trong ECS (Elastic Container Service). Dữ liệu có thể nằm trong Snowflake. Các *artifact* thử nghiệm có thể nằm trong Weights &amp; Biases. Các hàm *featurize* và dự đoán có thể nằm trong AWS Lambda. Một số nhà khoa học dữ liệu có thể theo dõi thủ công các vị trí này trong, ví dụ, một tệp README, nhưng tệp này có thể dễ dàng bị mất.

Một kho mô hình có thể lưu trữ đủ các trường hợp sử dụng chung còn xa mới là một vấn đề đã được giải quyết. Kể từ khi viết cuốn sách này, MLflow không nghi ngờ gì là kho mô hình phổ biến nhất không liên kết với một nhà cung cấp đám mây lớn. Tuy nhiên, ba trong số sáu câu hỏi hàng đầu về MLflow trên Stack Overflow là về việc lưu trữ và truy cập các *artifact* trong MLflow, như thể hiện trong Hình 10-9. Các kho mô hình đang cần được cải tiến, và tôi hy vọng rằng trong tương lai gần một *startup* sẽ đứng ra và giải quyết vấn đề này.

Hình 10-9. MLflow là kho mô hình phổ biến nhất, tuy nhiên nó còn lâu mới giải quyết được vấn đề *artifact*. Ba trong số sáu câu hỏi hàng đầu về MLflow trên Stack Overflow là về việc lưu trữ và truy cập các *artifact* trong MLflow. Nguồn: Ảnh chụp màn hình trang Stack Overflow.

![Image](output_content/DMLS_artifacts/image_000108_eb9b74c1c4e020a429968bea30df4562d9fed9ad3d98697e5509ef524ff66acc.png)

|

Do thiếu một giải pháp kho mô hình tốt, các công ty như Stitch Fix đã tự xây dựng kho mô hình của riêng mình. Hình 10-10 cho thấy các *artifact* mà kho mô hình của Stitch Fix theo dõi. Khi một mô hình được tải lên kho mô hình của họ, mô hình này đi kèm với liên kết đến mô hình được *serialize*, các phụ thuộc cần thiết để chạy mô hình (môi trường Python), *commit* Git nơi mã tạo mô hình được tạo (thông tin Git), các thẻ (để ít nhất chỉ định nhóm sở hữu mô hình), v.v.

Hình 10-10. Các *artifact* mà kho mô hình của Stitch Fix theo dõi. Nguồn: Chuyển thể từ một slide của Stefan Krawczyk cho CS 329S (Stanford).

![Image](output_content/DMLS_artifacts/image_000109_3611f61e07120efc83970c38dfc973b6ae3c950651e0497717b66e9db6a13dda.png)

## Kho *Feature*

'Kho *feature*' là một thuật ngữ ngày càng có nhiều ý nghĩa và có thể được những người khác nhau sử dụng để chỉ những thứ rất khác nhau. Đã có nhiều nỗ lực của các chuyên gia ML để định nghĩa các *feature* mà một kho *feature* nên có. 30 Về cốt lõi, có ba vấn đề chính mà một kho *feature* có thể giúp giải quyết: quản lý *feature*, chuyển đổi *feature* và tính nhất quán của *feature*. Một giải pháp kho *feature* có thể giải quyết một hoặc kết hợp các vấn đề này:

Quản lý *feature*

Một công ty có thể có nhiều mô hình ML, mỗi mô hình sử dụng rất nhiều *feature*. Trở lại năm 2017, Uber có khoảng 10.000 *feature* trên các nhóm! 31 Thường thì các *feature* được sử dụng cho một mô hình có thể hữu ích cho một mô hình khác. Ví dụ, nhóm A có thể có một mô hình để dự đoán khả năng một người dùng sẽ bỏ đi, và nhóm B có một mô hình để dự đoán khả năng một người dùng miễn phí sẽ chuyển đổi thành người dùng trả phí. Có nhiều *feature* mà hai mô hình này có thể chia sẻ. Nếu nhóm A phát hiện ra rằng *feature* X siêu hữu ích, nhóm B cũng có thể tận dụng điều đó.

Một kho *feature* có thể giúp các nhóm chia sẻ và khám phá các *feature*, cũng như quản lý vai trò và cài đặt chia sẻ cho mỗi *feature*. Ví dụ, bạn có thể không muốn mọi người trong công ty có quyền truy cập vào thông tin tài chính nhạy cảm của công ty hoặc người dùng. Trong khả năng này, một kho *feature* có thể được coi là một danh mục *feature*. Các ví dụ về công cụ quản lý *feature* là Amundsen (được phát triển tại Lyft) và DataHub (được phát triển tại LinkedIn).

Tính toán *feature* 32

Logic kỹ thuật *feature*, sau khi được định nghĩa, cần được tính toán. Ví dụ, logic *feature* có thể là: sử dụng thời gian chuẩn bị bữa ăn trung bình từ ngày hôm qua. Phần tính toán liên quan đến việc thực sự xem xét dữ liệu của bạn và tính toán giá trị trung bình này.

Ở điểm trước, chúng ta đã thảo luận về cách nhiều mô hình có thể chia sẻ một *feature*. Nếu việc tính toán *feature* này không quá tốn kém, thì việc tính toán *feature* này mỗi khi nó được một mô hình yêu cầu có thể chấp nhận được. Tuy nhiên, nếu việc tính toán tốn kém, bạn có thể muốn thực hiện nó chỉ một lần đầu tiên khi nó được yêu cầu, sau đó lưu trữ nó để sử dụng trong tương lai.

Một kho *feature* có thể giúp cả việc thực hiện tính toán *feature* và lưu trữ kết quả của tính toán này. Trong khả năng này, một kho *feature* hoạt động như một kho dữ liệu.

Tính nhất quán của *feature*

Trong Chương 7, chúng ta đã nói về vấn đề có hai *pipeline* riêng biệt cho cùng một mô hình: *pipeline* huấn luyện trích xuất các *feature* theo lô từ dữ liệu lịch sử và *pipeline* suy luận trích xuất các *feature* *streaming*. Trong quá trình phát triển, các nhà khoa học dữ liệu có thể định nghĩa các *feature* và tạo mô hình bằng Python. Mã sản xuất,

30 Neal Lathia, 'Building a Feature Store,' ngày 5 tháng 12 năm 2020, https://oreil.ly/DgsvA; Jordan Volz, 'Why You Need a Feature Store,' Continual, ngày 28 tháng 9 năm 2021, https://oreil.ly/kQPMb; Mike Del Balso, 'What Is a Feature Store?' Tecton, ngày 20 tháng 10 năm 2020, https://oreil.ly/pzy0I.

31 Jeremy Hermann và Mike Del Balso, 'Meet Michelangelo: Uber’s Machine Learning Platform,' *Uber Engineering*, ngày 5 tháng 9 năm 2017, https://oreil.ly/XteNy.

32 Một số người sử dụng thuật ngữ 'chuyển đổi *feature*.'

tuy nhiên, có thể được viết bằng một ngôn ngữ khác, chẳng hạn như Java hoặc C, để đạt hiệu suất.

Điều này có nghĩa là các định nghĩa *feature* được viết bằng Python trong quá trình phát triển có thể cần được chuyển đổi sang các ngôn ngữ được sử dụng trong sản xuất. Vì vậy, bạn phải viết cùng một *feature* hai lần, một lần để huấn luyện và một lần để suy luận. Thứ nhất, điều này gây khó chịu và tốn thời gian. Thứ hai, nó tạo thêm bề mặt cho lỗi vì một hoặc nhiều *feature* trong sản xuất có thể khác với các đối tác của chúng trong quá trình huấn luyện, gây ra các hành vi mô hình kỳ lạ.

Điểm bán hàng chính của các kho *feature* hiện đại là chúng hợp nhất logic cho cả *feature* theo lô và *feature* *streaming*, đảm bảo tính nhất quán giữa các *feature* trong quá trình huấn luyện và các *feature* trong quá trình suy luận.

Kho *feature* là một danh mục mới hơn chỉ bắt đầu phổ biến vào khoảng năm 2020. Mặc dù nhìn chung mọi người đều đồng ý rằng các kho *feature* nên quản lý định nghĩa *feature* và đảm bảo tính nhất quán của *feature*, nhưng khả năng chính xác của chúng khác nhau giữa các nhà cung cấp. Một số kho *feature* chỉ quản lý định nghĩa *feature* mà không tính toán *feature* từ dữ liệu; một số kho *feature* làm cả hai. Một số kho *feature* cũng thực hiện xác thực *feature*, tức là phát hiện khi một *feature* không tuân thủ một lược đồ đã định nghĩa trước, và một số kho *feature* để khía cạnh đó cho một công cụ giám sát.

Tính đến thời điểm viết cuốn sách này, kho *feature* mã nguồn mở phổ biến nhất là Feast. Tuy nhiên, sức mạnh của Feast nằm ở các *feature* theo lô, không phải các *feature* *streaming*. Tecton là một kho *feature* được quản lý hoàn toàn hứa hẹn có thể xử lý cả *feature* theo lô và *feature* trực tuyến, nhưng lực kéo thực tế của họ chậm vì họ yêu cầu tích hợp sâu. Các nền tảng như SageMaker và Databricks cũng cung cấp các diễn giải riêng về kho *feature*. Trong số 95 công ty tôi khảo sát vào tháng 1 năm 2022, chỉ khoảng 40% trong số họ sử dụng kho *feature*. Trong số những người sử dụng kho *feature*, một nửa trong số họ tự xây dựng kho *feature* của riêng mình.

## Xây dựng hay Mua

Ở phần đầu chương này, chúng ta đã thảo luận về việc khó khăn như thế nào để thiết lập cơ sở hạ tầng phù hợp cho nhu cầu ML của bạn. Cơ sở hạ tầng bạn cần phụ thuộc vào các ứng dụng bạn có và quy mô mà bạn chạy các ứng dụng này.

Mức độ bạn cần đầu tư vào cơ sở hạ tầng cũng phụ thuộc vào việc bạn muốn tự xây dựng trong nhà hay muốn mua. Ví dụ, nếu bạn muốn sử dụng các *cluster* Databricks được quản lý hoàn toàn, bạn có thể chỉ cần một kỹ sư. Tuy nhiên, nếu bạn muốn tự *host* các *cluster* Spark Elastic MapReduce của riêng mình, bạn có thể cần thêm năm người.

Ở một cực đoan, bạn có thể thuê ngoài tất cả các trường hợp sử dụng ML của mình cho một công ty cung cấp các ứng dụng ML đầu cuối, và sau đó có lẽ mảnh cơ sở hạ tầng duy nhất bạn cần là để di chuyển dữ liệu: di chuyển dữ liệu của bạn từ các ứng dụng đến nhà cung cấp của bạn, và di chuyển các dự đoán từ nhà cung cấp đó trở lại người dùng của bạn. Phần còn lại của cơ sở hạ tầng của bạn được quản lý bởi nhà cung cấp của bạn.

Ở cực đoan khác, nếu bạn là một công ty xử lý dữ liệu nhạy cảm ngăn cản bạn sử dụng các dịch vụ do công ty khác quản lý, bạn có thể cần xây dựng và duy trì tất cả cơ sở hạ tầng của mình trong nội bộ, thậm chí có trung tâm dữ liệu riêng.

Tuy nhiên, hầu hết các công ty không thuộc một trong hai thái cực này. Nếu bạn làm việc cho một trong những công ty này, bạn có thể sẽ có một số thành phần được quản lý bởi các công ty khác và một số thành phần được phát triển trong nội bộ. Ví dụ, điện toán của bạn có thể được quản lý bởi AWS EC2 và kho dữ liệu của bạn được quản lý bởi Snowflake, nhưng bạn có kho *feature* riêng và *dashboard* giám sát riêng của mình.

Các quyết định xây dựng hay mua của bạn phụ thuộc vào nhiều yếu tố. Ở đây, chúng ta sẽ thảo luận về ba yếu tố phổ biến mà tôi thường gặp khi nói chuyện với các trưởng bộ phận cơ sở hạ tầng về cách họ đánh giá các quyết định này:

Giai đoạn công ty của bạn đang ở

Ban đầu, bạn có thể muốn tận dụng các giải pháp của nhà cung cấp để bắt đầu càng nhanh càng tốt để bạn có thể tập trung các nguồn lực hạn chế của mình vào các dịch vụ cốt lõi của sản phẩm. Tuy nhiên, khi các trường hợp sử dụng của bạn phát triển, chi phí của nhà cung cấp có thể trở nên quá cao và việc đầu tư vào giải pháp của riêng bạn có thể rẻ hơn.

Những gì bạn tin là trọng tâm hoặc lợi thế cạnh tranh của công ty bạn

Stefan Krawczyk, quản lý nhóm nền tảng ML tại Stitch Fix, đã giải thích cho tôi quyết định xây dựng hay mua của anh ấy: 'Nếu đó là điều chúng tôi muốn thực sự giỏi, chúng tôi sẽ quản lý nó trong nội bộ. Nếu không, chúng tôi sẽ sử dụng một nhà cung cấp.' Đối với phần lớn các công ty ngoài lĩnh vực công nghệ—ví dụ, các công ty trong lĩnh vực bán lẻ, ngân hàng, sản xuất—cơ sở hạ tầng ML không phải là trọng tâm của họ, vì vậy họ có xu hướng ưu tiên mua. Khi tôi nói chuyện với các công ty này, họ thích các dịch vụ được quản lý, ngay cả các giải pháp điểm (ví dụ: các giải pháp giải quyết một vấn đề kinh doanh cho họ, như dịch vụ dự báo nhu cầu). Đối với nhiều công ty công nghệ nơi công nghệ là lợi thế cạnh tranh của họ, và các nhóm kỹ thuật mạnh mẽ của họ thích kiểm soát các *stack* của mình, họ có xu hướng ưu tiên xây dựng. Nếu họ sử dụng một dịch vụ được quản lý, họ có thể thích dịch vụ đó có tính mô-đun và tùy chỉnh, để họ có thể cắm và chạy với bất kỳ thành phần nào.

Mức độ trưởng thành của các công cụ có sẵn

Ví dụ, nhóm của bạn có thể quyết định rằng bạn cần một kho mô hình, và bạn sẽ thích sử dụng một nhà cung cấp, nhưng không có nhà cung cấp nào đủ trưởng thành cho nhu cầu của bạn, vì vậy bạn phải tự xây dựng kho *feature* của riêng mình, có lẽ dựa trên một giải pháp mã nguồn mở.

Đây là điều xảy ra trong những ngày đầu áp dụng ML trong ngành. Các công ty tiên phong, tức là các công ty công nghệ lớn, tự xây dựng cơ sở hạ tầng của riêng họ vì không có giải pháp nào đủ trưởng thành cho nhu cầu của họ. Điều này dẫn đến tình huống cơ sở hạ tầng của mỗi công ty là khác nhau. Vài năm sau, các dịch vụ giải pháp trưởng thành. Tuy nhiên, các dịch vụ này gặp khó khăn trong việc bán cho các công ty công nghệ lớn vì không thể tạo ra một giải pháp hoạt động với phần lớn cơ sở hạ tầng tùy chỉnh.

Khi chúng tôi xây dựng Claypot AI, các nhà sáng lập khác thực sự đã khuyên chúng tôi nên tránh bán cho các công ty công nghệ lớn vì, nếu chúng tôi làm vậy, chúng tôi sẽ bị cuốn vào cái mà họ gọi là 'địa ngục tích hợp'—dành nhiều thời gian hơn để tích hợp giải pháp của chúng tôi với cơ sở hạ tầng tùy chỉnh thay vì xây dựng các tính năng cốt lõi của chúng tôi. Họ khuyên chúng tôi nên tập trung vào các *startup* với nền tảng sạch hơn nhiều để xây dựng.

Một số người nghĩ rằng xây dựng rẻ hơn mua, điều này không nhất thiết đúng. Xây dựng có nghĩa là bạn sẽ phải thuê thêm kỹ sư để xây dựng và duy trì cơ sở hạ tầng của riêng mình. Nó cũng có thể đi kèm với chi phí trong tương lai: chi phí đổi mới. Cơ sở hạ tầng tùy chỉnh, nội bộ làm cho việc áp dụng các công nghệ mới có sẵn trở nên khó khăn do các vấn đề tích hợp.

Các quyết định xây dựng hay mua là phức tạp, phụ thuộc rất nhiều vào ngữ cảnh và có lẽ là điều mà các trưởng bộ phận cơ sở hạ tầng dành nhiều thời gian suy nghĩ. Erik Bernhardsson, cựu CTO của Better.com, đã nói trong một *tweet* rằng 'một trong những công việc quan trọng nhất của một CTO là lựa chọn nhà cung cấp/sản phẩm và tầm quan trọng của điều này tiếp tục tăng nhanh chóng mỗi năm vì không gian cơ sở hạ tầng phát triển quá nhanh.' 33 Không có cách nào mà một phần nhỏ có thể giải quyết tất cả các sắc thái của nó. Nhưng tôi hy vọng rằng phần này cung cấp cho bạn một số gợi ý để bắt đầu cuộc thảo luận.

33 Erik Bernhardsson trên Twitter (@bernhardsson), ngày 29 tháng 9 năm 2021, https://oreil.ly/GnxOH.

## Tóm tắt

Nếu bạn đã đồng hành cùng tôi cho đến bây giờ, tôi hy vọng bạn đồng ý rằng việc đưa các mô hình ML vào sản xuất là một vấn đề về cơ sở hạ tầng. Để cho phép các nhà khoa học dữ liệu phát triển và triển khai các mô hình ML, điều cốt yếu là phải có các công cụ và cơ sở hạ tầng phù hợp được thiết lập.

Trong chương này, chúng ta đã đề cập đến các lớp cơ sở hạ tầng khác nhau cần thiết cho hệ thống ML. Chúng ta bắt đầu từ lớp lưu trữ và điện toán, cung cấp các tài nguyên quan trọng cho bất kỳ dự án kỹ thuật nào đòi hỏi dữ liệu và tài nguyên điện toán chuyên sâu như các dự án ML. Lớp lưu trữ và điện toán được *commoditize* hóa rất nhiều, có nghĩa là hầu hết các công ty trả tiền cho các dịch vụ đám mây cho chính xác lượng lưu trữ và điện toán họ sử dụng thay vì tự thiết lập trung tâm dữ liệu của riêng họ. Tuy nhiên, trong khi các nhà cung cấp đám mây giúp một công ty dễ dàng bắt đầu, chi phí của họ trở nên quá cao khi công ty này phát triển, và ngày càng nhiều công ty lớn đang tìm cách *repatriate* từ đám mây về các trung tâm dữ liệu riêng.

Sau đó, chúng ta tiếp tục thảo luận về môi trường phát triển nơi các nhà khoa học dữ liệu viết mã và tương tác với môi trường sản xuất. Vì môi trường phát triển là nơi các kỹ sư dành phần lớn thời gian của họ, những cải tiến trong môi trường phát triển trực tiếp chuyển thành những cải tiến về năng suất. Một trong những điều đầu tiên một công ty có thể làm để cải thiện môi trường phát triển là tiêu chuẩn hóa môi trường phát triển cho các nhà khoa học dữ liệu và kỹ sư ML làm việc trong cùng một nhóm. Chúng ta đã thảo luận trong chương này về lý do tại sao việc tiêu chuẩn hóa được khuyến nghị và cách thực hiện.

Sau đó, chúng ta đã thảo luận về một chủ đề cơ sở hạ tầng mà sự liên quan của nó với các nhà khoa học dữ liệu đã được tranh luận gay gắt trong vài năm qua: quản lý tài nguyên. Quản lý tài nguyên rất quan trọng đối với các quy trình làm việc khoa học dữ liệu, nhưng câu hỏi đặt ra là liệu các nhà khoa học dữ liệu có nên được mong đợi xử lý nó hay không. Trong phần này, chúng ta đã theo dõi sự phát triển của các công cụ quản lý tài nguyên từ *cron* đến *scheduler* đến *orchestrator*. Chúng ta cũng đã thảo luận lý do tại sao các quy trình làm việc ML khác với các quy trình làm việc kỹ thuật phần mềm khác và tại sao chúng cần các công cụ quản lý quy trình làm việc riêng. Chúng ta đã so sánh các công cụ quản lý quy trình làm việc khác nhau như Airflow, Argo và Metaflow.

Nền tảng ML là một nhóm đã nổi lên gần đây khi việc áp dụng ML trưởng thành hơn. Vì đây là một khái niệm mới nổi, vẫn còn những bất đồng về việc một nền tảng ML nên bao gồm những gì. Chúng ta đã chọn tập trung vào ba bộ công cụ thiết yếu cho hầu hết các nền tảng ML: triển khai, kho mô hình và kho *feature*. Chúng ta đã bỏ qua việc giám sát nền tảng ML vì nó đã được đề cập trong Chương 8.

Khi làm việc với cơ sở hạ tầng, một câu hỏi luôn ám ảnh các nhà quản lý kỹ thuật và CTO: xây dựng hay mua? Chúng ta đã kết thúc chương này với một vài điểm thảo luận mà tôi hy vọng có thể cung cấp cho bạn hoặc nhóm của bạn đủ ngữ cảnh để đưa ra những quyết định khó khăn đó.

<div class="page-break"></div>

## CHƯƠNG 11 Khía cạnh Con người của Học máy

Xuyên suốt cuốn sách này, chúng ta đã đề cập đến nhiều khía cạnh kỹ thuật trong việc thiết kế một hệ thống ML. Tuy nhiên, hệ thống ML không chỉ có tính kỹ thuật. Chúng liên quan đến các nhà ra quyết định kinh doanh, người dùng và, tất nhiên, các nhà phát triển hệ thống. Chúng ta đã thảo luận về các bên liên quan và mục tiêu của họ trong Chương 1 và 2. Trong chương này, chúng ta sẽ thảo luận về cách người dùng và nhà phát triển hệ thống ML có thể tương tác với các hệ thống này.

Đầu tiên, chúng ta sẽ xem xét cách trải nghiệm người dùng có thể bị thay đổi và ảnh hưởng do bản chất xác suất của các mô hình ML. Chúng ta sẽ tiếp tục thảo luận về cấu trúc tổ chức để cho phép các nhà phát triển khác nhau của cùng một hệ thống ML làm việc cùng nhau một cách hiệu quả. Chúng ta sẽ kết thúc chương với cách hệ thống ML có thể ảnh hưởng đến toàn xã hội trong phần 'AI có trách nhiệm' ở trang 339.

## Trải nghiệm người dùng

Chúng ta đã thảo luận chi tiết về cách các hệ thống ML hoạt động khác với các hệ thống phần mềm truyền thống. Thứ nhất, hệ thống ML mang tính xác suất thay vì xác định. Thông thường, nếu bạn chạy cùng một phần mềm trên cùng một đầu vào hai lần vào những thời điểm khác nhau, bạn có thể mong đợi cùng một kết quả. Tuy nhiên, nếu bạn chạy cùng một hệ thống ML hai lần vào những thời điểm khác nhau trên cùng một đầu vào, bạn có thể nhận được các kết quả khác nhau. 1 Thứ hai, do bản chất xác suất này, các dự đoán của hệ thống ML hầu hết là đúng, và phần khó là chúng ta thường không biết hệ thống sẽ đúng với đầu vào nào! Thứ ba, hệ thống ML cũng có thể lớn và có thể mất một thời gian dài không mong muốn để tạo ra một dự đoán.

Những khác biệt này có nghĩa là hệ thống ML có thể ảnh hưởng đến trải nghiệm người dùng theo những cách khác nhau, đặc biệt đối với những người dùng đã quen với phần mềm truyền thống. Do việc sử dụng ML còn tương đối mới trong thế giới thực, cách hệ thống ML ảnh hưởng đến trải nghiệm người dùng vẫn chưa được nghiên cứu kỹ lưỡng. Trong phần này, chúng ta sẽ thảo luận về ba thách thức mà hệ thống ML đặt ra đối với trải nghiệm người dùng tốt và cách giải quyết chúng.

1 Đôi khi, bạn có thể nhận được các kết quả khác nhau nếu bạn chạy cùng một mô hình trên cùng một đầu vào hai lần vào cùng một thời điểm.

## Đảm bảo tính nhất quán của trải nghiệm người dùng

Khi sử dụng một ứng dụng hoặc một trang web, người dùng mong đợi một mức độ nhất quán nhất định. Ví dụ, tôi đã quen với việc Chrome có nút 'thu nhỏ' ở góc trên bên trái trên MacBook của tôi. Nếu Chrome di chuyển nút này sang bên phải, tôi sẽ bối rối, thậm chí khó chịu.

Các dự đoán của ML mang tính xác suất và không nhất quán, có nghĩa là các dự đoán được tạo cho một người dùng hôm nay có thể khác với những gì sẽ được tạo cho cùng một người dùng vào ngày hôm sau, tùy thuộc vào ngữ cảnh của các dự đoán. Đối với các tác vụ muốn tận dụng ML để cải thiện trải nghiệm người dùng, sự không nhất quán trong các dự đoán của ML có thể là một trở ngại.

Để cụ thể hóa điều này, hãy xem xét một trường hợp nghiên cứu được Booking.com công bố vào năm 2020. Khi bạn đặt chỗ ở trên Booking.com, có khoảng 200 bộ lọc bạn có thể sử dụng để chỉ định sở thích của mình, chẳng hạn như 'bao gồm bữa sáng', 'thân thiện với thú cưng' và 'phòng không hút thuốc'. Có quá nhiều bộ lọc mà người dùng phải mất thời gian để tìm các bộ lọc mà họ muốn. Nhóm ML ứng dụng tại Booking.com muốn sử dụng ML để tự động đề xuất các bộ lọc mà người dùng có thể muốn, dựa trên các bộ lọc họ đã sử dụng trong một phiên duyệt web nhất định.

Thách thức mà họ gặp phải là nếu mô hình ML của họ liên tục đề xuất các bộ lọc khác nhau mỗi lần, người dùng có thể bị bối rối, đặc biệt nếu họ không thể tìm thấy một bộ lọc mà họ đã áp dụng trước đó. Nhóm đã giải quyết thách thức này bằng cách tạo một quy tắc để chỉ định các điều kiện mà hệ thống phải trả về cùng một đề xuất bộ lọc (ví dụ: khi người dùng đã áp dụng một bộ lọc) và các điều kiện mà hệ thống có thể trả về các đề xuất mới (ví dụ: khi người dùng thay đổi điểm đến của họ). Điều này được gọi là sự đánh đổi giữa tính nhất quán và độ chính xác (*consistency-accuracy trade-off*), vì các đề xuất được hệ thống coi là chính xác nhất có thể không phải là các đề xuất có thể cung cấp tính nhất quán cho người dùng.

## Chống lại các dự đoán 'hầu hết là đúng'

Trong phần trước, chúng ta đã nói về tầm quan trọng của việc đảm bảo tính nhất quán của các dự đoán của mô hình. Trong phần này, chúng ta sẽ nói về cách, trong một số trường hợp, chúng ta muốn ít nhất quán hơn và đa dạng hơn trong các dự đoán của mô hình.

Kể từ năm 2018, mô hình ngôn ngữ lớn GPT và các phiên bản kế nhiệm của nó, GPT-2 và GPT-3, đã làm mưa làm gió trên thế giới. Một lợi thế của các mô hình ngôn ngữ lớn này là chúng có khả năng tạo ra các dự đoán cho một loạt các tác vụ với rất ít hoặc không cần dữ liệu huấn luyện cụ thể cho tác vụ. Ví dụ, bạn có thể sử dụng các yêu cầu cho một trang web làm đầu vào cho mô hình, và nó sẽ xuất ra mã React cần thiết để tạo trang web đó, như thể hiện trong Hình 11-1.

Hình 11-1. GPT-3 có thể giúp bạn viết mã cho trang web của mình. Nguồn: Chuyển thể từ ảnh chụp màn hình một video của Sharif Shameem.

![Image](output_content/DMLS_artifacts/image_000110_85cdaeeb455bbe3eefad5e94dfc1900be2c490a9149db76c2ad247bc210ef9c2.png)

Tuy nhiên, một nhược điểm của các mô hình này là các dự đoán này không phải lúc nào cũng chính xác, và việc tinh chỉnh chúng trên dữ liệu cụ thể của nhiệm vụ để cải thiện dự đoán của chúng rất tốn kém. Những dự đoán *hầu hết là đúng* này có thể hữu ích cho những người dùng có thể dễ dàng sửa chúng. Ví dụ, trong trường hợp hỗ trợ khách hàng, đối với mỗi yêu cầu của khách hàng, hệ thống ML có thể tạo ra các phản hồi *hầu hết là đúng* và các nhân viên vận hành con người có thể nhanh chóng chỉnh sửa các phản hồi đó. Điều này có thể tăng tốc độ phản hồi so với việc phải viết phản hồi từ đầu.

Tuy nhiên, những dự đoán *hầu hết là đúng* này sẽ không hữu ích nếu người dùng không biết cách hoặc không thể sửa các phản hồi. Hãy xem xét cùng một nhiệm vụ sử dụng một mô hình ngôn ngữ để tạo mã React cho một trang web. Mã được tạo có thể không hoạt động, hoặc nếu có, nó có thể không hiển thị thành một trang web đáp ứng các yêu cầu đã chỉ định. Một kỹ sư React có thể sửa mã này nhanh chóng, nhưng nhiều người dùng ứng dụng này có thể không biết React—đó là lý do tại sao họ cần ứng dụng này ngay từ đầu!

Để khắc phục điều này, một cách tiếp cận là hiển thị cho người dùng nhiều dự đoán kết quả cho cùng một đầu vào để tăng cơ hội ít nhất một trong số chúng là đúng. Những dự đoán này nên được hiển thị theo cách mà ngay cả những người dùng không chuyên cũng có thể đánh giá chúng. Trong trường hợp này, với một bộ yêu cầu được người dùng nhập, bạn có thể yêu cầu mô hình tạo ra nhiều đoạn mã React. Các đoạn mã được hiển thị thành các trang web trực quan để người dùng không phải kỹ sư có thể đánh giá đoạn nào tốt nhất cho họ.

Cách tiếp cận này rất phổ biến và đôi khi được gọi là AI *human-in-the-loop*, vì nó liên quan đến con người để chọn ra những dự đoán tốt nhất hoặc để cải thiện những dự đoán do máy tạo ra. Đối với độc giả quan tâm đến AI *human-in-the-loop*, tôi rất khuyến nghị bài viết 'Rethinking Human-AI Interaction' của Jessy Lin.

## Thất bại Mượt mà

Chúng ta đã thảo luận chi tiết về tác động của độ trễ suy luận của mô hình ML đến trải nghiệm người dùng trong phần 'Ưu tiên tính toán' trên trang 15. Chúng ta cũng đã thảo luận về cách nén mô hình và tối ưu hóa chúng để có tốc độ suy luận nhanh hơn trong phần 'Nén mô hình' trên trang 206. Tuy nhiên, các mô hình bình thường nhanh vẫn có thể mất thời gian với một số truy vấn nhất định. Điều này có thể xảy ra đặc biệt với các mô hình xử lý dữ liệu tuần tự như mô hình ngôn ngữ hoặc mô hình chuỗi thời gian - ví dụ, mô hình mất nhiều thời gian hơn để xử lý chuỗi dài so với chuỗi ngắn hơn. Chúng ta nên làm gì với những truy vấn mà mô hình mất quá nhiều thời gian để phản hồi?

Một số công ty mà tôi từng làm việc cùng sử dụng một hệ thống dự phòng kém tối ưu hơn hệ thống chính nhưng được đảm bảo tạo ra dự đoán nhanh chóng. Những hệ thống này có thể là các phương pháp heuristic hoặc mô hình đơn giản. Chúng thậm chí có thể là các dự đoán được tính toán trước đã được lưu vào bộ nhớ đệm. Điều này có nghĩa là bạn có thể có một quy tắc quy định: nếu mô hình chính mất hơn X mili giây để tạo dự đoán, hãy sử dụng mô hình dự phòng thay thế. Một số công ty, thay vì có quy tắc đơn giản này, có một mô hình khác để dự đoán mô hình chính sẽ mất bao lâu để tạo dự đoán cho một truy vấn nhất định, và sau đó chuyển hướng dự đoán đó đến mô hình chính hoặc mô hình dự phòng tương ứng. Tất nhiên, mô hình bổ sung này cũng có thể làm tăng độ trễ suy luận cho hệ thống của bạn.

Điều này liên quan đến sự đánh đổi giữa tốc độ và độ chính xác: một mô hình có thể có hiệu suất kém hơn mô hình khác nhưng có thể thực hiện suy luận nhanh hơn nhiều. Mô hình kém tối ưu nhưng nhanh này có thể cung cấp cho người dùng những dự đoán kém hơn nhưng vẫn có thể được ưu tiên trong các tình huống mà độ trễ là rất quan trọng. Nhiều công ty phải chọn mô hình này thay vì mô hình kia, nhưng với hệ thống dự phòng, bạn có thể thực hiện cả hai.

## Cấu trúc nhóm

Một dự án ML không chỉ liên quan đến các nhà khoa học dữ liệu và kỹ sư ML, mà còn các loại kỹ sư khác như kỹ sư DevOps và kỹ sư nền tảng cũng như các bên liên quan không phải là nhà phát triển như các chuyên gia về lĩnh vực (SME). Với một tập hợp đa dạng các bên liên quan, câu hỏi đặt ra là cấu trúc tối ưu khi tổ chức các nhóm ML là gì. Chúng ta sẽ tập trung vào hai khía cạnh: hợp tác giữa các nhóm đa chức năng và vai trò gây nhiều tranh cãi của một nhà khoa học dữ liệu toàn diện (end-to-end data scientist).

## Hợp tác giữa các nhóm đa chức năng

Các SME (bác sĩ, luật sư, nhân viên ngân hàng, nông dân, nhà tạo mẫu, v.v.) thường bị bỏ qua trong thiết kế các hệ thống ML, nhưng nhiều hệ thống ML sẽ không hoạt động nếu không có chuyên môn về lĩnh vực. Họ không chỉ là người dùng mà còn là nhà phát triển của các hệ thống ML.

Hầu hết mọi người chỉ nghĩ đến chuyên môn về lĩnh vực trong giai đoạn gắn nhãn dữ liệu – ví dụ, bạn sẽ cần các chuyên gia được đào tạo để gắn nhãn xem một bản quét CT phổi có dấu hiệu ung thư hay không. Tuy nhiên, khi việc đào tạo mô hình ML trở thành một quá trình liên tục trong sản xuất, việc gắn nhãn và gắn nhãn lại cũng có thể trở thành một quá trình liên tục kéo dài toàn bộ vòng đời dự án. Một hệ thống ML sẽ được hưởng lợi rất nhiều nếu có các SME tham gia vào phần còn lại của vòng đời, chẳng hạn như xác định vấn đề, kỹ thuật đặc trưng, phân tích lỗi, đánh giá mô hình, sắp xếp lại thứ hạng dự đoán và giao diện người dùng: cách tốt nhất để trình bày kết quả cho người dùng và/hoặc cho các phần khác của hệ thống.

Có nhiều thách thức phát sinh từ việc có nhiều hồ sơ khác nhau làm việc trên một dự án. Ví dụ, làm thế nào để bạn giải thích các giới hạn và khả năng của thuật toán ML cho các SME, những người có thể không có nền tảng kỹ thuật hoặc thống kê? Để xây dựng một hệ thống ML, chúng ta muốn mọi thứ được quản lý phiên bản, nhưng làm thế nào để bạn chuyển đổi chuyên môn lĩnh vực (ví dụ: nếu có một chấm nhỏ trong vùng này giữa X và Y thì đó có thể là dấu hiệu ung thư) thành mã và quản lý phiên bản đó?

Chúc may mắn khi cố gắng khiến bác sĩ của bạn sử dụng Git.

Điều quan trọng là phải thu hút các SME từ sớm trong giai đoạn lập kế hoạch dự án và trao quyền cho họ đóng góp mà không phải gây gánh nặng cho các kỹ sư để cấp quyền truy cập. Ví dụ, để giúp các SME tham gia nhiều hơn vào việc phát triển các hệ thống ML, nhiều công ty đang xây dựng các nền tảng không mã/ít mã (no-code/low-code) cho phép mọi người thực hiện thay đổi mà không cần viết mã. Hầu hết các giải pháp ML không mã cho SME hiện đang ở các giai đoạn gắn nhãn, đảm bảo chất lượng và phản hồi, nhưng nhiều nền tảng đang được phát triển để hỗ trợ các giao điểm quan trọng khác như tạo tập dữ liệu và các chế độ xem để điều tra các vấn đề cần đầu vào từ SME.

## Các nhà khoa học dữ liệu toàn diện (End-to-End Data Scientists)

Qua cuốn sách này, tôi hy vọng tôi đã thuyết phục bạn rằng sản xuất ML không chỉ là một vấn đề ML mà còn là một vấn đề cơ sở hạ tầng. Để thực hiện MLOps, chúng ta không chỉ cần chuyên môn ML mà còn cần chuyên môn Ops (vận hành), đặc biệt là về triển khai, container hóa, điều phối công việc và quản lý quy trình làm việc.

Để có thể đưa tất cả các lĩnh vực chuyên môn này vào một dự án ML, các công ty có xu hướng tuân theo một trong hai phương pháp sau: có một nhóm riêng để quản lý tất cả các khía cạnh Ops hoặc đưa các nhà khoa học dữ liệu vào nhóm và để họ sở hữu toàn bộ quy trình.

Hãy cùng xem xét kỹ hơn cách mỗi phương pháp này hoạt động trong thực tế.

## Phương pháp 1: Có một nhóm riêng để quản lý sản xuất

Trong phương pháp này, nhóm khoa học dữ liệu/ML phát triển các mô hình trong môi trường phát triển (dev environment). Sau đó, một nhóm riêng biệt, thường là nhóm Ops/nền tảng/kỹ thuật ML, đưa các mô hình vào sản xuất (prod). Phương pháp này giúp việc tuyển dụng dễ dàng hơn vì dễ tuyển người có một bộ kỹ năng hơn là người có nhiều bộ kỹ năng. Nó cũng có thể làm cho cuộc sống dễ dàng hơn cho mỗi người tham gia, vì họ chỉ phải tập trung vào một vấn đề (ví dụ: phát triển mô hình hoặc triển khai mô hình). Tuy nhiên, phương pháp này có nhiều nhược điểm:

Chi phí giao tiếp và điều phối

Một nhóm có thể trở thành rào cản cho các nhóm khác. Theo Frederick P. Brooks, 'Những gì một lập trình viên có thể làm trong một tháng, hai lập trình viên có thể làm trong hai tháng.'

Thách thức gỡ lỗi

Khi có lỗi, bạn không biết liệu mã của nhóm bạn hay mã của nhóm khác có thể đã gây ra nó. Nó thậm chí có thể không phải do mã của công ty bạn. Bạn cần sự hợp tác từ nhiều nhóm để tìm ra vấn đề.

Đổ lỗi

Ngay cả khi bạn đã tìm ra vấn đề, mỗi nhóm có thể nghĩ đó là trách nhiệm của nhóm khác để khắc phục.

Ngữ cảnh hẹp

Không ai có cái nhìn tổng thể về toàn bộ quy trình để tối ưu hóa/cải thiện nó. Ví dụ, nhóm nền tảng có ý tưởng về cách cải thiện cơ sở hạ tầng nhưng họ chỉ có thể hành động theo yêu cầu từ các nhà khoa học dữ liệu, nhưng các nhà khoa học dữ liệu không phải đối phó với cơ sở hạ tầng nên họ ít có động lực chủ động thực hiện thay đổi.

## Phương pháp 2: Các nhà khoa học dữ liệu sở hữu toàn bộ quy trình

Trong phương pháp này, nhóm khoa học dữ liệu cũng phải lo lắng về việc đưa các mô hình vào sản xuất. Các nhà khoa học dữ liệu trở thành những "kỳ lân khó tính" (grumpy unicorns), được kỳ vọng phải biết mọi thứ về quy trình, và họ có thể kết thúc bằng việc viết nhiều mã boilerplate hơn là khoa học dữ liệu.

Khoảng một năm trước, tôi đã tweet về một bộ kỹ năng mà tôi nghĩ là quan trọng để trở thành một kỹ sư ML hoặc nhà khoa học dữ liệu, như được thể hiện trong Hình 11-2. Danh sách bao gồm hầu hết mọi phần của quy trình làm việc: truy vấn dữ liệu, lập mô hình, đào tạo phân tán và thiết lập điểm cuối. Nó thậm chí còn bao gồm các công cụ như Kubernetes và Airflow.

![Image](output_content/DMLS_artifacts/image_000111_21142f997534fa07ad4a3ced9ab28a6804024922564e343e3c2aa245f895bb3e.png)

Hình 11-2. Tôi từng nghĩ rằng một nhà khoa học dữ liệu sẽ cần biết tất cả những điều này

Tweet này dường như đã gây được tiếng vang với khán giả của tôi. Eugene Yan cũng viết về cách 'các nhà khoa học dữ liệu nên toàn diện hơn.' 2 Eric Colson, giám đốc thuật toán của Stitch Fix (người trước đây cũng là Phó chủ tịch khoa học dữ liệu và kỹ thuật tại Netflix), đã viết một bài đăng về 'sức mạnh của nhà khoa học dữ liệu tổng hợp toàn diện và những nguy hiểm của sự phân chia lao động theo chức năng.' 3

2 Eugene Yan, "Unpopular Opinion—Data Scientists Should be More End-to-End," EugeneYan.com, ngày 9 tháng 8 năm 2020, https://oreil.ly/A6oPi.

3 Eric Colson, "Beware the Data Science Pin Factory: The Power of the Full-Stack Data Science Generalist and the Perils of Division of Labor Through Function," MultiThreaded, ngày 11 tháng 3 năm 2019, https://oreil.ly/m6WWu.

Khi tôi viết tweet đó, tôi tin rằng Kubernetes là điều cần thiết cho quy trình làm việc ML. Cảm nghĩ này xuất phát từ sự thất vọng trong công việc của chính tôi - cuộc sống của tôi với tư cách là một kỹ sư ML sẽ dễ dàng hơn nhiều nếu tôi thông thạo K8s hơn.

Tuy nhiên, khi tôi tìm hiểu thêm về cơ sở hạ tầng cấp thấp, tôi nhận ra việc mong đợi các nhà khoa học dữ liệu biết về nó là vô lý đến mức nào. Cơ sở hạ tầng yêu cầu một bộ kỹ năng rất khác so với khoa học dữ liệu. Về lý thuyết, bạn có thể học cả hai bộ kỹ năng. Trong thực tế, bạn càng dành nhiều thời gian cho cái này thì càng ít thời gian dành cho cái kia. Tôi thích phép loại suy của Erik Bernhardsson rằng mong đợi các nhà khoa học dữ liệu biết về cơ sở hạ tầng giống như mong đợi các nhà phát triển ứng dụng biết về cách nhân Linux hoạt động. 4 Tôi tham gia một công ty ML vì tôi muốn dành nhiều thời gian hơn cho dữ liệu, không phải để khởi tạo các phiên bản AWS, viết Dockerfiles, lên lịch/mở rộng cụm hoặc gỡ lỗi các tệp cấu hình YAML.

Để các nhà khoa học dữ liệu sở hữu toàn bộ quy trình, chúng ta cần các công cụ tốt. Nói cách khác, chúng ta cần một cơ sở hạ tầng tốt.

Điều gì sẽ xảy ra nếu chúng ta có một lớp trừu tượng để cho phép các nhà khoa học dữ liệu sở hữu quy trình từ đầu đến cuối mà không phải lo lắng về cơ sở hạ tầng?

Điều gì sẽ xảy ra nếu tôi chỉ cần nói với công cụ này, 'Đây là nơi tôi lưu trữ dữ liệu của mình (S3), đây là các bước để chạy mã của tôi (featurizing, modeling), đây là nơi mã của tôi nên chạy (các phiên bản EC2, các dịch vụ serverless như AWS Batch, Function, v.v.), đây là những gì mã của tôi cần để chạy ở mỗi bước (dependencies),' và sau đó công cụ này sẽ quản lý tất cả các vấn đề cơ sở hạ tầng cho tôi?

Theo cả Stitch Fix và Netflix, thành công của một nhà khoa học dữ liệu toàn diện dựa vào các công cụ mà họ có. Họ cần các công cụ 'trừu tượng hóa các nhà khoa học dữ liệu khỏi sự phức tạp của container hóa, xử lý phân tán, chuyển đổi dự phòng tự động và các khái niệm khoa học máy tính tiên tiến khác.' 5

Trong mô hình của Netflix, các chuyên gia – những người ban đầu sở hữu một phần của dự án – trước tiên tạo ra các công cụ tự động hóa phần của họ, như thể hiện trong Hình 11-3. Các nhà khoa học dữ liệu có thể tận dụng các công cụ này để sở hữu các dự án của họ từ đầu đến cuối.

4 Erik Bernhardsson trên Twitter (@bernhardsson), ngày 20 tháng 7 năm 2021, https://oreil.ly/7X4J9.

5 Colson, 'Beware the Data Science Pin Factory.'

Hình 11-3. Các nhà phát triển chu kỳ đầy đủ tại Netflix. Nguồn: Được điều chỉnh từ hình ảnh của Netflix 6

![Image](output_content/DMLS_artifacts/image_000112_4fd638930c899b8da2c92534b443e7193469b94c046302fa6a8892f581a949aa.png)

Chúng ta đã thảo luận về cách các hệ thống ML có thể ảnh hưởng đến trải nghiệm người dùng và cách cấu trúc tổ chức có thể ảnh hưởng đến năng suất của các dự án ML. Trong nửa sau của chương này, chúng ta sẽ tập trung vào một vấn đề thậm chí còn quan trọng hơn: cách các hệ thống ML có thể ảnh hưởng đến xã hội và các nhà phát triển hệ thống ML nên làm gì để đảm bảo rằng các hệ thống họ phát triển mang lại nhiều lợi ích hơn là tác hại.

## AI có trách nhiệm

Phần này được viết với sự đóng góp hào phóng từ Abhishek Gupta, người sáng lập và nhà nghiên cứu chính tại Viện Đạo đức AI Montreal. Công việc của ông tập trung vào các biện pháp kỹ thuật và chính sách ứng dụng để xây dựng các hệ thống AI có đạo đức, an toàn và toàn diện.

![Image](output_content/DMLS_artifacts/image_000113_432879fb56d89c70077f08731b9d9d0d9fcb86f09fa02d36dc207a3d41b4f002.png)

Câu hỏi làm thế nào để làm cho các hệ thống thông minh có trách nhiệm không chỉ liên quan đến các hệ thống ML mà còn cả các hệ thống trí tuệ nhân tạo (AI) nói chung. AI là một thuật ngữ rộng hơn bao gồm ML. Do đó, trong phần này, chúng ta sử dụng AI thay vì ML.

6 "Full Cycle Developers at Netflix—Operate What You Build," Netflix Technology Blog, ngày 17 tháng 5 năm 2018, https://oreil.ly/iYgQs.

AI có trách nhiệm là việc thực hành thiết kế, phát triển và triển khai các hệ thống AI với ý định tốt và nhận thức đầy đủ để trao quyền cho người dùng, tạo niềm tin và đảm bảo tác động công bằng và tích cực đến xã hội. Nó bao gồm các lĩnh vực như công bằng, quyền riêng tư, minh bạch và trách nhiệm giải trình.

Những thuật ngữ này không còn chỉ là những suy tư triết học, mà là những cân nhắc nghiêm túc cho cả các nhà hoạch định chính sách và các chuyên gia hàng ngày. Với việc ML đang được triển khai vào hầu hết mọi khía cạnh trong cuộc sống của chúng ta, việc không làm cho các hệ thống ML của chúng ta công bằng và có đạo đức có thể dẫn đến những hậu quả thảm khốc, như đã được nêu trong cuốn sách *Weapons of Math Destruction* (Cathy O'Neil, Crown Books, 2016), và thông qua các nghiên cứu trường hợp khác được đề cập trong cuốn sách này.

Với tư cách là các nhà phát triển hệ thống ML, bạn không chỉ có trách nhiệm suy nghĩ về cách các hệ thống của mình sẽ tác động đến người dùng và xã hội nói chung, mà còn phải giúp tất cả các bên liên quan nhận thức rõ hơn trách nhiệm của họ đối với người dùng bằng cách triển khai cụ thể các nguyên tắc đạo đức, an toàn và tính toàn diện vào các hệ thống ML của bạn. Phần này là một giới thiệu ngắn gọn về những gì có thể xảy ra khi không đủ nỗ lực để làm cho các hệ thống ML có trách nhiệm. Chúng ta sẽ bắt đầu với hai nghiên cứu trường hợp về những thất bại khá đáng tiếc và công khai của ML. Sau đó, chúng ta sẽ đề xuất một khung sơ bộ để các nhà khoa học dữ liệu và kỹ sư ML lựa chọn các công cụ và hướng dẫn tốt nhất để giúp làm cho các hệ thống ML của bạn có trách nhiệm.

Tuyên bố miễn trừ trách nhiệm: AI có trách nhiệm là một chủ đề phức tạp với tài liệu ngày càng phát triển, xứng đáng được đề cập riêng và dễ dàng kéo dài nhiều cuốn sách. Phần này còn xa mới là một hướng dẫn toàn diện. Chúng tôi chỉ nhằm mục đích cung cấp cho các nhà phát triển ML một cái nhìn tổng quan để điều hướng hiệu quả các diễn biến trong lĩnh vực này. Những ai quan tâm đến việc đọc thêm được khuyến nghị cao nên kiểm tra các tài nguyên sau:

- NIST Special Publication 1270: Towards a Standard for Identifying and Managing Bias in Artificial Intelligence
- Các ấn phẩm của Hội nghị ACM về Công bằng, Trách nhiệm giải trình và Minh bạch (ACM FAccT)
- Danh sách các tài nguyên được đề xuất và các bài báo cơ bản của Trustworthy ML dành cho các nhà nghiên cứu và chuyên gia muốn tìm hiểu thêm về ML đáng tin cậy
- Bộ slide tuyệt vời của Sara Hooker về công bằng, bảo mật và quản trị trong học máy (2022)
- Các hướng dẫn của Timnit Gebru và Emily Denton về công bằng, trách nhiệm giải trình, minh bạch và đạo đức (2020)

## AI vô trách nhiệm: Các nghiên cứu trường hợp

Chúng ta sẽ bắt đầu phần này bằng cách xem xét hai thất bại của các hệ thống AI đã gây ra thiệt hại nghiêm trọng không chỉ cho người dùng các hệ thống này mà còn cho các tổ chức đã phát triển chúng. Chúng ta sẽ tìm hiểu một số điểm mà các tổ chức đã sai lầm và những gì các chuyên gia có thể đã làm để có thể lường trước những điểm thất bại này. Những điểm nổi bật này sẽ đóng vai trò là bối cảnh khi chúng ta đi sâu vào khung kỹ thuật cho AI có trách nhiệm.

Có những ví dụ thú vị khác về 'các sự cố AI' được ghi lại trong AI Incident Database. Hãy nhớ rằng trong khi hai ví dụ sau đây và những ví dụ được ghi lại trong AI Incident Database là những trường hợp thu hút sự chú ý, có nhiều trường hợp AI vô trách nhiệm hơn xảy ra một cách thầm lặng.

## Nghiên cứu trường hợp I: Thiên vị của hệ thống chấm điểm tự động

Vào mùa hè năm 2020, Vương quốc Anh đã hủy bỏ kỳ thi A-levels, kỳ thi có tính quyết định cao trong việc xét tuyển đại học, do đại dịch COVID-19. Ofqual, cơ quan quản lý giáo dục và thi cử ở Vương quốc Anh, đã cho phép sử dụng một hệ thống tự động để gán điểm A-level cuối cùng cho học sinh - mà không cần các em tham gia kỳ thi. Theo Jones và Safak từ Viện Ada Lovelace, 'Việc cấp điểm cho học sinh dựa trên đánh giá của giáo viên ban đầu bị Ofqual từ chối với lý do không công bằng giữa các trường, không thể so sánh giữa các thế hệ và làm giảm giá trị kết quả do lạm phát điểm. Ofqual cho rằng, lựa chọn công bằng hơn là kết hợp dữ liệu thành tích trước đây và đánh giá của giáo viên để gán điểm, sử dụng một mô hình thống kê cụ thể - một 'thuật toán'.' 7

Tuy nhiên, kết quả được công bố bởi thuật toán này hóa ra lại không công bằng và không đáng tin cậy. Chúng nhanh chóng dẫn đến những làn sóng phản đối công khai đòi loại bỏ nó, với hàng trăm sinh viên hô vang biểu tình. 8

Điều gì đã gây ra sự phản đối công khai? Thoạt nhìn, dường như chỉ ra hiệu suất kém của thuật toán. Ofqual tuyên bố rằng mô hình của họ, được kiểm tra trên dữ liệu năm 2019, có độ chính xác trung bình khoảng 60% trên các môn A-level. 9 Điều này có nghĩa là họ mong đợi 40% số điểm được gán bởi mô hình này sẽ khác với điểm thực tế của học sinh.

7 Elliot Jones và Cansu Safak, "Can Algorithms Ever Make the Grade?" Ada Lovelace Institute Blog, 2020, https://oreil.ly/ztTxR.

8 Tom Simonite, "Skewed Grading Algorithms Fuel Backlash Beyond the Classroom," Wired, ngày 19 tháng 8 năm 2020, https://oreil.ly/GFRet.

9 Ofqual, "Awarding GCSE, AS &amp; A Levels in Summer 2020: Interim Report," Gov.uk, ngày 13 tháng 8 năm 2020, https://oreil.ly/r22iz.

Mặc dù độ chính xác của mô hình có vẻ thấp, Ofqual đã bảo vệ thuật toán của họ là có thể so sánh rộng rãi với độ chính xác của người chấm điểm. Khi so sánh điểm của một giám khảo với điểm của một giám khảo cấp cao, mức độ đồng thuận cũng vào khoảng 60%. 10 Độ chính xác của cả giám khảo con người và thuật toán đều cho thấy sự không chắc chắn cơ bản trong việc đánh giá học sinh tại một thời điểm duy nhất, 11 điều này càng làm tăng thêm sự thất vọng của công chúng.

Nếu bạn đã đọc cuốn sách này cho đến nay, bạn sẽ biết rằng độ chính xác tổng thể (coarse-grained accuracy) không đủ để đánh giá hiệu suất của một mô hình, đặc biệt đối với một mô hình mà hiệu suất của nó có thể ảnh hưởng đến tương lai của rất nhiều học sinh. Việc xem xét kỹ hơn thuật toán này cho thấy ít nhất ba thất bại lớn trong quá trình thiết kế và phát triển hệ thống chấm điểm tự động này:

- Thất bại trong việc đặt mục tiêu đúng
- Thất bại trong việc thực hiện đánh giá chi tiết để phát hiện các thiên vị tiềm ẩn
- Thất bại trong việc làm cho mô hình minh bạch

Chúng ta sẽ đi sâu vào chi tiết về từng thất bại này. Hãy nhớ rằng ngay cả khi những thất bại này được khắc phục, công chúng vẫn có thể không hài lòng với hệ thống chấm điểm tự động.

Thất bại 1: Đặt mục tiêu sai. Chúng ta đã thảo luận trong Chương 2 về việc mục tiêu của một dự án ML sẽ ảnh hưởng đến hiệu suất của hệ thống ML. Khi phát triển một hệ thống tự động để chấm điểm học sinh, bạn sẽ nghĩ rằng mục tiêu của hệ thống này sẽ là 'độ chính xác chấm điểm cho học sinh.'

Tuy nhiên, mục tiêu mà Ofqual dường như đã chọn để tối ưu hóa là 'duy trì tiêu chuẩn' giữa các trường - phù hợp với điểm dự đoán của mô hình với phân phối điểm lịch sử từ mỗi trường. Ví dụ, nếu trường A trong quá khứ có thành tích vượt trội hơn trường B, Ofqual muốn một thuật toán, trung bình, cũng cho học sinh từ trường A điểm cao hơn học sinh từ trường B. Ofqual ưu tiên sự công bằng giữa các trường hơn là sự công bằng giữa các học sinh - họ thích một mô hình cho kết quả cấp trường đúng hơn là một mô hình cho điểm của từng cá nhân đúng.

Do mục tiêu này, mô hình đã hạ cấp không cân xứng các nhóm học sinh có thành tích cao từ các trường có thành tích lịch sử thấp. Các học sinh điểm A từ các lớp mà học sinh trong quá khứ thường xuyên nhận được điểm D đã bị hạ xuống điểm B và C. 12

10 Ofqual, "Awarding GCSE, AS &amp; A levels."

11 Jones và Safak, "Can Algorithms Ever Make the Grade?"

12 Jones và Safak, "Can Algorithms Ever Make the Grade?"

Ofqual đã không tính đến thực tế rằng các trường có nhiều nguồn lực hơn có xu hướng hoạt động tốt hơn các trường có ít nguồn lực hơn. Bằng cách ưu tiên thành tích lịch sử của các trường hơn thành tích hiện tại của học sinh, hệ thống chấm điểm tự động này đã trừng phạt những học sinh từ các trường có nguồn lực thấp, những trường có xu hướng có nhiều học sinh từ các hoàn cảnh khó khăn hơn.

Thất bại 2: Đánh giá mô hình chi tiết không đủ để phát hiện các thiên vị. Thiên vị đối với học sinh từ các trường có thành tích lịch sử thấp chỉ là một trong nhiều thiên vị được phát hiện về mô hình này sau khi kết quả được công khai. Hệ thống chấm điểm tự động đã tính đến đánh giá của giáo viên làm đầu vào nhưng không giải quyết được sự không nhất quán của giáo viên trong đánh giá giữa các nhóm nhân khẩu học. Nó cũng 'không tính đến tác động của nhiều bất lợi đối với một số nhóm được bảo vệ [theo] Đạo luật Bình đẳng 2010, những người sẽ bị thiệt thòi gấp đôi/gấp ba bởi kỳ vọng thấp của giáo viên, [và] phân biệt đối xử chủng tộc phổ biến ở một số trường.' 13

Bởi vì mô hình đã tính đến thành tích lịch sử của mỗi trường, Ofqual thừa nhận rằng mô hình của họ không có đủ dữ liệu cho các trường nhỏ. Đối với những trường này, thay vì sử dụng thuật toán này để gán điểm cuối cùng, họ chỉ sử dụng điểm do giáo viên đánh giá. Trong thực tế, điều này dẫn đến 'điểm cao hơn cho học sinh trường tư, những người có xu hướng có lớp học nhỏ hơn.' 14

Có thể đã phát hiện những thiên vị này thông qua việc công bố công khai điểm dự đoán của mô hình với đánh giá chi tiết để hiểu hiệu suất của mô hình đối với các phân khúc dữ liệu khác nhau - ví dụ, đánh giá độ chính xác của mô hình đối với các trường có quy mô khác nhau và đối với học sinh từ các hoàn cảnh khác nhau.

Thất bại 3: Thiếu minh bạch. Minh bạch là bước đầu tiên trong việc xây dựng niềm tin vào các hệ thống, nhưng Ofqual đã thất bại trong việc công khai các khía cạnh quan trọng của hệ thống chấm điểm tự động của họ trước khi quá muộn. Ví dụ, họ đã không cho công chúng biết rằng mục tiêu của hệ thống của họ là duy trì sự công bằng giữa các trường cho đến ngày công bố điểm. Do đó, công chúng không thể bày tỏ mối quan ngại của họ về mục tiêu này khi mô hình đang được phát triển.

Hơn nữa, Ofqual đã không cho giáo viên biết đánh giá của họ sẽ được hệ thống chấm điểm tự động sử dụng như thế nào cho đến sau khi các đánh giá và xếp hạng học sinh đã được nộp. Lý do của Ofqual là để tránh giáo viên cố gắng thay đổi đánh giá của họ để ảnh hưởng đến dự đoán của mô hình. Ofqual đã chọn không công bố chính xác mô hình được sử dụng cho đến ngày công bố kết quả để đảm bảo rằng mọi người sẽ biết kết quả của họ cùng lúc.

13 Ofqual, "Awarding GCSE, AS &amp; A Levels."

14 Jones và Safak, "Can Algorithms Ever Make the Grade?"

Những cân nhắc này đến từ thiện chí; tuy nhiên, quyết định giữ kín quá trình phát triển mô hình của Ofqual có nghĩa là hệ thống của họ không nhận được sự giám sát độc lập, bên ngoài đầy đủ. Bất kỳ hệ thống nào hoạt động dựa trên niềm tin của công chúng đều phải được các chuyên gia độc lập được công chúng tin tưởng xem xét. Hiệp hội Thống kê Hoàng gia (RSS), trong cuộc điều tra về việc phát triển hệ thống chấm điểm tự động này, đã bày tỏ mối quan ngại về thành phần của 'nhóm cố vấn kỹ thuật' mà Ofqual đã tập hợp để đánh giá mô hình. RSS chỉ ra rằng 'nếu không có cơ sở thủ tục mạnh mẽ hơn để đảm bảo sự chặt chẽ về thống kê, và minh bạch hơn về các vấn đề mà Ofqual đang kiểm tra,' 15 tính hợp pháp của mô hình thống kê của Ofqual là đáng ngờ.

Nghiên cứu trường hợp này cho thấy tầm quan trọng của tính minh bạch khi xây dựng một mô hình có thể tác động trực tiếp đến cuộc sống của rất nhiều người, và những hậu quả có thể xảy ra khi không tiết lộ các khía cạnh quan trọng của mô hình của bạn vào đúng thời điểm. Nó cũng cho thấy tầm quan trọng của việc chọn mục tiêu tối ưu hóa phù hợp, vì mục tiêu sai (ví dụ: ưu tiên sự công bằng giữa các trường) không chỉ có thể dẫn bạn đến việc chọn một mô hình hoạt động kém cho mục tiêu đúng, mà còn duy trì các thiên vị.

Nó cũng minh họa ranh giới lộn xộn hiện nay giữa những gì nên được tự động hóa bằng thuật toán và những gì không nên. Chắc chắn có những người trong chính phủ Vương quốc Anh nghĩ rằng việc chấm điểm A-level được tự động hóa bằng thuật toán là chấp nhận được, nhưng cũng có thể lập luận rằng do tiềm năng gây ra hậu quả thảm khốc của việc chấm điểm A-level, nó đáng lẽ không bao giờ nên được tự động hóa ngay từ đầu. Cho đến khi có một ranh giới rõ ràng hơn, sẽ có nhiều trường hợp lạm dụng thuật toán AI hơn. Một ranh giới rõ ràng hơn chỉ có thể đạt được với nhiều khoản đầu tư về thời gian và nguồn lực cũng như những cân nhắc nghiêm túc từ các nhà phát triển AI, công chúng và các cơ quan chức năng.

## Nghiên cứu trường hợp II: Nguy hiểm của dữ liệu 'đã ẩn danh'

Nghiên cứu trường hợp này thú vị đối với tôi vì ở đây, thuật toán không phải là thủ phạm rõ ràng. Thay vào đó, chính cách thiết kế giao diện và thu thập dữ liệu đã cho phép rò rỉ dữ liệu nhạy cảm. Vì việc phát triển hệ thống ML phụ thuộc rất nhiều vào chất lượng dữ liệu, điều quan trọng là phải thu thập dữ liệu người dùng. Cộng đồng nghiên cứu cần quyền truy cập vào các tập dữ liệu chất lượng cao để phát triển các kỹ thuật mới. Các nhà thực hành và công ty yêu cầu quyền truy cập vào dữ liệu để khám phá các trường hợp sử dụng mới và phát triển các sản phẩm mới được hỗ trợ bởi AI.

15 "Royal Statistical Society Response to the House of Commons Education Select Committee Call for Evidence: The Impact of COVID-19 on Education and Children's Services Inquiry," Royal Statistical Society, ngày 8 tháng 6 năm 2020, https://oreil.ly/ernho.

Tuy nhiên, việc thu thập và chia sẻ bộ dữ liệu có thể vi phạm quyền riêng tư và bảo mật của những người dùng có dữ liệu là một phần của các bộ dữ liệu này. Để bảo vệ người dùng, đã có những lời kêu gọi ẩn danh hóa thông tin nhận dạng cá nhân (PII). Theo Bộ Lao động Hoa Kỳ, PII được định nghĩa là 'bất kỳ hình thức biểu diễn thông tin nào cho phép xác định danh tính của một cá nhân mà thông tin đó áp dụng, có thể được suy ra một cách hợp lý bằng cả phương tiện trực tiếp hoặc gián tiếp' như tên, địa chỉ hoặc số điện thoại. 16

Tuy nhiên, ẩn danh hóa có thể không đủ đảm bảo để ngăn chặn việc lạm dụng dữ liệu và sự xói mòn các kỳ vọng về quyền riêng tư. Năm 2018, ứng dụng theo dõi thể dục trực tuyến Strava đã công bố một bản đồ nhiệt (heatmap) cho thấy các con đường mà nó ghi lại của người dùng trên khắp thế giới khi họ tập thể dục, ví dụ như chạy bộ, đi bộ hoặc bơi lội. Bản đồ nhiệt này được tổng hợp từ một tỷ hoạt động được ghi lại từ năm 2015 đến tháng 9 năm 2017, bao gồm 27 tỷ kilômét khoảng cách. Strava tuyên bố rằng dữ liệu được sử dụng đã được ẩn danh, và 'loại trừ các hoạt động đã được đánh dấu là riêng tư và các vùng riêng tư do người dùng xác định.' 17

Vì Strava được sử dụng bởi quân nhân, dữ liệu công khai của họ, mặc dù đã được ẩn danh, đã cho phép mọi người phát hiện các mẫu lộ ra các hoạt động của các căn cứ quân sự Hoa Kỳ ở nước ngoài, bao gồm 'các căn cứ tiền phương ở Afghanistan, các cuộc tuần tra quân sự của Thổ Nhĩ Kỳ ở Syria, và một cuộc tuần tra bảo vệ có thể có ở khu vực hoạt động của Nga tại Syria.' 18 Một ví dụ về các mẫu phân biệt này được thể hiện trong Hình 11-4. Một số nhà phân tích thậm chí còn gợi ý rằng dữ liệu có thể tiết lộ tên và nhịp tim của từng người dùng Strava. 19

Vậy việc ẩn danh hóa đã sai ở đâu? Thứ nhất, cài đặt quyền riêng tư mặc định của Strava là 'từ chối tham gia' (opt-out), nghĩa là yêu cầu người dùng phải tự tắt nếu họ không muốn dữ liệu của mình bị thu thập. Tuy nhiên, người dùng đã chỉ ra rằng các cài đặt quyền riêng tư này không phải lúc nào cũng rõ ràng và có thể gây bất ngờ cho người dùng. 20 Một số cài đặt quyền riêng tư chỉ có thể được thay đổi thông qua trang web của Strava chứ không phải trong ứng dụng di động của nó. Điều này cho thấy tầm quan trọng của việc giáo dục người dùng về cài đặt quyền riêng tư của bạn. Tốt hơn, việc chọn tham gia dữ liệu (thu thập dữ liệu không phải là mặc định), chứ không phải từ chối tham gia, nên là mặc định.

16 "Guidance on the Protection of Personal Identifiable Information," US Department of Labor, https://oreil.ly/FokAV.

17 Sasha Lekach, "Strava's Fitness Heatmap Has a Major Security Problem for the Military," Mashable, ngày 28 tháng 1 năm 2018, https://oreil.ly/9ogYx.

18 Jeremy Hsu, "The Strava Heat Map and the End of Secrets," Wired, ngày 29 tháng 1 năm 2018, https://oreil.ly/mB0GD.

19 Matt Burgess, "Strava's Heatmap Data Lets Anyone See the Names of People Exercising on Military Bases," Wired, ngày 30 tháng 1 năm 2018, https://oreil.ly/eJPdj.

20 Matt Burgess, "Strava's Heatmap Data Lets Anyone See"; Rosie Spinks, "Using a Fitness App Taught Me the Scary Truth About Why Privacy Settings Are a Feminist Issue," Quartz, ngày 1 tháng 8 năm 2017, https://oreil.ly/DO3WR.

Hình 11-4. Hình ảnh được tạo dựa trên phân tích của BBC News 21

![Image](output_content/DMLS_artifacts/image_000114_447ed8d7667e9ab3df3c271251384e0d4f9261d33a9edfb16c589e017b025357.png)

Khi vấn đề với bản đồ nhiệt Strava trở nên công khai, một số trách nhiệm đã được chuyển sang người dùng: ví dụ, quân nhân không nên sử dụng các thiết bị không phải quân sự có theo dõi GPS và các dịch vụ định vị nên được tắt. 22

21 "Fitness App Strava Lights Up Staff at Military Bases," BBC News, ngày 29 tháng 1 năm 2018, https://oreil.ly/hXwpN.

22 Matt Burgess, "Strava's Heatmap Data Lets Anyone See."

Tuy nhiên, cài đặt quyền riêng tư và lựa chọn của người dùng chỉ giải quyết vấn đề ở bề mặt. Vấn đề cơ bản là các thiết bị chúng ta sử dụng ngày nay liên tục thu thập và báo cáo dữ liệu về chúng ta. Dữ liệu này phải được di chuyển và lưu trữ ở đâu đó, tạo cơ hội cho nó bị chặn và lạm dụng. Dữ liệu mà Strava có là nhỏ so với các ứng dụng được sử dụng rộng rãi hơn nhiều như Amazon, Facebook, Google, v.v. Sai lầm của Strava có thể đã làm lộ các hoạt động của căn cứ quân sự, nhưng các thất bại về quyền riêng tư khác có thể gây ra nhiều nguy hiểm hơn không chỉ cho các cá nhân mà còn cho toàn xã hội.

Thu thập và chia sẻ dữ liệu là yếu tố cần thiết cho sự phát triển của các công nghệ dựa trên dữ liệu như AI. Tuy nhiên, nghiên cứu trường hợp này cho thấy mối nguy tiềm ẩn của việc thu thập và chia sẻ dữ liệu, ngay cả khi dữ liệu được cho là đã ẩn danh và được phát hành với thiện chí. Các nhà phát triển ứng dụng thu thập dữ liệu người dùng phải hiểu rằng người dùng của họ có thể không có kiến thức kỹ thuật và nhận thức về quyền riêng tư để chọn cài đặt quyền riêng tư phù hợp cho bản thân, và do đó các nhà phát triển phải chủ động làm cho cài đặt phù hợp trở thành mặc định, ngay cả khi phải thu thập ít dữ liệu hơn.

## Một khung làm việc cho AI có trách nhiệm

Trong phần này, chúng ta sẽ đặt nền tảng để bạn, với tư cách là một chuyên gia ML, kiểm tra hành vi của mô hình và đưa ra các hướng dẫn giúp bạn đáp ứng tốt nhất nhu cầu của dự án. Khung làm việc này không đủ cho mọi trường hợp sử dụng. Có những ứng dụng mà việc sử dụng AI có thể hoàn toàn không phù hợp hoặc phi đạo đức (ví dụ: quyết định kết án hình sự, dự đoán hoạt động của cảnh sát), bất kể bạn tuân theo khung làm việc nào.

## Phát hiện các nguồn gây thiên vị cho mô hình

Với tư cách là người đã theo dõi các cuộc thảo luận về thiết kế hệ thống ML, bạn biết rằng các thiên vị có thể len lỏi vào hệ thống của bạn qua toàn bộ quy trình làm việc. Bước đầu tiên của bạn là khám phá cách các thiên vị này có thể len lỏi vào. Sau đây là một số ví dụ về các nguồn dữ liệu, nhưng hãy nhớ rằng danh sách này còn xa mới là đầy đủ. Một trong những lý do khiến các thiên vị rất khó chống lại là các thiên vị có thể đến từ bất kỳ bước nào trong vòng đời dự án.

Dữ liệu huấn luyện

Dữ liệu được sử dụng để phát triển mô hình của bạn có đại diện cho dữ liệu mà mô hình của bạn sẽ xử lý trong thế giới thực không? Nếu không, mô hình của bạn có thể bị thiên vị đối với các nhóm người dùng có ít dữ liệu được đại diện trong dữ liệu huấn luyện.

Gắn nhãn

Nếu bạn sử dụng người chú thích để gắn nhãn dữ liệu của bạn, làm thế nào bạn đo lường chất lượng của các nhãn này? Làm thế nào bạn đảm bảo rằng người chú thích tuân thủ các hướng dẫn tiêu chuẩn thay vì dựa vào kinh nghiệm chủ quan để gắn nhãn dữ liệu của bạn? Người chú thích càng phải dựa vào kinh nghiệm chủ quan của họ, thì càng có nhiều chỗ cho các thiên vị của con người.

Kỹ thuật đặc trưng

Mô hình của bạn có sử dụng bất kỳ đặc trưng nào chứa thông tin nhạy cảm không? Mô hình của bạn có gây ra tác động khác biệt đáng kể lên một nhóm nhỏ người không? Tác động khác biệt xảy ra 'khi một quy trình lựa chọn có kết quả rất khác nhau cho các nhóm khác nhau, ngay cả khi nó có vẻ trung lập.' 23 Điều này có thể xảy ra khi quyết định của mô hình dựa vào thông tin có tương quan với các lớp được bảo vệ hợp pháp (ví dụ: dân tộc, giới tính, thực hành tôn giáo) ngay cả khi thông tin này không được sử dụng trực tiếp trong huấn luyện mô hình. Ví dụ, một quy trình tuyển dụng có thể gây ra tác động khác biệt về chủng tộc nếu nó tận dụng các biến có tương quan với chủng tộc như mã bưu chính và bằng tốt nghiệp trung học phổ thông. Để giảm thiểu tác động khác biệt tiềm tàng này, bạn có thể muốn sử dụng các kỹ thuật loại bỏ tác động khác biệt được đề xuất bởi Feldman và cộng sự trong 'Certifying and Removing Disparate Impact' hoặc sử dụng hàm `DisparateImpactRemover` được triển khai bởi AI Fairness 360 (AIF360). Bạn cũng có thể xác định thiên vị ẩn trong các biến (sau đó có thể được loại bỏ khỏi tập huấn luyện) bằng phương pháp Infogram, được triển khai trong H2O.

Mục tiêu của mô hình

Bạn có tối ưu hóa mô hình của mình bằng cách sử dụng một mục tiêu cho phép công bằng cho tất cả người dùng không? Ví dụ, bạn có ưu tiên hiệu suất của mô hình đối với tất cả người dùng, điều này làm lệch mô hình của bạn về phía nhóm người dùng đa số không?

Đánh giá

Bạn có thực hiện đánh giá đầy đủ, chi tiết để hiểu hiệu suất của mô hình đối với các nhóm người dùng khác nhau không? Điều này được đề cập trong phần 'Đánh giá dựa trên phân khúc' trên trang 185. Đánh giá công bằng, đầy đủ phụ thuộc vào sự tồn tại của dữ liệu đánh giá công bằng, đầy đủ.

23 Michael Feldman, Sorelle Friedler, John Moeller, Carlos Scheidegger, và Suresh Venkatasubramanian, "Certifying and Removing Disparate Impact," arXiv, ngày 16 tháng 7 năm 2015, https://oreil.ly/FjSve.

## Hiểu các hạn chế của phương pháp tiếp cận dựa trên dữ liệu

ML là một phương pháp tiếp cận giải quyết vấn đề dựa trên dữ liệu. Tuy nhiên, điều quan trọng là phải hiểu rằng dữ liệu thôi là chưa đủ. Dữ liệu liên quan đến con người trong thế giới thực, với các khía cạnh kinh tế xã hội và văn hóa cần được xem xét. Chúng ta cần hiểu rõ hơn về những điểm mù do quá phụ thuộc vào dữ liệu. Điều này thường có nghĩa là phải vượt qua các ranh giới kỷ luật và chức năng, cả trong và ngoài tổ chức, để chúng ta có thể tính đến những trải nghiệm thực tế của những người sẽ bị ảnh hưởng bởi các hệ thống mà chúng ta xây dựng.

Ví dụ, để xây dựng một hệ thống chấm điểm tự động công bằng, điều cần thiết là phải làm việc với các chuyên gia lĩnh vực để hiểu phân bố nhân khẩu học của dân số sinh viên và cách các yếu tố kinh tế xã hội được phản ánh trong dữ liệu thành tích lịch sử.

## Hiểu sự đánh đổi giữa các mong muốn khác nhau

Khi xây dựng một hệ thống ML, có nhiều thuộc tính khác nhau mà bạn có thể muốn hệ thống này có. Ví dụ, bạn có thể muốn hệ thống của mình có độ trễ suy luận thấp, điều này có thể đạt được bằng các kỹ thuật nén mô hình như tỉa bỏ (pruning). Bạn cũng có thể muốn mô hình của mình có độ chính xác dự đoán cao, điều này có thể đạt được bằng cách thêm nhiều dữ liệu hơn. Bạn cũng có thể muốn mô hình của mình công bằng và minh bạch, điều này có thể yêu cầu mô hình và dữ liệu được sử dụng để phát triển mô hình này phải được công khai để công chúng xem xét.

Thông thường, tài liệu ML đưa ra giả định không thực tế rằng việc tối ưu hóa cho một thuộc tính, như độ chính xác của mô hình, giữ nguyên tất cả các thuộc tính khác. Mọi người có thể thảo luận về các kỹ thuật để cải thiện sự công bằng của mô hình với giả định rằng độ chính xác hoặc độ trễ của mô hình này sẽ giữ nguyên. Tuy nhiên, trong thực tế, việc cải thiện một thuộc tính có thể khiến các thuộc tính khác bị suy giảm. Dưới đây là hai ví dụ về những sự đánh đổi này:

Đánh đổi giữa quyền riêng tư và độ chính xác

Theo Wikipedia, quyền riêng tư khác biệt (differential privacy) là 'một hệ thống để chia sẻ công khai thông tin về một tập dữ liệu bằng cách mô tả các mẫu của các nhóm trong tập dữ liệu trong khi giữ lại thông tin về các cá nhân trong tập dữ liệu. Ý tưởng đằng sau quyền riêng tư khác biệt là nếu tác động của việc thực hiện một thay thế duy nhất tùy ý trong cơ sở dữ liệu là đủ nhỏ, kết quả truy vấn không thể được sử dụng để suy luận nhiều về bất kỳ cá nhân nào, và do đó cung cấp quyền riêng tư.' 24

Quyền riêng tư khác biệt là một kỹ thuật phổ biến được sử dụng trên dữ liệu đào tạo cho các mô hình ML. Sự đánh đổi ở đây là mức độ riêng tư mà quyền riêng tư khác biệt có thể cung cấp càng cao, độ chính xác của mô hình càng thấp. Tuy nhiên, sự giảm độ chính xác này không bằng nhau cho tất cả các mẫu. Như Bagdasaryan và Shmatikov (2019) đã chỉ ra,

24 Wikipedia, s.v. "Differential privacy," https://oreil.ly/UcxzZ.

'độ chính xác của các mô hình quyền riêng tư khác biệt giảm nhiều hơn đối với các lớp và nhóm phụ được đại diện dưới mức.' 25

Đánh đổi giữa tính nhỏ gọn và sự công bằng

Trong Chương 7, chúng ta đã thảo luận chi tiết về các kỹ thuật khác nhau để nén mô hình như tỉa bỏ và lượng tử hóa. Chúng ta đã biết rằng có thể giảm đáng kể kích thước của mô hình với chi phí độ chính xác tối thiểu, ví dụ, giảm số lượng tham số của mô hình 90% với chi phí độ chính xác tối thiểu.

Chi phí độ chính xác tối thiểu thực sự là tối thiểu nếu nó được phân bổ đồng đều trên tất cả các lớp, nhưng nếu chi phí tập trung vào chỉ một vài lớp thì sao? Trong bài báo năm 2019 của họ, 'What Do Compressed Deep Neural Networks Forget?', Hooker và cộng sự đã phát hiện ra rằng 'các mô hình có số lượng trọng số khác biệt đáng kể lại có các số liệu hiệu suất tổng thể tương đương nhưng lại khác biệt đáng kể về hành vi trên một tập con hẹp của bộ dữ liệu.' 26 Ví dụ, họ phát hiện ra rằng các kỹ thuật nén khuếch đại tác hại của thuật toán khi đặc trưng được bảo vệ (ví dụ: giới tính, chủng tộc, khuyết tật) nằm ở phần đuôi dài của phân phối. Điều này có nghĩa là việc nén tác động không cân xứng đến các đặc trưng được đại diện dưới mức. 27

Một phát hiện quan trọng khác từ công việc của họ là trong khi tất cả các kỹ thuật nén mà họ đánh giá đều có tác động không đồng đều, không phải tất cả các kỹ thuật đều có mức độ tác động khác biệt tương tự. Tỉa bỏ gây ra tác động khác biệt cao hơn nhiều so với các kỹ thuật lượng tử hóa mà họ đánh giá. 28

Những sự đánh đổi tương tự vẫn tiếp tục được khám phá. Điều quan trọng là phải nhận thức được những sự đánh đổi này để chúng ta có thể đưa ra các quyết định thiết kế sáng suốt cho các hệ thống ML của mình. Nếu bạn đang làm việc với một hệ thống được nén hoặc có quyền riêng tư khác biệt, việc phân bổ nhiều tài nguyên hơn cho việc kiểm tra hành vi của mô hình được khuyến nghị để tránh gây ra tác hại không mong muốn.

## Hành động sớm

Hãy xem xét một tòa nhà mới đang được xây dựng ở trung tâm thành phố. Một nhà thầu đã được yêu cầu xây dựng một cái gì đó sẽ tồn tại trong 75 năm tới. Để tiết kiệm chi phí, nhà thầu sử dụng xi măng kém chất lượng. Chủ sở hữu không đầu tư vào việc giám sát vì họ muốn tránh chi phí chung để có thể di chuyển nhanh. Nhà thầu tiếp tục xây dựng trên nền móng kém chất lượng đó và hoàn thành tòa nhà đúng thời hạn.

25 Eugene Bagdasaryan và Vitaly Shmatikov, "Differential Privacy Has Disparate Impact on Model Accuracy," arXiv, ngày 28 tháng 5 năm 2019, https://oreil.ly/nrJGK.

26 Sarah Hooker, Aaron Courville, Gregory Clark, Yann Dauphin, và Andrea Frome, "What Do Compressed Deep Neural Networks Forget?" arXiv, ngày 13 tháng 11 năm 2019, https://oreil.ly/bgfFX.

27 Sara Hooker, Nyalleng Moorosi, Gregory Clark, Samy Bengio, và Emily Denton, "Characterising Bias in Compressed Models," arXiv, ngày 6 tháng 10 năm 2020, https://oreil.ly/ZTI72.

28 Hooker và cộng sự, "Characterising Bias in Compressed Models."

Trong vòng một năm, các vết nứt bắt đầu xuất hiện và có vẻ như tòa nhà có thể đổ sập. Thành phố quyết định rằng tòa nhà này gây rủi ro về an toàn và yêu cầu phá dỡ. Quyết định tiết kiệm chi phí của nhà thầu và quyết định tiết kiệm thời gian của chủ sở hữu ngay từ đầu giờ đây lại khiến chủ sở hữu phải trả nhiều tiền và thời gian hơn.

Bạn có thể thường xuyên gặp phải câu chuyện này trong các hệ thống ML. Các công ty có thể quyết định bỏ qua các vấn đề đạo đức trong các mô hình ML để tiết kiệm chi phí và thời gian, chỉ để phát hiện ra rủi ro trong tương lai khi chúng tốn kém hơn rất nhiều, như các nghiên cứu trường hợp trước đó của Ofqual và Strava.

Càng sớm trong chu kỳ phát triển của một hệ thống ML mà bạn bắt đầu suy nghĩ về cách hệ thống này sẽ ảnh hưởng đến cuộc sống của người dùng và hệ thống của bạn có thể có những thiên vị nào, thì việc giải quyết những thiên vị này sẽ càng rẻ hơn. Một nghiên cứu của NASA cho thấy rằng đối với phát triển phần mềm, chi phí lỗi tăng lên theo cấp số nhân ở mỗi giai đoạn trong vòng đời dự án của bạn. 29

## Tạo thẻ mô hình (Model Cards)

Thẻ mô hình là các tài liệu ngắn đi kèm với các mô hình ML đã được đào tạo, cung cấp thông tin về cách các mô hình này được đào tạo và đánh giá. Thẻ mô hình cũng tiết lộ ngữ cảnh mà các mô hình được dự định sử dụng, cũng như các hạn chế của chúng. 30 Theo các tác giả của bài báo về thẻ mô hình, 'Mục tiêu của thẻ mô hình là chuẩn hóa thực hành và báo cáo đạo đức bằng cách cho phép các bên liên quan so sánh các mô hình ứng viên để triển khai không chỉ dựa trên các số liệu đánh giá truyền thống mà còn dựa trên các trục cân nhắc về đạo đức, tính toàn diện và công bằng.'

Danh sách sau đây đã được điều chỉnh từ nội dung trong bài báo 'Model Cards for Model Reporting' để hiển thị thông tin bạn có thể muốn báo cáo cho các mô hình của mình: 31

- Chi tiết mô hình: Thông tin cơ bản về mô hình.
- -Người hoặc tổ chức phát triển mô hình
- -Ngày tạo mô hình
- -Phiên bản mô hình
- -Loại mô hình
- -Thông tin về thuật toán đào tạo, tham số, ràng buộc công bằng hoặc các phương pháp tiếp cận khác được áp dụng, và các đặc trưng
- -Bài báo hoặc tài nguyên khác để biết thêm thông tin
- -Chi tiết trích dẫn
- -Giấy phép
- -Nơi gửi câu hỏi hoặc nhận xét về mô hình
- Mục đích sử dụng: Các trường hợp sử dụng đã được hình dung trong quá trình phát triển.
- -Các mục đích sử dụng chính
- -Người dùng chính
- -Các trường hợp sử dụng ngoài phạm vi
- Các yếu tố: Các yếu tố có thể bao gồm các nhóm nhân khẩu học hoặc kiểu hình, điều kiện môi trường, thuộc tính kỹ thuật hoặc các yếu tố khác.
- -Các yếu tố liên quan
- -Các yếu tố đánh giá
- Các số liệu: Các số liệu nên được chọn để phản ánh các tác động tiềm tàng trong thế giới thực của mô hình.
- -Các biện pháp hiệu suất mô hình
- -Ngưỡng quyết định
- -Các phương pháp tiếp cận biến thể
- Dữ liệu đánh giá: Chi tiết về (các) tập dữ liệu được sử dụng cho các phân tích định lượng trong thẻ.
- -Các tập dữ liệu
- -Động lực
- -Tiền xử lý
- Dữ liệu đào tạo: Có thể không thực tế để cung cấp. Khi có thể, phần này nên phản ánh Dữ liệu Đánh giá. Nếu không thể chi tiết như vậy, thông tin tối thiểu được phép nên được cung cấp ở đây, chẳng hạn như chi tiết về phân phối các yếu tố khác nhau trong các tập dữ liệu đào tạo.
- Phân tích định lượng
- -Kết quả đơn lẻ
- -Kết quả giao thoa
- Các cân nhắc về đạo đức
- Lưu ý và khuyến nghị

Thẻ mô hình là một bước hướng tới việc tăng cường tính minh bạch trong quá trình phát triển các mô hình ML. Chúng đặc biệt quan trọng trong các trường hợp mà những người sử dụng mô hình không phải là những người đã phát triển mô hình đó.

Lưu ý rằng thẻ mô hình sẽ cần được cập nhật mỗi khi mô hình được cập nhật. Đối với các mô hình cập nhật thường xuyên, điều này có thể tạo ra khá nhiều chi phí phụ cho các nhà khoa học dữ liệu nếu thẻ mô hình được tạo thủ công. Do đó, điều quan trọng là phải có các công cụ để tự động tạo thẻ mô hình, bằng cách tận dụng tính năng tạo thẻ mô hình của các công cụ như TensorFlow, Metaflow và scikit-learn hoặc bằng cách xây dựng tính năng này nội bộ. Bởi vì thông tin cần được theo dõi trong thẻ mô hình trùng lặp với thông tin cần được theo dõi bởi kho mô hình, tôi sẽ không ngạc nhiên nếu trong tương lai gần, các kho mô hình sẽ phát triển để tự động tạo thẻ mô hình.

## Thiết lập quy trình giảm thiểu thiên vị

Xây dựng AI có trách nhiệm là một quá trình phức tạp, và quy trình càng tùy tiện thì càng có nhiều chỗ cho sai sót. Điều quan trọng là các doanh nghiệp phải thiết lập các quy trình có hệ thống để làm cho các hệ thống ML của họ có trách nhiệm.

Bạn có thể muốn tạo một danh mục các công cụ nội bộ dễ dàng truy cập bởi các bên liên quan khác nhau. Các tập đoàn lớn có bộ công cụ mà bạn có thể tham khảo. Ví dụ, Google đã công bố các thực hành tốt nhất được khuyến nghị cho AI có trách nhiệm và IBM đã phát hành mã nguồn mở AI Fairness 360, chứa một bộ các số liệu, giải thích và thuật toán để giảm thiểu thiên vị trong tập dữ liệu và mô hình. Bạn cũng có thể xem xét việc sử dụng các cuộc kiểm toán của bên thứ ba.

## Luôn cập nhật về AI có trách nhiệm

AI là một lĩnh vực phát triển nhanh chóng. Các nguồn thiên vị mới trong AI không ngừng được khám phá, và những thách thức mới đối với AI có trách nhiệm liên tục xuất hiện. Các kỹ thuật mới để chống lại những thiên vị và thách thức này đang được phát triển tích cực. Điều quan trọng là phải luôn cập nhật những nghiên cứu mới nhất về AI có trách nhiệm. Bạn có thể muốn theo dõi Hội nghị ACM FAccT, Partnership on AI, nhóm Fairness, Transparency, Privacy của Viện Alan Turing và AI Now Institute.

## Tóm tắt

Mặc dù mang tính kỹ thuật của các giải pháp ML, việc thiết kế các hệ thống ML không thể chỉ giới hạn trong lĩnh vực kỹ thuật. Chúng được phát triển bởi con người, được sử dụng bởi con người và để lại dấu ấn trong xã hội. Trong chương này, chúng ta đã đi chệch khỏi chủ đề kỹ thuật của tám chương trước để tập trung vào khía cạnh con người của ML.

Đầu tiên, chúng ta đã tập trung vào cách bản chất xác suất, chủ yếu đúng và độ trễ cao của các hệ thống ML có thể ảnh hưởng đến trải nghiệm người dùng theo nhiều cách khác nhau. Bản chất xác suất có thể dẫn đến sự không nhất quán trong trải nghiệm người dùng, có thể gây ra sự thất vọng - 'Này, tôi vừa thấy tùy chọn này ở đây, và bây giờ tôi không thể tìm thấy nó ở đâu cả.' Bản chất chủ yếu đúng của một hệ thống ML có thể khiến nó trở nên vô dụng nếu người dùng không thể dễ dàng sửa các dự đoán này để chúng đúng. Để khắc phục điều này, bạn có thể muốn hiển thị cho người dùng nhiều dự đoán 'đúng nhất' cho cùng một đầu vào, với hy vọng rằng ít nhất một trong số chúng sẽ đúng.

Xây dựng một hệ thống ML thường đòi hỏi nhiều bộ kỹ năng, và một tổ chức có thể tự hỏi làm thế nào để phân phối các bộ kỹ năng cần thiết này: liệu có nên liên quan đến các nhóm khác nhau với các bộ kỹ năng khác nhau hay mong đợi cùng một nhóm (ví dụ: các nhà khoa học dữ liệu) có tất cả các kỹ năng. Chúng tôi đã khám phá những ưu và nhược điểm của cả hai phương pháp. Nhược điểm chính của phương pháp đầu tiên là chi phí giao tiếp. Nhược điểm chính của phương pháp thứ hai là khó tuyển dụng các nhà khoa học dữ liệu có thể sở hữu toàn bộ quy trình phát triển hệ thống ML từ đầu đến cuối. Ngay cả khi họ có thể, họ có thể không hài lòng khi làm điều đó. Tuy nhiên, phương pháp thứ hai có thể khả thi nếu những nhà khoa học dữ liệu toàn diện này được cung cấp đủ công cụ và cơ sở hạ tầng, đây là trọng tâm của Chương 10.

Chúng ta kết thúc chương này với điều mà tôi tin là chủ đề quan trọng nhất của cuốn sách này: AI có trách nhiệm. AI có trách nhiệm không còn chỉ là một khái niệm trừu tượng, mà là một thực tiễn thiết yếu trong ngành ML ngày nay đòi hỏi những hành động khẩn cấp. Việc tích hợp các nguyên tắc đạo đức vào các thực hành mô hình hóa và tổ chức của bạn sẽ không chỉ giúp bạn tạo sự khác biệt cho bản thân với tư cách là một nhà khoa học dữ liệu và kỹ sư ML chuyên nghiệp và tiên tiến mà còn giúp tổ chức của bạn giành được sự tin tưởng từ khách hàng và người dùng. Nó cũng sẽ giúp tổ chức của bạn đạt được lợi thế cạnh tranh trên thị trường khi ngày càng nhiều khách hàng và người dùng nhấn mạnh nhu cầu của họ đối với các sản phẩm và dịch vụ AI có trách nhiệm.

Điều quan trọng là không nên coi AI có trách nhiệm chỉ đơn thuần là một hoạt động kiểm tra tuân thủ mà chúng ta thực hiện để đáp ứng các yêu cầu tuân thủ cho tổ chức của mình. Đúng là khung làm việc được đề xuất trong chương này sẽ giúp bạn đáp ứng các yêu cầu tuân thủ cho tổ chức của mình, nhưng nó sẽ không thay thế cho tư duy phản biện về việc liệu một sản phẩm hoặc dịch vụ có nên được xây dựng ngay từ đầu hay không.

<div class="page-break"></div>

## Lời kết

Chà, bạn đã làm được! Bạn vừa hoàn thành một cuốn sách khá kỹ thuật dài 100.000 từ và hơn 100 hình minh họa được viết bởi một tác giả nói tiếng Anh là ngôn ngữ thứ hai của mình. Với sự giúp đỡ của nhiều đồng nghiệp và người cố vấn, tôi đã làm việc rất chăm chỉ cho cuốn sách này, và tôi rất biết ơn vì bạn đã chọn đọc nó trong số rất nhiều cuốn sách ngoài kia. Tôi hy vọng rằng những kiến thức bạn thu được từ cuốn sách này sẽ giúp công việc của bạn dễ dàng hơn một chút.

Với những thực hành tốt nhất và công cụ chúng ta có hiện nay, đã có rất nhiều trường hợp sử dụng ML đáng kinh ngạc ảnh hưởng đến cuộc sống hàng ngày của chúng ta. Tôi không nghi ngờ gì rằng số lượng các trường hợp sử dụng có tác động sẽ tăng lên theo thời gian khi công cụ trưởng thành, và bạn có thể là một trong những người sẽ biến điều này thành hiện thực. Tôi rất mong được thấy những gì bạn xây dựng!

Các hệ thống ML có rất nhiều thách thức. Không phải tất cả đều thú vị, nhưng tất cả đều là cơ hội để phát triển và tạo ra tác động. Nếu bạn muốn nói về những thách thức và cơ hội này, đừng ngần ngại liên hệ. Bạn có thể tìm thấy tôi trên Twitter tại @chipro hoặc qua email tại chip@claypot.ai.

Nguyễn Huy Thái