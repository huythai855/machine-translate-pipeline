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