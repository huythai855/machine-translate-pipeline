## Detecting Data Distribution Shifts

Data distribution shifts are only a problem if they cause your model's performance to degrade. So the first idea might be to monitor your model's accuracy-related metrics-accuracy, F1 score, recall, AUC-ROC, etc.-in production to see whether they have changed. 'Change' here usually means 'decrease,' but if my model's accuracy suddenly goes up or fluctuates significantly for no reason that I'm aware of, I' d want to investigate.

Accuracy-related metrics work by comparing the model's predictions to ground truth labels. 30 During  model  development,  you  have  access  to  labels,  but  in  production, you don't always have access to labels, and even if you do, labels will be delayed, as discussed in the section 'Natural Labels' on page 91. Having access to labels within a reasonable time window will vastly help with giving you visibility into your model's performance.

29 If you use a neural network using softmax as your last layer for your classification tax, the dimension of this softmax layer is [number\_of\_hidden\_units × number\_of\_classes]. When the number of classes changes, the number of parameters in your softmax layer changes.

30 You don't need ground truth labels if you use an unsupervised learning method, but the vast majority of applications today are supervised.

When ground truth labels are unavailable or too delayed to be useful, we can monitor other  distributions  of  interest  instead.  The  distributions  of  interest  are  the  input distribution P ( X ), the label distribution P ( Y ), and the conditional distributions P ( X | Y ) and P ( Y | X ).

While we don't need to know the ground truth labels Y to monitor the input distribution,  monitoring  the  label  distribution  and  both  of  the  conditional  distributions require  knowing Y .  In  research,  there  have  been  efforts  to  understand  and  detect label  shifts  without  labels  from  the  target  distribution.  One  such  effort  is  Black Box  Shift  Estimation  by  Lipton  et  al.  (2018).  However,  in  the  industry,  most  drift detection methods focus on detecting changes in the input distribution, especially the distributions of features, as we discuss in detail in this chapter.

## Statistical methods

In industry, a simple method many companies use to detect whether the two distributions  are  the  same  is  to  compare  their  statistics  like  min,  max,  mean,  median, variance,  various  quantiles  (such  as  5th,  25th,  75th,  or  95th  quantile),  skewness, kurtosis, etc. For example, you can compute the median and variance of the values of  a  feature  during  inference  and  compare  them  to  the  metrics  computed  during training.  As  of  October  2021,  even  TensorFlow  Extended's  built-in  data  validation tools use only summary statistics to detect the skew between the training and serving data and shifts between different days of training data. This is a good start, but these metrics  are  far  from  sufficient. 31 Mean,  median,  and  variance  are  only  useful  with the distributions for which the mean/median/variance are useful summaries. If those metrics  differ  significantly,  the  inference  distribution  might  have  shifted  from  the training distribution. However, if those metrics are similar, there's no guarantee that there's no shift.

A more sophisticated solution is to use a two-sample hypothesis test, shortened as two-sample test.  It's  a  test  to  determine  whether  the  difference  between  two  populations  (two  sets  of  data)  is  statistically  significant.  If  the  difference  is  statistically significant,  then  the  probability  that  the  difference  is  a  random  fluctuation  due  to sampling variability  is  very  low,  and,  therefore,  the  difference  is  caused  by  the  fact that these two populations come from two distinct distributions. If you consider the data from yesterday to be the source population and the data from today to be the target population and they are statistically different, it's likely that the underlying data distribution has shifted between yesterday and today.

31 Hamel Husain gave a great lecture on why TensorFlow Extended's skew detection is so bad for CS 329S: Machine Learning Systems Design (Stanford, 2022). You can find the video on YouTube.

A caveat is that just because the difference is statistically significant doesn't mean that it is practically important. However, a good heuristic is that if you are able to detect the difference from a relatively small sample, then it is probably a serious difference. If  it  takes  a  huge  number  of  samples  to  detect,  then  the  difference  is  probably  not worth worrying about.

A  basic  two-sample  test  is  the  Kolmogorov-Smirnov  test,  also  known  as  the  K-S or KS test. 32 It' s  a  nonparametric  statistical  test,  which  means  it  doesn't  require  any parameters of the underlying distribution to work. It doesn't make any assumption about  the  underlying  distribution,  which  means  it  can  work  for  any  distribution. However,  one  major  drawback  of  the  KS  test  is  that  it  can  only  be  used  for  onedimensional data. If your model's predictions and labels are one-dimensional (scalar numbers), then the KS test is useful to detect label or prediction shifts. However, it won't work for high-dimensional data, and features are usually high-dimensional. 33 KS tests can also be expensive and produce too many false positive alerts. 34

Another test is Least-Squares Density Difference, an algorithm that is based on the least squares density-difference estimation method. 35 There is also MMD, Maximum Mean Discrepancy (Gretton  et  al.  2012),  a  kernel-based  technique  for  multivariate two-sample  testing  and  its  variant  Learned  Kernel  MMD  (Liu  et  al.  2020).  MMD is  popular  in  research,  but  as  of  writing  this  book,  I'm  not  aware  of  any  company that is using it in the industry. Alibi Detect is a great open source package with the implementations of many drift detection algorithms, as shown in Figure 8-2.

Because two-sample tests often work better on low-dimensional data than on highdimensional  data,  it's  highly  recommended  that  you  reduce  the  dimensionality  of your data before performing a two-sample test on it. 36

32 I. M. Chakravarti, R. G. Laha, and J. Roy, Handbook of Methods of Applied Statistics , vol. 1, Techniques of Computation, Descriptive Methods, and Statistical Inference (New York: Wiley, 1967).

33 Eric Feigelson and G. Jogesh Babu, 'Beware the Kolmogorov-Smirnov Test!' Center for Astrostatistics, Penn State University, https://oreil.ly/7AHcT .

34 Eric Breck, Marty Zinkevich, Neoklis Polyzotis, Steven Whang, and Sudip Roy, 'Data Validation for Machine Learning,' Proceedings of SysML , 2019, https://oreil.ly/xoneh .

35 Li Bu, Cesare Alippi, and Dongbin Zhao, ' A pdf-Free Change Detection Test Based on Density Difference Estimation,' IEEE Transactions on Neural Networks and Learning Systems 29, no. 2 (February 2018): 324-34, https://oreil.ly/RD8Uy . The authors claim that the method works on multidimensional inputs.

36 Stephan Rabanser, Stephan Günnemann, and Zachary C. Lipton, 'Failing Loudly: An Empirical Study of Methods for Detecting Dataset Shift, ' arXiv , October 29, 2018, https://oreil.ly/HxAwV .

Figure 8-2. Some drift detection algorithms implemented by Alibi Detect. Source: Screenshot of the project's GitHub repository

![Image](output_content/DMLS_artifacts/image_000084_20cd17427d7d1c749a1358e0e6fa56341061679f5e047a28c2376e9a0dfe1e45.png)

## Time scale windows for detecting shifts

Not all types of shifts are equal-some are harder to detect than others. For example, shifts  happen  at  different  rates,  and  abrupt  changes  are  easier  to  detect  than  slow, gradual changes. 37 Shifts can also happen across two dimensions: spatial or temporal. Spatial shifts are shifts that happen across access points, such as your application gets a new group of users or your application is now served on a different type of device. Temporal shifts are shifts that happen over time. To detect temporal shifts, a common approach is to treat input data to ML applications as time-series data. 38

37 Manuel Baena-García, José del Campo-Ávila, Raúl Fidalgo, Albert Bifet, Ricard Gavaldà, and Rafael MoralesBueno, 'Early Drift Detection Method,' 2006, https://oreil.ly/Dnv0s .

38 Nandini Ramanan, Rasool Tahmasbi, Marjorie Sayer, Deokwoo Jung, Shalini Hemachandran, and Claudionor Nunes Coelho Jr., 'Real-time Drift Detection on Time-series Data, ' arXiv , October 12, 2021, https://oreil.ly/xmdqW .

When dealing  with  temporal  shifts,  the  time  scale  window  of  the  data  we  look  at affects the shifts we can detect. If your data has a weekly cycle, then a time scale of less  than  a  week  won't  detect  the  cycle.  Consider  the  data  in  Figure  8-3.  If  we  use data from day 9 to day 14 as the source distribution, then day 15 looks like a shift. However, if we use data from day 1 to day 14 as the source distribution, then all data points from day 15 are likely being generated by that same distribution. As illustrated by  this  example,  detecting  temporal  shifts  is  hard  when  shifts  are  confounded  by seasonal variation.

Figure 8-3. Whether a distribution has drifted over time depends on the time scale window specified

![Image](output_content/DMLS_artifacts/image_000085_493527603dffcaf1985312ed1eebcb5aa5e1fbfb8593f530ab18681693f84703.png)

When computing running statistics over time, it's important to differentiate between cumulative and sliding statistics .  Sliding  statistics  are  computed within a single time scale window, e.g., an hour. Cumulative statistics are continually updated with more data. This means, for the beginning of each time scale window, the sliding accuracy is reset, whereas the cumulative sliding accuracy is not. Because cumulative statistics contain information from previous time windows, they might obscure what happens in a specific time window. Figure 8-4 shows an example of how cumulative accuracy can hide the sudden dip in accuracy between hours 16 and 18.

Figure 8-4. Cumulative accuracy hides the sudden dip in accuracy between hours 16 and 18. Source: Adapted from an image by MadeWithML

![Image](output_content/DMLS_artifacts/image_000086_bbd2da764ea41f7ed802219f550673e0b4e967b0680f0d882e822bade0fa535f.png)

Working with data in the temporal space makes things so much more complicated, requiring knowledge of time-series analysis techniques such as time-series decompositions that are beyond the scope of this book. For readers interested in time-series decomposition, Lyft engineering has a great case study on how they decompose their time-series data to deal with the seasonality of the market.

As  of  today,  many  companies  use  the  distribution  of  the  training  data  as  the  base distribution  and  monitor  the  production  data  distribution  at  a  certain  granularity level, such as hourly and daily. 39 The shorter your time scale window, the faster you'll be able to detect changes in your data distribution. However, too short a time scale window can lead to false alarms of shifts, like the example in Figure 8-3.

Some platforms, especially those dealing with real-time data analytics such as monitoring,  provide  a  merge  operation  that  allows  merging  statistics  from  shorter  time scale windows to create statistics for larger time scale windows. For example, you can compute the data statistics you care about hourly, then merge these hourly statistics chunks into daily views.

More advanced monitoring platforms even attempt a root cause analysis (RCA) feature that automatically analyzes statistics across various time window sizes to detect exactly the time window where a change in data happened. 40

39 I'm working on a solution that can handle the minute granularity level.

40 Thanks Goku Mohandas for sharing this tip on the MLOps Discord server.

## Addressing Data Distribution Shifts

How companies address  data  shifts  depends  on  how  sophisticated  their  ML  infrastructure setups are. At one end of the spectrum, we have companies that have just started  with  ML  and  are  still  working  on  getting  ML  models  into  production,  so they might not have gotten to the point where data shifts are catastrophic to them. However, at some point in the future-maybe three months, maybe six months-they might realize that their initial deployed models have degraded to the point that they do more harm than good. They will then need to adapt their models to the shifted distributions or to replace them with other solutions.

At  the  same  time,  many  companies  assume  that  data  shifts  are  inevitable,  so  they periodically retrain their models-once a month, once a week, or once a day-regardless  of  the  extent  of  the  shift.  How  to  determine  the  optimal  frequency  to  retrain your models is an important decision that many companies still determine based on gut  feelings  instead  of  experimental  data. 41 We'll  discuss  more  about  the  retraining frequency in Chapter 9.

To make a model work with a new distribution in production, there are three main approaches. The first is the approach that currently dominates research: train models using massive datasets. The hope here is that if the training dataset is large enough, the model will be able to learn such a comprehensive distribution that whatever data points the model will encounter in production will likely come from this distribution.

The second approach, less popular in research, is to adapt a trained model to a target distribution without requiring new labels .  Zhang et al. (2013) used causal interpretations  together  with  kernel  embedding  of  conditional  and  marginal  distributions  to correct  models'  predictions  for  both  covariate  shifts  and  label  shifts  without  using labels from the target distribution. 42 Similarly, Zhao et al. (2020) proposed domaininvariant  representation  learning:  an  unsupervised  domain  adaptation  technique that  can  learn  data  representations  invariant  to  changing  distributions. 43 However, this  area  of  research  is  heavily  underexplored  and  hasn't  found  wide  adoption  in industry. 44

41 As Han-chung Lee, one early reviewer, pointed out, this is also because smaller companies don't have enough data on their models. When you don't have a lot of data, it's better to have a time-based regimen than to overfit your regime to insufficient data.

42 Kun Zhang, Bernhard Schölkopf, Krikamol Muandet, and Zhikun Wang, 'Domain Adaptation under Target and Conditional Shift, ' Proceedings of the 30th International Conference on Machine Learning (2013), https://oreil.ly/C123l .

43 Han Zhao, Remi Tachet Des Combes, Kun Zhang, and Geoffrey Gordon, 'On Learning Invariant Representations for Domain Adaptation,' Proceedings of Machine Learning Research 97 (2019): 7523-32, https://oreil.ly/W78hH .

44 Zachary C. Lipton, Yu-Xiang Wang, and Alex Smola, 'Detecting and Correcting for Label Shift with Black Box Predictors, ' arXiv , February 12, 2018, https://oreil.ly/zKSlj .

The third approach is what is usually done in the industry today: retrain your model using the labeled data from the target distribution. However, retraining your model is not so straightforward. Retraining can mean retraining your model from scratch on both the old and new data or continuing training the existing model on new data. The latter approach is also called fine-tuning.

If  you  want  to  retrain  your  model,  there  are  two  questions.  First,  whether  to  train your model from scratch (stateless retraining) or continue training it from the last checkpoint (stateful training). Second, what data to use: data from the last 24 hours, last week, last 6 months, or from the point when data has started to drift. You might need to run experiments to figure out which retraining strategy works best for you. 45

In  this  book,  we  use  'retraining'  to  refer  to  both  training  from  scratch  and  finetuning. We'll discuss more about retraining strategy in the next chapter.

Readers familiar with data shift literature might often see data shifts mentioned along with domain adaptation and transfer learning. If you consider a distribution to be a domain, then the question of how to adapt your model to new distributions is similar to the question of how to adapt your model to different domains.

Similarly, if you consider learning a joint distribution P ( X , Y ) as a task, then adapting a model trained on one joint distribution for another joint distribution can be framed as a form of transfer learning. As discussed in Chapter 4, transfer learning refers to the family of methods where a model developed for a task is reused as the starting point for a model on a second task. The difference is that with transfer learning, you don't retrain the base model from scratch for the second task. However, to adapt your model to a new distribution, you might need to retrain your model from scratch.

Addressing  data  distribution  shifts  doesn't  have  to  start  after  the  shifts  have  happened. It's possible to design your system to make it more robust to shifts. A system uses  multiple  features,  and  different  features  shift  at  different  rates.  Consider  that you're building a model to predict whether a user will download an app. You might be tempted to use that app's ranking in the app store as a feature since higher-ranking apps tend to be downloaded more. However, app ranking changes very quickly. You might want to instead bucket each app's ranking into general categories such as top 10,  between  11  and  100,  between  101  and  1,000,  between  1,001  and  10,000,  and so on. At the same time, an app's categories might change a lot less frequently, but they might have less power to predict whether a user will download that app. When choosing features for your models, you might want to consider the trade-off between the  performance  and  the  stability  of  a  feature:  a  feature  might  be  really  good  for accuracy but deteriorate quickly, forcing you to train your model more often.

45 Some monitoring vendors claim that their solutions are able to detect not only when your model should be retrained, but also what data to retrain on. I haven't been able to verify the validity of these claims.

You  might  also  want  to  design  your  system  to  make  it  easier  for  it  to  adapt  to shifts.  For  example,  housing  prices  might  change  a  lot  faster  in  major  cities  like San  Francisco  than  in  rural  Arizona,  so  a  housing  price  prediction  model  serving rural  Arizona  might  need  to  be  updated  less  frequently  than  a  model  serving  San Francisco. If you use the same model to serve both markets, you'll have to use data from  both  markets  to  update  your  model  at  the  rate  demanded  by  San  Francisco. However, if you use a separate model for each market, you can update each of them only when necessary.

Before we move on to the next section, I want to reiterate that not all performance degradation of models in production requires ML solutions. Many ML failures today are  still  caused  by  human  errors.  If  your  model  failure  is  caused  by  human  errors, you'd first  need  to  find  those  errors  to  fix  them.  Detecting  a  data  shift  is  hard,  but determining what causes a shift can be even harder.

## Monitoring and Observability

As the industry realized that many things can go wrong with an ML system, many companies started investing in monitoring and observability for their ML systems in production.

Monitoring and observability are sometimes used exchangeably, but they are different. Monitoring refers to the act of tracking, measuring, and logging different metrics that can help us determine when something goes wrong. Observability means setting up our system in a way that gives us visibility into our system to help us investigate what  went  wrong.  The  process  of  setting  up  our  system  in  this  way  is  also  called 'instrumentation.' Examples of instrumentation are adding timers to your functions, counting NaNs in your features, tracking how inputs are transformed through your systems, logging unusual events such as unusually long inputs, etc. Observability is part of monitoring. Without some level of observability, monitoring is impossible.

Monitoring is all about metrics. Because ML systems are software systems, the first class of metrics you' d need to monitor are the operational metrics. These metrics are designed to convey the health of your systems. They are generally divided into three levels: the network the system is run on, the machine the system is run on, and the application that the system runs. Examples of these metrics are latency; throughput; the  number  of  prediction  requests  your  model  receives  in  the  last  minute,  hour, day;  the  percentage  of  requests  that  return  with  a  2xx  code;  CPU/GPU  utilization; memory  utilization;  etc.  No  matter  how  good  your  ML  model  is,  if  the  system  is down, you're not going to benefit from it.

Let's  look  at  an  example.  One  of  the  most  important  characteristics  of  a  software system  in  production  is  availability-how  often  the  system  is  available  to  offer reasonable  performance  to  users.  This  characteristic  is  measured  by uptime ,  the

percentage  of  time  a  system  is  up.  The  conditions  to  determine  whether  a  system is  up  are  defined  in  the  service  level  objectives  (SLOs)  or  service  level  agreements (SLAs). For example, an SLA may specify that the service is considered to be up if it has a median latency of less than 200 ms and a 99th percentile under 2 s.

A service provider might offer an SLA that specifies their uptime guarantee, such as 99.99% of the time, and if this guarantee is not met, they'll give their customers back money. For example, as of October 2021, AWS EC2 service offers a monthly uptime percentage of at least 99.99% (four nines), and if the monthly uptime percentage is lower than that, they'll give you back a service credit toward future EC2 payments. 46 A 99.99% monthly uptime means the service is only allowed to be down a little over 4 minutes a month, and 99.999% means only 26 seconds a month!

However, for ML systems, the system health extends beyond the system uptime. If your ML system is up but its predictions are garbage, your users aren't going to be happy. Another class of metrics you' d want to monitor are ML-specific metrics that tell you the health of your ML models.

## ML-Specific Metrics

Within ML-specific metrics, there are generally four artifacts to monitor: a model's accuracy-related  metrics,  predictions,  features,  and  raw  inputs.  These  are  artifacts generated at four different stages of an ML system pipeline, as shown in Figure 8-5. The  deeper  into  the  pipeline  an  artifact  is,  the  more  transformations  it  has  gone through,  which  makes  a  change  in  that  artifact  more  likely  to  be  caused  by  errors in one of those transformations. However, the more transformations an artifact has gone through, the more structured it's become and the closer it is to the metrics you actually  care  about,  which  makes  it  easier  to  monitor.  We'll  look  at  each  of  these artifacts in detail in the following sections.

Figure 8-5. The more transformations an artifact has gone through, the more likely its changes are to be caused by errors in one of those transformations

![Image](output_content/DMLS_artifacts/image_000087_942412c0e30d9ab23fd6d884d2460c3a7d5b726a4c25c3bfcd094309164f468f.png)

46 ' Amazon Compute Service Level Agreement,' Amazon Web Services, last updated August 24, 2021, https://oreil.ly/5bjx9 .

## Monitoring accuracy-related metrics

If  your  system  receives  any  type  of  user  feedback  for  the  predictions  it  makesclick, hide, purchase, upvote, downvote, favorite, bookmark, share, etc.-you should definitely log and track it. Some feedback can be used to infer natural labels, which can then be used to calculate your model's accuracy-related metrics. Accuracy-related metrics are the most direct metrics to help you decide whether a model's performance has degraded.

Even if  the  feedback  can't  be  used  to  infer  natural  labels  directly,  it  can  be  used  to detect changes in your ML model's performance. For example, when you're building a system to recommend to users what videos to watch next on YouTube, you want to track not only whether the users click on a recommended video (click-through rate), but also the duration of time users spend on that video and whether they complete watching it (completion rate). If, over time, the click-through rate remains the same but  the  completion  rate  drops,  it  might  mean  that  your  recommender  system  is getting worse. 47

It' s  also  possible  to  engineer  your  system  so  that  you  can  collect  users'  feedback. For  example,  Google  Translate  has  the  option  for  users  to  upvote  or  downvote  a translation, as shown in Figure 8-6. If the number of downvotes the system receives suddenly goes up, there might be issues. These downvotes can also be used to guide the labeling process, such as getting human experts to generate new translations for the samples with downvotes, to train the next iteration of their models.

Figure 8-6. Google Translate allows users to upvote or downvote a translation. These votes will be used to evaluate their translation model's quality as well as to guide the labeling process.

![Image](output_content/DMLS_artifacts/image_000088_3f22f55f9f737471aa7efdcac80bf9da00f336bf753979dfc928fd17e2ddecfd.png)

## Monitoring predictions

Prediction  is  the  most  common  artifact  to  monitor.  If  it's  a  regression  task,  each prediction  is  a  continuous  value  (e.g.,  the  predicted  price  of  a  house),  and  if  it's a classification task, each prediction is a discrete value corresponding to the predicted  category.  Because  each  prediction  is  usually  just  a  number  (low  dimension),

47 Be careful when using the completion rate as a metric to optimize for, as it might bias your recommender system toward short videos.

predictions are easy to visualize, and their summary statistics are straightforward to compute and interpret.

You  can  monitor  predictions  for  distribution  shifts.  Because  predictions  are  low dimensional,  it's  also  easier  to  compute  two-sample  tests  to  detect  whether  the prediction  distribution  has  shifted.  Prediction  distribution  shifts  are  also  a  proxy for  input  distribution  shifts.  Assuming  that  the  function  that  maps  from  input  to output doesn't change-the weights and biases of your model haven't changed-then a change in the prediction distribution generally indicates a change in the underlying input distribution.

You can also monitor predictions for anything odd happening, such as predicting an unusual number of False in a row. There could be a long delay between predictions and  ground  truth  labels,  as  discussed  in  the  section  'Natural  Labels'  on  page  91. Changes in accuracy-related metrics might not become obvious for days or weeks, whereas a model predicting all False for 10 minutes can be detected immediately.

## Monitoring features

ML monitoring solutions in the industry focus on tracking changes in features, both the features that a model uses as inputs and the intermediate transformations from raw inputs into final features. Feature monitoring is appealing because compared to raw input data, features are well structured following a predefined schema. The first step of feature monitoring is feature validation : ensuring that your features follow an expected schema. The expected schemas are usually generated from training data or from common sense. If these expectations are violated in production, there might be a shift in the underlying distribution. For example, here are some of the things you can check for a given feature:

- If the min, max, or median values of a feature are within an acceptable range
- If the values of a feature satisfy a regular expression format
- If all the values of a feature belong to a predefined set
- If the values of a feature are always greater than the values of another feature

Because features are often organized into tables-each column representing a feature and each row representing a data sample-feature validation is also known as table testing or table validation. Some call them unit tests for data. There are many open source libraries that help you do basic feature validation, and the two most common are Great Expectations and Deequ, which is by AWS. Figure 8-7 shows some of the built-in feature validation functions by Great Expectations and an example of how to use them.

Figure 8-7. Some of the built-in feature validation functions by Great Expectations and an example of how to use them. Source: Adapted from content in the Great Expectations GitHub repository

![Image](output_content/DMLS_artifacts/image_000089_bf2e4caafff2d5c4c959688ff8a3229c8322c6b2ac1334e28583a9b1242b8bd6.png)

Beyond basic feature validation, you can also use two-sample tests to detect whether the  underlying  distribution  of  a  feature  or  a  set  of  features  has  shifted.  Since  a feature or a set of features can be high-dimensional, you might need to reduce their dimension before performing the test on them, which can make the test less effective.

There are four major concerns when doing feature monitoring:

A company might have hundreds of models in production, and each model uses hundreds, if not thousands, of features.

Even something as simple as computing summary statistics for all these features every  hour  can  be  expensive,  not  only  in  terms  of  compute  required  but  also memory used. Tracking, i.e.,  constantly  computing,  too  many  metrics  can  also slow down your system and increase both the latency that your users experience and the time it takes for you to detect anomalies in your system.

While tracking features is useful for debugging purposes, it's not very useful for detecting model performance degradation.

In theory, a small distribution shift can cause catastrophic failure, but in practice, an individual feature's minor changes might not harm the model's performance at  all.  Feature  distributions  shift  all  the  time,  and  most  of  these  changes  are

benign. 48 If  you  want  to  be  alerted  whenever  a  feature  seems  to  have  drifted, you might soon be overwhelmed by alerts and realize that most of these alerts are false positives. This can cause a phenomenon called 'alert fatigue' where the monitoring team stops paying attention to the alerts because they are so frequent. The  problem  of  feature  monitoring  becomes  the  problem  of  trying  to  decide which feature shifts are critical and which are not.

Feature extraction is often done in multiple steps (such as filling missing values and standardization), using multiple libraries (such as pandas, Spark), on multiple services (such as BigQuery or Snowflake).

You might have a relational database as an input to the feature extraction process and  a  NumPy  array  as  the  output.  Even  if  you  detect  a  harmful  change  in  a feature,  it  might  be  impossible  to  detect  whether  this  change  is  caused  by  a change in the underlying input distribution or whether it's caused by an error in one of the multiple processing steps.

The schema that your features follow can change over time.

If you don't have a way to version your schemas and map each of your features to  its  expected  schema,  the  cause  of  the  reported  alert  might  be  due  to  the mismatched schema rather than a change in the data.

These  concerns  are  not  to  dismiss  the  importance  of  feature  monitoring;  changes in  the  feature  space  are  a  useful  source  of  signals  to  understand  the  health  of  your ML systems. Hopefully, thinking about these concerns can help you choose a feature monitoring solution that works for you.

## Monitoring raw inputs

As  discussed  in  the  previous  section,  a  change  in  the  features  might  be  caused  by problems in processing  steps  and  not  by  changes  in  data.  What  if  we  monitor  the raw  inputs  before  they  are  processed?  The  raw  input  data  might  not  be  easier  to monitor, as it can come from multiple sources in different formats, following multiple structures. The way many ML workflows are set up today also makes it impossible for ML engineers to get direct access to raw input data, as the raw input data is often managed by a data platform team who processes and moves the data to a location like a data warehouse, and the ML engineers can only query for data from that data warehouse where the data is already partially processed. Therefore, monitoring raw inputs is often a responsibility of the data platform team, not the data science or ML team. Therefore, it's out of scope for this book.

48 Rabanser, Günnemann, and Lipton, 'Failing Loudly.'

So far, we've discussed different types of metrics to monitor, from operational metrics generally used for software systems to ML-specific metrics that help you keep track of the health of your ML models. In the next section, we'll discuss the toolbox you can use to help with metrics monitoring.

## Monitoring Toolbox

Measuring,  tracking,  and  interpreting  metrics  for  complex  systems  is  a  nontrivial task,  and  engineers  rely  on  a  set  of  tools  to  help  them  do  so.  It's  common  for the  industry  to  herald  metrics,  logs,  and  traces  as  the  three  pillars  of  monitoring. However,  I  find  their  differentiations  murky.  They  seem  to  be  generated  from  the perspective of people who develop monitoring systems: traces are a form of logs and metrics can be computed from logs. In this section, I' d like to focus on the set of tools from the perspective of users of the monitoring systems: logs, dashboards, and alerts.

## Logs

Traditional software systems rely on logs to record events produced at runtime. An event is anything that can be of interest to the system developers, either at the time the event happens or later for debugging and analysis purposes. Examples of events are when a container starts, the amount of memory it takes, when a function is called, when that function finishes running, the other functions that this function calls, the input and output of that function, etc. Also, don't forget to log crashes, stack traces, error codes, and more. In the words of Ian Malpass at Etsy, 'If it moves, we track it. ' 49 They also track things that haven't changed yet, in case they'll move later.

The  number  of  logs  can  grow  very  large  very  quickly.  For  example,  back  in  2019, the dating app Badoo was handling 20 billion events a day. 50 When something goes wrong,  you'll  need  to  query  your  logs  for  the  sequence  of  events  that  caused  it,  a process that can feel like searching for a needle in a haystack.

In the early days of software deployment, an application might be one single service. When  something  happened,  you  knew  where  that  happened.  But  today,  a  system might consist of many different components: containers, schedulers, microservices, polyglot  persistence,  mesh  routing,  ephemeral  auto-scaling  instances,  serverless Lambda  functions.  A  request  may  do  20-30  hops  from  when  it's  sent  until  when a  response  is  received.  The  hard  part  might  not  be  in  detecting  when  something happened, but where the problem was. 51

49 Ian Malpass, 'Measure Anything, Measure Everything,' Code as Craft , February 15, 2011, https://oreil.ly/3KF1K .

50 Andrew Morgan, 'Data Engineering in Badoo: Handling 20 Billion Events Per Day,' InfoQ, August 9, 2019, https://oreil.ly/qnnuV .

51 Charity Majors, 'Observability-A 3-Year Retrospective,' The New Stack , August 6, 2019, https://oreil.ly/Logby .

When we log an event, we want to make it as easy as possible for us to find it later. This  practice  with  microservice  architecture  is  called distributed  tracing .  We  want to  give  each  process  a  unique  ID  so  that,  when  something  goes  wrong,  the  error message will (hopefully) contain that ID. This allows us to search for the log messages associated with it. We also want to record with each event all the metadata necessary: the time when it happens, the service where it happens, the function that is called, the user associated with the process, if any, etc.

Because logs have grown so large and so difficult to manage, there have been many tools  developed  to  help  companies  manage  and  analyze  logs.  The  log  management market is estimated to be worth USD 2.3 billion in 2021, and it's expected to grow to USD 4.1 billion by 2026. 52

Analyzing billions  of  logged  events  manually  is  futile,  so  many  companies  use  ML to  analyze  logs.  An  example  use  case  of  ML  in  log  analysis  is  anomaly  detection: to  detect  abnormal events in your system. A more sophisticated model might even classify each event in terms of its priorities such as usual, abnormal, exception, error, and fatal.

Another use case of ML in log analysis is that when a service fails, it might be helpful to  know  the  probability  of  related  services  being  affected.  This  could  be  especially useful when the system is under cyberattack.

Many companies process logs in batch processes. In this scenario, you collect a large number of logs, then periodically query over them looking for specific events using SQL or process them using a batch process like in a Spark or Hadoop or Hive cluster. This makes the processing of logs efficient because you can leverage distributed and MapReduce processes to increase your processing throughput. However, because you process your logs periodically, you can only discover problems periodically.

To discover anomalies in your logs as soon as they happen, you want to process your events  as  soon  as  they  are  logged.  This  makes  log  processing  a  stream  processing problem. 53 Y ou  can  use  real-time  transport  such  as  Kafka  or  Amazon  Kinesis  to transport events as they are logged. To search for events with specific characteristics in real time, you can leverage a streaming SQL engine like KSQL or Flink SQL.

52 'Log Management Market Size, Share and Global Market Forecast to 2026,' MarketsandMarkets, 2021, https://oreil.ly/q0xgh .

53 For readers unfamiliar with stream processing, please refer to the section 'Batch Processing Versus Stream Processing' on page 78.

## Dashboards

A picture is worth a thousand words. A series of numbers might mean nothing to you,  but  visualizing  them  on  a  graph  might  reveal  the  relationships  among  these numbers. Dashboards to visualize metrics are critical for monitoring.

Another use of dashboards is to make monitoring accessible to nonengineers. Monitoring isn't just for the developers of a system, but also for nonengineering stakeholders including product managers and business developers.

Even though graphs can help a lot with understanding metrics, they aren't sufficient on their own. You still need experience and statistical knowledge. Consider the two graphs in Figure 8-8. The only thing that is obvious from these graphs is that the loss fluctuates a lot. If there's a distribution shift in any of these two graphs, I can't tell. It's easier to plot a graph to draw a wiggling line than to understand what this wiggly line means.

Figure 8-8. Graphs are useful for making sense of numbers, but they aren't sufficient

![Image](output_content/DMLS_artifacts/image_000090_0101d65bcd2c3a3fb16a69ee61f6f86a8ec3624e3c50257e90fdd80335a2028e.png)

Excessive  metrics  on  a  dashboard  can  also  be  counterproductive,  a  phenomenon known  as dashboard  rot .  It' s  important  to  pick  the  right  metrics  or  abstract  out lower-level metrics to compute higher-level signals that make better sense for your specific tasks.

## Alerts

When our monitoring system detects something suspicious, it's necessary to alert the right people about it. An alert consists of the following three components:

An alert policy

This describes the condition for an alert. You might want to create an alert when a  metric  breaches a threshold, optionally over a certain duration. For example, you might want to be notified when a model's accuracy is under 90%, or that the HTTP response latency is higher than a second for at least 10 minutes.

Notification channels

These describe who is to be notified when the condition is met. The alerts will be shown in the monitoring service you employ, such as Amazon CloudWatch or GCP Cloud Monitoring, but you also want to reach responsible people when they're not on these monitoring services. For example, you might configure your alerts to be sent to an email address such as mlops-monitoring@ [your company email domain] ,  or  to  post  to  a  Slack  channel  such  as  #mlops-monitoring  or  to PagerDuty.

A description of the alert

This helps the alerted person understand what's going on. The description should be as detailed as possible, such as:

## Recommender model accuracy below 90%

${timestamp}: This alert originated from the service ${service-name}

Depending  on  the  audience  of  the  alert,  it's  often  necessary  to  make  the  alert actionable by providing mitigation instructions or a runbook, a compilation of routine procedures and operations that might help with handling the alert.

Alert  fatigue  is  a  real  phenomenon,  as  discussed  previously  in  this  chapter.  Alert fatigue can be demoralizing-nobody likes to be awakened in the middle of the night for something outside of their responsibilities. It's also dangerous-being exposed to trivial alerts can desensitize people to critical alerts. It's important to set meaningful conditions so that only critical alerts are sent out.

## Observability

Since  the  mid-2010s,  the  industry  has  started  embracing  the  term  'observability' instead  of  'monitoring. '  Monitoring  makes  no  assumption  about  the  relationship between  the  internal  state  of  a  system  and  its  outputs.  Y ou  monitor  the  external outputs of the system to figure out when something goes wrong inside the systemthere's  no  guarantee  that  the  external  outputs  will  help  you  figure  out what goes wrong.

In the early days of software deployment, software systems were simple enough that monitoring external outputs was sufficient for software maintenance. A system used to consist of only a few components, and a team used to have control over the entire codebase. If something went wrong, it was possible to make changes to the system to test and figure out what went wrong.

However,  software  systems  have  grown  significantly  more  complex  over  the  last decade. Today, a software system consists of many components. Many of these components are services run by other companies-cue all cloud native services-which means that a team doesn't even have control of the inside of all the components of their  system.  When  something  goes  wrong,  a  team  can  no  longer  just  break  apart their system to find out. The team has to rely on external outputs of their system to figure out what's going on internally.

Observability is a term used to address this challenge. It's a concept drawn from control theory, and it refers to bringing 'better visibility into understanding the complex behavior of software using [outputs] collected from the system at run time. ' 54

## Telemetry

A system's outputs collected at runtime are also called telemetry . Telemetry is another term that has emerged in the software monitoring industry over the last decade. The word 'telemetry' comes from the Greek roots tele ,  meaning  'remote, '  and metron , meaning 'measure.' So telemetry basically means 'remote measures.' In the monitoring context, it refers to logs and metrics collected from remote components such as cloud services or applications run on customer devices.

In other words, observability makes an assumption stronger than traditional monitoring:  that  the  internal  states  of  a  system  can  be  inferred  from  knowledge  of  its external outputs. Internal states can be current states, such as 'the GPU utilization right  now, '  and  historical  states,  such  as  'the  average  GPU  utilization  over  the  last day. '

When something goes wrong with an observable system, we should be able to figure out what went wrong by looking at the system's logs and metrics without having to ship new code to the system. Observability is about instrumenting your system in a way to ensure that sufficient information about a system's runtime is collected and analyzed.

54 Suman Karumuri, Franco Solleza, Stan Zdonik, and Nesime Tatbul, 'Towards Observability Data Management at Scale, ' ACM SIGMOD Record 49, no. 4 (December 2020): 18-23, https://oreil.ly/oS5hn .

Monitoring centers around metrics, and metrics are usually aggregated. Observability allows  more  fine-grain  metrics,  so  that  you  can  know  not  only  when  a  model's performance degrades but also for what types of inputs or what subgroups of users or  over  what  period  of  time  the  model  degrades.  For  example,  you  should  be  able to  query  your  logs  for  the  answers  to  questions  like:  'show  me  all  the  users  for which model A returned wrong predictions over the last hour, grouped by their zip codes' or 'show me the outliers requests in the last 10 minutes' or 'show me all the intermediate outputs of this input through the system. ' To achieve this, you need to have logged your system's outputs using tags and other identifying keywords to allow these outputs to later be sliced and diced along different dimensions of your data.

In  ML,  observability  encompasses  interpretability.  Interpretability  helps  us  understand how an ML model works, and observability helps us understand how the entire ML  system,  which  includes  the  ML  model,  works.  For  example,  when  a  model's performance degrades over the last hour, being able to interpret which feature contributes the most to all the wrong predictions made over the last hour will help with figuring out what went wrong with the system and how to fix it. 55

In  this  section,  we've  discussed  multiple  aspects  of  monitoring,  from  what  data  to monitor  and  what  metrics  to  keep  track  of  to  different  tools  for  monitoring  and observability. Even though monitoring is a powerful concept, it's inherently passive . You  wait  for  a  shift  to  happen  to  detect  it.  Monitoring  helps  unearth  the  problem without correcting it. In the next section, we'll introduce continual learning, a paradigm that can actively help you update your models to address shifts.

## Summary

This might have been the most challenging chapter for me to write in this book. The reason is that despite the importance of understanding how and why ML systems fail in production, the literature surrounding it is limited. We usually think of research preceding production, but this is an area of ML where research is still trying to catch up with production.

To understand failures of ML systems, we differentiated between two types of failures: software  systems  failures  (failures  that  also  happen  to  non-ML  systems)  and  MLspecific failures. Even though the majority of ML failures today are non-ML-specific, as tooling and infrastructure around MLOps matures, this might change.

We discussed  three  major  causes  of  ML-specific  failures:  production  data  differing from training data, edge cases, and degenerate feedback loops. The first two causes are  related  to  data,  whereas  the  last  cause  is  related  to  system  design  because  it happens when the system's outputs influence the same system's input.

55 See the section 'Feature Importance' on page 142.

We zeroed  into  one  failure  that  has  gathered  much  attention  in  recent  years:  data distribution  shifts.  We  looked  into  three  types  of  shifts:  covariate  shift,  label  shift, and concept drift. Even though studying distribution shifts is a growing subfield of ML research, the research community hasn't yet found a standard narrative. Different papers  call  the  same  phenomena  by  different  names.  Many  studies  are  still  based on the assumption that we know in advance how the distribution will shift or have the labels for the data from both the source distribution and the target distribution. However, in reality, we don't know what the future data will be like, and obtaining labels for new data might be costly, slow, or just infeasible.

To be able to detect shifts, we need to monitor our deployed systems. Monitoring is an important set of practices for any software engineering system in production, not just ML, and it's an area of ML where we should learn as much as we can from the DevOps world.

Monitoring is all about metrics. We discussed different metrics we need to monitor: operational metrics-the metrics that should be monitored with any software systems such as  latency,  throughput,  and  CPU  utilization-and  ML-specific  metrics.  Monitoring  can  be  applied  to  accuracy-related  metrics,  predictions,  features,  and/or  raw inputs.

Monitoring  is  hard  because  even  if  it's  cheap  to  compute  metrics,  understanding metrics  isn't  straightforward.  It's  easy  to  build  dashboards  to  show  graphs,  but  it's much  more  difficult  to  understand  what  a  graph  means,  whether  it  shows  signs of  drift,  and,  if  there's  drift,  whether  it's  caused  by  an  underlying  data  distribution change or by errors in the pipeline. An understanding of statistics might be required to make sense of the numbers and graphs.

Detecting model performance's degradation in production is the first step. The next step is how to adapt our systems to changing environments, which we'll discuss in the next chapter.

## CHAPTER 9 Continual Learning and Test in Production

In  Chapter  8,  we  discussed  various  ways  an  ML  system  can  fail  in  production. We focused on one especially  thorny  problem  that  has  generated  much  discussion among both researchers and practitioners: data distribution shifts. We also discussed multiple monitoring techniques and tools to detect data distribution shifts.

This chapter is a continuation of this discussion: how do we adapt our models to data distribution shifts? The answer is by continually updating our ML models. We'll start with a discussion on what continual learning is and its challenges-spoiler: continual learning is largely an infrastructural problem. Then we'll lay out a four-stage plan to make continual learning a reality.

After  you've  set  up  your  infrastructure  to  allow  you  to  update  your  models  as  frequently as you want, you might want to consider the question that I've been asked by almost every single ML engineer I've met: 'How often should I retrain my models?' This question is the focus of the next section of the book.

If  the  model  is  retrained  to  adapt  to  the  changing  environment,  evaluating  it  on a  stationary  test  set  isn't  enough.  We'll  cover  a  seemingly  terrifying  but  necessary concept: test in production. This process is a way to test your systems with live data in production to ensure that your updated model indeed works without catastrophic consequences.

Topics in this chapter and the previous chapter are tightly coupled. Test in production is  complementary  to  monitoring.  If  monitoring  means  passively  keeping  track  of the  outputs  of  whatever  model  is  being  used,  test  in  production  means  proactively choosing  which  model  to  produce  outputs  so  that  we  can  evaluate  it.  The  goal  of both monitoring and test in production is to understand a model's performance and figure out when to update it. The goal of continual learning is to safely and efficiently

automate the update. All of these concepts allow us to design an ML system that is maintainable and adaptable to changing environments.

This  is  the  chapter  I'm  most  excited  to  write  about,  and  I  hope  that  I  can  get  you excited about it too!

## Continual Learning

When  hearing  'continual  learning, '  many  people  think  of  the  training  paradigm where a model updates itself  with  every  incoming  sample  in  production.  Very  few companies actually do that. First,  if  your  model  is  a  neural  network,  learning  with every incoming sample makes it susceptible to catastrophic forgetting. Catastrophic forgetting  refers  to  the  tendency  of  a  neural  network  to  completely  and  abruptly forget previously learned information upon learning new information. 1

Second, it can make training more expensive-most hardware backends today were designed for batch processing, so processing only one sample at a time causes a huge waste of compute power and is unable to exploit data parallelism.

Companies  that  employ  continual  learning  in  production  update  their  models  in micro-batches.  For  example,  they  might  update  the  existing  model  after  every  512 or  1,024  examples-the  optimal  number  of  examples  in  each  micro-batch  is  task dependent.

The updated model shouldn't be deployed until it's been evaluated. This means that you shouldn't make changes to the existing model directly. Instead, you create a replica of the existing model and update this replica on new data, and only replace the existing model with the updated replica if the updated replica proves to be better. The existing model is called the champion model, and the updated replica, the challenger. This process is shown in Figure 9-1. This is an oversimplification of the process for the sake of understanding. In reality, a company might have multiple challengers at the  same  time,  and  handling  the  failed  challenger  is  a  lot  more  sophisticated  than simply discarding it.

1 Joan Serrà, Dídac Surís, Marius Miron, and Alexandros Karatzoglou, 'Overcoming Catastrophic Forgetting with Hard Attention to the Task, ' arXiv , January 4, 2018, https://oreil.ly/P95EZ .

Figure 9-1. A simplification of how continual learning might work in production. In reality, the process of handling the failed challenger is a lot more sophisticated than simply discarding it.

![Image](output_content/DMLS_artifacts/image_000091_18fac73e8c2834fb184d6a959cef97369647a216efff29c1f89d8f202204c2fb.png)

Still,  the  term  'continual  learning'  makes  people  imagine  updating  models  very frequently, such as every 5 or 10 minutes. Many people argue that most companies don't need to update their models that frequently because of two reasons. First, they don't have enough traffic (i.e., enough new data) for that retraining schedule to make sense. Second, their models don't decay that fast. I agree with them. If changing the retraining schedule from a week to a day gives no return and causes more overhead, there's no need to do it.

## Stateless Retraining Versus Stateful Training

However,  continual  learning  isn't  about  the  retraining  frequency,  but  the  manner in which the model is retrained. Most companies do stateless retraining -the model is  trained  from  scratch  each  time.  Continual  learning  means  also  allowing stateful training -the model continues training on new data. 2 Stateful training is also known as  fine-tuning  or  incremental  learning.  The  difference  between  stateless  retraining and stateful training is visualized in Figure 9-2.

2 It' s 'stateful training' instead of 'stateful retraining' because there's no re -training here. The model continues training from the last state.

Figure 9-2. Stateless retraining versus stateful training

![Image](output_content/DMLS_artifacts/image_000092_c8bc84ca252e61a9e7ddc2b88361eb62257079bac27f2fd72e90a86434a460ef.png)

Stateful  training  allows  you  to  update  your  model  with  less  data.  Training  a  model from scratch tends to require a lot more data than fine-tuning the same model. For example,  if  you  retrain  your  model  from  scratch,  you  might  need  to  use  all  data from the last three months. However, if you fine-tune your model from yesterday's checkpoint, you only need to use data from the last day.

Grubhub found out that stateful training allows their models to converge faster and require  much  less  compute  power.  Going  from  daily  stateless  retraining  to  daily stateful  training  reduced  their  training  compute  cost  45  times  and  increased  their purchase-through rate by 20%. 3

One beautiful property that is often overlooked is that with stateful training, it might be possible to avoid storing data altogether. In the traditional stateless retraining, a data  sample  might  be  reused  during  multiple  training  iterations  of  a  model,  which means that data needs to be stored. This isn't always possible, especially for data with strict privacy requirements. In the stateful training paradigm, each model update is trained using only the fresh data, so a data sample is used only once for training, as shown in Figure 9-2. This means that it's possible to train your model without having to store data in permanent storage, which helps eliminate many concerns about data privacy.  However,  this  is  overlooked  because  today's  let's-keep-track-of-everything practice still makes many companies reluctant to throw away data.

3 Alex Egg, 'Online Learning for Recommendations at Grubhub,' arXiv , July 15, 2021, https://oreil.ly/FBBUw .

Stateful  training  doesn't  mean  no  training  from  scratch.  The  companies  that  have most  successfully  used  stateful  training  also  occasionally  train  their  model  from scratch on a large amount of data to calibrate it. Alternatively, they might also train their  model  from  scratch  in  parallel  with  stateful  training  and  then  combine  both updated models using techniques such as parameter server. 4

Once  your  infrastructure  is  set  up  to  allow  both  stateless  retraining  and  stateful training, the training frequency is just a knob to twist. You can update your models once an hour, once a day, or whenever a distribution shift is detected. How to find the optimal retraining schedule will be discussed in the section 'How Often to Update Your Models' on page 279.

Continual learning is about setting up infrastructure in a way that allows you, a data scientist or ML engineer, to update your models whenever it is needed, whether from scratch or fine-tuning, and to deploy this update quickly.

You might wonder: stateful training sounds cool, but how does this work if I want to add a new feature or another layer to my model? To answer this, we must differentiate two types of model updates:

## Model iteration

A new feature is added to an existing model architecture or the model architecture is changed.

## Data iteration

The model architecture and features remain the same, but you refresh this model with new data.

As of  today,  stateful  training  is  mostly  applied  for  data  iteration,  as  changing  your model architecture or adding a new feature still requires training the resulting model from scratch.  There  has  been  research  showing  that  it  might  be  possible  to  bypass training  from  scratch  for  model  iteration  by  using  techniques  such  as  knowledge transfer  (Google, 2015) and model surgery (OpenAI, 2019). According to OpenAI, 'Surgery  transfers  trained  weights  from  one  network  to  another  after  a  selection process to determine which sections of the model are unchanged and which must be re-initialized. ' 5 Several large research labs have experimented with this; however, I'm not aware of any clear results in the industry.

4 Mu Li, Li Zhou, Zichao Yang, Aaron Li, Fei Xia, David G. Andersen, and Alexander Smola, 'Parameter Server for Distributed Machine Learning' (NIPS Workshop on Big Learning, Lake Tahoe, CA, 2013), https://oreil.ly/ xMmru .

5 Jonathan Raiman, Susan Zhang, and Christy Dennison, 'Neural Network Surgery with Sets,' arXiv , December 13, 2019, https://oreil.ly/SU0F1 .

## Terminology Ambiguity

I  use  the  term  'continual  learning'  instead  of  'online  learning'  because  when  I say  'online  learning, '  people  usually  think  of  online  education.  If  you  enter  'online learning' on Google, the top results will likely be about online courses.

Some people use 'online learning' to refer to the specific setting where a model learns from each incoming new sample. In this setting, continual learning is a generalization of online learning.

I also use the term 'continual learning' instead of 'continuous learning. ' Continuous learning  refers  to  the  regime  in  which  your  model  continuously  learns  with  each incoming sample, whereas with continual learning, the learning is done in a series of batches or micro-batches.

Continuous learning is sometimes used to refer to continuous delivery of ML, which is closely related to continual learning as both help companies to speed up the iteration cycle of their ML models. However, the difference is that 'continuous learning, ' when used in this sense, is from the DevOps perspective about setting up the pipeline for continuous delivery, whereas 'continual learning' is from the ML perspective.

Due to the ambiguity of the term 'continuous learning,' I hope that the community can stay away from this term altogether.

## Why Continual Learning?

We discussed that continual learning is about setting up infrastructure so that you can update your models and deploy these changes as fast as you want. But why would you need the ability to update your models as fast as you want?

The first use case of continual learning is to combat data distribution shifts, especially when  the  shifts  happen  suddenly.  Imagine  you're  building  a  model  to  determine the  prices  for  a  ride-sharing  service  like  Lyft. 6 Historically,  the  ride  demand  on  a Thursday evening in this particular neighborhood is slow, so the model predicts low ride  prices,  which  makes  it  less  appealing  for  drivers  to  get  on  the  road.  However, on this Thursday evening, there's a big event in the neighborhood, and suddenly the ride demand surges. If your model can't respond to this change quickly enough by increasing  its  price  prediction  and  mobilizing  more  drivers  to  that  neighborhood, riders will have to wait a long time for a ride, which causes negative user experience. They might even switch to a competitor, which causes you to lose revenue.

Another use case of continual learning is to adapt to rare events. Imagine you work for an ecommerce website like Amazon. Black Friday is an important shopping event

6 This type of problem is also called 'dynamic pricing. '

that  happens  only  once  a  year.  There's  no  way  you  will  be  able  to  gather  enough historical data for your model to be able to make accurate predictions on how your customers will behave throughout Black Friday this year. To improve performance, your  model  should  learn  throughout  the  day  with  fresh  data.  In  2019,  Alibaba acquired Data Artisans, the team leading the development of the stream processing framework Apache Flink, for $103 million so that the team could help them adapt Flink for ML use cases. 7 Their flagship use case was making better recommendations on Singles Day, a shopping occasion in China similar to Black Friday in the US.

A huge challenge for ML production today that continual learning can help overcome is the continuous cold start problem. The cold start problem arises when your model has to make predictions for a new user without any historical data. For example, to recommend to a user what movies they might want to watch next, a recommender system often needs to know what that user has watched before. But if that user is new, you won't have their watch history and will have to generate them something generic, e.g., the most popular movies on your site right now. 8

Continuous cold start is a generalization of the cold start problem, 9 as it can happen not  just  with  new  users  but  also  with  existing  users.  For  example,  it  can  happen because an existing user switches from a laptop to a mobile phone, and their behavior on a phone is different from their behavior on a laptop. It can happen because users are not logged in-most news sites don't require readers to log in to read.

It can also happen when a user visits a service so infrequently that whatever historical data the service has about this user is outdated. For example, most people only book hotels and flights a few times a year. Coveo, a company that provides search engine and recommender systems to ecommerce websites, found that it is common for an ecommerce  site  to  have  more  than  70%  of  their  shoppers  visit  their  site  less  than three times a year. 10

If your model doesn't adapt quickly enough, it won't be able to make recommendations relevant to these users until the next time the model is updated. By that time, these  users  might  have  already  left  the  service  because  they  don't  find  anything relevant to them.

7 Jon Russell, ' Alibaba Acquires German Big Data Startup Data Artisans for $103M, ' TechCrunch , January 8, 2019, https://oreil.ly/4tf5c . An early reviewer mentioned that it's also possible that the main goal of this acquisition was to increase Alibaba's open source footprint, which is tiny compared to other tech giants.

8 The problem is also equally challenging if you want your model to figure out when to recommend a new movie that no one has watched and given feedback on yet.

9 Lucas Bernardi, Jaap Kamps, Julia Kiseleva, and Melanie J. I. Müller, 'The Continuous Cold Start Problem in e-Commerce Recommender Systems,' arXiv , August 5, 2015, https://oreil.ly/GWUyD .

10 Jacopo Tagliabue, Ciro Greco, Jean-Francis Roy, Bingqing Yu, Patrick John Chia, Federico Bianchi, and Giovanni Cassani, 'SIGIR 2021 E-Commerce Workshop Data Challenge,' arXiv , April 19, 2021, https://oreil.ly/8QxmS .

If  we  could  make  our  models  adapt  to  each  user  within  their  visiting  session,  the models would be able to make accurate, relevant predictions to users even on their first  visit.  TikTok,  for  example,  has  successfully  applied  continual  learning  to  adapt their recommender system to each user within minutes. You download the app and, after  a  few  videos,  TikTok's  algorithms  are  able  to  predict  with  high  accuracy  what you  want  to  watch  next. 11 I  don't  think  everyone  should  try  to  build  something as  addictive  as  TikTok,  but  it's  proof  that  continual  learning  can  unlock  powerful predictive potential.

'Why  continual  learning?'  should  be  rephrased  as  'why  not  continual  learning?' Continual learning is a superset of batch learning, as it allows you to do everything the traditional batch learning can do. But continual learning also allows you to unlock use cases that batch learning can't.

If continual learning takes the same effort to set up and costs the same to do as batch learning, there's no reason not to do continual learning. As of writing this book, there are still a lot of challenges in setting up continual learning, as we'll go deeper into in the  following  section.  However,  MLOps tooling for continual learning is maturing, which means, one day not too far in the future, it might be as easy to set up continual learning as batch learning.

## Continual Learning Challenges

Even  though  continual  learning  has  many  use  cases  and  many  companies  have applied  it  with  great  success,  continual  learning  still  has  many  challenges.  In  this section,  we'll  discuss  three  major  challenges:  fresh  data  access,  evaluation,  and algorithms.

## Fresh data access challenge

The  first  challenge  is  the  challenge  to  get  fresh  data.  If  you  want  to  update  your model every hour, you need new data every hour. Currently, many companies pull new training data from their data warehouses. The speed at which you can pull data from your data warehouses depends on the speed at which this data is deposited into your data warehouses. The speed can be slow, especially if data comes from multiple sources. An alternative is to allow pull data before it's deposited into data warehouses, e.g., directly from real-time transports such as Kafka and Kinesis that transport data from applications to data warehouses, 12 as shown in Figure 9-3.

11 Catherine Wang, 'Why TikTok Made Its User So Obsessive? The AI Algorithm That Got You Hooked,' Towards Data Science , June 7, 2020, https://oreil.ly/BDWf8 .

12 See the section 'Data Passing Through Real-Time Transport' on page 74.

Figure 9-3. Pulling data directly from real-time transports, before it's deposited into data warehouses, can allow you to access fresher data

![Image](output_content/DMLS_artifacts/image_000093_a68abe7c7558c00b3ef7e94c7364b56ccf41f145ee3a69865f3f75afd3171f54.png)

Being  able  to  pull  fresh  data  isn't  enough.  If  your  model  needs  labeled  data  to update, as most models today do, this data will need to be labeled as well. In many applications, the speed at which a model can be updated is bottlenecked by the speed at which data is labeled.

The best candidates for continual learning are tasks where you can get natural labels with  short  feedback  loops.  Examples  of  these  tasks  are  dynamic  pricing  (based  on estimated demand and availability), estimating time of arrival, stock price prediction, ads  click-through  prediction,  and  recommender  systems  for  online  content  like tweets, songs, short videos, articles, etc.

However, these natural labels are usually not generated as labels, but rather as behavioral  activities  that  need  to  be  extracted  into  labels.  Let's  walk  through  an  example to make this clear. If you run an ecommerce website, your application might register that at 10:33 p.m., user A clicks on the product with the ID of 32345. Your system needs to look back into the logs to see if this product ID was ever recommended to this user, and if yes, then what query prompted this recommendation, so that your system can match this query to this recommendation and label this recommendation as a good recommendation, as shown in Figure 9-4.

Figure 9-4. A simplification of the process of extracting labels from user feedback

![Image](output_content/DMLS_artifacts/image_000094_fa59735987eeddf8dcf9b74d99f80e0020e8fc1b2d51ae95f0ee69537adb3a62.png)

The process of looking back into the logs to extract labels is called label computation. It can be quite costly if the number of logs is large. Label computation can be done with  batch  processing:  e.g.,  waiting  for  logs  to  be  deposited  into  data  warehouses

first  before  running a batch job to extract all labels from logs at once. However, as discussed previously, this means that we' d need to wait for data to be deposited first, then wait for the next batch job to run. A much faster approach would be to leverage stream processing to extract labels from the real-time transports directly. 13

If your model's speed iteration is bottlenecked by labeling speed, it's also possible to speed up the labeling process by leveraging programmatic labeling tools like Snorkel to generate fast labels with minimal human intervention. It might also be possible to leverage crowdsourced labels to quickly annotate fresh data.

Given  that  tooling  around  streaming  is  still nascent, architecting an  efficient streaming-first infrastructure for accessing fresh data and extracting fast labels from real-time transports can be engineering-intensive and costly. The good news is that tooling  around  streaming  is  growing  fast.  Confluent,  the  platform  built  on  top  of Kafka, is a $16 billion company as of October 2021. In late 2020, Snowflake started a team focusing on streaming. 14 As of September 2021, Materialize has raised $100 million to develop a streaming SQL database. 15 As tooling around streaming matures, it'll be much easier and cheaper for companies to develop a streaming-first infrastructure for ML.

## Evaluation challenge

The biggest challenge of continual learning isn't in writing a function to continually update  your  model-you  can  do  that  by  writing  a  script!  The  biggest  challenge  is in making sure that this update is good enough to be deployed. In this book, we've discussed how ML systems make catastrophic failures in production, from millions of minorities being unjustly denied loans, to drivers who trust autopilot too much being involved in fatal crashes. 16

The  risks  for  catastrophic  failures  amplify  with  continual  learning.  First,  the  more frequently you update your models, the more opportunities there are for updates to fail.

Second,  continual  learning  makes  your  models  more  susceptible  to  coordinated manipulation  and  adversarial attack.  Because  your  models  learn  online  from

13 See the section 'Batch Processing Versus Stream Processing' on page 78.

14 Tyler Akidau, 'Snowflake Streaming: Now Hiring! Help Design and Build the Future of Big Data and Stream Processing, ' Snowflake blog, October 26, 2020, https://oreil.ly/Knh2Y .

15 Arjun Narayan, 'Materialize Raises a $60M Series C, Bringing Total Funding to Over $100M, ' Materialize , September 30, 2021, https://oreil.ly/dqxRb .

16 Khristopher J. Brooks, 'Disparity in Home Lending Costs Minorities Millions, Researchers Find, ' CBS News , November 15, 2019, https://oreil.ly/SpZ1N ; Lee Brown, 'Tesla Driver Killed in Crash Posted Videos Driving Without His Hands on the Wheel,' New York Post , May 16, 2021, https://oreil.ly/uku9S ; ' A Tesla Driver Is Charged in a Crash Involving Autopilot That Killed 2 People, ' NPR , January 18, 2022, https://oreil.ly/WWaRA .

real-world  data,  it  makes  it  easier  for  users  to  input  malicious  data  to  trick  models  into  learning  wrong  things.  In  2016,  Microsoft  released  Tay,  a  chatbot  capable of  learning  through  'casual  and  playful  conversation'  on  Twitter.  As  soon  as  Tay launched, trolls started tweeting the bot racist and misogynist remarks. The bot soon began to post inflammatory and offensive tweets, causing Microsoft to shut down the bot 16 hours after its launch. 17

To avoid similar or worse incidents, it's crucial to thoroughly test each of your model updates  to  ensure  its  performance  and  safety  before  deploying  the  updates  to  a wider audience. We already discussed model offline evaluation in Chapter 6, and will discuss online evaluation (test in production) in this chapter.
