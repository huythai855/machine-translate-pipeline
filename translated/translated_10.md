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