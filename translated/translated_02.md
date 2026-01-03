9. Các mô hình thay đổi liên tục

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