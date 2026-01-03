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

## Lời kết

Chà, bạn đã làm được! Bạn vừa hoàn thành một cuốn sách khá kỹ thuật dài 100.000 từ và hơn 100 hình minh họa được viết bởi một tác giả nói tiếng Anh là ngôn ngữ thứ hai của mình. Với sự giúp đỡ của nhiều đồng nghiệp và người cố vấn, tôi đã làm việc rất chăm chỉ cho cuốn sách này, và tôi rất biết ơn vì bạn đã chọn đọc nó trong số rất nhiều cuốn sách ngoài kia. Tôi hy vọng rằng những kiến thức bạn thu được từ cuốn sách này sẽ giúp công việc của bạn dễ dàng hơn một chút.

Với những thực hành tốt nhất và công cụ chúng ta có hiện nay, đã có rất nhiều trường hợp sử dụng ML đáng kinh ngạc ảnh hưởng đến cuộc sống hàng ngày của chúng ta. Tôi không nghi ngờ gì rằng số lượng các trường hợp sử dụng có tác động sẽ tăng lên theo thời gian khi công cụ trưởng thành, và bạn có thể là một trong những người sẽ biến điều này thành hiện thực. Tôi rất mong được thấy những gì bạn xây dựng!

Các hệ thống ML có rất nhiều thách thức. Không phải tất cả đều thú vị, nhưng tất cả đều là cơ hội để phát triển và tạo ra tác động. Nếu bạn muốn nói về những thách thức và cơ hội này, đừng ngần ngại liên hệ. Bạn có thể tìm thấy tôi trên Twitter tại @chipro hoặc qua email tại chip@claypot.ai.

Nguyễn Huy Thái