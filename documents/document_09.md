
32 As of October 2020, TensorFlow's quantization aware training doesn't actually train models with weights in lower bits, but collects statistics to use for post-training quantization.

33 Chip Huyen, Igor Gitman, Oleksii Kuchaiev, Boris Ginsburg, Vitaly Lavrukhin, Jason Li, Vahid Noroozi, and Ravi Gadde, 'Mixed Precision Training for NLP and Speech Recognition with OpenSeq2Seq,' NVIDIA Devblogs , October 9, 2018, https://oreil.ly/WDT1l . It' s my post!

34 Shibo Wang and Pankaj Kanwar, 'BFloat16: The Secret to High Performance on Cloud TPUs,' Google Cloud Blog , August 23, 2019, https://oreil.ly/ZG5p0 .

35 Itay Hubara, Matthieu Courbariaux, Daniel Soudry, Ran El-Yaniv, and Yoshua Bengio, 'Quantized Neural Networks: Training Neural Networks with Low Precision Weights and Activations,' Journal of Machine Learning Research 18 (2018): 1-30; Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang, Andrew Howard, Hartwig Adam, and Dmitry Kalenichenko, 'Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference, ' arXiv , December 15, 2017, https://oreil.ly/sUuMT .

## Case Study

To  get  a  better  understanding  of  how  to  optimize  models  in  production,  consider a  fascinating  case  study  from  Roblox  on  how  they  scaled  BERT  to  serve  1+  billion daily requests on CPUs. 36 For many of their NLP services, they needed to handle over 25,000 inferences per second at a latency of under 20 ms, as shown in Figure 7-10. They started with a large BERT model with fixed shape input, then replaced BERT with DistilBERT and fixed shape input with dynamic shape input, and finally quantized it.

Figure 7-10. Latency improvement by various model compression methods. Source: Adapted from an image by Le and Kaehler

![Image](output_content/DMLS_artifacts/image_000076_8b690c3b662132795800734d42d580f81b8ab384edaa8b28349c542728590a0b.png)

The biggest performance boost they got came from quantization. Converting 32-bit floating points to 8-bit integers reduces the latency 7 times and increases throughput 8 times.

The results here seem very promising to improve latency; however, they should be taken with a grain of salt since there's no mention of changes in output quality after each performance improvement.

36 Quoc Le and Kip Kaehler, 'How We Scaled Bert To Serve 1+ Billion Daily Requests on CPUs,' Roblox, May 27, 2020, https://oreil.ly/U01Uj .

## ML on the Cloud and on the Edge

Another  decision  you'll  want  to  consider  is  where  your  model's  computation  will happen: on the cloud or on the edge. On the cloud means a large chunk of computation  is  done  on  the  cloud,  either  public  clouds  or  private  clouds.  On  the  edge means a large chunk of computation is done on consumer devices-such as browsers, phones,  laptops,  smartwatches,  cars,  security  cameras,  robots,  embedded  devices, FPGAs (field programmable gate arrays), and ASICs (application-specific integrated circuits)-which are also known as edge devices.

The  easiest  way  is  to  package  your  model  up  and  deploy  it  via  a  managed  cloud service  such  as  AWS  or  GCP ,  and  this  is  how  many  companies  deploy  when  they get  started  in  ML.  Cloud  services  have  done  an  incredible  job  to  make  it  easy  for companies to bring ML models into production.

However,  there  are  many  downsides  to  cloud  deployment.  The  first  is  cost.  ML models  can  be  compute-intensive,  and  compute  is  expensive.  Even  back  in  2018, big  companies  like  Pinterest,  Infor,  and  Intuit  were  already  spending  hundreds  of millions  of  dollars  on  cloud  bills  every  year. 37 That  number  for  small  and  medium companies  can  be  between  $50K  and  $2M  a  year. 38 A  mistake  in  handling  cloud services can cause startups to go bankrupt. 39

As their cloud bills climb, more and more companies are looking for ways to push their computations to edge devices. The more computation is done on the edge, the less is required on the cloud, and the less they'll have to pay for servers.

Other  than  help  with  controlling  costs,  there  are  many  properties  that  make  edge computing appealing. The first is that it allows your applications to run where cloud computing  cannot.  When  your  models  are  on  public  clouds,  they  rely  on  stable internet connections to send data to the cloud and back. Edge computing allows your models to work in situations where there are no internet connections or where the connections are unreliable, such as in rural areas or developing countries. I've worked with several companies and organizations that have strict no-internet policies, which means that whichever applications we wanted to sell them must not rely on internet connections.

37 Amir Efrati and Kevin McLaughlin, ' As AWS Use Soars, Companies Surprised by Cloud Bills,' The Information , February 25, 2019, https://oreil.ly/H9ans ; Mats Bauer, 'How Much Does Netflix Pay Amazon Web Services Each Month?' Quora, 2020, https://oreil.ly/HtrBk .

38 '2021 State of Cloud Cost Report, ' Anodot, https://oreil.ly/5ZIJK .

39 'Burnt $72K Testing Firebase and Cloud Run and Almost Went Bankrupt,' Hacker News, December 10, 2020, https://oreil.ly/vsHHC ; 'How to Burn the Most Money with a Single Click in Azure, ' Hacker News, March 29, 2020, https://oreil.ly/QvCiI . We'll discuss in more detail how companies respond to high cloud bills in the section 'Public Cloud Versus Private Data Centers' on page 300.

Second,  when  your  models  are  already  on  consumers'  devices,  you  can  worry  less about  network  latency.  Requiring  data  transfer  over  the  network  (sending  data  to the  model  on  the  cloud  to  make  predictions  then  sending  predictions  back  to  the users)  might  make  some  use  cases  impossible.  In  many  cases,  network  latency  is  a bigger bottleneck than inference latency. For example, you might be able to reduce the inference latency of ResNet-50 from 30 ms to 20 ms, but the network latency can go up to seconds, depending on where you are and what services you're trying to use.

Putting  your  models  on  the  edge  is  also  appealing  when  handling  sensitive  user data. ML on the cloud means that your systems might have to send user data over networks,  making  it  susceptible  to  being  intercepted.  Cloud  computing  also  often means storing data of many users in the same place, which means a breach can affect many people. 'Nearly 80% of companies experienced a cloud data breach in [the] past 18 months,' according to Security magazine. 40

Edge computing makes it easier to comply with regulations, like GDPR, about how user data can be transferred or stored. While edge computing might reduce privacy concerns, it doesn't eliminate them altogether. In some cases, edge computing might make it easier for attackers to steal user data, such as they can just take the device with them.

To move computation to the edge, the edge devices have to be powerful enough to handle the computation, have enough memory to store ML models and load them into memory, as well as have enough battery or be connected to an energy source to power the application for a reasonable amount of time. Running a full-sized BERT on your phone, if your phone is capable of running BERT, is a very quick way to kill its battery.

Because of the many benefits that edge computing has over cloud computing, companies  are  in  a  race  to  develop  edge  devices  optimized  for  different  ML  use  cases. Established companies including Google, Apple, and Tesla have all announced their plans to make their own chips. Meanwhile, ML hardware startups have raised billions of dollars to develop better AI chips. 41 It' s projected that by 2025 the number of active edge devices worldwide will be over 30 billion. 42

With so many new offerings for hardware to run ML models on, one question arises: how do we make our model run on arbitrary hardware efficiently? In the following section,  we'll  discuss  how  to  compile  and  optimize  a  model  to  run  it  on  a  certain

40 'Nearly 80% of Companies Experienced a Cloud Data Breach in Past 18 Months,' Security , June 5, 2020, https://oreil.ly/gA1am .

41 See slide #53, CS 329S's Lecture 8: Deployment - Prediction Service, 2022, https://oreil.ly/cXTou .

42 'Internet of Things (IoT) and Non-IoT Active Device Connections Worldwide from 2010 to 2025,' Statista, https://oreil.ly/BChLN.

hardware backend. In the process, we'll introduce important concepts that you might encounter when handling models on the edge, including intermediate representations (IRs) and compilers.

## Compiling and Optimizing Models for Edge Devices

For  a  model  built  with  a  certain  framework,  such  as  TensorFlow  or  PyTorch,  to run  on  a  hardware  backend,  that  framework  has  to  be  supported  by  the  hardware vendor. For example, even though TPUs were released publicly in February 2018, it wasn't until September 2020 that PyTorch was supported on TPUs. Before then, if you wanted to use a TPU, you' d have to use a framework that TPUs supported.

Providing support for a framework on a hardware backend is time-consuming and engineering-intensive. Mapping from ML workloads to a hardware backend requires understanding  and  taking  advantage  of  that  hardware's  design,  and  different  hardware backends have different memory layouts and compute primitives, as shown in Figure 7-11.

Figure 7-11. Different compute primitives and memory layouts for CPU, GPU, and TPU. Source: Adapted from an image by Chen et al. 43

![Image](output_content/DMLS_artifacts/image_000077_e0e9907dc6bf834f9455e55cf1df0bc0d10597401d0ce7271f2924c8a41afd9f.png)

43 Tianqi Chen, Thierry Moreau, Ziheng Jiang, Lianmin Zheng, Eddie Yan, Meghan Cowan, Haichen Shen, et al., 'TVM: An Automated End-to-End Optimizing Compiler for Deep Learning,' arXiv , February 12, 2018, https://oreil.ly/vGnkW .

For  example,  the  compute  primitive  of  CPUs  used  to  be  a  number  (scalar)  and the  compute  primitive  of  GPUs  used  to  be  a  one-dimensional  vector,  whereas  the compute  primitive  of  TPUs  is  a  two-dimensional  vector  (tensor). 44 Performing  a convolution operator will be very different with one-dimensional vectors compared to  two-dimensional vectors. Similarly, you' d need to take into account different L1, L2, and L3 layouts and buffer sizes to use them efficiently.

Because of this challenge, framework developers tend to focus on providing support to only a handful of server-class hardware, and hardware vendors tend to offer their own kernel libraries for a narrow range of frameworks. Deploying ML models to new hardware requires significant manual effort.

Instead  of  targeting  new  compilers  and  libraries  for  every  new  hardware  backend, what  if  we  create  a  middleman  to  bridge  frameworks  and  platforms?  Framework developers will no longer have to support every type of hardware; they will only need to translate their framework code into this middleman. Hardware vendors can then support one middleman instead of multiple frameworks.

This type of 'middleman' is called an intermediate representation (IR). IRs lie at the core of how compilers work. From the original code for a model, compilers generate a  series  of  high-  and  low-level  IRs  before  generating the code native to a hardware backend so that it can run on that hardware backend, as shown in Figure 7-12.

Figure 7-12. A series of high- and low-level IRs between the original model code to machine code that can run on a given hardware backend

![Image](output_content/DMLS_artifacts/image_000078_87ebf2eee56d285188f6270f2d4004229ea210730278c0bec2e7b5a8d8a055c2.png)

44 Nowadays, many CPUs have vector instructions and some GPUs have tensor cores, which are two-dimensional.

This process is also called lowering , as in you 'lower' your high-level framework code into low-level hardware-native code. It's not translating because there's no one-to-one mapping between them.

High-level IRs are usually computation graphs of your ML models. A computation graph  is  a  graph  that  describes  the  order  in  which  your  computation  is  executed. Readers interested can read about computation graphs in PyTorch and TensorFlow.

## Model optimization

After  you've  'lowered'  your  code  to  run  your  models  into  the  hardware  of  your choice,  an  issue  you  might  run  into  is  performance.  The  generated  machine  code might  be  able  to  run  on  a  hardware  backend,  but  it  might  not  be  able  to  do  so efficiently. The generated code may not take advantage of data locality and hardware caches, or it may not leverage advanced features such as vector or parallel operations that could speed code up.

A  typical  ML  workflow  consists  of  many  frameworks  and  libraries.  For  example, you  might  use  pandas/dask/ray  to  extract  features  from  your  data.  You  might  use NumPy to perform  vectorization.  You  might  use  a  pretrained  model  like  Hugging Face's Transformers to generate features, then make predictions using an ensemble of models built with various frameworks like sklearn, TensorFlow, or LightGBM.

Even  though  individual  functions  in  these  frameworks  might  be  optimized,  there's little to no optimization across frameworks. A naive way of moving data across these functions for computation can cause an order of magnitude slowdown in the whole workflow.  A  study  by  researchers  at  Stanford  DAWN  lab  found  that  typical  ML workloads using NumPy, pandas, and TensorFlow run 23 times slower in one thread compared to hand-optimized code. 45

In  many companies, what usually happens is that data scientists and ML engineers develop models that seem to be working fine in development. However, when these models are deployed, they turn out to be too slow, so their companies hire optimization  engineers  to  optimize  their  models  for  the  hardware  their  models  run  on.  An example of a job description for optimization engineers at Mythic follows:

45 Shoumik Palkar, James Thomas, Deepak Narayanan, Pratiksha Thaker, Rahul Palamuttam, Parimajan Negi, Anil Shanbhag, et al., 'Evaluating End-to-End Optimization for Data Analytics Applications in Weld, ' Proceedings of the VLDB Endowment 11, no. 9 (2018): 1002-15, https://oreil.ly/ErUIo .

This vision comes together in the AI Engineering team, where our expertise is used to develop AI algorithms and models that are optimized for our hardware, as well as to provide guidance to Mythic's hardware and compiler teams.

The AI Engineering team significantly impacts Mythic by:

- Developing quantization and robustness AI retraining tools
- Investigating new features for our compiler that leverage the adaptability of neural networks
- Developing new neural networks that are optimized for our hardware products
- Interfacing with internal and external customers to meet their development needs

Optimization  engineers  are  hard  to  come  by  and  expensive  to  hire  because  they need to have expertise in both ML and hardware architectures. Optimizing compilers (compilers  that  also  optimize  your  code)  are  an  alternative  solution,  as  they  can automate  the  process  of  optimizing  models.  In  the  process  of  lowering  ML  model code into machine code, compilers can look at the computation graph of your ML model and the operators it consists of-convolution, loops, cross-entropy-and find a way to speed it up.

There are two ways to optimize your ML models: locally and globally. Locally is when you optimize an operator or a set of operators of your model. Globally is when you optimize the entire computation graph end to end.

There are standard local optimization techniques that are known to speed up your model, most of them making things run in parallel or reducing memory access on chips. Here are four of the common techniques:

## Vectorization

Given a loop or a nested loop, instead of executing it one item at a time, execute multiple  elements  contiguous  in  memory  at  the  same  time  to  reduce  latency caused by data I/O.

## Parallelization

Given an input array (or n -dimensional array), divide it into different, independent work chunks, and do the operation on each chunk individually.

Loop tiling 46

Change the data accessing order in a loop to leverage hardware's memory layout and  cache.  This  kind  of  optimization  is  hardware  dependent.  A  good  access pattern on CPUs is not a good access pattern on GPUs.

Operator fusion

Fuse multiple operators into one to avoid redundant memory access. For example,  two  operations  on  the  same  array  require  two  loops  over  that  array.  In  a fused case, it's just one loop. Figure 7-13 shows an example of operator fusion.

Figure 7-13. An example of an operator fusion. Source: Adapted from an image by Matthias Boehm 47

![Image](output_content/DMLS_artifacts/image_000079_a91760121af879eddb41ab83ab3d36eee4304b76c630e56335a0eb7801b306c1.png)

To  obtain  a  much  bigger  speedup,  you' d  need  to  leverage  higher-level  structures of  your  computation  graph.  For  example,  a  convolution  neural  network  with  the computation graph can be fused vertically or horizontally to reduce memory access and speed up the model, as shown in Figure 7-14.

46 For a helpful visualization of loop tiling, see slide 33 from Colfax Research's presentation ' Access to Caches and Memory', session 10 of their Programming and Optimization for Intel Architecture: Hands-on Workshop series. The entire series is available at https://oreil.ly/hT1g4 .

47 Matthias Boehm, ' Architecture of ML Systems 04 Operator Fusion and Runtime Adaptation,' Graz University of Technology, April 5, 2019, https://oreil.ly/py43J .

Figure 7-14. Vertical and horizontal fusion of the computation graph of a convolution neural network. Source: Adapted from an image by TensorRT team 48

![Image](output_content/DMLS_artifacts/image_000080_57b689e94e945c288cb9aefe2e33582b734a8ec1679bb358e42d8b8214fea6fe.png)

48 Shashank Prasanna, Prethvi Kashinkunti, and Fausto Milletari, 'TensorRT 3: Faster TensorFlow Inference and Volta Support, ' NVIDIA Developer, December 4, 2017, https://oreil.ly/d9h98 . CBR stands for 'convolution, bias, and ReLU. '

## Using ML to optimize ML models

As hinted by the previous section with the vertical and horizontal fusion for a convolutional neural network, there are many possible ways to execute a given computation graph. For example, given three operators A, B, and C, you can fuse A with B, fuse B with C, or fuse A, B, and C all together.

Traditionally,  framework  and  hardware  vendors  hire  optimization  engineers  who, based  on  their  experience,  come  up  with  heuristics  on  how  to  best  execute  the computation graph of a model. For example, NVIDIA might have an engineer or a team of engineers who focus exclusively on how to make ResNet-50 run really fast on their DGX A100 server. 49

There are a couple of drawbacks to hand-designed heuristics. First, they're nonoptimal. There's no guarantee that the heuristics an engineer comes up with are the best possible  solution.  Second,  they  are  nonadaptive.  Repeating  the  process  on  a  new framework or a new hardware architecture requires an enormous amount of effort.

This is complicated by the fact that model optimization is dependent on the operators its computation graph consists of. Optimizing a convolution neural network is different from optimizing a recurrent neural network, which is different from optimizing a  transformer.  Hardware  vendors  like  NVIDIA  and  Google  focus  on  optimizing popular models like ResNet-50 and BERT for their hardware. But what if you, as an ML researcher, come up with a new model architecture? You might need to optimize it  yourself  to  show  that  it's  fast  first  before  it's  adopted  and  optimized  by  hardware vendors.

If  you  don't  have  ideas  for  good  heuristics,  one  possible  solution  might  be  to  try all possible ways to execute a computation graph, record the time they need to run, then  pick  the  best  one.  However,  given  a  combinatorial  number  of  possible  paths, exploring  them  all  would  be  intractable.  Luckily,  approximating  the  solutions  to intractable problems is what ML is good at. What if we use ML to narrow down the search  space  so  we  don't  have  to  explore  that  many  paths,  and  predict  how  long  a path will take so that we don't have to wait for the entire computation graph to finish executing?

To  estimate  how  much  time  a  path  through  a  computation  graph  will  take  to  run turns out to be difficult, as it requires making a lot of assumptions about that graph. It' s much easier to focus on a small part of the graph.

49 This is also why you shouldn't read too much into benchmarking results, such as MLPerf's results. A popular model running really fast on a type of hardware doesn't mean an arbitrary model will run really fast on that hardware. It might just be that this model is over-optimized.

If  you  use  PyTorch  on  GPUs,  you  might  have  seen torch.backends.cudnn.bench mark=True . When this is set to True, cuDNN autotune will be enabled. cuDNN autotune searches over a predetermined set of options to execute a convolution operator and  then  chooses  the  fastest  way.  cuDNN  autotune,  despite  its  effectiveness,  only works for convolution operators. A much more general solution is autoTVM, which is  part  of  the  open  source  compiler  stack  TVM.  autoTVM  works  with  subgraphs instead  of  just  an  operator,  so  the  search  spaces  it  works  with  are  much  more complex. The way autoTVM works is quite complicated, but in simple terms:

1. It first breaks your computation graph into subgraphs.
2. It predicts how big each subgraph is.
3. It allocates time to search for the best possible path for each subgraph.
4. It  stitches  the  best  possible  way  to  run  each  subgraph  together  to  execute  the entire graph.

autoTVM measures the actual  time  it  takes  to  run  each  path  it  goes  down,  which gives  it  ground  truth  data  to  train  a  cost  model  to  predict  how  long  a  future  path will take. The pro of this approach is that because the model is trained using the data generated during runtime, it can adapt to any type of hardware it runs on. The con is that it takes more time for the cost model to start improving. Figure 7-15 shows the performance gain that autoTVM gave compared to cuDNN for the model ResNet-50 on NVIDIA TITAN X.

While the results of ML-powered compilers are impressive, they come with a catch: they can be slow. You go through all the possible paths and find the most optimized ones. This process can take hours, even days for complex ML models. However, it's a one-time operation, and the results of your optimization search can be cached and used to both optimize existing models and provide a starting point for future tuning sessions.  You  optimize  your  model  once  for  one  hardware  backend  then  run  it  on multiple devices of that same hardware type. This sort of optimization is ideal when you have a model ready for production and target hardware to run inference on.

Figure 7-15. Speedup achieved by autoTVM over cuDNN for ResNet-50 on NVIDIA TITAN X. It takes ~70 trials for autoTVM to outperform cuDNN. Source: Chen et al. 50

![Image](output_content/DMLS_artifacts/image_000081_817f9f4409505cef9e3d397245eeffcd225566b5909ef0fc82e06d186d9e3570.png)

## ML in Browsers

We've been talking about how compilers can help us generate machine-native code run models on certain hardware backends. It is, however, possible to generate code that  can  run  on  just  any  hardware  backends  by  running  that  code  in  browsers.  If you can run your model in a browser, you can run your model on any device that supports browsers: MacBooks, Chromebooks, iPhones, Android phones, and more. You wouldn't need to care what chips those devices use. If Apple decides to switch from Intel chips to ARM chips, it's not your problem.

When talking about browsers, many people think of JavaScript. There are tools that can help you compile your models into JavaScript, such as TensorFlow.js, Synaptic, and brain.js. However, JavaScript is slow, and its capacity as a programming language is limited for complex logics such as extracting features from data.

50 Chen et al., 'TVM: An Automated End-to-End Optimizing Compiler for Deep Learning.'

A more promising approach is WebAssembly (WASM). WASM is an open standard that  allows  you  to  run  executable  programs  in  browsers.  After  you've  built  your models  in  scikit-learn,  PyTorch,  TensorFlow,  or  whatever  frameworks  you've  used, instead of compiling your models to run on specific hardware, you can compile your model to WASM. You get back an executable file that you can just use with JavaScript.

WASM is one of the most exciting technological trends I've seen in the last couple of years. It's performant, easy to use, and has an ecosystem that is growing like wildfire. 51 As of September 2021, it's supported by 93% of devices worldwide. 52

The  main  drawback  of  WASM  is  that  because  WASM  runs  in  browsers,  it's  slow. Even though WASM is already much faster than JavaScript, it's still slow compared to running code natively on devices (such as iOS or Android apps). A study by Jangda et al. showed that applications compiled to WASM run slower than native applications by an average of 45% (on Firefox) to 55% (on Chrome). 53

## Summary

Congratulations, you've finished possibly one of the most technical chapters in this book!  The  chapter  is  technical  because  deploying  ML  models  is  an  engineering challenge, not an ML challenge.

We've discussed different ways to deploy a model, comparing online prediction with batch prediction, and ML on the edge with ML on the cloud. Each way has its own challenges. Online prediction makes your model more responsive to users' changing preferences,  but  you  have  to  worry  about  inference  latency.  Batch  prediction  is  a workaround for when your models take too long to generate predictions, but it makes your model less flexible.

Similarly, doing inference on the cloud is easy to set up, but it becomes impractical with  network latency  and  cloud  cost.  Doing  inference  on  the  edge  requires  having edge devices with sufficient compute power, memory, and battery.

However,  I  believe  that  most  of  these  challenges  are  due  to  the  limitations  of  the hardware that ML models run on. As hardware becomes more powerful and optimized for ML, I believe that ML systems will transition to making online prediction on-device, illustrated in Figure 7-16.

51 Wasmer, https://oreil.ly/dTRxr ; Awesome Wasm, https://oreil.ly/hlIFb .

52 Can I Use \_\_\_\_\_?, https://oreil.ly/slI05 .

53 Abhinav Jangda, Bobby Powers, Emery D. Berger, and Arjun Guha, 'Not So Fast: Analyzing the Performance of WebAssembly vs. Native Code,' USENIX, https://oreil.ly/uVzrX .

Figure 7-16. As hardware becomes more powerful, ML models will move to online and on the edge

![Image](output_content/DMLS_artifacts/image_000082_2ae10d6bb4aa66caf37e7e17b4c27d870bfcbf828ddf84ca7ab278e151ef9e6b.png)

I  used to think that an ML project is done after the model is deployed, and I hope that I've made clear in this chapter that I was seriously mistaken. Moving the model from the development environment to the production environment creates a whole new  host  of  problems.  The  first  is  how  to  keep  that  model  in  production.  In  the next  chapter,  we'll  discuss  how  our  models  might  fail  in  production,  and  how  to continually monitor models to detect issues and address them as fast as possible.

## CHAPTER 8

## Data Distribution Shifts and Monitoring

Let's start the chapter with a story I was told by an executive that many readers might be  able  to  relate  to.  About  two  years  ago,  his  company  hired  a  consulting  firm  to develop an ML model to help them predict how many of each grocery item they'd need next week, so they could restock the items accordingly. The consulting firm took six months to develop the model. When the consulting firm handed the model over, his company deployed it and was very happy with its performance. They could finally boast to their investors that they were an AI-powered company.

However, a year later,  their  numbers  went  down.  The  demand  for  some  items  was consistently being overestimated, which caused the extra items to expire. At the same time, the demand for some items was consistently being underestimated, leading to lost sales. 1 Initially, his inventory team manually changed the model's predictions to correct the patterns they noticed, but eventually, the model's predictions had become so  bad  that  they  could  no  longer  use  it.  They  had  three  options:  pay  the  same consulting  firm  an  obscene  amount  of  money  to  update  the  model,  pay  another consulting  firm  even  more  money  because  this  firm  would  need  time  to  get  up  to speed, or hire an in-house team to maintain the model onward.

1 This seems to be a fairly common pattern for inventory prediction. Eugene Yan wrote about a similar story to illustrate the problem of degenerate feedback loops in his article '6 Little-Known Challenges After Deploying Machine Learning' (2021).

His company learned the hard way an important lesson that the rest of the industry is also discovering: deploying a model isn't the end of the process. A model's performance degrades over time in production. Once a model has been deployed, we still have to continually monitor its performance to detect issues as well as deploy updates to fix these issues.

In  this  chapter  and  the  next,  we'll  cover  the  necessary  topics  to  help  you  keep  a model in production. We'll start by covering reasons why ML models that perform great  during  development fail  in  production.  Then,  we'll  take  a  deep  dive  into  one especially prevalent and thorny issue that affects almost all ML models in production: data distribution shifts. This occurs when the data distribution in production differs and diverges from the data distribution the model was exposed to during training. We'll continue with how to monitor for distribution shifts. In the next chapter, we'll cover how to continually update your models in production to adapt to shifts in data distributions.

## Causes of ML System Failures

Before we identify the cause of ML system failures, let's briefly discuss what an ML system failure is. A failure happens when one or more expectations of the system is violated. In traditional software, we mostly care about a system's operational expectations: whether the system executes its logic within the expected operational metrics, e.g., latency and throughput.

For  an  ML  system,  we  care  about  both  its  operational  metrics  and  its  ML  performance metrics. For example, consider an English-French machine translation system. Its  operational  expectation  might  be  that,  given  an  English  sentence,  the  system returns a French translation within a one-second latency. Its ML performance expectation is that the returned translation is an accurate translation of the original English sentence 99% of the time.

If you enter an English sentence into the system and don't get back a translation, the first expectation is violated, so this is a system failure.

If  you  get  back  a  translation  that  isn't  correct,  it's  not  necessarily  a  system  failure because the accuracy expectation allows some margin of error. However, if you keep entering  different  English  sentences  into  the  system  and  keep  getting  back  wrong translations, the second expectation is violated, which makes it a system failure.

Operational  expectation  violations  are  easier  to  detect,  as  they're  usually  accompanied  by  an  operational  breakage  such  as  a  timeout,  a  404  error  on  a  webpage,  an out-of-memory error, or a segmentation fault. However, ML performance expectation violations  are  harder  to  detect  as  doing  so  requires  measuring  and  monitoring  the performance of ML models in production. In the preceding example of the EnglishFrench machine translation system, detecting whether the returned translations are correct  99%  of  the  time  is  difficult  if  we  don't  know  what  the  correct  translations are  supposed  to  be.  There  are  countless  examples  of  Google  Translate's  painfully wrong translations being used by users because they aren't aware that these are wrong translations. For this reason, we say that ML systems often fail silently.

To effectively detect and fix ML system failures in production, it's useful to understand why a model, after proving to work well during development, would fail in production. We'll examine two types of failures: software system failures and ML-specific failures.

## Software System Failures

Software system failures are failures that would have happened to non-ML systems. Here are some examples of software system failures:

Dependency failure

A software  package  or  a  codebase  that  your  system  depends  on  breaks,  which leads your system to break. This failure mode is common when the dependency is  maintained  by  a  third  party,  and  especially  common  if  the  third  party  that maintains the dependency no longer exists. 2

Deployment failure

Failures caused by deployment errors, such as when you accidentally deploy the binaries of an older version of your model instead of the current version, or when your systems don't have the right permissions to read or write certain files.

2 This is one of the reasons why many companies are hesitant to use products by startups, and why many companies prefer to use open source software. When a product you use is no longer maintained by its creators, if that product is open source, at least you'll be able to access the codebase and maintain it yourself.

Hardware failures

When the hardware that you use to deploy your model, such as CPUs or GPUs, doesn't behave the way it should. For example, the CPUs you use might overheat and break down. 3

Downtime or crashing

If a component of your system runs from a server somewhere, such as AWS or a hosted service, and that server is down, your system will also be down.

Just because some failures are not specific to ML doesn't mean they're not important for  ML  engineers  to  understand.  In  2020,  Daniel  Papasian  and  Todd  Underwood, two ML engineers at Google, looked at 96 cases where a large ML pipeline at Google broke. They reviewed data from over the previous 15 years to determine the causes and found out that 60 out of these 96 failures happened due to causes not directly related to ML. 4 Most of the issues are related to distributed systems, e.g., where the workflow scheduler or orchestrator makes a mistake, or related to the data pipeline, e.g., where data from multiple sources is joined incorrectly or the wrong data structures are being used.

Addressing software system failures requires not ML skills, but traditional software engineering skills, and addressing them is beyond the scope of this book. Because of the  importance  of  traditional  software  engineering  skills  in  deploying  ML  systems, ML engineering is  mostly  engineering,  not  ML. 5 For  readers  interested  in  learning how to make ML systems reliable from the software engineering perspective, I highly recommend  the  book Reliable  Machine  Learning ,  published  by  O'Reilly  with  Todd Underwood as one of the authors.

A reason for the prevalence of software system failures is that because ML adoption in  the  industry  is  still  nascent,  tooling  around  ML  production  is  limited  and  best practices are not yet well developed or standardized. However, as toolings and best practices for ML production mature, there are reasons to believe that the proportion of  software system failures will decrease and the proportion of ML-specific failures will increase.

3 Cosmic rays can cause your hardware to break down (Wikipedia, s.v. 'Soft error, ' https://oreil.ly/4cvNg ).

4 Daniel Papasian and Todd Underwood, 'How ML Breaks: A Decade of Outages for One Large ML Pipeline,' Google, July 17, 2020, video, 19:06, https://oreil.ly/WGabN . A non-ML failure might still be indirectly due to ML. For example, a server can crash for non-ML systems, but because ML systems tend to require more compute power, it might cause this server to crash more often.

5 The peak of my career: Elon Musk agreed with me.

## ML-Specific Failures

ML-specific failures are failures specific to ML systems. Examples include data collection and processing problems, poor hyperparameters, changes in the training pipeline not correctly replicated in the inference pipeline and vice versa, data distribution shifts  that  cause  a  model's  performance  to  deteriorate  over  time,  edge  cases,  and degenerate feedback loops.

In  this  chapter,  we'll  focus  on  addressing  ML-specific  failures.  Even  though  they account  for  a  small  portion  of  failures,  they  can  be  more  dangerous  than  non-ML failures  as  they're  hard  to  detect  and  fix,  and  they  can  prevent  ML  systems  from being  used  altogether.  We've  covered  data  problems  in  great  detail  in  Chapter  4, hyperparameter tuning in Chapter 6, and the danger of having two separate pipelines for training and inference in Chapter 7. In this chapter, we'll discuss three new but very common problems that arise after a model has been deployed: production data differing from training data, edge cases, and degenerate feedback loops.

## Production data differing from training data

When  we  say  that  an  ML  model  learns  from  the  training  data,  it  means  that  the model learns the underlying distribution of the training data with the goal of leveraging this learned distribution to generate accurate predictions for unseen data-data that it didn't see during training. We'll go into what this means mathematically in the section 'Data Distribution Shifts' on page 237. When the model is able to generate accurate predictions for unseen data, we say that this model 'generalizes to unseen data. ' 6 The test data that we use to evaluate a model during development is supposed to represent unseen data, and the model's performance on the test data is supposed to give us an idea of how well the model will generalize.

One of the first things I learned in ML courses is that it's essential for the training data and the unseen data to come from a similar distribution. The assumption is that the unseen data comes from a stationary distribution that is the same as the training data distribution. If the unseen data comes from a different distribution, the model might not generalize well. 7

6 Back when in-person academic conferences were still a thing, I often heard researchers arguing about whose models can generalize better. 'My model generalizes better than your model' is the ultimate flex.

7 Masashi Sugiyama and Motoaki Kawanabe, Machine Learning in Non-stationary Environments: Introduction to Covariate Shift Adaptation (Cambridge, MA: MIT Press, 2012).

This  assumption  is  incorrect  in  most  cases  for  two  reasons.  First,  the  underlying distribution of the real-world data is unlikely to be the same as the underlying distribution of the training data. Curating a training dataset that can accurately represent the  data  that  a  model  will  encounter  in  production  turns  out  to  be  very  difficult. 8 Real-world data is multifaceted and, in many cases, virtually infinite, whereas training data is finite and constrained by the time, compute, and human resources available during the dataset creation and processing. There are many different selection and sampling biases, as discussed in Chapter 4, that can happen and make real-world data diverge from training data. The divergence can be something as minor as real-world data using a different type of encoding of emojis. This type of divergence leads to a common failure mode known as the  train-serving  skew :  a  model  that  does  great  in development but performs poorly when deployed.

Second,  the  real  world  isn't stationary .  Things  change.  Data  distributions  shift.  In 2019, when people searched for Wuhan, they likely wanted to get travel information, but  since  COVID-19,  when  people  search  for  Wuhan,  they  likely  want  to  know about the place where COVID-19 originated. Another common failure mode is that a model does great when first deployed, but its performance degrades over time as the data distribution changes. This failure mode needs to be continually monitored and detected for as long as a model remains in production.

When I use COVID-19 as an example that causes data shifts, some people have the impression  that  data  shifts  only  happen  because  of  unusual  events,  which  implies they  don't  happen  often.  Data  shifts  happen  all  the  time,  suddenly,  gradually,  or seasonally. They can happen suddenly because of a specific event, such as when your existing competitors change their pricing policies and you have to update your price predictions in response, or when you launch your product in a new region, or when a celebrity mentions your product, which causes a surge in new users, and so on. They can  happen  gradually  because  social  norms,  cultures,  languages,  trends,  industries, etc. just change over time. They can also happen due to seasonal variations, such as people might be more likely to request rideshares in the winter when it's cold and snowy than in the spring.

Due  to  the  complexity  of  ML  systems  and  the  poor  practices  in  deploying  them, a  large  percentage  of  what  might  look  like  data  shifts  on  monitoring  dashboards are  caused  by  internal  errors, 9 such  as  bugs  in  the  data  pipeline,  missing  values incorrectly  inputted,  inconsistencies  between  the  features  extracted  during  training and inference, features standardized using statistics from the wrong subset of data,

8 John Mcquaid, 'Limits to Growth: Can AI's Voracious Appetite for Data Be Tamed?' Undark , October 18, 2021, https://oreil.ly/LSjVD .

9 The chief technology officer (CTO) of a monitoring service company told me that, in his estimate, 80% of the drifts captured by his service are caused by human errors.

wrong model version, or bugs in the app interface that force users to change their behaviors.

Since this is an error mode that affects almost all ML models, we'll cover this in detail in the section 'Data Distribution Shifts' on page 237.

## Edge cases

Imagine there existed a self-driving car that can drive you safely 99.99% of the time, but  the  other  0.01%  of  the  time,  it  might  get  into  a  catastrophic  accident  that  can leave you permanently injured or even dead. 10 Would you use that car?

If  you're  tempted  to  say  no,  you're  not  alone.  An  ML  model  that  performs  well  on most cases but fails on a small number of cases might not be usable if these failures cause  catastrophic  consequences.  For  this  reason,  major  self-driving  car  companies are focusing on making their systems work on edge cases. 11

Edge  cases  are  the  data  samples  so  extreme  that  they  cause  the  model  to  make catastrophic mistakes. Even though edge cases generally refer to data samples drawn from  the  same  distribution,  if  there  is  a  sudden  increase  in  the  number  of  data samples in which your model doesn't perform well, it could be an indication that the underlying data distribution has shifted.

Autonomous  vehicles  are  often  used  to  illustrate  how  edge  cases  can  prevent  an ML system from being deployed. But this is also true for any safety-critical application such as medical diagnosis, traffic control, e-discovery, 12 etc.  It  can  also  be  true for  non-safety-critical  applications.  Imagine  a  customer  service  chatbot  that  gives reasonable responses to most of the requests, but sometimes, it spits out outrageously racist or sexist content. This chatbot will be a brand risk for any company that wants to use it, thus rendering it unusable.

10 This means the self-driving car is a bit safer than an average human driver. As of 2019, the ratio of traffic-related fatalities per 100,000 licensed drivers was 15.8, or 0.0158% ('Fatality Rate per 100,000 Licensed Drivers in the U.S. from 1990 to 2019, ' Statista, 2021, https://oreil.ly/w3wYh ).

11 Rodney Brooks, 'Edge Cases for Self Driving Cars, ' Robots, AI, and Other Stuff , June 17, 2017, https:// oreil.ly/Nyp4F ; Lance Eliot, 'Whether Those Endless Edge or Corner Cases Are the Long-Tail Doom for AI Self-Driving Cars, ' Forbes , July 13, 2021, https://oreil.ly/L2Sbp ; Kevin McAllister, 'Self-Driving Cars Will Be Shaped by Simulated, Location Data,' Protocol , March 25, 2021, https://oreil.ly/tu8hs .

12 e-discovery, or electronic discovery, refers to discovery in legal proceedings, such as litigation, government investigations, or Freedom of Information Act requests, where the information sought is in electronic format.

## Edge Cases and Outliers

You might wonder about the differences between an outlier and an edge case. The definition  of  what  makes  an  edge  case  varies  by  discipline.  In  ML,  because  of  its recent  adoption  in  production,  edge  cases  are  still  being  discovered,  which  makes their definition contentious.

In  this  book,  outliers  refer  to  data:  an  example  that  differs  significantly  from  other examples.  Edge  cases  refer  to  performance:  an  example  where  a  model  performs significantly  worse  than  other  examples.  An  outlier  can  cause  a  model  to  perform unusually  poorly,  which  makes  it  an  edge  case.  However,  not  all  outliers  are  edge cases. For example, a person jaywalking on a highway is an outlier, but it's not an edge case if your self-driving car can accurately detect that person and decide on a motion response appropriately.

During model development, outliers can negatively affect your model's performance, as  shown  in  Figure  8-1.  In  many  cases,  it  might  be  beneficial  to  remove  outliers as  it  helps  your  model  to  learn  better  decision  boundaries  and  generalize  better  to unseen data. However, during inference, you don't usually have the option to remove or  ignore  the  queries  that  differ  significantly  from  other  queries.  Y ou  can  choose to transform it-for example, when you enter 'mechin learnin' into Google Search, Google  might  ask  if  you  mean  'machine  learning. '  But  most  likely  you'll  want  to develop a model so that it can perform well even on unexpected inputs.

Figure 8-1. The image on the left shows the decision boundary when there's no outlier. The image on the right shows the decision boundary when there's one outlier, which is very different from the decision boundary in the first case, and probably less accurate.

![Image](output_content/DMLS_artifacts/image_000083_cf295e6094b72099163c8f90d822d7ade82801df2f4a1a90474b59bf2db01e1d.png)

## Degenerate feedback loops

In the section 'Natural Labels' on page 91, we discussed a feedback loop as the time it takes from when a prediction is shown until the time feedback on the prediction is provided. The feedback can be used to extract natural labels to evaluate the model's performance and train the next iteration of the model.

A degenerate feedback loop can happen when the predictions themselves influence the feedback, which, in turn, influences the next iteration of the model. More formally, a degenerate feedback loop is created when a system's outputs are used to generate the system's future inputs, which, in turn, influence the system's future outputs. In ML, a system's predictions can influence how users interact with the system, and because users' interactions with the system are sometimes used as training data to the same system,  degenerate  feedback  loops  can  occur  and  cause  unintended  consequences. Degenerate feedback loops are especially common in tasks with natural labels from users, such as recommender systems and ads click-through-rate prediction.

To  make  this  concrete,  imagine  you  build  a  system  to  recommend  to  users  songs that  they  might  like.  The  songs  that  are  ranked  high  by  the  system  are  shown  first to  users.  Because  they  are  shown  first,  users  click  on  them  more,  which  makes  the system more confident that these recommendations are good. In the beginning, the rankings of two songs, A and B, might be only marginally different, but because A was originally ranked a bit higher, it showed up higher in the recommendation list, making users click on A more, which made the system rank A even higher. After a while, A 's ranking became much higher than B's. 13 Degenerate feedback loops are one reason why popular movies, books, or songs keep getting more popular, which makes it  hard for new items to break into popular lists. This type of scenario is incredibly common in production, and it's heavily researched. It goes by many different names, including  'exposure  bias, '  'popularity  bias, '  'filter  bubbles, '  and  sometimes  'echo chambers.'

Here's  another  example  to  drive  the  danger  of  degenerative  feedback  loops  home. Imagine  building  a  resume-screening  model  to  predict  whether  someone  with  a certain  resume  is  qualified  for  the  job.  The  model  finds  that  feature  X  accurately predicts whether someone is qualified, so it recommends resumes with feature X. You can replace X with features like 'went to Stanford, ' 'worked at Google, ' or 'identifies as male. ' Recruiters only interview people whose resumes are recommended by the model,  which  means  they  only  interview  candidates  with  feature  X,  which  means the  company only hires  candidates  with  feature  X.  This,  in  turn,  makes  the  model put even more weight on feature X. 14 Having visibility into how your model makes

13 Ray Jiang, Silvia Chiappa, Tor Lattimore, András György, and Pushmeet Kohli, 'Degenerate Feedback Loops in Recommender Systems,' arXiv , February 27, 2019, https://oreil.ly/b9G7o .

14 This is related to 'survivorship bias. '

predictions-such  as  measuring  the  importance  of  each  feature  for  the  model,  as discussed in Chapter 5-can help detect the bias toward feature X in this case.

Left unattended, degenerate feedback loops can cause your model to perform suboptimally at best. At worst, they can perpetuate and magnify biases embedded in data, such as biasing against candidates without feature X.

Detecting degenerate feedback loops. If  degenerate feedback loops are so bad, how do we  know  if  a  feedback  loop  in  a  system  is  degenerate?  When  a  system  is  offline, degenerate feedback loops are difficult to detect. Degenerate loops result from user feedback, and a system won't have users until it's online (i.e., deployed to users).

For  the  task  of  recommender  systems,  it's  possible  to  detect  degenerate  feedback loops  by  measuring  the  popularity  diversity  of  a  system's  outputs  even  when  the system is offline. An item's popularity can be measured based on how many times it has been interacted with (e.g., seen, liked,  bought,  etc.)  in  the  past.  The  popularity of  all  the  items  will  likely  follow  a  long-tail  distribution:  a  small  number  of  items are interacted with a lot, while most items are rarely interacted with at all. Various metrics  such  as aggregate  diversity and average  coverage  of  long-tail  items proposed by Brynjolfsson et al. (2011), Fleder and Hosanagar (2009), and Abdollahpouri et al. (2019) can help you measure the diversity of the outputs of a recommender system. 15 Low scores mean that the outputs of your system are homogeneous, which might be caused by popularity bias.

In  2021,  Chia  et  al.  went  a  step  further  and  proposed  the  measurement  of  hit  rate against popularity. They first divided items into buckets based on their popularitye.g.,  bucket  1  consists  of  items  that  have  been  interacted  with  less  than  100  times, bucket 2 consists of items that have been interacted with more than 100 times but less than 1,000 times, etc. Then they measured the prediction accuracy of a recommender system for each of these buckets. If a recommender system is much better at recommending popular items than recommending less popular items, it likely suffers from  popularity  bias. 16 Once  your  system  is  in  production  and  you  notice  that  its predictions become more homogeneous over time, it likely suffers from degenerate feedback loops.

15 Erik Brynjolfsson, Yu (Jeffrey) Hu, and Duncan Simester, 'Goodbye Pareto Principle, Hello Long Tail: The Effect of Search Costs on the Concentration of Product Sales, ' Management Science 57, no. 8 (2011): 1373-86, https://oreil.ly/tGhHi ; Daniel Fleder and Kartik Hosanagar, 'Blockbuster Culture's Next Rise or Fall: The Impact of Recommender Systems on Sales Diversity, ' Management Science 55, no. 5 (2009), https:// oreil.ly/Zwkh8 ; Himan Abdollahpouri, Robin Burke, and Bamshad Mobasher, 'Managing Popularity Bias in Recommender Systems with Personalized Re-ranking,' arXiv , January 22, 2019, https://oreil.ly/jgYLr .

16 Patrick John Chia, Jacopo Tagliabue, Federico Bianchi, Chloe He, and Brian Ko, 'Beyond NDCG: Behavioral Testing of Recommender Systems with RecList,' arXiv , November 18, 2021, https://oreil.ly/7GfHk .

Correcting degenerate feedback loops. Because  degenerate  feedback  loops  are  a  common problem, there  are  many  proposed  methods  on  how  to  correct  them.  In  this chapter,  we'll  discuss  two  methods.  The  first  one  is  to  use  randomization,  and  the second one is to use positional features.

We've  discussed  that  degenerate  feedback  loops  can  cause  a  system's  outputs  to  be more  homogeneous  over  time.  Introducing  randomization  in  the  predictions  can reduce their homogeneity. In the case of recommender systems, instead of showing the users only the items that the system ranks highly for them, we show users random items and use their feedback to determine the true quality of these items. This is the approach that TikTok follows. Each new video is randomly assigned an initial pool of traffic (which can be up to hundreds of impressions). This pool of traffic is used to evaluate each video's unbiased quality to determine whether it should be moved to a bigger pool of traffic or be marked as irrelevant. 17

Randomization has been shown to improve diversity, but at the cost of user experience. 18 Showing our users completely random items might cause users to lose interest in  our  product.  An  intelligent  exploration  strategy,  such  as  those  discussed  in  the section 'Contextual bandits as an exploration strategy' on page 289, can help increase item  diversity  with  acceptable  prediction  accuracy  loss.  Schnabel  et  al.  use  a  small amount of randomization and causal inference techniques to estimate the unbiased value of each song. 19 They were able to show that this algorithm was able to correct a recommender system to make recommendations fair to creators.

We've  also  discussed  that  degenerate  feedback  loops  are  caused  by  users'  feedback on  predictions,  and  users'  feedback  on  a  prediction  is  biased  based  on  where  it  is shown. Consider the preceding recommender system example, where each time you recommend five songs to users. You realize that the top recommended song is much more  likely  to  be  clicked  on  compared  to  the  other  four  songs.  You  are  unsure whether your model is exceptionally good at picking the top song, or whether users click on any song as long as it's recommended on top.

17 Catherine Wang, 'Why TikTok Made Its User So Obsessive? The AI Algorithm That Got You Hooked,' Towards Data Science , June 7, 2020, https://oreil.ly/J7nJ9 .

18 Gediminas Adomavicius and YoungOk Kwon, 'Improving Aggregate Recommendation Diversity Using Ranking-Based Techniques,' IEEE Transactions on Knowledge and Data Engineering 24, no. 5 (May 2012): 896-911, https://oreil.ly/0JjUV .

19 Tobias Schnabel, Adith Swaminathan, Ashudeep Singh, Navin Chandak, and Thorsten Joachims, 'Recommendations as Treatments: Debiasing Learning and Evaluation,' arXiv , February 17, 2016, https://oreil.ly/oDPSK .

If  the  position  in  which  a  prediction  is  shown  affects  its  feedback  in  any  way,  you might want to encode the position information using positional  features .  Positional features  can  be  numerical  (e.g.,  positions  are  1,  2,  3,...)  or  Boolean  (e.g.,  whether  a prediction is shown in the first position or not). Note that 'positional features' are different from 'positional embeddings' mentioned in Chapter 5.

Here  is  a  naive  example  to  show  how  to  use  positional  features.  During  training, you add 'whether a song is recommended first' as a feature to your training data, as shown in Table 8-1. This feature allows your model to learn how much being a top recommendation influences how likely a song is clicked on.

Table 8-1. Adding positional features to your training data to mitigate degenerate feedback loops

|   ID | Song      | Genre   |   Year | Artist          | User       | 1st Position   | Click   |
|------|-----------|---------|--------|-----------------|------------|----------------|---------|
|    1 | Shallow   | Pop     |   2020 | Lady Gaga       | listenr32  | False          | No      |
|    2 | Good Vibe | Funk    |   2019 | Funk Overlord   | listenr32  | False          | No      |
|    3 | Beat It   | Rock    |   1989 | Michael Jackson | fancypants | False          | No      |
|    4 | In Bloom  | Rock    |   1991 | Nirvana         | fancypants | True           | Yes     |
|    5 | Shallow   | Pop     |   2020 | Lady Gaga       | listenr32  | True           | Yes     |

During inference, you want to predict whether a user will click on a song regardless of where the song is recommended, so you might want to set the 1st Position feature to be False. Then you look at the model's predictions for various songs for each user and can choose the order in which to show each song.

This  is  a  naive  example  because  doing  this  alone  might  not  be  enough  to  combat degenerate  feedback  loops.  A  more  sophisticated  approach  would  be  to  use  two different models. The first model predicts the probability that the user will see and consider  a  recommendation taking into account the position at which that recommendation will be shown. The second model then predicts the probability that the user will click on the item given that they saw and considered it. The second model doesn't concern positions at all.

## Data Distribution Shifts

In the previous section, we discussed common causes for ML system failures. In this section,  we'll  zero  in  onto  one  especially  sticky  cause  of  failures:  data  distribution shifts,  or  data  shifts  for  short.  Data  distribution  shift  refers  to  the  phenomenon  in supervised  learning  when  the  data  a  model  works  with  changes  over  time,  which causes  this  model's  predictions  to  become  less  accurate  as  time  passes.  The  distribution  of  the  data  the  model  is  trained  on  is  called  the source  distribution .  The distribution of the data the model runs inference on is called the target distribution .

Even though discussions around data distribution shift have only become common in  recent  years  with  the  growing  adoption  of  ML  in  the  industry,  data  distribution shift in systems that learned from data has been studied as early as in 1986. 20 There's also  a  book  on  dataset  distribution  shifts, Dataset  Shift  in  Machine  Learning by Quiñonero-Candela et al., published by MIT Press in 2008.

## Types of Data Distribution Shifts

While  data  distribution  shift  is  often  used  interchangeably  with  concept  drift  and covariate  shift  and  occasionally  label  shift,  these  are  three  distinct  subtypes  of  data shift.  Note  that  this  discussion  on  different  types  of  data  shifts  is  math-heavy  and mostly useful from a research perspective: to develop efficient algorithms to detect and address data shifts requires understanding the causes of those shifts. In production,  when  encountering  a  distribution  shift,  data  scientists  don't  usually  stop  to wonder what type of shift it is. They mostly care about what they can do to handle this shift. If you find this discussion dense, feel free to skip to the section 'General Data Distribution Shifts' on page 241.

To understand what concept drift, covariate shift, and label shift mean, we first need to define a couple of mathematical notations. Let's call the inputs to a model X and its outputs Y .  We know that in supervised learning, the training data can be viewed as a set of samples from the joint distribution P ( X , Y ), and then ML usually models P ( Y | X ). This joint distribution P ( X , Y ) can be decomposed in two ways:

- P ( X , Y ) = P ( Y | X ) P ( X )
- P ( X , Y ) = P ( X | Y ) P ( Y )

20 Jeffrey C. Schlimmer and Richard H. Granger, Jr., 'Incremental Learning from Noisy Data, ' Machine Learning 1 (1986): 317-54, https://oreil.ly/FxFQi .

P ( Y | X ) denotes the conditional probability of an output given an input-for example, the probability of an email being spam given the content of the email. P ( X ) denotes the  probability  density  of  the  input. P ( Y )  denotes  the  probability  density  of  the output. Label shift, covariate shift, and concept drift are defined as follows:

Covariate shift

When P ( X ) changes but P ( Y | X ) remains the same. This refers to the first decomposition of the joint distribution.

Label shift

When P ( Y )  changes  but P ( X | Y )  remains  the  same.  This  refers  to  the  second decomposition of the joint distribution.

Concept drift

When P ( Y | X ) changes but P ( X ) remains the same. This refers to the first decomposition of the joint distribution. 21

If you find this confusing, don't panic. We'll go over examples in the following section to illustrate their differences.

## Covariate shift

Covariate shift is one of the most widely studied forms of data distribution shift. 22 In statistics, a covariate is an independent variable that can influence the outcome of a given statistical trial but which is not of direct interest. Consider that you are running an  experiment  to  determine  how  locations  affect  the  housing  prices.  The  housing price  variable  is  your  direct  interest,  but  you  know  the  square  footage  affects  the price, so the square footage is a covariate. In supervised ML, the label is the variable of direct interest, and the input features are covariate variables.

Mathematically, covariate shift is when P ( X ) changes, but P ( Y | X ) remains the same, which means that the distribution of the input changes, but the conditional probability of an output given an input remains the same.

To make this concrete, consider the task of detecting breast cancer. You know that the risk of breast cancer is higher for women over the age of 40, 23 so you have a variable 'age' as your input. You might have more women over the age of 40 in your training data than in your inference data, so the input distributions differ for your training and inference data. However, for an example with a given age, such as above 40, the

21 You might wonder what about the case when P ( X | Y ) changes but P ( Y ) remains the same, as in the second decomposition. I've never encountered any research in this setting. I asked a couple of researchers who specialize in data shifts about it, and they also told me that setting would be too difficult to study.

22 Wouter M. Kouw and Marco Loog, 'An Introduction to Domain Adaptation and Transfer Learning,' arXiv , December 31, 2018, https://oreil.ly/VKSVP .

23 'Breast Cancer Risk in American Women,' National Cancer Institute, https://oreil.ly/BFP3U .

probability that this example has breast cancer is constant. So P ( Y | X ), the probability of having breast cancer given age over 40, is the same.

During model development, covariate shifts can happen due to biases during the data selection process, which could result from difficulty in collecting examples for certain classes. For example, suppose that to study breast cancer, you get data from a clinic where women go to test for breast cancer. Because people over 40 are encouraged by their  doctors  to  get  checkups,  your  data  is  dominated  by  women  over  40.  For  this reason, covariate shift is closely related to the sample selection bias problem. 24

Covariate  shifts  can  also  happen  because  the  training  data  is  artificially  altered  to make it easier for your model to learn. As discussed in Chapter 4, it's hard for ML models to learn from imbalanced datasets, so you might want to collect more samples of the rare classes or oversample your data on the rare classes to make it easier for your model to learn the rare classes.

Covariate shift can also be caused by the model's learning process, especially through active learning. In Chapter 4, we defined active learning as follows: instead of randomly selecting samples to train a model on, we use the samples most helpful to that model according to some heuristics. This means that the training input distribution is altered by the learning process to differ from the real-world input distribution, and covariate shifts are a by-product. 25

In production, covariate shift usually happens because of major changes in the environment or in the way your application is used. Imagine you have a model to predict how likely a free user will be to convert to a paid user. The income level of the user is a feature. Y our company's marketing department recently launched a campaign that attracts users from a demographic more affluent than your current demographic. The input distribution into your model has changed, but the probability that a user with a given income level will convert remains the same.

If  you know in advance how the real-world input distribution will differ from your training input distribution, you can leverage techniques such as importance weighting to train your model to work for the real-world data. Importance weighting consists of two steps: estimate the density ratio between the real-world input distribution and the training input distribution, then weight the training data according to this ratio and train an ML model on this weighted data. 26

24 Arthur Gretton, Alex Smola, Jiayuan Huang, Marcel Schmittfull, Karsten Borgwardt, and Bernard Schölkopf, 'Covariate Shift by Kernel Mean Matching, ' Journal of Machine Learning Research (2009), https://oreil.ly/s49MI .

25 Sugiyama and Kawanabe, Machine Learning in Non-stationary Environments .

26 Tongtong Fang, Nan Lu, Gang Niu, and Masashi Sugiyama, 'Rethinking Importance Weighting for Deep Learning under Distribution Shift, ' NeurIPS Proceedings 2020, https://oreil.ly/GzJ1r ; Gretton et al., 'Covariate Shift by Kernel Mean Matching.'

However, because we don't know in advance how the distribution will change in the real world, it's very difficult to preemptively train your models to make them robust to new, unknown distributions. There has been research that attempts to help models learn representations of latent variables that are invariant across data distributions, 27 but I'm not aware of their adoption in the industry.

## Label shift

Label shift, also known as prior shift, prior probability shift, or target shift, is when P ( Y ) changes but P ( X | Y ) remains the same. You can think of this as the case when the output distribution changes but, for  a  given  output ,  the  input  distribution  stays  the same.

Remember  that  covariate  shift  is  when  the  input  distribution  changes.  When  the input  distribution  changes,  the  output  distribution  also  changes,  resulting  in  both covariate  shift  and  label  shift  happening  at  the  same  time.  Consider  the  preceding breast cancer example for covariate shift. Because there are more women over 40 in our training data than in our inference data, the percentage of POSITIVE labels is higher during training. However, if you randomly select person A with breast cancer from your training data and person B with breast cancer from your test data, A and B have the same probability of being over 40. This means that P ( X | Y ), or probability of age over 40 given having breast cancer, is the same. So this is also a case of label shift.

However,  not  all  covariate  shifts  result  in  label  shifts.  It's  a  subtle  point,  so  we'll consider  another  example.  Imagine  that  there  is  now  a  preventive  drug  that  every woman takes that helps reduce their chance of getting breast cancer. The probability P ( Y | X )  reduces  for  women  of  all  ages,  so  it's  no  longer  a  case  of  covariate  shift. However, given a person with breast cancer, the age distribution remains the same, so this is still a case of label shift.

Because  label  shift  is  closely  related  to  covariate  shift,  methods  for  detecting  and adapting models to label shifts are similar to covariate shift adaptation methods. We'll discuss them more later in this chapter.

27 Han Zhao, Remi Tachet Des Combes, Kun Zhang, and Geoffrey Gordon, 'On Learning Invariant Representations for Domain Adaptation,' Proceedings of Machine Learning Research 97 (2019): 7523-32, https://oreil.ly/ZxYWD .

## Concept drift

Concept drift, also known as posterior shift, is when the input distribution remains the same but the conditional distribution of the output given an input changes. You can  think  of  this  as  'same  input,  different  output. '  Consider  you're  in  charge  of  a model that predicts the price of a house based on its features. Before COVID-19, a three-bedroom  apartment  in  San  Francisco  could  cost  $2,000,000.  However,  at  the beginning  of  COVID-19,  many  people  left  San  Francisco,  so  the  same  apartment would  cost  only  $1,500,000.  So  even  though  the  distribution  of  house  features remains  the  same,  the  conditional  distribution  of  the  price  of  a  house  given  its features has changed.

In many cases, concept drifts are cyclic or seasonal. For example, rideshare prices will fluctuate  on  weekdays  versus  weekends,  and  flight  ticket  prices  rise  during  holiday seasons.  Companies  might  have  different  models  to  deal  with  cyclic  and  seasonal drifts. For example, they might have one model to predict rideshare prices on weekdays and another model for weekends.

## General Data Distribution Shifts

There are other types of changes in the real world that, even though not well studied in research, can still degrade your models' performance.

One  is feature  change ,  such  as  when  new  features  are  added,  older  features  are removed, or the set of all possible values of a feature changes. 28 For  example,  your model was using years for  the  'age'  feature,  but  now  it  uses  months,  so  the  range of  this  feature's  values  has  drifted.  One  time,  our  team  realized  that  our  model's performance plummeted because a bug in our pipeline caused a feature to become NaNs (short for 'not a number').

Label schema change is when the set of possible values for Y change. With label shift, P ( Y ) changes but P ( X | Y ) remains the same. With label schema change, both P ( Y ) and P ( X | Y ) change. A schema describes the structure of the data, so the label schema of a task describes the structure of the labels of that task. For example, a dictionary that maps from a class to an integer value, such as {'POSITIVE': 0, 'NEGATIVE': 1} , is a schema.

28 You can think of this as the case where both P ( X ) and P ( Y | X ) change.

With regression tasks, label schema change could happen because of changes in the possible range of label values. Imagine you're building a model to predict someone's credit score. Originally, you used a credit score system that ranged from 300 to 850, but you switched to a new system that ranges from 250 to 900.

With classification tasks, label schema change could happen because you have new classes.  For  example,  suppose  you  are  building  a  model  to  diagnose  diseases  and there's  a  new  disease  to  diagnose.  Classes  can  also  become  outdated  or  more  finegrained.  Imagine  that  you're  in  charge  of  a  sentiment  analysis  model  for  tweets that mention your brand. Originally, your model predicted only three classes: POSITIVE, NEGATIVE, and NEUTRAL. However, your marketing department realized the  most  damaging  tweets  are  the  angry  ones,  so  they  wanted  to  break  the  NEGATIVE  class  into  two  classes:  SAD  and  ANGRY.  Instead  of  having  three  classes, your  task  now  has  four  classes.  When  the  number  of  classes  changes,  your  model's  structure  might  change, 29 and  you  might  need  to  both  relabel  your  data  and retrain  your  model  from  scratch.  Label  schema  change  is  especially  common  with high-cardinality  tasks-tasks  with  a  high  number  of  classes-such  as  product  or documentation categorization.

There's  no  rule  that  says  that  only  one  type  of  shift  should  happen  at  one  time.  A model might suffer from multiple types of drift, which makes handling them a lot more difficult.

