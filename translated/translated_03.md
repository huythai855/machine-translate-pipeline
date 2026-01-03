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