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

## CHƯƠNG 11

## Khía cạnh Con người của Học máy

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