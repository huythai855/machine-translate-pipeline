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