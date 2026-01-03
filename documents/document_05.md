
## The outputs of other models

Such as if an existing system classifies this as EMERGENT

After you've written LFs, you can apply them to the samples you want to label.

Because LFs encode heuristics, and heuristics are noisy, labels produced by LFs are noisy.  Multiple  LFs  might  apply  to  the  same  data  examples,  and  they  might  give conflicting labels. One function might think a nurse's note is EMERGENT but  another function  might  think  it's  not.  One  heuristic  might  be  much  more  accurate  than another heuristic, which you might not know because you don't have ground truth labels to compare them to. It's important to combine, denoise, and reweight all LFs to

11 Alexander Ratner, Stephen H. Bach, Henry Ehrenberg, Jason Fries, Sen Wu, and Christopher Ré, 'Snorkel: Rapid Training Data Creation with Weak Supervision,' Proceedings of the VLDB Endowment 11, no. 3 (2017): 269-82, https://oreil.ly/vFPjk .

get a set of most likely to be correct labels. Figure 4-4 shows at a high level how LFs work.

Figure 4-4. A high-level overview of how labeling functions are combined. Source: Adapted from an image by Ratner et al. 12

![Image](output_content/DMLS_artifacts/image_000033_a1c2eb1d2de0abac67eb42b47a119e1ed4a07ed43019537902d374586e002260.png)

In  theory,  you  don't  need  any  hand  labels  for  weak  supervision.  However,  to  get  a sense of how accurate your LFs are, a small number of hand labels is recommended. These hand labels can help you discover patterns in your data to write better LFs.

Weak supervision can be especially useful when your data has strict privacy requirements. You only need to see a small, cleared subset of data to write LFs, which can be applied to the rest of your data without anyone looking at it.

With LFs,  subject  matter  expertise  can  be  versioned,  reused,  and  shared.  Expertise owned by one team can be encoded and used by another team. If your data changes or  your  requirements  change,  you  can  just  reapply  LFs  to  your  data  samples.  The approach of using LFs to generate labels for your data is also known as programmatic labeling. Table 4-3 shows some of the advantages of programmatic labeling over hand labeling.

Table 4-3. The advantages of programmatic labeling over hand labeling

| Hand labeling                                                     | Programmatic labeling                                                                                                      |
|-------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Expensive : Especially when subject matter expertise required     | Cost saving : Expertise can be versioned, shared, and reused across an organization                                        |
| Lack of privacy : Need to ship data to human annotators           | Privacy : Create LFs using a cleared data subsample and then apply LFs to other data without looking at individual samples |
| Slow : Time required scales linearly with number of labels needed | Fast : Easily scale from 1K to 1M samples                                                                                  |
| Nonadaptive : Every change requires relabeling the data           | Adaptive : When changes happen, just reapply LFs!                                                                          |

|

Here is a case study to show how well weak supervision works in practice. In a study with Stanford Medicine, 13 models trained with weakly supervised labels obtained by a single radiologist after eight hours of writing LFs had comparable performance with models trained on data obtained through almost a year of hand labeling, as shown in Figure 4-5. There are two interesting facts about the results of the experiment. First, the models continued improving with more unlabeled data even without more LFs. Second, LFs were being reused across tasks. The researchers were able to reuse six LFs between the CXR (chest X-rays) task and EXR (extremity X-rays) task. 14

Figure 4-5. Comparison of the performance of a model trained on fully supervised labels (FS) and a model trained with programmatic labels (DP) on CXR and EXR tasks. Source: Dunnmon et al. 15

![Image](output_content/DMLS_artifacts/image_000034_a45ab38e147e306ffb65c5bd15c785966681f0e8657e3fed386edfe94ab0574e.png)

My students often ask that if heuristics work so well to label data, why do we need ML models? One reason is that LFs might not cover all data samples, so we can train ML models on data programmatically labeled with LFs and use this trained model to generate predictions for samples that aren't covered by any LF.

Weak supervision  is  a  simple  but  powerful  paradigm.  However,  it's  not  perfect.  In some cases, the labels obtained by weak supervision might be too noisy to be useful. But even in these cases, weak supervision can be a good way to get you started when

13 Jared A. Dunnmon, Alexander J. Ratner, Khaled Saab, Matthew P. Lungren, Daniel L. Rubin, and Christopher Ré, 'Cross-Modal Data Programming Enables Rapid Medical Machine Learning,' Patterns 1, no. 2 (2020): 100019, https://oreil.ly/nKt8E .

14 The two tasks in this study use only 18 and 20 LFs respectively. In practice, I've seen teams using hundreds of LFs for each task.

15 Dummon et al., 'Cross-Modal Data Programming.'

you want to explore the effectiveness of ML without wanting to invest too much in hand labeling up front.

## Semi-supervision

If  weak  supervision  leverages  heuristics  to  obtain  noisy  labels,  semi-supervision leverages structural assumptions to generate new labels based on a small set of initial labels. Unlike weak supervision, semi-supervision requires an initial set of labels.

Semi-supervised learning  is  a  technique  that  was  used  back  in  the  90s, 16 and  since then many semi-supervision methods have been developed. A comprehensive review of  semi-supervised  learning  is  out  of  the  scope  of  this  book.  We'll  go  over  a  small subset of these methods to give readers a sense of how they are used. For a comprehensive review, I recommend 'Semi-Supervised Learning Literature Survey' (Xiaojin Zhu, 2008) and ' A Survey on Semi-Supervised Learning' (Engelen and Hoos, 2018).

A classic semi-supervision method is self-training .  Y ou  start  by  training a model on your existing set of labeled data and use this model to make predictions for unlabeled samples. Assuming that predictions with high raw probability scores are correct, you add the labels predicted with high probability to your training set and train a new model on this expanded training set. This goes on until you're happy with your model performance.

Another semi-supervision method assumes that data samples that share similar characteristics share the same labels. The similarity might be obvious, such as in the task of  classifying  the  topic  of  Twitter  hashtags.  Y ou  can  start  by  labeling  the  hashtag '#AI' as Computer Science. Assuming that hashtags that appear in the same tweet or profile are likely about the same topic, given the profile of MIT CSAIL in Figure 4-6, you can also label the hashtags '#ML ' and '#BigData' as Computer Science.

Figure 4-6. Because #ML and #BigData appear in the same Twitter profile as #AI, we can assume that they belong to the same topic

![Image](output_content/DMLS_artifacts/image_000035_484f93562086a612127099f04ca4d403151d5e1a1cb9f671c00f3a2eed5b38a9.png)

16 Avrim Blum and Tom Mitchell, 'Combining Labeled and Unlabeled Data with Co-Training,' in Proceedings of the Eleventh Annual Conference on Computational Learning Theory (July 1998): 92-100, https://oreil.ly/T79AE .

|

In  most  cases,  the  similarity  can  only  be  discovered  by  more  complex  methods. For  example,  you  might  need  to  use  a  clustering  method  or  a k -nearest  neighbors algorithm to discover samples that belong to the same cluster.

A  semi-supervision  method  that  has  gained  popularity  in  recent  years  is  the perturbation-based  method.  It's  based  on  the  assumption  that  small  perturbations to a sample shouldn't change its label. So you apply small perturbations to your training instances to obtain new training instances. The perturbations might be applied directly to the samples (e.g., adding white noise to images) or to their representations (e.g., adding small random values to embeddings of words). The perturbed samples have the same labels as the unperturbed samples. We'll discuss more about this in the section 'Perturbation' on page 114.

In some cases, semi-supervision approaches have reached the performance of purely supervised learning, even when a substantial portion of the labels in a given dataset has been discarded. 17

Semi-supervision is the most useful when the number of training labels is limited. One thing to consider when doing semi-supervision with limited data is how much of this limited data should be used to evaluate multiple candidate models and select the  best  one.  If  you  use  a  small  amount,  the  best  performing  model  on  this  small evaluation set might be the one that overfits the most to this set. On the other hand, if  you  use  a  large  amount  of  data  for  evaluation,  the  performance  boost  gained  by selecting  the  best  model  based  on  this  evaluation  set  might  be  less  than  the  boost gained  by  adding  the  evaluation  set  to  the  limited  training  set.  Many  companies overcome this trade-off by using a reasonably large evaluation set to select the best model, then continuing training the champion model on the evaluation set.

## Transfer learning

Transfer learning refers to the family of methods where a model developed for a task is reused as the starting point for a model on a second task. First, the base model is trained for a base task. The base task is usually a task that has cheap and abundant training  data.  Language  modeling  is  a  great  candidate  because  it  doesn't  require labeled data. Language models can be trained on any body of text-books, Wikipedia articles, chat histories-and the task is: given a sequence of tokens, 18 predict the next token. When given the sequence 'I bought NVIDIA shares because I believe in the importance  of, '  a  language  model  might  output  'hardware'  or  'GPU'  as  the  next token.

17 Avital Oliver, Augustus Odena, Colin Raffel, Ekin D. Cubuk, and Ian J. Goodfellow, 'Realistic Evaluation of Deep Semi-Supervised Learning Algorithms,' NeurIPS 2018 Proceedings , https://oreil.ly/dRmPV .

18 A token can be a word, a character, or part of a word.

The trained model can then be used for the task that you're interested in-a downstream task-such as sentiment analysis, intent detection, or question answering. In some cases, such as in zero-shot learning scenarios, you might be able to use the base model  on  a  downstream  task  directly.  In  many  cases,  you  might  need  to fine-tune the base model. Fine-tuning means making small changes to the base model, such as continuing to train the base model or a part of the base model on data from a given downstream task. 19

Sometimes, you might need to modify the inputs using a template to prompt the base model to generate the outputs you want. 20 For example, to use a language model as the base model for a question answering task, you might want to use this prompt:

Q: When was the United States founded?

A: July 4, 1776.

Q: Who wrote the Declaration of Independence?

A: Thomas Jefferson.

Q: What year was Alexander Hamilton born?

A:

When you input this prompt into a language model such as GPT-3, it might output the year Alexander Hamilton was born.

Transfer  learning  is  especially  appealing  for  tasks  that  don't  have  a  lot  of  labeled data. Even for tasks that have a lot of labeled data, using a pretrained model as the starting  point  can  often  boost  the  performance  significantly  compared  to  training from scratch.

Transfer  learning  has  gained  a  lot  of  interest  in  recent  years  for  the  right  reasons. It  has  enabled  many  applications  that  were  previously  impossible  due  to  the  lack of  training  samples.  A  nontrivial  portion  of  ML  models  in  production  today  are the results of transfer learning, including object detection models that leverage models  pretrained  on  ImageNet  and  text  classification  models  that  leverage  pretrained language models such as BERT or GPT-3. 21 Transfer  learning  also  lowers  the  entry

19 Jeremy Howard and Sebastian Ruder, 'Universal Language Model Fine-tuning for Text Classification, ' arXiv , January 18, 2018, https://oreil.ly/DBEbw .

20 Pengfei Liu, Weizhe Yuan, Jinlan Fu, Zhengbao Jiang, Hiroaki Hayashi, and Graham Neubig, 'Pre-train, Prompt, and Predict: A Systematic Survey of Prompting Methods in Natural Language Processing,' arXiv , July 28, 2021, https://oreil.ly/0lBgn .

21 Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova, 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,' arXiv , October 11, 2018, https://oreil.ly/RdIGU ; Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, et al., 'Language Models Are Few-Shot Learners, ' OpenAI, 2020, https://oreil.ly/YVmrr .

barriers into ML, as it helps reduce the up-front cost needed for labeling data to build ML applications.

A trend that  has  emerged  in  the  last  five  years  is  that  (usually)  the  larger  the  pretrained base model, the better its performance on downstream tasks. Large models are  expensive to train.  Based  on  the  configuration  of  GPT-3,  it's  estimated  that  the cost of training this model is in the tens of millions USD. Many have hypothesized that  in  the  future  only  a  handful  of  companies  will  be  able  to  afford  to  train  large pretrained models. The rest of the industry will use these pretrained models directly or fine-tune them for their specific needs.

## Active learning

Active  learning  is  a  method  for  improving  the  efficiency  of  data  labels.  The  hope here  is  that  ML  models  can  achieve  greater  accuracy  with  fewer  training  labels  if they  can  choose  which  data  samples  to  learn  from.  Active  learning  is  sometimes called query learning-though this term is getting increasingly unpopular-because a  model (active learner) sends back queries in the form of unlabeled samples to be labeled by annotators (usually humans).

Instead of randomly labeling data samples, you label the samples that are most helpful to your models according to some metrics or heuristics. The most straightforward metric is uncertainty measurement-label the examples that your model is the least certain about, hoping that they will help your model learn the decision boundary better. For example, in the case of classification problems where your model outputs raw probabilities  for  different  classes,  it  might  choose  the  data  samples  with  the  lowest probabilities for the predicted class. Figure 4-7 illustrates how well this method works on a toy example.

Figure 4-7. How uncertainty-based active learning works. (a) A toy dataset of 400 instances, evenly sampled from two class Gaussians. (b) A model trained on 30 samples randomly labeled gives an accuracy of 70%. (c) A model trained on 30 samples chosen by active learning gives an accuracy of 90%. Source: Burr Settles 22

![Image](output_content/DMLS_artifacts/image_000036_852000f1a6795061c809114fa0acacd9186c0312aa6a5a4e3892130fb66b015f.png)

22 Burr Settles, Active Learning (Williston, VT: Morgan &amp; Claypool, 2012).

Another  common  heuristic  is  based  on  disagreement  among  multiple  candidate models.  This  method  is  called  query-by-committee,  an  example  of  an  ensemble method. 23 Y ou need a committee of several candidate models, which are usually the same model trained with different sets of hyperparameters or the same model trained on different slices of data. Each model can make one vote for which samples to label next, and it might vote based on how uncertain it is about the prediction. You then label the samples that the committee disagrees on the most.

There are other heuristics such as choosing samples that, if trained on them, will give the highest gradient updates or will reduce the loss the most. For a comprehensive review  of  active  learning  methods,  check  out  ' Active  Learning  Literature  Survey' (Settles 2010).

The samples to be labeled can come from different data regimes. They can be synthesized where your model generates samples in the region of the input space that it's most uncertain about. 24 They can come from a stationary distribution where you've already collected a lot of unlabeled data and your model chooses samples from this pool  to  label.  They  can  come  from  the  real-world  distribution  where  you  have  a stream of data coming in, as in production, and your model chooses samples from this stream of data to label.

I'm most excited about active learning when a system works with real-time data. Data changes  all  the  time,  a  phenomenon  we  briefly  touched  on  in  Chapter  1  and  will further detail in Chapter 8. Active learning in this data regime will allow your model to learn more effectively in real time and adapt faster to changing environments.

## Class Imbalance

Class imbalance typically refers to a problem in classification tasks where there is a substantial difference in the number of samples in each class of the training data. For example, in a training dataset for the task of detecting lung cancer from X-ray images, 99.99%  of  the  X-rays  might  be  of  normal  lungs,  and  only  0.01%  might  contain cancerous cells.

Class imbalance can also happen with regression tasks where the labels are continuous.  Consider  the  task  of  estimating  health-care  bills. 25 Health-care  bills  are  highly skewed-the median bill is low, but the 95th percentile  bill  is  astronomical.  When predicting  hospital  bills,  it  might  be  more  important  to  predict  accurately  the  bills at  the  95th  percentile  than  the  median  bills.  A  100%  difference  in  a  $250  bill  is acceptable (actual $500, predicted $250), but a 100% difference on a $10k bill is not

23 We'll cover ensembles in Chapter 6.

24 Dana Angluin, 'Queries and Concept Learning,' Machine Learning 2 (1988): 319-42, https://oreil.ly/0uKs4 .

25 Thanks to Eugene Yan for this wonderful example!

(actual  $20k,  predicted  $10k).  Therefore,  we  might  have  to  train  the  model  to  be better at predicting 95th percentile bills, even if it reduces the overall metrics.

## Challenges of Class Imbalance

ML, especially deep learning, works well in situations when the data distribution is more balanced, and usually not so well when the classes are heavily imbalanced, as illustrated in Figure 4-8. Class imbalance can make learning difficult for the following three reasons.

Figure 4-8. ML works well in situations where the classes are balanced. Source: Adapted from an image by Andrew Ng 26

![Image](output_content/DMLS_artifacts/image_000037_91e4b7d6e991e147b7e08d54367d5d0c6ad218c414c6afe46a13bfd3f0f161a0.png)

The  first  reason  is  that  class  imbalance  often  means  there's  insufficient  signal  for your model to learn to detect the minority classes. In the case where there is a small number of instances in the minority class, the problem becomes a few-shot learning problem  where  your  model  only  gets  to  see  the  minority  class  a  few  times  before having to make a decision on it. In the case where there is no instance of the rare classes in your training set, your model might assume these rare classes don't exist.

The  second  reason  is  that  class  imbalance  makes  it  easier  for  your  model  to  get stuck  in  a  nonoptimal  solution  by  exploiting  a  simple  heuristic  instead  of  learning anything useful about the underlying pattern of the data. Consider the preceding lung cancer detection example. If your model learns to always output the majority class, its accuracy is already 99.99%. 27 This heuristic can be very hard for gradient descent

26 Andrew Ng, 'Bridging AI's Proof-of-Concept to Production Gap' (HAI Seminar, September 22, 2020), video, 1:02:07, https://oreil.ly/FSFWS .

27 And this is why accuracy is a bad metric for tasks with class imbalance, as we'll explore more in the section 'Handling Class Imbalance' on page 105.

algorithms  to  beat  because  a  small  amount  of  randomness  added  to  this  heuristic might lead to worse accuracy.

The third reason is that class imbalance leads to asymmetric costs of error-the cost of  a  wrong  prediction  on  a  sample  of  the  rare  class  might  be  much  higher  than  a wrong prediction on a sample of the majority class.

For example, misclassification on an X-ray with cancerous cells is much more dangerous than misclassification on an X-ray of a normal lung. If your loss function isn't configured to address this asymmetry, your model will treat all samples the same way. As a result, you might obtain a model that performs equally well on both majority and minority classes, while you much prefer a model that performs less well on the majority class but much better on the minority one.

When I was in school, most datasets I was given had more or less balanced classes. 28 It was a shock for me to start working and realize that class imbalance is the norm. In real-world settings, rare events are often more interesting (or more dangerous) than regular events, and many tasks focus on detecting those rare events.

The classical  example  of  tasks  with  class  imbalance  is  fraud  detection.  Most  credit card transactions are not fraudulent. As of 2018, 6.8¢ for every $100 in cardholder spending is fraudulent. 29 Another is churn prediction. The majority of your customers  are  probably  not  planning  on  canceling  their  subscription.  If  they  are,  your business has more to worry about than churn prediction algorithms. Other examples include disease screening (most people, fortunately, don't have terminal illness) and resume screening (98% of job seekers are eliminated at the initial resume screening 30 ).

A  less  obvious  example  of  a  task  with  class  imbalance  is  object  detection.  Object detection algorithms currently work by generating a large number of bounding boxes over an image then predicting which boxes are most likely to have objects in them. Most bounding boxes do not contain a relevant object.

Outside the cases where class imbalance is inherent in the problem, class imbalance can also be caused by biases during the sampling process. Consider the case when you want to create training data to detect whether an email is spam or not. You decide to use all the anonymized emails from your company's email database. According to Talos Intelligence, as of May 2021, nearly 85% of all emails are spam. 31 But most spam

28 I imagined that it' d be easier to learn ML theory if I didn't have to figure out how to deal with class imbalance.

29 The Nilson Report, 'Payment Card Fraud Losses Reach $27.85 Billion,' PR Newswire, November 21, 2019, https://oreil.ly/NM5zo .

30 'Job Market Expert Explains Why Only 2% of Job Seekers Get Interviewed,' WebWire, January 7, 2014, https://oreil.ly/UpL8S .

31 'Email and Spam Data,' Talos Intelligence, last accessed May 2021, https://oreil.ly/lI5Jr .

emails  were  filtered  out  before  they  reached  your  company's  database,  so  in  your dataset, only a small percentage is spam.

Another cause  for  class  imbalance,  though  less  common,  is  due  to  labeling  errors. Annotators might have read the instructions wrong or followed the wrong instructions  (thinking  there  are  only  two  classes,  POSITIVE  and  NEGATIVE, while there are actually three), or simply made errors. Whenever faced with the problem of class imbalance, it's important to examine your data to understand the causes of it.

## Handling Class Imbalance

Because of its prevalence in real-world applications, class imbalance has been thoroughly studied over the last two decades. 32 Class  imbalance  affects  tasks  differently based  on  the  level  of  imbalance.  Some  tasks  are  more  sensitive  to  class  imbalance than  others.  Japkowicz  showed  that  sensitivity  to  imbalance  increases  with  the complexity  of  the  problem,  and  that  noncomplex,  linearly  separable  problems  are unaffected by all levels of class imbalance. 33 Class imbalance in binary classification problems is a much easier problem than class imbalance in multiclass classification problems.  Ding  et  al.  showed  that  very  deep  neural  networks-with  'very  deep' meaning over 10 layers back in 2017-performed much better on imbalanced data than shallower neural networks. 34

There have been many techniques suggested to mitigate the effect of class imbalance. However, as neural networks have grown to be much larger and much deeper, with more learning capacity, some might argue that you shouldn't try to 'fix' class imbalance  if  that's  how  the  data  looks  in  the  real  world.  A  good  model  should  learn  to model  that  imbalance.  However,  developing  a  model  good  enough  for  that  can  be challenging, so we still have to rely on special training techniques.

In this section, we will cover three approaches to handling class imbalance: choosing the right metrics for your problem; data-level methods, which means changing the data  distribution  to  make  it  less  imbalanced;  and  algorithm-level  methods,  which means changing your learning method to make it more robust to class imbalance.

These techniques might be necessary but not sufficient. For a comprehensive survey, I recommend 'Survey on Deep Learning with Class Imbalance' (Johnson and Khoshgoftaar 2019).

32 Nathalie Japkowciz and Shaju Stephen, 'The Class Imbalance Problem: A Systematic Study,' 2002, https://oreil.ly/d7lVu .

33 Nathalie Japkowicz, 'The Class Imbalance Problem: Significance and Strategies, ' 2000, https://oreil.ly/Ma50Z .

34 Wan Ding, Dong-Yan Huang, Zhuo Chen, Xinguo Yu, and Weisi Lin, 'Facial Action Recognition Using Very Deep Networks for Highly Imbalanced Class Distribution,' 2017 Asia-Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC) , 2017, https://oreil.ly/WeW6J .

## Using the right evaluation metrics

The most important thing to do when facing a task with class imbalance is to choose the appropriate evaluation metrics. Wrong metrics will give you the wrong ideas of how your models are doing and, subsequently, won't be able to help you develop or choose models good enough for your task.

The overall accuracy and error rate are the most frequently used metrics to report the performance of ML models. However, these are insufficient metrics for tasks with class imbalance because they treat all classes equally, which means the performance of your model on the majority class will dominate these metrics. This is especially bad when the majority class isn't what you care about.

Consider  a  task  with  two  labels:  CANCER  (the  positive  class)  and  NORMAL  (the negative class), where 90% of the labeled data is NORMAL. Consider two models, A and B, with the confusion matrices shown in Tables 4-4 and 4-5.

Table 4-4. Model A's confusion matrix; model A can detect 10 out of 100 CANCER cases

| Model A          |   Actual CANCER |   Actual NORMAL |
|------------------|-----------------|-----------------|
| Predicted CANCER |              10 |              10 |
| Predicted NORMAL |              90 |             890 |

Table 4-5. Model B's confusion matrix; model B can detect 90 out of 100 CANCER cases

| Model B          |   Actual CANCER |   Actual NORMAL |
|------------------|-----------------|-----------------|
| Predicted CANCER |              90 |              90 |
| Predicted NORMAL |              10 |             810 |

If you're like most people, you' d probably prefer model B to make predictions for you since it has a better chance of telling you if you actually have cancer. However, they both have the same accuracy of 0.9.

Metrics that help you understand your model's performance with respect to specific classes would be better choices. Accuracy can still be a good metric if you use it for each class individually. The accuracy of model A on the CANCER class is 10% and the accuracy of model B on the CANCER class is 90%.

F1,  precision,  and  recall  are  metrics  that  measure  your  model's  performance  with respect  to  the  positive  class  in  binary  classification  problems,  as  they  rely  on  true positive-an outcome where the model correctly predicts the positive class. 35

## Precision, Recall, and F1

For readers needing a refresh, precision, recall, and F1 scores, for binary tasks, are calculated using the count of true positives, true negatives, false positives, and false negatives. Definitions for these terms are shown in Table 4-6.

Table 4-6. Definitions of True Positive, False Positive, False Negative, and True Negative in a binary classification task

|                | Predicted Positive                         | Predicted Negative                   |
|----------------|--------------------------------------------|--------------------------------------|
| Positive label | True Positive (hit)                        | False Negative (type II error, miss) |
| Negative label | False Positive (type I error, false alarm) | True Negative (correct rejection)    |

Precision = True Positive / (True Positive + False Positive)

Recall = True Positive / (True Positive + False Negative)

F1 = 2 × Precision × Recall / (Precision + Recall)

F1,  precision,  and  recall  are  asymmetric  metrics,  which  means  that  their  values change depending on which class is considered the positive class. In our case, if we consider CANCER the positive class, model A's F1 is 0.17. However, if we consider NORMAL the positive class, model A's F1 is 0.95. Accuracy, precision, recall, and F1 scores  of  model  A  and  model  B  when  CANCER  is  the  positive  class  are  shown  in Table 4-7.

Table 4-7. Both models have the same accuracy even though one model is clearly superior

|         | CANCER (1)   | NORMAL (0)   |   Accuracy |   Precision |   Recall |   F1 |
|---------|--------------|--------------|------------|-------------|----------|------|
| Model A | 10/100       | 890/900      |        0.9 |         0.5 |      0.1 | 0.17 |
| Model B | 90/100       | 810/900      |        0.9 |         0.5 |      0.9 | 0.64 |

Many classification  problems  can  be  modeled  as  regression  problems.  Your  model can output a probability, and based on that probability, you classify the sample. For example, if  the  value  is  greater  than  0.5,  it's  a  positive  label,  and  if  it's  less  than  or

35 As of July 2021, when you use scikit-learn.metrics.f1\_score , pos\_label is set to 1 by default, but you can change it to 0 if you want 0 to be your positive label.

equal  to  0.5,  it's  a  negative  label.  This  means  that  you  can  tune  the  threshold  to increase the true positive rate (also known as recall ) while decreasing the false positive rate (also known as the probability of false alarm ), and vice versa. We can plot the true positive rate against the false positive rate for different thresholds. This plot is known as  the ROC curve (receiver  operating  characteristics).  When  your  model  is  perfect, the  recall  is  1.0,  and  the  curve  is  just  a  line  at  the  top.  This  curve  shows  you  how your model's performance changes depending on the threshold, and helps you choose the threshold that works best for you. The closer to the perfect line, the better your model's performance.

The  area  under  the  curve  (AUC)  measures  the  area  under  the  ROC  curve.  Since the  closer  to  the  perfect  line  the  better,  the  larger  this  area  the  better,  as  shown  in Figure 4-9.

Figure 4-9. ROC curve

![Image](output_content/DMLS_artifacts/image_000038_bf0de2a1a244c3c205dce8cbe46f359c16962ecbae292bffa24b53b1111300fa.png)

Like F1 and recall, the ROC curve focuses only on the positive class and doesn't show how well your model does on the negative class. Davis and Goadrich suggested that we should plot precision against recall  instead,  in  what  they  termed  the  PrecisionRecall  Curve.  They  argued  that  this  curve  gives  a  more  informative  picture  of  an algorithm's performance on tasks with heavy class imbalance. 36

36 Jesse Davis and Mark Goadrich, 'The Relationship Between Precision-Recall and ROC Curves,' Proceedings of the 23rd International Conference on Machine Learning , 2006, https://oreil.ly/s40F3 .

## Data-level methods: Resampling

Data-level methods modify the distribution of the training data to reduce the level of imbalance to make it easier for the model to learn. A common family of techniques is  resampling.  Resampling  includes  oversampling,  adding  more  instances  from  the minority classes, and undersampling, removing instances of the majority classes. The simplest  way  to  undersample  is  to  randomly  remove  instances  from  the  majority class,  whereas  the  simplest  way  to  oversample  is  to  randomly  make  copies  of  the minority  class  until  you  have  a  ratio  that  you're  happy  with.  Figure  4-10  shows  a visualization of oversampling and undersampling.

Figure 4-10. Illustrations of how undersampling and oversampling work. Source: Adapted from an image by Rafael Alencar 37

![Image](output_content/DMLS_artifacts/image_000039_603364148569c9c16e657a31039631905dc49ee6400569074587e96b43e58a43.png)

A popular method of undersampling low-dimensional data that was developed back in 1976 is Tomek links. 38 With this technique, you find pairs of samples from opposite classes that are close in proximity and remove the sample of the majority class in each pair.

While this makes the decision boundary more clear and arguably helps models learn the boundary better, it may make the model less robust because the model doesn't get to learn from the subtleties of the true decision boundary.

A  popular  method  of  oversampling  low-dimensional  data  is  SMOTE  (synthetic minority oversampling technique). 39 It synthesizes novel samples of the minority class

37 Rafael Alencar, 'Resampling Strategies for Imbalanced Datasets, ' Kaggle, https://oreil.ly/p8Whs .

38 Ivan Tomek, ' An Experiment with the Edited Nearest-Neighbor Rule,' IEEE Transactions on Systems, Man, and Cybernetics (June 1976): 448-52, https://oreil.ly/JCxHZ .

39 N.V. Chawla, K.W. Bowyer, L.O. Hall, and W .P . Kegelmeyer, 'SMOTE: Synthetic Minority Over-sampling Technique, Journal of Artificial Intelligence Research 16 (2002): 341-78, https://oreil.ly/f6y46 .

through sampling convex combinations of existing data points within the minority class. 40

Both SMOTE and Tomek links have only been proven effective in low-dimensional data.  Many  of  the  sophisticated  resampling  techniques,  such  as  Near-Miss  and one-sided selection, 41 require calculating the distance between instances or between instances  and  the  decision  boundaries,  which  can  be  expensive  or  infeasible  for high-dimensional  data  or  in  high-dimensional  feature  space,  such  as  the  case  with large neural networks.

When  you  resample  your  training  data,  never  evaluate  your  model  on  resampled data, since it will cause your model to overfit to that resampled distribution.

Undersampling runs the risk of losing important data from removing data. Oversampling runs the risk of overfitting on training data, especially if the added copies of the minority class are replicas of existing data. Many sophisticated sampling techniques have been developed to mitigate these risks.

One such technique is two-phase learning. 42 You first train your model on the resampled  data.  This  resampled  data  can  be  achieved  by  randomly  undersampling  large classes until each class has only N instances. You then fine-tune your model on the original data.

Another technique is dynamic sampling: oversample the low-performing classes and undersample the high-performing classes during the training process. Introduced by Pouyanfar  et  al., 43 the  method  aims  to  show  the  model  less  of  what  it  has  already learned and more of what it has not.

## Algorithm-level methods

If data-level methods mitigate the challenge of class imbalance by altering the distribution of your training data, algorithm-level methods keep the training data distribution intact but alter the algorithm to make it more robust to class imbalance.

40 'Convex' here approximately means 'linear.'

41 Jianping Zhang and Inderjeet Mani, 'kNN Approach to Unbalanced Data Distributions: A Case Study involving Information Extraction' (Workshop on Learning from Imbalanced Datasets II, ICML, Washington, DC, 2003), https://oreil.ly/qnpra ; Miroslav Kubat and Stan Matwin, ' Addressing the Curse of Imbalanced Training Sets: One-Sided Selection, ' 2000, https://oreil.ly/8pheJ .

42 Hansang Lee, Minseok Park, and Junmo Kim, 'Plankton Classification on Imbalanced Large Scale Database via Convolutional Neural Networks with Transfer Learning,' 2016 IEEE International Conference on Image Processing (ICIP) , 2016, https://oreil.ly/YiA8p .

43 Samira Pouyanfar, Yudong Tao, Anup Mohan, Haiman Tian, Ahmed S. Kaseb, Kent Gauen, Ryan Dailey, et al., 'Dynamic Sampling in Convolutional Neural Networks for Imbalanced Data Classification, ' 2018 IEEE Conference on Multimedia Information Processing and Retrieval (MIPR) , 2018, https://oreil.ly/D3Ak5 .

Because the  loss  function  (or  the  cost  function)  guides  the  learning  process,  many algorithm-level  methods  involve  adjustment  to  the  loss  function.  The  key  idea  is that  if  there  are  two  instances, x 1 and x 2 ,  and  the  loss  resulting  from  making  the wrong prediction on x 1 is higher than x 2 , the model will prioritize making the correct prediction  on x 1 over  making  the  correct  prediction  on x 2 .  By  giving  the  training instances  we  care  about  higher  weight,  we  can  make  the  model  focus  more  on learning these instances.

Let L x ; θ be the loss caused by the instance x for the model with the parameter set θ . The model's loss is often defined as the average loss caused by all instances. N denotes the total number of training samples.

<!-- formula-not-decoded -->

This loss function values the loss caused by all instances equally, even though wrong predictions  on  some  instances  might  be  much  costlier  than  wrong  predictions  on other instances. There are many ways to modify this cost function. In this section, we will focus on three of them, starting with cost-sensitive learning.

Cost-sensitive learning. Back  in  2001,  based  on  the  insight  that  misclassification  of different  classes  incurs  different  costs,  Elkan  proposed  cost-sensitive  learning  in which the individual loss function is modified to take into account this varying cost. 44 The method started by using a cost matrix to specify Cij : the cost if class i is classified as  class j .  If i = j ,  it' s  a  correct  classification,  and  the  cost  is  usually  0.  If  not,  it's  a misclassification. If classifying POSITIVE examples as NEGATIVE is twice as costly as the other way around, you can make C 10 twice as high as C 01 .

For example, if you have two classes, POSITIVE and NEGATIVE, the cost matrix can look like that in Table 4-8.

Table 4-8. Example of a cost matrix

|                    | Actual NEGATIVE   | Actual POSITIVE   |
|--------------------|-------------------|-------------------|
| Predicted NEGATIVE | C (0, 0)= C 00    | C (1, 0)= C 10    |
| Predicted POSITIVE | C (0, 1)= C 01    | C (1, 1)= C 11    |

The  loss  caused  by  instance x of  class i will  become  the  weighted  average  of  all possible classifications of instance x .

<!-- formula-not-decoded -->

The  problem  with  this  loss  function  is  that  you  have  to  manually  define  the  cost matrix, which is different for different tasks at different scales.

Class-balanced loss. What might happen with a model trained on an imbalanced dataset is that it'll bias toward majority classes and make wrong predictions on minority classes.  What  if  we  punish  the  model  for  making  wrong  predictions  on  minority classes to correct this bias?

In its vanilla form, we can make the weight of each class inversely proportional to the number of samples in that class, so that the rarer classes have higher weights. In the following equation, N denotes the total number of training samples:

<!-- formula-not-decoded -->

The loss caused by instance x of class i will become as follows, with Loss( x , j ) being the  loss  when x is  classified  as  class j .  It  can  be  cross  entropy  or  any  other  loss function.

<!-- formula-not-decoded -->

A more sophisticated version of this loss can take into account the overlap among existing samples, such as class-balanced loss based on effective number of samples. 45

Focal loss. In  our  data,  some  examples  are  easier  to  classify  than  others,  and  our model  might  learn  to  classify  them  quickly.  We  want  to  incentivize  our  model  to focus on learning the samples it still has difficulty classifying. What if we adjust the loss  so  that  if  a  sample  has  a  lower  probability  of  being  right,  it'll  have  a  higher weight?  This  is  exactly  what  focal  loss  does. 46 The  equation  for  focal  loss  and  its performance compared to cross entropy loss is shown in Figure 4-11.

45 Yin Cui, Menglin Jia, Tsung-Yi Lin, Yang Song, and Serge Belongie, 'Class-Balanced Loss Based on Effective Number of Samples,' Proceedings of the Conference on Computer Vision and Pattern , 2019, https://oreil.ly/jCzGH .

46 Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and Piotr Dollár, 'Focal Loss for Dense Object Detection, ' arXiv , August 7, 2017, https://oreil.ly/Km2dF .

In practice, ensembles have shown to help with the class imbalance problem. 47  However, we don't include ensembling in this section because class imbalance isn't usually why ensembles are used. Ensemble techniques will be covered in Chapter 6.

Figure 4-11. The model trained with focal loss (FL) shows reduced loss values compared to the model trained with cross entropy loss (CE). Source: Adapted from an image by Lin et al.

![Image](output_content/DMLS_artifacts/image_000040_d70b61b475efe1fa42fb6d4ec5d80d535908b40787f04be27ec5aea4f77355bf.png)

## Data Augmentation

Data  augmentation  is  a  family  of  techniques  that  are  used  to  increase  the  amount of  training data. Traditionally, these techniques are used for tasks that have limited training data, such as in medical imaging. However, in the last few years, they have shown to be useful even when we have a lot of data-augmented data can make our models more robust to noise and even adversarial attacks.

Data augmentation has become a standard step in many computer vision tasks and is  finding  its  way  into  natural  language  processing  (NLP)  tasks.  The  techniques depend  heavily  on  the  data  format,  as  image  manipulation  is  different  from  text manipulation. In this section, we will cover three main types of data augmentation: simple  label-preserving  transformations;  perturbation,  which  is  a  term  for  'adding

47 Mikel Galar, Alberto Fernandez, Edurne Barrenechea, Humberto Bustince, and Francisco Herrera, ' A Review on Ensembles for the Class Imbalance Problem: Bagging-, Boosting-, and Hybrid-Based Approaches,' IEEE Transactions on Systems, Man, and Cybernetics, Part C (Applications and Reviews) 42, no. 4 (July 2012): 463-84, https://oreil.ly/1ND4g .

noises'; and data synthesis. In each type, we'll go over examples for both computer vision and NLP.

## Simple Label-Preserving Transformations

In computer vision, the simplest data augmentation technique is to randomly modify an image while preserving its label. You can modify the image by cropping, flipping, rotating, inverting (horizontally or vertically), erasing part of the image, and more. This makes sense because a rotated image of a dog is still a dog. Common ML frameworks like PyTorch, TensorFlow, and Keras all have support for image augmentation. According to Krizhevsky et al. in their legendary AlexNet paper, 'The transformed images  are  generated  in  Python  code  on  the  CPU  while  the  GPU  is  training  on the  previous  batch  of  images.  So  these  data  augmentation  schemes  are,  in  effect, computationally free. ' 48

In  NLP,  you  can  randomly  replace  a  word  with  a  similar  word,  assuming  that  this replacement wouldn't change the meaning or the sentiment of the sentence, as shown in  Table  4-9.  Similar  words  can  be  found  either  with  a  dictionary  of  synonymous words  or  by  finding  words  whose  embeddings  are  close  to  each  other  in  a  word embedding space.

Table 4-9. Three sentences generated from an original sentence

| Original sentence   | I'm so happy to see you.                                                       |
|---------------------|--------------------------------------------------------------------------------|
| Generated sentences | I'm so glad to see you. I'm so happy to see y'all . I'm very happy to see you. |

This type of data augmentation is a quick way to double or triple your training data.

## Perturbation

Perturbation is also a label-preserving operation, but because sometimes it's used to trick models into making wrong predictions, I thought it deserves its own section.

Neural networks, in general, are sensitive to noise. In the case of computer vision, this means that adding a small amount of noise to an image can cause a neural network to  misclassify  it.  Su  et  al.  showed  that  67.97%  of  the  natural  images  in  the  Kaggle CIFAR-10 test dataset and 16.04% of the ImageNet test images can be misclassified by changing just one pixel (see Figure 4-12). 49

48 Alex Krizhevsky, Ilya Sutskever, and Geoffrey E. Hinton, 'ImageNet Classification with Deep Convolutional Neural Networks, 2012, https://oreil.ly/aphzA .

49 Jiawei Su, Danilo Vasconcellos Vargas, and Sakurai Kouichi, 'One Pixel Attack for Fooling Deep Neural Networks,' IEEE Transactions on Evolutionary Computation 23, no. 5 (2019): 828-41, https://oreil.ly/LzN9D .

Figure 4-12. Changing one pixel can cause a neural network to make wrong predictions. The three models used are AllConv, NiN, and VGG. The original labels made by those models are above the labels made after one pixel was changed. Source: Su et al. 50

![Image](output_content/DMLS_artifacts/image_000041_e6a6e20feb6e910499ce07d35ecfc7b1e4bd2a1c2e55c158ab0be9eca2e39082.png)

50 Su et al., 'One Pixel Attack. '

Using  deceptive  data  to  trick  a  neural  network  into  making  wrong  predictions  is called adversarial attacks. Adding noise to samples is a common technique to create adversarial samples. The success of adversarial attacks is especially exaggerated as the resolution of images increases.

Adding noisy samples to training data can help models recognize the weak spots in their learned decision boundary and improve their performance. 51 Noisy samples can be created by either adding random noise or by a search strategy. Moosavi-Dezfooli et al. proposed an algorithm, called DeepFool, that finds the minimum possible noise injection  needed  to  cause  a  misclassification  with  high  confidence. 52 This  type  of augmentation is called adversarial augmentation. 53

Adversarial augmentation is less common in NLP (an image of a bear with randomly added  pixels  still  looks  like  a  bear,  but  adding  random  characters  to  a  random sentence  will  likely  render  it  gibberish),  but  perturbation  has  been  used  to  make models more robust. One of the most notable examples is BERT, where the model chooses 15% of all tokens in each sequence at random and chooses to replace 10% of the chosen tokens with random words. For example, given the sentence 'My dog is hairy, ' and the model randomly replacing 'hairy' with 'apple, ' the sentence becomes 'My dog is apple.' So 1.5% of all tokens might result in nonsensical meaning. Their ablation studies show that a small fraction of random replacement gives their model a small performance boost. 54

In Chapter 6, we'll go over how to use perturbation not just as a way to improve your model's performance, but also as a way to evaluate its performance.

## Data Synthesis

Since collecting data is expensive and slow, with many potential privacy concerns, it' d be a dream if we could sidestep it altogether and train our models with synthesized data.  Even  though  we're  still  far  from  being  able  to  synthesize  all  training  data,  it's possible to synthesize some training data to boost a model's performance.

51 Ian J. Goodfellow, Jonathon Shlens, and Christian Szegedy, 'Explaining and Harnessing Adversarial Examples, ' arXiv , March 20, 2015, https://oreil.ly/9v2No ; Ian J. Goodfellow, David Warde-Farley, Mehdi Mirza, Aaron Courville, and Yoshua Bengio, 'Maxout Networks, arXiv , February 18, 2013, https://oreil.ly/L8mch .

52 Seyed-Mohsen Moosavi-Dezfooli, Alhussein Fawzi, and Pascal Frossard, 'DeepFool: A Simple and Accurate Method to Fool Deep Neural Networks,' in Proceedings of IEEE Conference on Computer Vision and Pattern Recognition (CVPR) , 2016, https://oreil.ly/dYVL8 .

53 Takeru Miyato, Shin-ichi Maeda, Masanori Koyama, and Shin Ishii, 'Virtual Adversarial Training: A Regularization Method for Supervised and Semi-Supervised Learning,' IEEE Transactions on Pattern Analysis and Machine Intelligence , 2017, https://oreil.ly/MBQeu .

54 Devlin et al., 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. '

In NLP, templates can be a cheap way to bootstrap your model. One team I worked with used templates to bootstrap training data for their conversational AI (chatbot). A  template  might  look  like:  'Find  me  a  [CUISINE]  restaurant  within  [NUMBER] miles of [LOCATION]' (see Table 4-10). With lists of all possible cuisines, reasonable numbers  (you  would  probably  never  want  to  search  for  restaurants  beyond  1,000 miles), and locations (home, office, landmarks, exact addresses) for each city, you can generate thousands of training queries from a template.

Table 4-10. Three sentences generated from a template

| Template          | Find me a [CUISINE] restaurant within [NUMBER] miles of [LOCATION].                                                                                                                      |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Generated queries | Find me a Vietnamese restaurant within 2 miles of my office . Find me a Thai restaurant within 5 miles of my home . Find me a Mexican restaurant within 3 miles of Google headquarters . |

In computer vision, a straightforward way to synthesize new data is to combine existing  examples  with  discrete  labels  to  generate  continuous  labels.  Consider  a  task  of classifying images with two possible labels: DOG (encoded as 0) and CAT (encoded as 1). From example x 1 of label DOG and example x 2 of label CAT, you can generate x ' such as:

<!-- formula-not-decoded -->

The label of x '  is  a  combination  of  the  labels  of x 1 and x 2 : γ × 0 + 1 γ × 1.  This method is called mixup. The authors showed that mixup improves models' generalization,  reduces  their  memorization  of  corrupt  labels,  increases  their  robustness  to adversarial examples, and stabilizes the training of generative adversarial networks. 55

Using  neural  networks  to  synthesize  training  data  is  an  exciting  approach  that  is actively being researched but not yet popular in production. Sandfort et al. showed that  by  adding  images  generated  using  CycleGAN  to  their  original  training  data, they  were  able  to  improve  their  model's  performance  significantly  on  computed tomography (CT) segmentation tasks. 56

If you're interested in learning more about data augmentation for computer vision, ' A Survey on Image Data Augmentation for Deep Learning' (Shorten and Khoshgoftaar 2019) is a comprehensive review.

55 Hongyi Zhang, Moustapha Cisse, Yann N. Dauphin, and David Lopez-Paz, ' mixup : Beyond Empirical Risk Minimization,' ICLR 2018 , https://oreil.ly/lIM5E .

56 Veit Sandfort, Ke Yan, Perry J. Pickhardt, and Ronald M. Summers, 'Data Augmentation Using Generative Adversarial Networks (CycleGAN) to Improve Generalizability in CT Segmentation Tasks,' Scientific Reports 9, no. 1 (2019): 16884, https://oreil.ly/TDUwm .

## Summary

Training data still forms the foundation of modern ML algorithms. No matter how clever your algorithms might be, if your training data is bad, your algorithms won't be  able  to  perform  well.  It's  worth  it  to  invest  time  and  effort  to  curate  and  create training data that will enable your algorithms to learn something meaningful.

In  this  chapter,  we've  discussed  the  multiple  steps  to  create  training  data.  We  first covered different sampling methods, both nonprobability sampling and random sampling, that can help us sample the right data for our problem.

Most ML algorithms in use today are supervised ML algorithms, so obtaining labels is an integral part of creating training data. Many tasks, such as delivery time estimation or recommender systems, have natural labels. Natural labels are usually delayed, and the time it takes from when a prediction is served until when the feedback on it is provided  is  the  feedback  loop  length.  Tasks  with  natural  labels  are  fairly  common in the industry, which might mean that companies prefer to start on tasks that have natural labels over tasks without natural labels.

For tasks that don't have natural labels, companies tend to rely on human annotators to  annotate  their  data.  However,  hand  labeling  comes  with  many  drawbacks.  For example, hand labels can be expensive and slow. To combat the lack of hand labels, we  discussed  alternatives  including  weak  supervision,  semi-supervision,  transfer learning, and active learning.

ML algorithms work well in situations when the data distribution is more balanced, and  not  so  well  when  the  classes  are  heavily  imbalanced.  Unfortunately,  problems with  class  imbalance  are  the  norm  in  the  real  world.  In  the  following  section,  we discussed  why  class  imbalance  made  it  hard  for  ML  algorithms  to  learn.  We  also discussed  different  techniques  to  handle  class  imbalance,  from  choosing  the  right metrics to resampling data to modifying the loss function to encourage the model to pay attention to certain samples.

We ended the chapter with a discussion on data augmentation techniques that can be used to improve a model's performance and generalization for both computer vision and NLP tasks.

Once you have your training data, you will want to extract features from it to train your ML models, which we will cover in the next chapter.

## CHAPTER 5 Feature Engineering

In  2014,  the  paper  'Practical  Lessons  from  Predicting  Clicks  on  Ads  at  Facebook' claimed that having the right features is the most important thing in developing their ML models. Since then, many of the companies that I've worked with have discovered time and time again that once they have a workable model, having the right features tends  to  give  them  the  biggest  performance  boost  compared  to  clever  algorithmic techniques such as hyperparameter tuning. State-of-the-art model architectures can still perform poorly if they don't use a good set of features.

Due to its importance, a large part of many ML engineering and data science jobs is  to  come  up  with  new  useful  features.  In  this  chapter,  we  will  go  over  common techniques  and  important  considerations  with  respect  to  feature  engineering.  We will  dedicate  a  section  to  go  into  detail  about  a  subtle  yet  disastrous  problem  that has  derailed  many  ML  systems  in  production:  data  leakage  and  how  to  detect  and avoid it.

We  will  end  the  chapter  discussing  how  to  engineer  good  features,  taking  into account both the feature importance and feature generalization. Talking about feature engineering, some people might think of feature stores. Since feature stores are closer to  infrastructure  to  support  multiple  ML  applications,  we'll  cover  feature  stores  in Chapter 10.

## Learned Features Versus Engineered Features

When I cover this topic in class,  my  students  frequently  ask:  'Why  do  we  have  to worry about feature engineering? Doesn't deep learning promise us that we no longer have to engineer features?'

They  are  right.  The  promise  of  deep  learning  is  that  we  won't  have  to  handcraft features. For this reason, deep learning is sometimes called feature learning. 1 Many features  can  be  automatically  learned  and  extracted  by  algorithms.  However,  we're still  far  from the point where all features can be automated. This is not to mention that,  as  of  this  writing,  the  majority  of  ML  applications  in  production  aren't  deep learning. Let's go over an example to understand what features can be automatically extracted and what features still need to be handcrafted.

Imagine that you want to build a sentiment analysis classifier to classify whether a comment is spam or not. Before deep learning, when given a piece of text, you would have  to  manually  apply  classical  text  processing  techniques  such  as  lemmatization, expanding  contractions,  removing  punctuation,  and  lowercasing  everything.  After that, you might want to split your text into n-grams with n values of your choice.

For  those  unfamiliar,  an  n-gram  is  a  contiguous  sequence  of n items  from  a  given sample of text. The items can be phonemes, syllables, letters, or words. For example, given  the  post  'I  like  food, '  its  word-level  1-grams  are  ['I' ,  'like' ,  'food']  and  its word-level 2-grams are ['I like' , 'like food']. This sentence's set of n-gram features, if we want n to be 1 and 2, is: ['I' , 'like' , 'food' , 'I like' , 'like food'].

Figure 5-1 shows an example of classical text processing techniques you can use to handcraft n-gram features for your text.

1 Loris Nanni, Stefano Ghidoni, and Sheryl Brahnam, 'Handcrafted vs. Non-handcrafted Features for Computer Vision Classification, ' Pattern Recognition 71 (November 2017): 158-72, https://oreil.ly/CGfYQ ; Wikipedia, s.v. 'Feature learning, ' https://oreil.ly/fJmwN .

Figure 5-1. An example of techniques that you can use to handcraft n-gram features for your text

![Image](output_content/DMLS_artifacts/image_000042_47241d15407593b412c355133254335c40db9f71ecd177314f3a9e57dd31155d.png)

Once you've generated n-grams for your training data, you can create a vocabulary that  maps  each  n-gram  to  an  index.  Then  you  can  convert  each  post  into  a  vector based on its n-grams' indices. For example, if we have a vocabulary of seven n-grams as  shown  in  Table  5-1,  each  post  can  be  a  vector  of  seven  elements.  Each  element corresponds to the number of times the n-gram at that index appears in the post. 'I like food' will be encoded as the vector [1, 1, 0, 1, 1, 0, 1]. This vector can then be used as an input into an ML model.

Table 5-1. Example of a 1-gram and 2-gram vocabulary
