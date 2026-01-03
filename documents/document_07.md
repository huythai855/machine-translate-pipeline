
Because  the  performance  of  a  model  architecture  depends  heavily  on  the  context it' s  evaluated in-e.g., the task, the training data, the test data, the hyperparameters, etc.-it's extremely difficult to make claims that a model architecture is better than another architecture. The claim might be true in a context, but unlikely true for all possible contexts.

Evaluate good performance now versus good performance later. The best model now does not  always  mean  the  best  model  two  months  from  now.  For  example,  a  tree-based model  might  work  better  now  because  you  don't  have  a  ton  of  data  yet,  but  two months from now, you might be able to double your amount of training data, and your neural network might perform much better. 1

A simple way to estimate how your model's performance might change with more data  is  to  use  learning  curves.  A  learning  curve  of  a  model  is  a  plot  of  its  performance-e.g., training loss, training accuracy, validation accuracy-against the number  of  training  samples  it  uses,  as  shown  in  Figure  6-1.  The  learning  curve  won't help you estimate exactly how much performance gain you can get from having more

1 Andrew Ng has a great lecture where he explains that if a learning algorithm suffers from high bias, getting more training data by itself won't help much. Whereas if a learning algorithm suffers from high variance, getting more training data is likely to help.

training data, but it can give you a sense of whether you can expect any performance gain at all from more training data.

Figure 6-1. The learning curves of a naive Bayes model and an SVM model. Source: scikit-learn

![Image](output_content/DMLS_artifacts/image_000052_45aa2fad5c8e5727e6eaacc04958764b21c039b3b31d3d2a42816b0fa0cd714d.png)

A situation that I've encountered is when a team evaluates a simple neural network against a collaborative filtering model for making recommendations. When evaluating  both  models  offline,  the  collaborative  filtering  model  outperformed.  However, the  simple  neural  network  can  update  itself  with  each  incoming  example,  whereas the collaborative filtering has to look at all the data to update its underlying matrix. The  team  decided  to  deploy  both  the  collaborative  filtering  model  and  the  simple neural network. They used the collaborative filtering model to make predictions for users,  and  continually  trained  the  simple  neural  network  in  production  with  new, incoming data. After two weeks, the simple neural network was able to outperform the collaborative filtering model.

While  evaluating  models,  you  might  want  to  take  into  account  their  potential  for improvements  in  the  near  future,  and  how  easy/difficult  it  is  to  achieve  those improvements.

Evaluate trade-offs. There are many trade-offs you have to make when selecting models. Understanding what's more important in the performance of your ML system will help you choose the most suitable model.

One classic  example  of  trade-off  is  the  false  positives  and  false  negatives  trade-off. Reducing the number of false positives might increase the number of false negatives, and vice versa. In a task where false positives are more dangerous than false negatives, such as fingerprint unlocking (unauthorized people shouldn't be classified as authorized  and  given  access),  you  might  prefer  a  model  that  makes  fewer  false  positives. Similarly,  in  a  task  where  false  negatives  are  more  dangerous  than  false  positives, such as COVID-19 screening (patients with COVID-19 shouldn't be classified as no COVID-19), you might prefer a model that makes fewer false negatives.

Another example of trade-off is compute requirement and accuracy-a more complex  model  might  deliver  higher  accuracy  but  might  require  a  more  powerful machine, such as a GPU instead of a CPU, to generate predictions with acceptable inference latency. Many people also care about the interpretability and performance trade-off. A more complex model can give a better performance, but its results are less interpretable.

Understand your model's assumptions. The statistician George Box said in 1976 that 'all models are wrong, but some are useful.' The real world is intractably complex, and models can only approximate using assumptions. Every single model comes with its own assumptions. Understanding what assumptions a model makes and whether our data  satisfies  those  assumptions  can  help  you  evaluate  which  model  works  best  for your use case.

Following are some of the common assumptions. It's not meant to be an exhaustive list, but just a demonstration:

Prediction assumption

Every  model  that  aims  to  predict  an  output Y from  an  input X makes  the assumption that it's possible to predict Y based on X .

IID

Neural networks assume that the examples are independent and identically distributed, which means that all the examples are independently drawn from the same joint distribution.

Smoothness

Every supervised machine learning method assumes that there's a set of functions that can transform inputs into outputs such that similar inputs are transformed into similar outputs. If an input X produces an output Y , then an input close to X would produce an output proportionally close to Y .

Tractability

Let X be  the  input  and Z be  the  latent  representation  of X .  Every  generative model makes the assumption that it's tractable to compute the probability P ( Z | X ).

Boundaries

A linear classifier assumes that decision boundaries are linear.

Conditional independence

A naive Bayes classifier assumes that the attribute values are independent of each other given the class.

Normally distributed

Many statistical methods assume that data is normally distributed.

## Ensembles

When considering an ML solution to your problem, you might want to start with a  system that contains just one model (the process of selecting one model for your problem  was  discussed  earlier  in  the  chapter).  After  developing  one  single  model, you might think about how to continue improving its performance. One method that has consistently given a performance boost is to use an ensemble of multiple models instead of just an individual model to make predictions. Each model in the ensemble is  called  a base learner .  For  example, for the task of predicting whether an email is SPAM or NOT SPAM, you might have three different models. The final prediction for each email is the majority vote of all three models. So if at least two base learners output SPAM, the email will be classified as SPAM.

Twenty out of 22 winning solutions on Kaggle competitions in 2021, as of August 2021,  use  ensembles. 2 As  of  January  2022,  20  top  solutions  on  SQuAD  2.0,  the Stanford Question Answering Dataset, are ensembles, as shown in Figure 6-2.

Ensembling  methods  are  less  favored  in  production  because  ensembles  are  more complex to deploy and harder to maintain. However, they are still common for tasks where a small performance boost can lead to a huge financial gain, such as predicting click-through rate for ads.

2 I went through the winning solutions listed on Farid Rashidi's 'Kaggle Solutions' web page. One solution used 33 models (Giba, '1st Place-Winner Solution-Gilberto Titericz and Stanislav Semenov, ' Kaggle, https://oreil.ly/z5od8 ).

Figure 6-2. As of January 2022, the top 20 solutions on SQuAD 2.0 are all ensembles

![Image](output_content/DMLS_artifacts/image_000053_4fa263f3370da1577a09ac780888d1d328361a76761cc8bdf3020901ccf64b37.png)

We'll go over an example to give you the intuition of why ensembling works. Imagine you  have  three  email  spam  classifiers,  each  with  an  accuracy  of  70%.  Assuming that each classifier has an equal probability of making a correct prediction for each email, and that these three classifiers are not correlated, we'll show that by taking the majority vote of these three classifiers, we can get an accuracy of 78.4%.

For each email, each classifier has a 70% chance of being correct. The ensemble will be correct if at least two classifiers are correct. Table 6-1 shows the probabilities of different possible outcomes of the ensemble given an email. This ensemble will have an accuracy of 0.343 + 0.441 = 0.784, or 78.4%.

Table 6-1. Possible outcomes of the ensemble that takes the majority vote from three classifiers

| Outputs of three models   | Probability                  | Ensemble's output   |
|---------------------------|------------------------------|---------------------|
| All three are correct     | 0.7 * 0.7 * 0.7 =0.343       | Correct             |
| Only two are correct      | (0.7 * 0.7 * 0.3) * 3 =0.441 | Correct             |
| Only one is correct       | (0.3 * 0.3 * 0.7) * 3 =0.189 | Wrong               |
| None are correct          | 0.3 * 0.3 * 0.3 =0.027       | Wrong               |

This  calculation  only  holds  if  the  classifiers  in  an  ensemble  are  uncorrelated.  If  all classifiers  are  perfectly  correlated-all  three  of  them  make  the  same  prediction  for every email-the ensemble will have the same accuracy as each individual classifier. When creating  an  ensemble,  the  less  correlation  there  is  among  base  learners,  the better the ensemble will be. Therefore, it's common to choose very different types of models for an ensemble. For example, you might create an ensemble that consists of one transformer model, one recurrent neural network, and one gradient-boosted tree.

There  are  three  ways  to  create  an  ensemble:  bagging,  boosting,  and  stacking.  In addition to helping boost performance, according to several survey papers, ensemble methods such as boosting and bagging, together with resampling, have shown to help with imbalanced datasets. 3 We'll  go  over  each  of  these  three  methods,  starting  with bagging.

## Bagging

Bagging,  shortened  from bootstrap  aggregating ,  is  designed  to  improve  both  the training  stability  and  accuracy  of  ML  algorithms. 4 It  reduces  variance  and  helps  to avoid overfitting.

Given a dataset, instead of training one classifier on the entire dataset, you sample with replacement to create different datasets, called bootstraps, and train a classification  or  regression  model  on  each  of  these  bootstraps.  Sampling  with  replacement ensures that each bootstrap is created independently from its peers. Figure 6-3 shows an illustration of bagging.

3 Mikel Galar, Alberto Fernandez, Edurne Barrenechea, Humberto Bustince, and Francisco Herrera, ' A Review on Ensembles for the Class Imbalance Problem: Bagging-, Boosting-, and Hybrid-Based Approaches,' IEEE Transactions on Systems, Man, and Cybernetics, Part C (Applications and Reviews) 42, no. 4 (July 2012): 46384, https://oreil.ly/ZBlgE ; G. Rekha, Amit Kumar Tyagi, and V . Krishna Reddy, 'Solving Class Imbalance Problem Using Bagging, Boosting Techniques, With and Without Using Noise Filtering Method,' International Journal of Hybrid Intelligent Systems 15, no. 2 (January 2019): 67-76, https://oreil.ly/hchzU .

4 Training stability here means less fluctuation in the training loss.

Figure 6-3. Bagging illustration. Source: Adapted from an image by Sirakorn

![Image](output_content/DMLS_artifacts/image_000054_8230a2d3f0b161dd29fc10bb5cac9a39d275c3c826aa4df1035052bcce23192d.png)

If the problem is classification, the final prediction is decided by the majority vote of all models. For example, if 10 classifiers vote SPAM and 6 models vote NOT SPAM, the final prediction is SPAM.

If  the  problem  is  regression,  the  final  prediction  is  the  average  of  all  models' predictions.

Bagging generally improves unstable methods, such as neural networks, classification and regression trees, and subset selection in linear regression. However, it can mildly degrade the performance of stable methods such as k -nearest neighbors. 5

A random forest is an example of bagging. A random forest is a collection of decision trees constructed by both bagging and feature randomness, where each tree can pick only from a random subset of features to use.

## Boosting

Boosting is a family of iterative  ensemble  algorithms  that  convert  weak  learners  to strong ones. Each learner in this ensemble is trained on the same set of samples, but the samples are weighted differently among iterations. As a result, future weak learners focus more on the examples that previous weak learners misclassified. Figure 6-4 shows an illustration of boosting, which involves the steps that follow.

5 Leo Breiman, 'Bagging Predictors,' Machine Learning 24 (1996): 123-40, https://oreil.ly/adzJu .

|

Figure 6-4. Boosting illustration. Source: Adapted from an image by Sirakorn

![Image](output_content/DMLS_artifacts/image_000055_c1a37437aaa6d8b0b7e80e8c3aec3ad13ddb424b3e795dedbff1418d49cd2154.png)

1. You start by training the first weak classifier on the original dataset.
2. Samples are reweighted based on how well the first classifier classifies them, e.g., misclassified samples are given higher weight.
3. Train the second classifier on this reweighted dataset. Your ensemble now consists of the first and the second classifiers.
4. Samples are weighted based on how well the ensemble classifies them.
5. Train the third classifier on this reweighted dataset. Add the third classifier to the ensemble.
6. Repeat for as many iterations as needed.
7. Form the final strong classifier as a weighted combination of the existing classifiers-classifiers with smaller training errors have higher weights.

An example of a boosting algorithm is a gradient boosting machine (GBM), which produces a prediction model typically from weak decision trees. It builds the model in  a  stage-wise  fashion  like  other  boosting  methods  do,  and  it  generalizes  them  by allowing optimization of an arbitrary differentiable loss function.

XGBoost, a variant of GBM, used to be the algorithm of choice for many winning teams of ML competitions. 6 It' s been used in a wide range of tasks from classification, ranking,  to  the  discovery  of  the  Higgs  Boson. 7 However,  many  teams  have  been opting for LightGBM, a distributed gradient boosting framework that allows parallel learning, which generally allows faster training on large datasets.

## Stacking

Stacking means that you train base learners from the training data then create a metalearner that combines the outputs of the base learners to output final predictions, as shown in Figure 6-5. The meta-learner can be as simple as a heuristic: you take the majority vote (for classification tasks) or the average vote (for regression tasks) from all  base  learners.  It  can  be  another  model,  such  as  a  logistic  regression  model  or  a linear regression model.

Figure 6-5. A visualization of a stacked ensemble from three base learners

![Image](output_content/DMLS_artifacts/image_000056_97aebaae6868cab4077c0005516fd58eb278ba6506a1a9b9bed60d0e48c11f58.png)

For more great advice on how to create an ensemble, refer to the awesome ensemble guide by one of Kaggle's legendary teams, MLWave.

6 'Machine Learning Challenge Winning Solutions,' https://oreil.ly/YjS8d .

7 Tianqi Chen and Tong He, 'Higgs Boson Discovery with Boosted Trees,' Proceedings of Machine Learning Research 42 (2015): 69-80, https://oreil.ly/ysBYO .

## Experiment Tracking and Versioning

During  the  model  development  process,  you  often  have  to  experiment  with  many architectures  and  many  different  models  to  choose  the  best  one  for  your  problem. Some models might seem similar to each other and differ in only one hyperparameter-such  as  one  model  using  a  learning  rate  of  0.003  and  another  model  using a  learning  rate  of  0.002-and  yet  their  performances  are  dramatically  different.  It's important to keep track of all the definitions needed to re-create an experiment and its relevant artifacts. An artifact is a file generated during an experiment-examples of  artifacts  can  be  files  that  show  the  loss  curve,  evaluation  loss  graph,  logs,  or intermediate  results  of  a  model  throughout  a  training  process.  This  enables  you to  compare  different  experiments  and  choose  the  one  best  suited  for  your  needs. Comparing different experiments can also help you understand how small changes affect your model's performance, which, in turn, gives you more visibility into how your model works.

The process of tracking the progress and results of an experiment is called experiment tracking. The process of logging all the details of an experiment for the purpose of  possibly  recreating  it  later  or  comparing  it  with  other  experiments  is  called  versioning. These two go hand in hand with each other. Many tools originally set out to be experiment tracking tools, such as MLflow and Weights &amp; Biases, have grown to incorporate versioning. Many tools originally set out to be versioning tools, such as DVC, have also incorporated experiment tracking.

## Experiment tracking

A  large  part  of  training  an  ML  model  is  babysitting  the  learning  processes.  Many problems can arise during the training process, including loss not decreasing, overfitting,  underfitting,  fluctuating  weight  values,  dead  neurons,  and  running  out  of memory. It's  important  to  track  what's  going  on  during  training  not  only  to  detect and address these issues but also to evaluate whether your model is learning anything useful.

When I just started getting into ML, all I was told to track was loss and speed. Fastforward several years, and people are tracking so many things that their experiment tracking boards look both beautiful and terrifying at the same time. Following is just a short list of things you might want to consider tracking for each experiment during its training process:

- The loss curve corresponding to the train split and each of the eval splits.
- The model performance metrics that you care about on all nontest splits, such as accuracy, F1, perplexity.
- The log of corresponding sample, prediction, and ground truth label . This comes in handy for ad hoc analytics and sanity check.

- The speed of your model, evaluated by the number of steps per second or, if your data is text, the number of tokens processed per second.
- System  performance  metrics such  as  memory  usage  and  CPU/GPU  utilization. They're important to identify bottlenecks and avoid wasting system resources.
- The values over time of any parameter and hyperparameter whose changes can affect your model's performance, such as the learning rate if you use a learning rate  schedule;  gradient  norms (both globally and per layer), especially if you're clipping your gradient norms; and weight norm, especially if you're doing weight decay.

In  theory,  it's  not  a  bad  idea  to  track  everything  you  can.  Most  of  the  time,  you probably don't need to look at most of them. But when something does happen, one or more of them might give you clues to understand and/or debug your model. In general, tracking gives you observability into the state of your model. 8 However, in practice, due to the limitations of tooling today, it can be overwhelming to track too many things, and tracking less important things can distract you from tracking what is really important.

Experiment  tracking  enables  comparison  across  experiments.  By  observing  how  a certain  change  in  a  component  affects  the  model's  performance,  you  gain  some understanding into what that component does.

A simple way to track  your  experiments  is  to  automatically  make  copies  of  all  the code files needed for an experiment and log all outputs with their timestamps. 9 Using third-party  experiment  tracking  tools,  however,  can  give  you  nice  dashboards  and allow you to share your experiments with your coworkers.

## Versioning

Imagine  this  scenario.  You  and  your  team  spent  the  last  few  weeks  tweaking  your model, and one of the runs finally showed promising results. You wanted to use it for more extensive tests, so you tried to replicate it using the set of hyperparameters you'd noted down somewhere, only to find out that the results weren't quite the same. You remembered that you'd made some changes to the code between that run and the next, so you tried your best to undo the changes from memory because your reckless past self had decided that the change was too minimal to be committed. But you still couldn't replicate the promising result because there are just too many possible ways to make changes.

8 We'll cover observability in Chapter 8.

9 I'm still waiting for an experiment tracking tool that integrates with Git commits and DVC commits.

This problem could have been avoided if you versioned your ML experiments. ML systems are part code, part data, so you need to not only version your code but your data  as  well.  Code  versioning  has  more  or  less  become  a  standard  in  the  industry. However,  at  this  point,  data  versioning  is  like  flossing.  Everyone  agrees  it's  a  good thing to do, but few do it.

There  are  a  few  reasons  why  data  versioning  is  challenging.  One  reason  is  that because  data  is  often  much  larger  than  code,  we  can't  use  the  same  strategy  that people usually use to version code to version data.

For example, code versioning is done by keeping track of all the changes made to a codebase. A change is known as a diff, short for difference. Each change is measured by  line-by-line  comparison.  A  line  of  code  is  usually  short  enough  for  line-by-line comparison to make sense. However, a line of your data, especially if it's stored in a binary format, can be indefinitely long. Saying that this line of 1,000,000 characters is different from the other line of 1,000,000 characters isn't going to be that helpful.

Code versioning tools allow users to revert to a previous version of the codebase by keeping  copies  of  all  the  old  files.  However,  a  dataset  used  might  be  so  large  that duplicating it multiple times might be unfeasible.

Code versioning tools allow for multiple people to work on the same codebase at the same time by duplicating the codebase on each person's local machine. However, a dataset might not fit into a local machine.

Second, there's still confusion in what exactly constitutes a diff when we version data. Would diffs  mean  changes  in  the  content  of  any  file  in  your  data  repository,  only when a file is removed or added, or when the checksum of the whole repository has changed?

As of 2021, data versioning tools like DVC only register a diff if the checksum of the total directory has changed and if a file is removed or added.

Another  confusion  is  in  how  to  resolve  merge  conflicts:  if  developer  1  uses  data version X to train model A and developer 2 uses data version Y to train model B, it doesn't make sense to merge data versions X and Y to create Z, since there's no model corresponding with Z.

Third, if you use user data to train your model, regulations like General Data Protection Regulation (GDPR) might make versioning this data complicated. For example, regulations  might  mandate that  you  delete  user  data  if  requested,  making  it  legally impossible to recover older versions of your data.

Aggressive  experiment  tracking  and  versioning  helps  with  reproducibility,  but it  doesn't  ensure  reproducibility.  The  frameworks  and  hardware  you  use  might

introduce nondeterminism to your experiment results, 10 making it impossible to replicate the result of an experiment without knowing everything about the environment your experiment runs in.

The  way  we  have  to  run  so  many  experiments  right  now  to  find  the  best  possible model is the result of us treating ML as a black box. Because we can't predict which configuration  will  work  best,  we  have  to  experiment  with  multiple  configurations. However,  I  hope  that  as  the  field  progresses,  we'll  gain  more  understanding  into different models and can reason about what model will work best instead of running hundreds or thousands of experiments.

## Debugging ML Models

Debugging is an inherent part of developing any piece of software. ML models aren't an exception. Debugging is never fun, and debugging ML models can be especially frustrating for the following three reasons.

First,  ML  models  fail  silently,  a  topic  we'll  cover  in  depth  in  Chapter  8.  The  code compiles.  The  loss  decreases  as  it  should.  The  correct  functions  are  called.  The predictions are made, but the predictions are wrong. The developers don't notice the errors. And worse, users don't either and use the predictions as if the application was functioning as it should.

Second,  even  when  you  think  you've  found  the  bug,  it  can  be  frustratingly  slow to  validate  whether the bug has been fixed. When debugging a traditional software program, you might be able to make changes to the buggy code and see the result immediately.  However,  when  making  changes  to  an  ML  model,  you  might  have  to retrain the model and wait until it converges to see whether the bug is fixed, which can take hours. In some cases, you can't even be sure whether the bugs are fixed until the model is deployed to the users.

Third,  debugging  ML  models  is  hard  because  of  their  cross-functional  complexity. There are many components in an ML system: data, labels, features, ML algorithms, code,  infrastructure,  etc.  These  different  components  might  be  owned  by  different teams.  For  example,  data  is  managed  by  data  engineers,  labels  by  subject  matter experts,  ML  algorithms  by  data  scientists,  and  infrastructure  by  ML  engineers  or the  ML  platform  team.  When  an  error  occurs,  it  could  be  because  of  any  of  these components or a combination of them, making it hard to know where to look or who should be looking into it.

10 Notable examples include atomic operations in CUDA where nondeterministic orders of operations lead to different floating point rounding errors between runs.

Here are some of the things that might cause an ML model to fail:

## Theoretical constraints

As discussed previously, each model comes with its own assumptions about the data and the features it uses. A model might fail because the data it learns from doesn't conform to its assumptions. For example, you use a linear model for the data whose decision boundaries aren't linear.

## Poor implementation of model

The model might be a good fit for the data, but the bugs are in the implementation  of  the  model.  For  example,  if  you  use  PyTorch,  you  might  have  forgotten to  stop  gradient  updates  during  evaluation  when  you  should.  The  more  components  a  model  has,  the  more  things  that  can  go  wrong,  and  the  harder  it is  to  figure  out  which  goes  wrong.  However,  with  models  being  increasingly commoditized and more and more companies using off-the-shelf models, this is becoming less of a problem.

## Poor choice of hyperparameters

With the same model, one set of hyperparameters can give you the state-of-theart  result  but  another  set  of  hyperparameters  might  cause  the  model  to  never converge.  The  model  is  a  great  fit  for  your  data,  and  its  implementation  is correct, but a poor set of hyperparameters might render your model useless.

Data problems

There are many things that could go wrong in data collection and preprocessing that  might  cause  your  models  to  perform  poorly,  such  as  data  samples  and labels being incorrectly paired, noisy labels, features normalized using outdated statistics, and more.

## Poor choice of features

There might be many possible features for your models to learn from. Too many features  might  cause  your  models  to  overfit  to  the  training  data  or  cause  data leakage.  Too  few  features  might  lack  predictive  power  to  allow  your  models  to make good predictions.

Debugging should be both preventive and curative. You should have healthy practices to  minimize  the  opportunities  for  bugs  to  proliferate  as  well  as  a  procedure  for detecting,  locating,  and  fixing  bugs.  Having  the  discipline  to  follow  both  the  best practices  and  the  debugging  procedure is  crucial  in  developing,  implementing,  and deploying ML models.

There  is,  unfortunately,  still  no  scientific  approach  to  debugging  in  ML.  However, there  have  been  a  number  of  tried-and-true  debugging  techniques  published  by experienced ML engineers and researchers. The following are three of them. Readers interested in learning more might want to check out Andrej Karpathy's awesome post ' A Recipe for Training Neural Networks'.

Start simple and gradually add more components

Start  with  the  simplest  model  and  then  slowly  add  more  components  to  see  if it helps or hurts the performance. For example, if you want to build a recurrent neural  network  (RNN),  start  with  just  one  level  of  RNN  cell  before  stacking multiple together or adding more regularization. If you want to use a BERT-like model (Devlin et al. 2018), which uses both a masked language model (MLM) and next sentence prediction (NSP) loss, you might want to use only the MLM loss before adding NSP loss.

Currently, many people start out by cloning an open source implementation of a state-of-the-art model and plugging in their own data. On the off-chance that it works, it's great. But if it doesn't, it's very hard to debug the system because the problem could have been caused by any of the many components in the model.

Overfit a single batch

After  you  have  a  simple  implementation  of  your  model,  try  to  overfit  a  small amount of training data and run evaluation on the same data to make sure that it  gets  to  the  smallest  possible  loss.  If  it's  for  image  recognition,  overfit  on  10 images  and  see  if  you  can  get  the  accuracy  to  be  100%,  or  if  it's  for  machine translation, overfit on 100 sentence pairs and see if you can get to a BLEU score of near 100. If it can't overfit a small amount of data, there might be something wrong with your implementation.

Set a random seed

There  are  so  many  factors  that  contribute  to  the  randomness  of  your  model: weight initialization, dropout, data shuffling, etc. Randomness makes it hard to compare results across different experiments-you have no idea if the change in performance is due to a change in the model or a different random seed. Setting a random seed ensures consistency between different runs. It also allows you to reproduce errors and other people to reproduce your results.

## Distributed Training

As models are getting bigger and more resource-intensive, companies care a lot more about training at scale. 11 Expertise in scalability is hard to acquire because it requires having regular access to massive compute resources. Scalability is a topic that merits a series of books. This section covers some notable issues to highlight the challenges of doing ML at scale and provide a scaffold to help you plan the resources for your project accordingly.

It' s  common to train a model using data that doesn't fit into memory. It's especially common when dealing with medical data such as CT scans or genome sequences. It can also happen with text data if you work for teams that train large language models (cue OpenAI, Google, NVIDIA, Cohere).

When  your  data  doesn't  fit  into  memory,  your  algorithms  for  preprocessing  (e.g., zero-centering, normalizing, whitening), shuffling, and batching data will need to run out of core and in parallel. 12 When a sample of your data is large, e.g., one machine can handle a few samples at a time, you might only be able to work with a small batch size, which leads to instability for gradient descent-based optimization.

In  some cases, a data sample is so large it can't even fit into memory and you will have  to  use  something  like  gradient  checkpointing,  a  technique  that  leverages  the memory footprint and compute trade-off to make your system do more computation with  less  memory.  According  to  the  authors  of  the  open  source  package  gradientcheckpointing,  'For  feed-forward  models  we  were  able  to  fit  more  than  10x  larger models onto our GPU, at only a 20% increase in computation time.' 13 Even when a sample fits into memory, using checkpointing can allow you to fit more samples into a batch, which might allow you to train your model faster.

## Data parallelism

It' s  now  the  norm  to  train  ML  models  on  multiple  machines.  The  most  common parallelization  method  supported  by  modern  ML  frameworks  is  data  parallelism: you  split  your  data  on  multiple  machines,  train  your  model  on  all  of  them,  and accumulate gradients. This gives rise to a couple of issues.

11 For products that serve a large number of users, you also have to care about scalability in serving a model, which is outside of the scope of an ML project so not covered in this book.

12 According to Wikipedia, 'Out-of-core algorithms are algorithms that are designed to process data that are too large to fit into a computer's main memory at once' (s.v. 'External memory algorithm, ' https://oreil.ly/apv5m ).

13 Tim Salimans, Yaroslav Bulatov, and contributors, gradient-checkpointing repository, 2017, https://oreil.ly/GTUgC .

A challenging problem is how to accurately and effectively accumulate gradients from different machines. As each machine produces its own gradient, if your model waits for  all  of  them  to  finish  a  run-synchronous  stochastic  gradient  descent  (SGD)stragglers  will  cause  the  entire  system  to  slow  down,  wasting  time  and  resources. 14 The straggler problem grows with the number of machines, as the more workers, the more likely  that  at  least  one  worker  will  run  unusually  slowly  in  a  given  iteration. However, there have been many algorithms that effectively address this problem. 15

If your model updates the weight using the gradient from each machine separatelyasynchronous SGD-gradient staleness might become a problem because the gradients from one machine have caused the weights to change before the gradients from another machine have come in. 16

The  difference  between  synchronous  SGD  and  asynchronous  SGD  is  illustrated  in Figure 6-6.

Figure 6-6. Synchronous SGD versus asynchronous SGD for data parallelism. Source: Adapted from an image by Jim Dowling 17

![Image](output_content/DMLS_artifacts/image_000057_359c159e41f82646a969f5b3726bc98e1589c968c43686b049eb0f9c84af4446.png)

14 Dipankar Das, Sasikanth Avancha, Dheevatsa Mudigere, Karthikeyan Vaidynathan, Srinivas Sridharan, Dhiraj Kalamkar, Bharat Kaul, and Pradeep Dubey, 'Distributed Deep Learning Using Synchronous Stochastic Gradient Descent,' arXiv , February 22, 2016, https://oreil.ly/ma8Y6 .

15 Jianmin Chen, Xinghao Pan, Rajat Monga, Samy Bengio, and Rafal Jozefowicz, 'Revisiting Distributed Synchronous SGD,' ICLR 2017, https://oreil.ly/dzVZ5 ; Matei Zaharia, Andy Konwinski, Anthony D. Joseph, Randy Katz, and Ion Stoica, 'Improving MapReduce Performance in Heterogeneous Environments,' 8th USENIX Symposium on Operating Systems Design and Implementation, https://oreil.ly/FWswd ; Aaron Harlap, Henggang Cui, Wei Dai, Jinliang Wei, Gregory R. Ganger, Phillip B. Gibbons, Garth A. Gibson, and Eric P. Xing, ' Addressing the Straggler Problem for Iterative Convergent Parallel ML ' (SoCC '16, Santa Clara, CA, October 5-7, 2016), https://oreil.ly/wZgOO .

16 Jeffrey Dean, Greg Corrado, Rajat Monga, Kai Chen, Matthieu Devin, Mark Mao, Marc'aurelio Ranzato, et al., 'Large Scale Distributed Deep Networks,' NIPS 2012, https://oreil.ly/EWPun .

17 Jim Dowling, 'Distributed TensorFlow,' O'Reilly Media, December 19, 2017, https://oreil.ly/VYlOP .

In theory, asynchronous SGD converges but requires more steps than synchronous SGD. However, in practice,  when  the  number  of  weights  is  large,  gradient  updates tend  to  be  sparse,  meaning  most  gradient  updates  only  modify  small  fractions  of the parameters, and it's less likely that two gradient updates from different machines will modify the same weights. When gradient updates are sparse, gradient staleness becomes less of a problem and the model converges similarly for both synchronous and asynchronous SGD. 18

Another problem is that spreading your model on multiple machines can cause your batch  size  to  be  very  big.  If  a  machine  processes  a  batch  size  of  1,000,  then  1,000 machines  process  a  batch  size  of  1M  (OpenAI's  GPT-3  175B  uses  a  batch  size  of 3.2M in 2020). 19 To oversimplify the calculation, if training an epoch on a machine takes 1M steps, training on 1,000 machines might take only 1,000 steps. An intuitive approach is to scale up the learning rate to account for more learning at each step, but we also can't make the learning rate too big as it will lead to unstable convergence. In practice, increasing the batch size past a certain point yields diminishing returns. 20

Last but not least, with the same model setup, the main worker sometimes uses a lot more resources than other workers. If that's the case, to make the most use out of all machines, you need to figure out a way to balance out the workload among them. The easiest way, but not the most effective way, is to use a smaller batch size on the main worker and a larger batch size on other workers.

## Model parallelism

With data parallelism, each worker has its own copy of the whole model and does all  the  computation necessary for its copy of the model. Model parallelism is when different  components  of  your  model  are  trained  on  different  machines,  as  shown in  Figure  6-7.  For  example,  machine  0  handles  the  computation  for  the  first  two layers while machine 1 handles the next two layers, or some machines can handle the forward pass while several others handle the backward pass.

18 Feng Niu, Benjamin Recht, Christopher Ré, and Stephen J. Wright, 'Hogwild!: A Lock-Free Approach to Parallelizing Stochastic Gradient Descent, ' 2011, https://oreil.ly/sAEbv .

19 Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, et al., 'Language Models Are Few-Shot Learners, ' arXiv , May 28, 2020, https://oreil.ly/qjg2S .

20 Sam McCandlish, Jared Kaplan, Dario Amodei, and OpenAI Dota Team, ' An Empirical Model of LargeBatch Training, ' arXiv , December 14, 2018, https://oreil.ly/mcjbV ; Christopher J. Shallue, Jaehoon Lee, Joseph Antognini, Jascha Sohl-Dickstein, Roy Frostig, and George E. Dahl, 'Measuring the Effects of Data Parallelism on Neural Network Training,' Journal of Machine Learning Research 20 (2019): 1-49, https://oreil.ly/YAEOM .

Figure 6-7. Data parallelism and model parallelism. Source: Adapted from an image by Jure Leskovec 21

![Image](output_content/DMLS_artifacts/image_000058_22a24afbd93e23cfb5ee1b0724d3b6c56e5a73e689d2290e1bb2fa55bb2b40eb.png)

Model parallelism can be misleading because in some cases parallelism doesn't mean that different parts of the model in different machines are executed in parallel. For example, if your model is a massive matrix and the matrix is split into two halves on two machines, then these two halves might be executed in parallel. However, if your model is a neural network and you put the first layer on machine 1 and the second layer on machine 2, and layer 2 needs outputs from layer 1 to execute, then machine 2 has to wait for machine 1 to finish first to run.

Pipeline  parallelism is  a  clever  technique  to  make  different  components  of  a  model on  different  machines  run  more  in  parallel.  There  are  multiple  variants  to  this, but  the  key  idea  is  to  break  the  computation  of  each  machine  into  multiple  parts. When machine 1 finishes the first part of its computation, it passes the result onto machine 2, then continues to the second part, and so on. Machine 2 now can execute its  computation  on  the  first  part  while  machine  1  executes  its  computation  on  the second part.

21 Jure Leskovec, Mining Massive Datasets course, Stanford, lecture 13, 2020, https://oreil.ly/gZcja .

To  make  this  concrete,  consider  you  have  four  different  machines  and  the  first, second,  third,  and  fourth  layers  are  on  machine  1,  2,  3,  and  4  respectively.  With pipeline  parallelism,  each  mini-batch  is  broken  into  four  micro-batches.  Machine 1  computes  the  first  layer  on  the  first  micro-batch,  then  machine  2  computes  the second layer on machine 1's results while machine 1 computes the first layer on the second micro-batch, and so on. Figure 6-8 shows what pipeline parallelism looks like on four machines; each machine runs both the forward pass and the backward pass for one component of a neural network.

Figure 6-8. Pipeline parallelism for a neural network on four machines; each machine runs both the forward pass (F) and the backward pass (B) for one component of the neural network. Source: Adapted from an image by Huang et al. 22

![Image](output_content/DMLS_artifacts/image_000059_54d25fbb6b720fc1c234824473a00c198c25f67fd5ad36256a46965b02f3d1ce.png)

Model  parallelism  and  data  parallelism  aren't  mutually  exclusive.  Many  companies use both methods for better utilization of their hardware, even though the setup to use both methods can require significant engineering effort.

## AutoML

There's a joke that a good ML researcher is someone who will automate themselves out of job, designing an AI algorithm intelligent enough to design itself. It was funny until the TensorFlow Dev Summit 2018, where Jeff Dean took the stage and declared that Google intended on replacing ML expertise with 100 times more computational power, introducing AutoML to the excitement and horror of the community. Instead of paying a group of 100 ML researchers/engineers to fiddle with various models and eventually  select  a  suboptimal  one,  why  not  use  that  money  on  compute  to  search for  the  optimal  model?  A  screenshot  from  the  recording  of  the  event  is  shown  in Figure 6-9.

22 Yanping Huang, Youlong Cheng, Ankur Bapna, Orhan Firat, Mia Xu Chen, Dehao Chen, HyoukJoong Lee, et al., 'GPipe: Easy Scaling with Micro-Batch Pipeline Parallelism, ' arXiv , July 25, 2019, https://oreil.ly/wehkx .

Figure 6-9. Jeff Dean unveiling Google's AutoML at TensorFlow Dev Summit 2018

![Image](output_content/DMLS_artifacts/image_000060_9e66f8980c8ca6fa7202e33ae25ade8a56119e06b40347ed65ddcb13b56706da.png)

## Soft AutoML: Hyperparameter tuning

AutoML refers  to  automating  the  process  of  finding  ML  algorithms  to  solve  realworld problems. One mild form, and the most popular form, of AutoML in production  is  hyperparameter  tuning.  A  hyperparameter  is  a  parameter  supplied  by  users whose  value  is  used  to  control  the  learning  process,  e.g.,  learning  rate,  batch  size, number of hidden layers, number of hidden units, dropout probability, β 1 and β 2 in Adam optimizer, etc.  Even  quantization-e.g.,  whether  to  use  32  bits,  16  bits,  or  8 bits to represent a number or a mixture of these representations-can be considered a hyperparameter to tune. 23

With different sets of hyperparameters, the same model can give drastically different performances on the same dataset. Melis et al. showed in their 2018 paper 'On the State of the Art of Evaluation in Neural Language Models' that weaker models with well-tuned  hyperparameters  can  outperform  stronger,  fancier  models.  The  goal  of hyperparameter  tuning  is  to  find  the  optimal  set  of  hyperparameters  for  a  given model within a search space-the performance of each set evaluated on a validation set.

23 We'll cover quantization in Chapter 7.

Despite knowing its importance, many still ignore systematic approaches to hyperparameter  tuning  in  favor  of  a  manual,  gut-feeling  approach.  The  most  popular  is arguably graduate student descent (GSD), a technique in which a graduate student fiddles around with the hyperparameters until the model works. 24

However, more and more people are adopting hyperparameter tuning as part of their standard  pipelines.  Popular  ML  frameworks  either  come  with  built-in  utilities  or have third-party utilities for hyperparameter tuning-for example, scikit-learn with auto-sklearn, 25 TensorFlow with Keras Tuner, and Ray with Tune. Popular methods for hyperparameter tuning include random search, 26 grid search, and Bayesian optimization. 27 The book AutoML: Methods, Systems, Challenges by the AutoML group at the University of Freiburg dedicates its first chapter (which you can read online for free) to hyperparameter optimization.

When tuning hyperparameters, keep in mind that a model's performance might be more  sensitive  to  the  change  in  one  hyperparameter  than  another,  and  therefore sensitive hyperparameters should be more carefully tuned.

![Image](output_content/DMLS_artifacts/image_000061_ab7bb69a332cc858c04f0aeeb9fe39b76af07ad29f116626e7fa2e56bc9074b0.png)

It' s  crucial  to  never  use  your  test  split  to  tune  hyperparameters. Choose the best set  of  hyperparameters  for  a  model  based  on  its performance  on  a  validation  split,  then  report  the  model's  final performance  on  the  test  split.  If  you  use  your  test  split  to  tune hyperparameters, you risk overfitting your model to the test split.

## Hard AutoML: Architecture search and learned optimizer

Some teams take hyperparameter tuning to the next level: what if we treat other components of a model or the entire model as hyperparameters. The size of a convolution layer  or  whether  or  not  to  have  a  skip  layer  can  be  considered  a  hyperparameter. Instead  of  manually  putting  a  pooling  layer  after  a  convolutional  layer  or  ReLu (rectified linear unit) after linear, you give your algorithm these building blocks and let it figure out how to combine them. This area of research is known as architectural

24 GSD is a well-documented technique. See 'How Do People Come Up With All These Crazy Deep Learning Architectures?, ' Reddit, https://oreil.ly/5vEsH ; 'Debate About Science at Organizations like Google Brain/ FAIR/DeepMind,' Reddit, https://oreil.ly/2K77r ; 'Grad Student Descent, ' Science Dryad , January 25, 2014, https://oreil.ly/dIR9r ; and Guy Zyskind (@GuyZys), 'Grad Student Descent: the preferred #nonlinear #optimization technique #machinelearning,' Twitter, April 27, 2015, https://oreil.ly/SW1or .

25 auto-sklearn 2.0 also provides basic model selection capacity.

26 Our team at NVIDIA developed Milano, a framework-agnostic tool for automatic hyperparameter tuning using random search.

27 A common practice I've observed is to start with coarse-to-fine random search, then experiment with Bayesian or grid search once the search space has been significantly reduced.

search, or neural architecture search (NAS) for neural networks, as it searches for the optimal model architecture.

A NAS setup consists of three components:

A search space

Defines possible model architectures-i.e., building blocks to choose from and constraints on how they can be combined.

## A performance estimation strategy

To evaluate the performance of a candidate architecture without having to train each  candidate  architecture  from  scratch  until  convergence.  When  we  have  a large  number  of  candidate  architectures,  say  1,000,  training  all  of  them  until convergence can be costly.

A search strategy

To  explore  the  search  space.  A  simple  approach  is  random  search-randomly choosing from all possible configurations-which is unpopular because it's prohibitively expensive even for NAS. Common approaches include reinforcement learning (rewarding the choices that improve the performance estimation) and evolution  (adding  mutations  to  an  architecture,  choosing  the  best-performing ones, adding mutations to them, and so on). 28

For  NAS,  the  search  space  is  discrete-the  final  architecture  uses  only  one  of  the available options for each layer/operation, 29 and you have to provide the set of building blocks. The common building blocks are various convolutions of different sizes, linear, various activations, pooling, identity, zero, etc. The set of building blocks varies based on the base architecture, e.g., convolutional neural networks or transformers.

In a typical ML training process, you have a model and then a learning procedure, an algorithm that helps your model find the set of parameters that minimize a given objective function for a given set of data. The most common learning procedure for neural  networks  today  is  gradient  descent,  which  leverages  an  optimizer  to  specify how to  update  a  model's  weights  given  gradient  updates. 30 Popular  optimizers  are, as  you  probably  already  know,  Adam,  Momentum,  SGD,  etc.  In  theory,  you  can include  optimizers  as  building  blocks  in  NAS  and  search  for  one  that  works  best. In  practice,  this  is  difficult  to  do,  since  optimizers  are  sensitive  to  the  setting  of

28 Barret Zoph and Quoc V. Le, 'Neural Architecture Search with Reinforcement Learning,' arXiv , November 5, 2016, https://oreil.ly/FhsuQ ; Esteban Real, Alok Aggarwal, Yanping Huang, and Quoc V . Le, 'Regularized Evolution for Image Classifier Architecture Search, ' AAAI 2019, https://oreil.ly/FWYjn .

29 You can make the search space continuous to allow differentiation, but the resulting architecture has to be converted into a discrete architecture. See 'DARTS: Differentiable Architecture Search' (Liu et al. 2018).

30 We cover learning procedures and optimizers in more detail in the section 'Basic ML Reviews' in the book's GitHub repository.

their hyperparameters, and the default hyperparameters don't often work well across architectures.

This  leads  to  an  exciting  research  direction:  what  if  we  replace  the  functions  that specify  the  update  rule  with  a  neural  network?  How  much  to  update  the  model's weights will  be  calculated  by  this  neural  network.  This  approach  results  in  learned optimizers, as opposed to hand-designed optimizers.

Since learned optimizers are neural networks, they need to be trained. You can train your learned optimizer on the same dataset you're training the rest of  your  neural network on, but this requires you to train an optimizer every time you have a task.

Another  approach  is  to  train  a  learned  optimizer  once  on  a  set  of  existing  tasks -using  aggregated  loss  on  those  tasks  as  the  loss  function  and  existing  designed optimizers as the learning rule-and use it for every new task after that. For example, Metz et al. constructed a set of thousands of tasks to train learned optimizers. Their learned optimizer was able to generalize to both new datasets and domains as well as new architectures. 31 And the beauty of this approach is that the learned optimizer can then be used to train a better-learned optimizer, an algorithm that improves on itself.

Whether it's architecture search or meta-learning learning rules, the up-front training cost is  expensive enough that only a handful of companies in the world can afford to pursue them. However, it's important for people interested in ML in production to be aware of the progress in AutoML for two reasons. First, the resulting architectures and learned optimizers can allow ML algorithms to work off-the-shelf on multiple real-world tasks, saving production time and cost, during both training and inferencing.  For  example,  EfficientNets,  a  family  of  models  produced  by  Google's  AutoML team, surpass state-of-the-art accuracy with up to 10x better efficiency. 32 Second, they might  be  able  to  solve  many  real-world  tasks  previously  impossible  with  existing architectures and optimizers.

31 Luke Metz, Niru Maheswaranathan, C. Daniel Freeman, Ben Poole, and Jascha Sohl-Dickstein, 'Tasks, Stability, Architecture, and Compute: Training More Effective Learned Optimizers, and Using Them to Train Themselves,' arXiv , September 23, 2020, https://oreil.ly/IH7eT .

32 Mingxing Tan and Quoc V. Le, 'EfficientNet: Improving Accuracy and Efficiency through AutoML and Model Scaling,' Google AI Blog , May 29, 2019, https://oreil.ly/gonEn .

## Four Phases of ML Model Development

Before  we  transition  to  model  training,  let's  take  a  look  at  the  four  phases  of  ML model development. Once you've decided to explore ML, your strategy depends on which phase of ML adoption you are in. There are four phases of adopting ML. The solutions  from  a  phase  can  be  used  as  baselines  to  evaluate  the  solutions  from  the next phase:

## Phase 1. Before machine learning

If  this  is  your  first  time  trying  to  make  this  type  of  prediction  from  this  type of  data,  start  with  non-ML solutions. Your first stab at the problem can be the simplest  heuristics.  For  example,  to  predict  what  letter  users  are  going  to  type next in English, you can show the top three most common English letters, 'e, ' 't, ' and 'a, ' which might get your accuracy to be 30%.

Facebook newsfeed was introduced in 2006 without any intelligent algorithmsposts  were  shown  in  chronological  order,  as  shown  in  Figure  6-10. 33 It  wasn't until 2011 that Facebook started displaying news updates you were most interested in at the top of the feed.

Figure 6-10. Facebook newsfeed circa 2006. Source: Iveta Ryšavá 34

![Image](output_content/DMLS_artifacts/image_000062_ab0209dbe731f3a0202aa25b49992131e68b0510a6eb2b20d85fe46b2dc8efd1.png)

33 Samantha Murphy, 'The Evolution of Facebook News Feed,' Mashable , March 12, 2013, https://oreil.ly/1HMXh .

34 Iveta Ryšavá, 'What Mark Zuckerberg's News Feed Looked Like in 2006,' Newsfeed.org, January 14, 2016, https://oreil.ly/XZT6Q .

According to Martin Zinkevich in his magnificent 'Rules of Machine Learning: Best Practices for ML Engineering': 'If you think that machine learning will give you a 100% boost, then a heuristic will get you 50% of the way there. ' 35 You might even find that non-ML solutions work fine and you don't need ML yet.

- Phase 2. Simplest machine learning models

For your first ML model, you want to start with a simple algorithm, something that gives you visibility into its working to allow you to validate the usefulness of your problem framing and your data. Logistic regression, gradient-boosted trees, k -nearest neighbors can be great for that. They are also easier to implement and deploy, which allows you to quickly build out a framework from data engineering to development to deployment that you can test out and gain confidence on.

- Phase 3. Optimizing simple models Once you have your ML framework in place, you can focus on optimizing the

simple  ML  models  with  different  objective  functions,  hyperparameter  search, feature engineering, more data, and ensembles.

- Phase 4. Complex models

Once you've reached the limit of your simple models and your use case demands significant model improvement, experiment with more complex models.

You'll also want to experiment to figure out how quickly your model decays in production (e.g., how often it'll need to be retrained) so that you can build out your infrastructure to support this retraining requirement. 36

## Model Offline Evaluation

One common but quite difficult question I often encounter when helping companies with their ML strategies is: 'How do I know that our ML models are any good?' In one case, a company deployed ML to detect intrusions to 100 surveillance drones, but they had no way of measuring how many intrusions their system failed to detect, and they couldn't decide if one ML algorithm was better than another for their needs.

Lacking a clear understanding of how to evaluate your ML systems is not necessarily a  reason  for  your  ML  project  to  fail,  but  it  might  make  it  impossible  to  find  the best solution for your need, and make it harder to convince your managers to adopt ML. You might want to partner with the business team to develop metrics for model evaluation that are more relevant to your company's business. 37

35 Martin Zinkevich, 'Rules of Machine Learning: Best Practices for ML Engineering, ' Google, 2019, https://oreil.ly/YtEsN .

36 We'll go in depth about how often to update your models in Chapter 9.

37 See the section 'Business and ML Objectives' on page 26.

Ideally,  the  evaluation  methods  should  be  the  same  during  both  development  and production. But in many cases, the ideal is impossible because during development, you have ground truth labels, but in production, you don't.

For certain tasks, it's possible to infer or approximate labels in production based on users' feedback, as covered in the section 'Natural Labels' on page 91. For example, for  the  recommendation task, it's possible to infer if a recommendation is good by whether users click on it. However, there are many biases associated with this.

For  other  tasks,  you  might  not  be  able  to  evaluate  your  model's  performance  in production directly and might have to rely on extensive monitoring to detect changes and failures in your ML system's performance. We'll cover monitoring in Chapter 8.

Once your model is deployed, you'll need to continue monitoring and testing your model in production. In this section, we'll discuss methods to evaluate your model's performance before it's deployed. We'll start with the baselines against which we will evaluate our models. Then we'll cover some of the common methods to evaluate your model beyond overall accuracy metrics.

## Baselines

Someone once told me that her new generative model achieved the FID score of 10.3 on ImageNet. 38 I  had no idea what this number meant or whether her model would be useful for my problem.

Another  time,  I  helped  a  company  implement  a  classification  model  where  the positive  class  appears  90%  of  the  time.  An  ML  engineer  on  the  team  told  me,  all excited, that their initial model achieved an F1 score of 0.90. I asked him how it was compared  to  random.  He  had  no  idea.  It  turned  out  that  because  for  his  task  the POSITIVE class accounts for 90% of the labels, if his model randomly outputs the positive class 90% of the time, its F1 score would also be around 0.90. 39 His  model might as well be making predictions at random. 40

38 Fréchet inception distance, a common metric for measuring the quality of synthesized images. The smaller the value, the higher the quality is supposed to be.

39 The accuracy, in this case, would be around 0.80.

40 Revisit the section 'Using the right evaluation metrics' on page 106 for a refresh on the asymmetry of F1.

Evaluation  metrics,  by  themselves,  mean  little.  When  evaluating  your  model,  it's essential to know the baseline you're evaluating it against. The exact baselines should vary from one use case to another, but here are the five baselines that might be useful across use cases:

Random baseline

If  our  model  just  predicts  at  random,  what's  the  expected  performance?  The predictions are generated at random following a specific distribution, which can be the uniform distribution or the task's label distribution.

For example, consider the task that has two labels, NEGATIVE that appears 90% of the time and POSITIVE that appears 10% of the time. Table 6-2 shows the F1 and accuracy scores of baseline models making predictions at random. However, as an exercise to see how challenging it is for most people to have an intuition for these values, try to calculate these raw numbers in your head before looking at the table.

Table 6-2. F1 and accuracy scores of a baseline model predicting at random

| Random distribution       | Meaning                                                           |    F1 |   Accuracy |
|---------------------------|-------------------------------------------------------------------|-------|------------|
| Uniform random            | Predicting each label with equal probability (50%)                | 0.167 |       0.5  |
| Task's label distribution | Predicting NEGATIVE 90% of the time, and POSITIVE 10% of the time | 0.1   |       0.82 |

## Simple heuristic

Forget ML. If you just make predictions based on simple heuristics, what performance would you expect? For example, if you want to build a ranking system to rank items on a user's newsfeed with the goal of getting that user to spend more time on the newsfeed, how much time would a user spend if you just rank all the items in reverse chronological order, showing the latest one first?

## Zero rule baseline

The zero rule baseline is a special case of the simple heuristic baseline when your baseline model always predicts the most common class.

For example, for the task of recommending the app a user is most likely to use next  on  their  phone,  the  simplest  model  would  be  to  recommend  their  most frequently used app. If this simple heuristic can predict the next app accurately 70% of the time, any model you build has to outperform it significantly to justify the added complexity.
