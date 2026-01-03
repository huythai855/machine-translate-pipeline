
When designing  the  evaluation  pipeline  for  continual  learning,  keep  in  mind  that evaluation takes time, which can be another bottleneck for model update frequency. For  example,  a  major  online  payment  company  I  worked  with  has  an  ML  system to detect fraudulent transactions. 18 The fraud patterns change quickly, so they' d like to update their system quickly to adapt to the changing patterns. They can't deploy the new model before it's been A/B tested against the current model. However, due to the imbalanced nature of the task-most transactions aren't fraud-it takes them approximately two weeks to see enough fraud transactions to be able to accurately assess which model is better. 19 Therefore, they can only update their system every two weeks.

## Algorithm challenge

Compared to the fresh data challenge and the evaluation, this is a 'softer' challenge as  it  only  affects  certain  algorithms  and  certain  training  frequencies.  To  be  precise, it only affects matrix-based and tree-based models that want to be updated very fast (e.g., hourly).

To illustrate this point, consider two different models: a neural network and a matrixbased model, such as a collaborative filtering model. The collaborative filtering model uses a user-item matrix and a dimension reduction technique.

You can update the neural network model with a data batch of any size. You can even perform the update step with just one data sample. However, if you want to update the collaborative filtering model, you first need to use the entire dataset to build the user-item matrix before performing dimensionality reduction on it. Of course, you can apply dimensionality reduction to your matrix each time you update the matrix

17 James Vincent, 'Twitter Taught Microsoft's Friendly AI Chatbot to Be a Racist Asshole in Less Than a Day, ' The Verge , May 24, 2016, https://oreil.ly/NJEVF .

18 Their fraud detection system consists of multiple ML models.

19 In the section 'Bandits' on page 287, we'll learn about how bandits can be used as a more data-efficient alternative to A/B testing.

with a new data sample, but if your matrix is large, the dimensionality reduction step would be too slow and expensive to perform frequently. Therefore, this model is less suitable for learning with a partial dataset than the preceding neural network model. 20

It' s  much  easier  to  adapt  models  like  neural  networks  than  matrix-based  and  treebased  models  to  the  continual  learning  paradigm.  However,  there  have  been  algorithms to create tree-based models that can learn from incremental amounts of data, most notably Hoeffding Tree and its variants Hoeffding Window Tree and Hoeffding Adaptive Tree, 21 but their uses aren't yet widespread.

Not  only  does  the  learning  algorithm  need  to  work  with  partial  datasets,  but  the feature extract code has to as well. We discussed in the section 'Scaling' on page 126 that it's  often necessary to scale your features using statistics such as the min, max, median, and variance. To compute these statistics for a dataset, you often need to do a pass over the entire dataset. When your model can only see a small subset of data at a time, in theory, you can compute these statistics for each subset of data. However, this  means  that  these  statistics  will  fluctuate  a  lot  between  different  subsets.  The statistics computed from one subset might differ wildly from the next subset, making it difficult for the model trained on one subset to generalize to the next subset.

To  keep  these  statistics  stable  across  different  subsets,  you  might  want  to  compute these  statistics  online.  Instead  of  using  the  mean  or  variance  from  all  your  data  at once, you compute or approximate these statistics incrementally as you see new data, such as the algorithms outlined in 'Optimal Quantile Approximation in Streams.' 22 Popular frameworks today offer some capacity for computing running statistics-for example, sklearn's StandardScaler has a partial\_fit that allows a feature scaler to be used with running statistics-but the built-in methods are slow and don't support a wide range of running statistics.

## Four Stages of Continual Learning

We've discussed what continual learning is, why continual learning matters, and the challenges of continual learning. Next, we'll discuss how to overcome these challenges and  make  continual  learning  happen.  As  of  the  writing  of  this  book,  continual learning isn't something that companies start out with. The move toward continual

20 Some people call this setting 'learning with partial information, ' but learning with partial information refers to another setting, as outlined in the paper 'Subspace Learning with Partial Information' by Gonen et al. (2016).

21 Pedro Domingos and Geoff Hulten, 'Mining High-Speed Data Streams,' in Proceedings of the Sixth International Conference on Knowledge Discovery and Data Mining (Boston: ACM Press, 2000), 71-80; Albert Bifet and Ricard Gavaldà, ' Adaptive Parameter-free Learning from Evolving Data Streams, ' 2009, https://oreil.ly/XIMpl .

22 Zohar Karnin, Kevin Lang, and Edo Liberty, 'Optimal Quantile Approximation in Streams,' arXiv , March 17, 2016, https://oreil.ly/bUu4H .

learning happens in four stages, as outlined next. We'll go over what happens in each stage  as  well  as  the  requirements  necessary  to  move  from  a  previous  stage  to  this stage.

## Stage 1: Manual, stateless retraining

In the beginning, the ML team often focuses on developing ML models to solve as many business problems as possible. For example, if your company is an ecommerce website, you might develop four models in the following succession:

1. A model to detect fraudulent transactions
2. A model to recommend relevant products to users
3. A model to predict whether a seller is abusing a system
4. A model to predict how long it will take to ship an order

Because your team is focusing on developing new models, updating existing models takes a backseat. You update an existing model only when the following two conditions are met: the model's performance has degraded to the point that it's doing more harm than good, and your team has time to update it. Some of your models are being updated once every six months. Some are being updated once a quarter. Some have been out in the wild for a year and haven't been updated at all.

The  process  of  updating  a  model  is  manual  and  ad  hoc.  Someone,  usually  a  data engineer, has to query the data warehouse for new data. Someone else cleans this new data, extracts features from it, retrains that model from scratch on both the old and new data, and then exports the updated model into a binary format. Then someone else  takes  that  binary  format  and  deploys the updated model. Oftentimes, the code encapsulating  data,  features,  and  model  logic  was  changed  during  the  retraining process but these changes failed to be replicated to production, causing bugs that are hard to track down.

If this process sounds painfully familiar to you, you're not alone. A vast majority of companies outside the tech industry-e.g., any company that adopted ML less than three years ago and doesn't have an ML platform team-are in this stage. 23

## Stage 2: Automated retraining

After  a  few  years,  your  team  has  managed  to  deploy  models  to  solve  most  of  the obvious  problems.  You  have  anywhere  between  5  and  10  models  in  production. Your  priority  is  no  longer  to  develop  new  models,  but  to  maintain  and  improve existing models. The ad hoc, manual process of updating models mentioned from the

23 We'll cover ML platforms in the section 'ML Platform' on page 319.

previous stage has grown into a pain point too big to be ignored. Your team decides to write a script to automatically execute all the retraining steps. This script is then run periodically using a batch process such as Spark.

Most  companies  with  somewhat  mature  ML  infrastructure  are  in  this  stage.  Some sophisticated  companies  run  experiments  to  determine  the  optimal  retraining  frequency.  However,  for  most  companies  in  this  stage,  the  retraining  frequency  is  set based  on  gut  feeling-e.g.,  'once  a  day  seems  about  right'  or  'let's  kick  off  the retraining process each night when we have idle compute. '

When creating scripts to automate the retraining process for your system, you need to  take  into  account  that  different  models  in  your  system  might  require  different retraining schedules. For example, consider a recommender system that consists of two models: one model to generate embeddings for all products, and another model to  rank  the  relevance  of  each  product  given  a  query.  The  embedding  model  might need to be retrained a lot less frequently than the ranking model. Because products' characteristics don't change that often, you might be able to get away with retraining your  embeddings  once  a  week, 24 whereas  your  ranking  models  might  need  to  be retrained once a day.

The automating script  might  get  even  more  complicated  if  there  are  dependencies among your models. For example, because the ranking model depends on the embeddings, when the embeddings change, the ranking model should be updated too.

Requirements. If  your  company  has  ML  models  in  production,  it's  likely  that  your company already has most of the infrastructure pieces needed for automated retraining. The feasibility of this stage revolves around the feasibility of writing a script to automate your workflow and configure your infrastructure to automatically:

1. Pull data.
2. Downsample or upsample this data if necessary.
3. Extract features.
4. Process and/or annotate labels to create training data.
5. Kick off the training process.
6. Evaluate the newly trained model.
7. Deploy it.

How long  it  will  take  to  write  this  script  depends  on  many  factors,  including  the script writer's competency. However, in general, the three major factors that will affect the feasibility of this script are: scheduler, data, and model store.

24 You might need to train your embedding model more frequently if you have a lot of new items each day.

A scheduler is basically a tool that handles task scheduling, which we'll cover in the section 'Cron, Schedulers, and Orchestrators' on page 311. If you don't already have a scheduler, you'll need time to set up one. However, if you already have a scheduler such as Airflow or Argo, wiring the scripts together shouldn't be that hard.

The  second  factor  is  the  availability  and  accessibility  of  your  data.  Do  you  need to  gather  data  yourself  into  your  data  warehouse?  Will  you  have  to  join  data  from multiple organizations? Do you need to extract a lot of features from scratch? Will you also need to label your data? The more questions you answer yes to, the more time it will take to set up this script. Stefan Krawczyk, ML/data platform manager at Stitch Fix, commented that he suspects most people's time might be spent here.

The third factor you'll need is a model store to automatically version and store all the artifacts needed to reproduce a model. The simplest model store is probably just an S3 bucket that stores serialized blobs of models in some structured manner. However, blob storage like S3 is neither very good at versioning artifacts nor human-readable. You  might  need  a  more  mature  model  store  like  Amazon  SageMaker  (managed service) and Databricks' MLflow (open source). We'll go into detail on what a model store is and evaluate different model stores in the section 'Model Store' on page 321.

![Image](output_content/DMLS_artifacts/image_000095_7fd63e966f1550419fc5395c3a4ca79cd065d9404015b8f3c7b3399fac849c62.png)

## Feature Reuse (Log and Wait)

When creating training data from new data to update your model, remember that the new data has already gone through the prediction service. This prediction service has already extracted features from  this  new  data  to  input  into  models  for  predictions.  Some companies  reuse  these  extracted  features  for  model  retraining, which both saves computation and allows for consistency between prediction and training. This approach is known as 'log and wait. ' It' s a classic approach to reduce the train-serving skew discussed in Chapter 8 (see the section 'Production data differing from training data' on page 229).

Log  and  wait  isn't  yet  a  popular  approach,  but  it's  getting  more popular. Faire has a great blog post discussing the pros and cons of their 'log and wait' approach.

## Stage 3: Automated, stateful training

In  stage  2,  each  time  you  retrain  your  model,  you  train  it  from  scratch  (stateless retraining).  It  makes  your  retraining  costly,  especially  for  retraining  with  a  higher frequency.  You  read  the  section  'Stateless  Retraining  Versus  Stateful  Training'  on page 265 and decide that you want to do stateful training-why train on data from the last three months every day when you can continue training using only data from the last day?

So  in  this  stage,  you  reconfigure  your  automatic  updating  script  so  that,  when  the model update is kicked off, it first locates the previous checkpoint and loads it into memory before continuing training on this checkpoint.

Requirements. The  main  thing  you  need  in  this  stage  is  a  change  in  the  mindset: retraining from scratch is such a norm-many companies are so used to data scientists handing off a model to engineers to deploy from scratch each time-that many companies don't think about setting up their infrastructure to enable stateful training.

Once  you're  committed  to  stateful  training,  reconfiguring  the  updating  script  is straightforward. The main thing you need at this stage is a way to track your data and model lineage.  Imagine  you  first  upload  model  version  1.0.  This  model  is  updated with  new  data  to  create  model  version  1.1,  and  so  on  to  create  model  1.2.  Then another model is uploaded and called model version 2.0. This model is updated with new data to create model version 2.1. After a while, you might have model version 3.32,  model  version  2.11,  model  version  1.64.  Y ou  might  want  to  know  how  these models evolve over time, which model was used as its base model, and which data was used to update it so that you can reproduce and debug it. As far as I know, no existing model store has this model lineage capacity, so you'll likely have to build the solution in-house.

If  you  want  to  pull  fresh  data  from  the  real-time  transports  instead  of  from  data warehouses,  as  discussed  in  the  section  'Fresh  data  access  challenge'  on  page  270, and your streaming infrastructure isn't  mature  enough,  you  might  need  to  revamp your streaming pipeline.

## Stage 4: Continual learning

At  stage  3,  your  models  are  still  updated  based  on  a  fixed  schedule  set  out  by developers. Finding the optimal schedule isn't straightforward and can be situationdependent. For example, last week, nothing much happened in the market, so your models  didn't  decay  that  fast.  However,  this  week,  a  lot  of  events  happen,  so  your models decay much faster and require a much faster retraining schedule.

Instead  of  relying  on  a  fixed  schedule,  you  might  want  your  models  to  be  automatically  updated  whenever  data  distributions  shift  and  the  model's  performance plummets.

The holy grail is when you combine continual learning with edge deployment. Imagine you can ship a base model with a new device-a phone, a watch, a drone, etc.and the model on that device will continually update and adapt to its environment as needed without having to sync with a centralized server. There will be no need for a centralized server, which means no centralized server cost. There will also be no need to transfer data back and forth between device and cloud, which means better data security and privacy!

Requirements. The move from stage 3 to stage 4 is steep. You'll first need a mechanism to trigger model updates. This trigger can be:

Time-based

For example, every five minutes

Performance-based

For example, whenever model performance plummets

Volume-based

For example, whenever the total amount of labeled data increases by 5%

Drift-based

For example, whenever a major data distribution shift is detected

For  this  trigger  mechanism  to  work,  you'll  need  a  solid  monitoring  solution.  We discussed in the section 'Monitoring and Observability' on page 250 that the hard part  is  not  to  detect  the  changes,  but  to  determine  which  of  these  changes  matter. If your monitoring solution gives a lot of false alerts, your model will end up being updated much more frequently than it needs to be.

You'll also need a solid pipeline to continually evaluate your model updates. Writing a function to update your models isn't much different from what you' d do in stage 3. The hard part is to ensure that the updated model is working properly. We'll go over various testing techniques you can use in the section 'Test in Production' on page 281.

## How Often to Update Your Models

Now that your infrastructure has been set up to update a model quickly, you started asking the question that has been haunting ML engineers at companies of all shapes and sizes: 'How often should I update my models?' Before attempting to answer that question, we first need to figure out how much gain your model will get from being updated with fresh data. The more gain your model can get from fresher data, the more frequently it should be retrained.

## Value of data freshness

The question of how often to update a model becomes a lot easier if we know how much the model performance will improve with updating. For example, if we switch from retraining our model every month to every week, how much performance gain can  we  get?  What  if  we  switch  to  daily  retraining?  People  keep  saying  that  data distributions shift, so fresher data is better, but how much better is fresher data?

One way to figure out the gain is by training your model on the data from different time windows in the past and evaluating it on the data from today to see how the performance changes. For example, consider that you have data from the year 2020. To  measure  the  value  of  data  freshness,  you  can  experiment  with  training  model version A on the data from January to June 2020, model version B on the data from April to September, and model version C on the data from June to November, then test each of these model versions on the data from December, as shown in Figure 9-5. The  difference  in  the  performance  of  these  versions  will  give  you  a  sense  of  the performance gain your model can get from fresher data. If the model trained on data from a quarter ago is much worse than the model trained on data from a month ago, you know that you shouldn't wait a quarter to retrain your model.

Figure 9-5. To get a sense of the performance gain you can get from fresher data, train your model on data from different time windows in the past and test on data from today to see how the performance changes

![Image](output_content/DMLS_artifacts/image_000096_e3a7b7ee7be3f3888d5437a9c1b7c0afab83af79c554b5e7e1517bd62ffe7347.png)

This is  a  simple  example  to  illustrate  how  the  data  freshness  experiment  works.  In practice, you might want your experiments to be much more fine-grained, operating not  in  months  but  in  weeks,  days,  even  hours  or  minutes.  In  2014,  Facebook  did a  similar  experiment  for  ad  click-through-rate  prediction  and  found  out  that  they could reduce the model's loss by 1% by going from retraining weekly to retraining daily,  and  this  performance  gain  was  significant  enough  for  them  to  switch  their retraining  pipeline  from  weekly  to  daily. 25 Given  that  online  contents  today  are  so much more diverse and users' attention online changes much faster, we can imagine that  the  value  of  data  freshness  for  ad  click-through  rate  is  even  higher.  Some  of the companies with sophisticated ML infrastructure have found enough performance gain to switch their retraining pipeline to every few minutes. 26

25 Xinran He, Junfeng Pan, Ou Jin, Tianbing Xu, Bo Liu, Tao Xu, Tanxin Shi, et al., 'Practical Lessons from Predicting Clicks on Ads at Facebook, ' in ADKDD '14: Proceedings of the Eighth International Workshop on Data Mining for Online Advertising (August 2014): 1-9, https://oreil.ly/oS16J .

26 Qian Yu, 'Machine Learning with Flink in Weibo,' QCon 2019, video, 17:57, https://oreil.ly/Yia6v .

## Model iteration versus data iteration

We  discussed  earlier  in  this  chapter  that  not  all  model  updates  are  the  same.  We differentiated  between  model  iteration  (adding  a  new  feature  to  an  existing  model architecture  or  changing  the  model  architecture)  and  data  iteration  (same  model architecture  and  features  but  you  refresh  this  model  with  new  data).  You  might wonder  not  only  how  often  to  update  your  model,  but  also  what  kind  of  model updates to perform.

In theory, you can do both types of updates, and in practice, you should do both from time  to  time.  However,  the  more  resources  you  spend  in  one  approach,  the  fewer resources you can spend in another.

On  the  one  hand,  if  you  find  that  iterating  on  your  data  doesn't  give  you  much performance gain, then you should spend your resources on finding a better model. On the other hand, if finding a better model architecture requires 100X compute for training  and  gives  you  1%  performance whereas updating the same model on data from the last three hours requires only 1X compute and also gives 1% performance gain, you'll be better off iterating on data.

Maybe in the near future, we'll get more theoretical understanding to know in what situation  an  approach  will  work  better  (cue  'call  for  research'),  but  as  of  today,  no book can give you the answer on which approach will work better for your specific model on your specific task. You'll have to do experiments to find out.

The question on how often to update your model is a difficult one to answer, and I hope that this section has sufficiently explained its nuances. In the beginning, when your  infrastructure  is  nascent  and  the  process  of  updating  a  model  is  manual  and slow, the answer is: as often as you can .

However,  as  your  infrastructure  matures  and  the  process  of  updating  a  model  is partially automated and can be done in a matter of hours, if not minutes, the answer to this question is contingent on the answer to the following question: 'How much performance gain would I get from fresher data?' It's important to run experiments to quantify the value of data freshness to your models.

## Test in Production

Throughout  this  book,  including  this  chapter,  we've  talked  about  the  danger  of deploying  models  that  haven't  been  sufficiently  evaluated.  To  sufficiently  evaluate your models, you first  need  a  mixture  of  offline  evaluation  discussed  in  Chapter  6 and online evaluation discussed in this section. To understand why offline evaluation isn't  enough, let's go over two major test types for offline evaluation: test splits and backtests.

The first type of model evaluation you might think about is the good old test splits that you can use to evaluate your models offline, as discussed in Chapter 6. These test splits are usually static and have to be static so that you have a trusted benchmark to compare multiple models. It'll be hard to compare the test results of two models if they are tested on different test sets.

However, if you update the model to adapt to a new data distribution, it's not sufficient to evaluate this new model on test splits from the old distribution. Assuming that the fresher the data, the more likely it is to come from the current distribution, one idea is to test your model on the most recent data that you have access to. So, after  you've  updated  your  model  on  the  data  from  the  last  day,  you  might  want  to test this model on the data from the last hour (assuming that data from the last hour wasn't  included  in  the  data  used  to  update  your  model).  The  method  of  testing  a predictive  model  on  data  from  a  specific  period  of  time  in  the  past  is  known  as  a backtest .

The question is whether backtests are sufficient to replace static test splits. Not quite. If something went wrong with your data pipeline and some data from the last hour is corrupted, evaluating your model solely on this recent data isn't sufficient.

With backtests, you should still evaluate your model on a static test set that you have extensively studied and (mostly) trust as a form of sanity check.

Because  data  distributions  shift,  the  fact  that  a  model  does  well  on  the  data  from the last hour doesn't mean that it will continue doing well on the data in the future. The only way to know whether a model will do well in production is to deploy it. This insight led to one seemingly terrifying but necessary concept: test in production. However, test in production doesn't have to be scary. There are techniques to help you evaluate your models in production (mostly) safely. In this section, we'll cover the following techniques: shadow deployment, A/B testing, canary analysis, interleaving experiments, and bandits.

## Shadow Deployment

Shadow deployment might be the safest way to deploy your model or any software update. Shadow deployment works as follows:

1. Deploy the candidate model in parallel with the existing model.
2. For each incoming request, route it to both models to make predictions, but only serve the existing model's prediction to the user.
3. Log the predictions from the new model for analysis purposes.

Only  when  you've  found  that  the  new  model's  predictions  are  satisfactory  do  you replace the existing model with the new model.

Because  you  don't  serve  the  new  model's  predictions  to  users  until  you've  made sure  that  the  model's  predictions  are  satisfactory,  the  risk  of  this  new  model  doing something funky is low,  at  least  not  higher  than  the  existing  model.  However,  this technique isn't always favorable because it's expensive. It doubles the number of predictions your system has to generate, which generally means doubling your inference compute cost.

## A/B Testing

A/B testing is a way to compare two variants of an object, typically by testing responses to these two variants, and determining which of the two variants is more effective. In our case, we have the existing model as one variant, and the candidate model (the recently updated model) as another variant. We'll use A/B testing to determine which model is better according to some predefined metrics.

A/B testing has become so prevalent that, as of 2017, companies like Microsoft and Google each conduct over 10,000 A/B tests annually. 27 It is many ML engineers' first response to how to evaluate ML models in production. A/B testing works as follows:

1. Deploy the candidate model alongside the existing model.
2. A  percentage  of  traffic  is  routed  to  the  new  model  for  predictions;  the  rest is  routed  to  the  existing  model  for  predictions.  It's  common  for  both  variants to  serve  prediction  traffic  at  the  same  time.  However,  there  are  cases  where one model's predictions might affect another model's predictions-e.g., in ridesharing's dynamic pricing, a model's predicted prices might influence the number of available drivers and riders, which, in turn, influence the other model's predictions. In those cases, you might have to run your variants alternatively, e.g., serve model A one day and then serve model B the next day.
3. Monitor and analyze the predictions and user feedback, if any, from both models to determine whether the difference in the two models' performance is statistically significant.

To do A/B testing the right way requires doing many things right. In this book, we'll discuss two important things. First, A/B testing consists of a randomized experiment: the  traffic  routed  to  each  model  has  to  be  truly  random.  If  not,  the  test  result  will be invalid. For example, if there's a selection bias in the way traffic is routed to the two models, such as users who are exposed to model A are usually on their phones whereas users exposed to model B are usually on their desktops, then if model A has

27 Ron Kohavi and Stefan Thomke, 'The Surprising Power of Online Experiments,' Harvard Business Review , September-October 2017, https://oreil.ly/OHfj0 .

better accuracy than model B, we can't tell whether it's because A is better than B or whether 'being on a phone' influences the prediction quality.

Second,  your  A/B  test  should  be  run  on  a  sufficient  number  of  samples  to  gain enough  confidence  about  the  outcome.  How  to  calculate  the  number  of  samples needed for an A/B test is a simple question with a very complicated answer, and I' d recommend readers reference a book on A/B testing to learn more.

The gist here is that if your A/B test result shows that a model is better than another with  statistical  significance,  you  can  determine  which  model  is  indeed  better.  To measure statistical significance, A/B testing uses statistical hypothesis testing such as two-sample tests. We saw two-sample tests in Chapter 8 when we used them to detect distribution shifts.  As  a  reminder,  a  two-sample  test  is  a  test  to  determine  whether the difference between these two populations is statistically significant. In the distribution shift use case, if a statistical difference suggests that the two populations come from different distributions, this means that the original distribution has shifted. In the  A/B  testing  use  case,  statistical  differences  mean  that  we've  gathered  sufficient evidence to show that one variant is better than the other variant.

Statistical significance, while useful, isn't foolproof. Say we run a two-sample test and get  the  result  that  model  A  is  better  than  model  B  with  the p -value  of p =  0.05  or 5%, and we define statistical significance as p ≤  0.5.  This  means  that  if  we  run  the same A/B testing experiment multiple times, (100 - 5 =) 95% of the time, we'll get the result that A is better than B, and the other 5% of the time, B is better than A. So even if the result is statistically significant, it's possible that if we run the experiment again, we'll pick another model.

Even if your A/B test result isn't statistically significant, it doesn't mean that this A/B test fails. If you've run your A/B test with a lot of samples and the difference between the two tested models is statistically insignificant, maybe there isn't much difference between these two models, and it's probably OK for you to use either.

For  readers  interested  in  learning  more  about  A/B  testing  and  other  statistical concepts  important  in  ML,  I  recommend  Ron  Kohav's  book Trustworthy  Online Controlled  Experiments  (A  Practical  Guide  to  A/B  Testing) (Cambridge  University Press)  and  Michael  Barber's  great  introduction  to  statistics  for  data  science  (much shorter).

Often,  in  production,  you  don't  have  just  one  candidate  but  multiple  candidate models. It's possible to do A/B testing with more than two variants, which means we can have A/B/C testing or even A/B/C/D testing.

## Canary Release

Canary release is a technique to reduce the risk of introducing a new software version in  production  by  slowly  rolling  out  the  change  to  a  small  subset  of  users  before rolling it out to the entire infrastructure and making it available to everybody. 28 In the context of ML deployment, canary release works as follows:

1. Deploy the candidate model alongside the existing model. The candidate model is called the canary.
2. A portion of the traffic is routed to the candidate model.
3. If  its  performance  is  satisfactory,  increase  the  traffic  to  the  candidate  model.  If not, abort the canary and route all the traffic back to the existing model.
4. Stop  when  either  the  canary  serves  all  the  traffic  (the  candidate  model  has replaced the existing model) or when the canary is aborted.

The candidate model's performance is measured against the existing model's performance according to the metrics you care about. If the candidate model's key metrics degrade significantly,  the  canary  is  aborted  and  all  the  traffic  will  be  routed  to  the existing model.

Canary releases can be used to implement A/B testing due to the similarities in their setups. However, you can do canary analysis without A/B testing. For example, you don't have to randomize the traffic to route to each model. A plausible scenario is that you first roll out the candidate model to a less critical market before rolling out to everybody.

For  readers  interested  in  how  canary  release  works  in  the  industry,  Netflix  and Google have a great shared blog post on how automated canary analysis is used at their companies.

## Interleaving Experiments

Imagine  you  have  two  recommender  systems,  A  and  B,  and  you  want  to  evaluate which one is better. Each time, a model recommends 10 items users might like. With A/B testing, you' d divide your users into two groups: one group is exposed to A and the other group is exposed to B. Each user will be exposed to the recommendations made by one model.

What if  instead  of  exposing  a  user  to  recommendations  from  a  model,  we  expose that user to recommendations from both models and see which model's recommendations they will click on? That's the idea behind interleaving experiments, originally

28 Danilo Sato, 'CanaryRelease, ' June 25, 2014, MartinFowler.com, https://oreil.ly/YtKJE .

proposed  by  Thorsten  Joachims  in  2002  for  the  problems  of  search  rankings. 29 In experiments,  Netflix  found  that  interleaving  'reliably  identifies  the  best  algorithms with considerably smaller sample size compared to traditional A/B testing. ' 30

Figure  9-6  shows  how  interleaving  differs  from  A/B  testing.  In  A/B  testing,  core metrics like  retention  and  streaming  are  measured  and  compared between the two groups. In interleaving, the two algorithms can be compared by measuring user preferences. Because interleaving can be decided by user preferences, there's no guarantee that user preference will lead to better core metrics.

Figure 9-6. An illustration of interleaving versus A/B testing. Source: Adapted from an image by Parks et al.

![Image](output_content/DMLS_artifacts/image_000097_1922e79375c683e074caaffc5ac22b9c8253029af7c8c6e8b3c9c94874c34561.png)

When we show recommendations from multiple models to users, it's important to note  that  the  position  of  a  recommendation  influences  how  likely  a  user  will  click on it. For example, users are much more likely to click on the top recommendation than  the  bottom  recommendation.  For  interleaving  to  yield  valid  results,  we  must ensure  that  at  any  given  position,  a  recommendation  is  equally  likely  to  be  generated  by  A  or  B.  To  ensure  this,  one  method  we  can  use  is  team-draft  interleaving, which  mimics  the  drafting  process  in  sports.  For  each  recommendation  position, we randomly select A or B with equal probability, and the chosen model picks the

29 Thorsten Joachims, 'Optimizing Search Engines using Clickthrough Data,' KDD 2002, https://oreil.ly/XnH5G .

30 Joshua Parks, Juliette Aurisset, and Michael Ramm, 'Innovating Faster on Personalization Algorithms at Netflix Using Interleaving, ' Netflix Technology Blog , November 29, 2017, https://oreil.ly/lnvDY .

top  recommendation  that  hasn't  already  been  picked. 31 A  visualization  of  how  this team-drafting method works is shown in Figure 9-7.

Figure 9-7. Interleaving video recommendations from two ranking algorithms using team draft. Source: Parks et al. 32

![Image](output_content/DMLS_artifacts/image_000098_687bce926aec9d8a3d0c9e9d93aed80caf6faecefc4e801d46fce4cad5a12465.png)

## Bandits

For those unfamiliar, bandit algorithms originated in gambling. A casino has multiple slot machines with different payouts. A slot machine is also known as a one-armed bandit, hence the name. You don't know which slot machine gives the highest payout. You can experiment over time to find out which slot machine is the best while maximizing your payout. Multi-armed bandits are algorithms that allow you to balance between exploitation (choosing the slot machine that has paid the most in the past) and exploration (choosing other slot machines that may pay off even more).

31 Olivier Chapelle, Thorsten Joachims, Filip Radlinski, and Yisong Yue, 'Large-Scale Validation and Analysis of Interleaved Search Evaluation, ' ACM Transactions on Information Systems 30, no. 1 (February 2012): 6, https://oreil.ly/lccvK .

32 Parks et al., 'Innovating Faster on Personalization Algorithms. '

As  of  today,  the  standard  method  for  testing  models  in  production  is  A/B  testing. With  A/B  testing,  you  randomly  route  traffic  to  each  model  for  predictions  and measure at the end of your trial which model works better. A/B testing is stateless: you  can  route  traffic  to  each  model  without  having  to  know  about  their  current performance. You can do A/B testing even with batch prediction.

When you have multiple  models  to  evaluate,  each  model  can  be  considered  a  slot machine whose payout (i.e., prediction accuracy) you don't know. Bandits allow you to determine how to route traffic to each model for prediction to determine the best model while maximizing prediction accuracy for your users. Bandit is stateful: before routing a request to a model, you need to calculate all models' current performance. This requires three things:

- Your model must be able to make online predictions.
- Preferably short feedback loops: you need to get feedback on whether a prediction is good or not. This is usually true for tasks where labels can be determined from users' feedback, like in recommendations-if users click on a recommendation, it's inferred to be good. If the feedback loops are short, you can update the payoff of each model quickly.
- A  mechanism  to  collect  feedback,  calculate  and  keep  track  of  each  model's performance, and route prediction requests  to  different  models  based  on  their current performance.

Bandits  are  well-studied  in  academia  and  have  been  shown  to  be  a  lot  more  dataefficient than A/B testing (in many cases, bandits are even optimal). Bandits require less data to determine which model is the best and, at the same time, reduce opportunity  cost  as  they  route  traffic  to  the  better  model  more  quickly.  See  discussions  on bandits  at  LinkedIn,  Netflix,  Facebook,  and  Dropbox,  Zillow,  and  Stitch  Fix.  For  a more  theoretical  view,  see  Chapter  2  of Reinforcement  Learning (Sutton  and  Barto 2020).

In  an  experiment  by  Google's  Greg  Rafferty,  A/B  testing  required  over  630,000 samples  to  get  a  confidence  interval  of  95%,  whereas  a  simple  bandit  algorithm (Thompson Sampling) determined that a model was 5% better than the other with less than 12,000 samples. 33

However,  bandits  are  a  lot  more  difficult  to  implement  than  A/B  testing  because it  requires computing and keeping track of models' payoffs. Therefore, bandit algorithms are not widely used in the industry other than at a few big tech companies.

33 Greg Rafferty, ' A/B Testing-Is There a Better Way? An Exploration of Multi-Armed Bandits, ' Towards Data Science , January 22, 2020, https://oreil.ly/MsaAK .

## Bandit Algorithms

Many of  the  solutions  for  the  multi-armed  bandit  problem  can  be  used  here.  The simplest algorithm for exploration is ε -greedy. For a percentage of time, say 90% of the time or ε = 0.9, you route traffic to the model that is currently the best-performing one, and for the other 10% of the time, you route traffic to a random model. This means that for each of the predictions your system generates, 90% of them come from the best-at-that-point-in-time model.

Two of the most popular exploration algorithms are Thompson Sampling and Upper Confidence Bound (UCB). Thompson Sampling selects a model with a probability that this model is optimal given the current knowledge. 34 In  our case, it means that the  algorithm  selects  the  model  based  on  its  probability  of  having  a  higher  value (better performance) than all other models. On the other hand, UCB selects the item with the highest upper confidence bound. 35 We say that UCB implements optimism in the face of uncertainty , it gives an 'uncertainty bonus, ' also called 'exploration bonus, ' to the items it's uncertain about.

## Contextual bandits as an exploration strategy

If bandits for model evaluation are to determine the payout (i.e., prediction accuracy) of  each  model,  contextual  bandits  are  to  determine  the  payout  of  each  action.  In the case of recommendations/ads, an action is an item/ad to show to users, and the payout is how likely it is a user will click on it. Contextual bandits, like other bandits, are an amazing technique to improve the data efficiency of your model.

![Image](output_content/DMLS_artifacts/image_000099_12f91ca88c3fb8d9f2bee326b71f33117a20f8d62d4dda233760ec905ed41685.png)

Some  people  also  call  bandits  for  model  evaluation  'contextual bandits. '  This  makes  conversations  confusing,  so  in  this  book, 'contextual bandits' refer to exploration strategies to determine the payout of predictions.

Imagine that you're building a recommender system with 1,000 items to recommend, which makes it a 1,000-arm bandit problem. Each time, you can only recommend the top 10 most relevant items to a user. In bandit terms, you'll have to choose the best 10 arms. The shown items get user feedback, inferred via whether the user clicks on them. But you won't get feedback on the other 990 items. This is known as the partial

34 William R. Thompson, 'On the Likelihood that One Unknown Probability Exceeds Another in View of the Evidence of Two Samples,' Biometrika 25, no. 3/4 (December 1933): 285-94, https://oreil.ly/TH1HC .

35 Peter Auer, 'Using Confidence Bounds for Exploitation-Exploration Trade-offs, ' Journal of Machine Learning Research 3 (November 2002): 397-422, https://oreil.ly/vp9mI .

feedback problem,  also  known  as bandit  feedback .  Y ou  can  also  think  of  contextual bandits as a classification problem with bandit feedback.

Let's say that each time a user clicks on an item, this item gets 1 value point. When an item has 0 value points, it could either be because the item has never been shown to a user, or because it's been shown but not clicked on. You want to show users the items with the highest value to them, but if you keep showing users only the items with the most value points, you'll keep on recommending the same popular items, and the never-before-shown items will keep having 0 value points.

Contextual bandits are algorithms that help you balance between showing users the items they will like and showing the items that you want feedback on. 36 It' s the same exploration-exploitation  trade-off  that  many  readers  might  have  encountered  in reinforcement learning. Contextual bandits are also called 'one-shot' reinforcement learning  problems. 37 In  reinforcement  learning,  you  might  need  to  take  a  series  of actions before seeing the rewards. In contextual bandits, you can get bandit feedback right  away  after  an  action-e.g.,  after  recommending  an  ad,  you  get  feedback  on whether a user has clicked on that recommendation.

Contextual  bandits  are  well  researched  and  have  been  shown  to  improve  models' performance significantly (see reports by Twitter and Google). However, contextual bandits  are  even  harder  to  implement  than  model  bandits,  since  the  exploration strategy  depends  on  the  ML  model's  architecture  (e.g.,  whether  it's  a  decision  tree or  a  neural  network),  which  makes  it  less  generalizable  across  use  cases.  Readers interested  in  combining  contextual  bandits  with  deep  learning  should  check  out  a great paper written by a team at Twitter: 'Deep Bayesian Bandits: Exploring in Online Personalized Recommendations' (Guo et al. 2020).

Before we wrap up this section, there's one point I want to emphasize. We've gone through  multiple  types  of  tests  for  ML  models.  However,  it's  important  to  note that  a  good  evaluation  pipeline  is  not  only  about  what  tests  to  run,  but  also  about who should run those tests.  In  ML,  the  evaluation  process  is  often  owned  by  data scientists-the same people who developed the model are responsible for evaluating it. Data scientists tend to evaluate their new model ad hoc using the sets of tests that they like. First, this process is imbued with biases-data scientists have contexts about their models that most users don't, which means they probably won't use this model in  a  way  most  of  their  users  will.  Second,  the  ad  hoc  nature  of  the  process  means

36 Lihong Li, Wei Chu, John Langford, and Robert E. Schapire, ' A Contextual-Bandit Approach to Personalized News Article Recommendation,' arXiv , February 28, 2010, https://oreil.ly/uaWHm .

37 According to Wikipedia, multi-armed bandit is a classic reinforcement learning problem that exemplifies the exploration-exploitation trade-off dilemma (s.v., 'Multi-armed bandit, ' https://oreil.ly/ySjwo ). The name comes from imagining a gambler at a row of slot machines (sometimes known as 'one-armed bandits') who has to decide which machines to play, how many times to play each machine and in which order to play them, and whether to continue with the current machine or try a different machine.

that the results might be variable. One data scientist might perform a set of tests and find that model A is better than model B, while another data scientist might report differently.

The  lack  of  a  way  to  ensure  models'  quality  in  production  has  led  to  many  models  failing  after  being  deployed,  which,  in  turn,  fuels  data  scientists'  anxiety  when deploying models. To mitigate this issue, it's important for each team to outline clear pipelines on how models should be evaluated: e.g., the tests to run, the order in which they should run, the thresholds they must pass in order to be promoted to the next stage. Better, these pipelines should be automated and kicked off whenever there's a new model update. The results should be reported and reviewed, similar to the continuous integration/continuous deployment (CI/CD) process for traditional software engineering.  It's  crucial  to  understand  that  a  good  evaluation  process  involves  not only what tests to run but also who should run those tests.

## Summary

This chapter touches on a topic that I believe is among the most exciting yet underexplored  topics:  how  to  continually  update  your  models  in  production  to  adapt them to changing data distributions. We discussed the four stages a company might go  through  in  the  process  of  modernizing  their  infrastructure  for  continual  learning:  from  the  manual,  training  from  scratch  stage  to  automated,  stateless  continual learning.

We then examined the question that haunts ML engineers at companies of all shapes and sizes, 'How often should I  update my models?' by urging them to consider the value  of  data  freshness  to  their  models  and  the  trade-offs  between  model  iteration and data iteration.

Similar  to  online  prediction  discussed  in  Chapter  7,  continual  learning  requires a  mature  streaming  infrastructure.  The  training  part  of  continual  learning  can  be done  in  batch,  but  the  online  evaluation  part  requires  streaming.  Many  engineers worry that streaming is hard and costly. It was true three years ago, but streaming technologies  have  matured  significantly  since  then.  More  and  more  companies  are providing solutions to make it easier for companies to move to streaming, including Spark Streaming, Snowflake Streaming, Materialize, Decodable, Vectorize, etc.

Continual learning is a problem specific to ML, but it largely requires an infrastructural solution. To be able to speed up the iteration cycle and detect failures in new model updates quickly, we need to set up our infrastructure in the right way. This requires  the  data  science/ML  team  and  the  platform  team  to  work  together.  We'll discuss infrastructure for ML in the next chapter.

## CHAPTER 10 Infrastructure and Tooling for MLOps

In Chapters 4 to 6, we discussed the logic for developing ML systems. In Chapters 7  to  9,  we  discussed  the  considerations  for  deploying,  monitoring,  and  continually updating  an  ML  system.  Up  until  now,  we've  assumed  that  ML  practitioners  have access to all the tools and infrastructure they need to implement that logic and carry out these considerations. However, that assumption is far from being true. Many data scientists have told me that they know the right things to do for their ML systems, but they can't do them because their infrastructure isn't set up in a way that enables them to do so.

ML systems are complex. The more complex a system, the more it can benefit from good infrastructure. Infrastructure, when set up right, can help automate processes, reducing the need for specialized knowledge and engineering time. This, in turn, can speed up the development and delivery of ML applications, reduce the surface area for  bugs,  and enable new use cases. When set up wrong, however, infrastructure is painful to use and expensive to replace. In this chapter, we'll discuss how to set up infrastructure right for ML systems.

Before we dive in, it's important to note that every company's infrastructure needs are different. The infrastructure required for you depends on the number of applications you develop and how specialized the applications are. At one end of the spectrum, you  have  companies  that  use  ML  for  ad  hoc  business  analytics  such  as  to  project the number of new users they'll have next year to present at their quarterly planning meeting.  These  companies  probably  won't  need  to  invest  in  any  infrastructureJupyter  Notebooks,  Python,  and  Pandas  would  be  their  best  friends.  If  you  have only one simple ML use case, such as an Android app for object detection to show your  friends,  you  probably  won't  need  any  infrastructure  either-you  just  need  an Android-compatible ML framework like TensorFlow Lite.

At  the  other  end  of  the  spectrum,  there  are  companies  that  work  on  applications with unique requirements. For example, self-driving cars have unique accuracy and latency  requirements-the  algorithm  must  be  able  to  respond  within  milliseconds and its  accuracy must be near-perfect since a wrong prediction can lead to serious accidents. Similarly, Google Search has a unique scale requirement since most companies don't process 63,000 search queries a second, which translates to 234 million search  queries  an  hour,  like  Google  does. 1 These  companies  will  likely  need  to develop  their  own  highly  specialized  infrastructure.  Google  developed  a  large  part of their internal infrastructure for search; so did self-driving car companies like Tesla and Waymo. 2 It' s common that part of specialized infrastructure is later made public and adopted by other companies. For example, Google extended their internal cloud infrastructure to the public, resulting in Google Cloud Platform.

In  the  middle  of  the  spectrum  are  the  majority  of  companies,  those  who  use  ML for  multiple  common  applications-a  fraud  detection  model,  a  price  optimization model, a churn prediction model, a recommender system, etc.-at reasonable scale. 'Reasonable scale' refers to companies that work with data in the order of gigabytes and terabytes, instead of petabytes, a day. Their data science team might range from 10  to  hundreds  of  engineers. 3 This  category  might  include  any  company  from  a 20-person  startup  to  a  company  at  Zillow's  scale,  but  not  at  FAAAM  scale. 4 For example, back in 2018, Uber was adding tens of terabytes of data a day to their data lake,  and Zillow's biggest dataset was bringing in 2 terabytes of uncompressed data a day. 5 In contrast, even back in 2014, Facebook was generating 4 petabytes of data a day. 6

1 Kunal Shah, 'This Is What Makes SEO Important for Every Business,' Entrepreneur India , May 11, 2020, https://oreil.ly/teQlX .

2 For a sneak peek into Tesla's compute infrastructure for ML, I highly recommend watching the recording of Tesla AI Day 2021 on YouTube.

3 The definition for 'reasonable scale' was inspired by Jacopo Tagliabue in his paper 'You Do Not Need a Bigger Boat: Recommendations at Reasonable Scale in a (Mostly) Serverless and Open Stack, ' arXiv , July 15, 2021, https://oreil.ly/YNRZQ . For more discussion on reasonable scale, see 'ML and MLOps at a Reasonable Scale' by Ciro Greco (October 2021).

4 FAAAM is short for Facebook, Apple, Amazon, Alphabet, Microsoft.

5 Reza Shiftehfar, 'Uber's Big Data Platform: 100+ Petabytes with Minute Latency, ' Uber Engineering , October 17, 2018, https://oreil.ly/6Ykd3 ; Kaushik Krishnamurthi, 'Building a Big Data Pipeline to Process Clickstream Data,' Zillow, April 6, 2018, https://oreil.ly/SGmNe .

6 Nathan Bronson and Janet Wiener, 'Facebook's Top Open Data Problems,' Meta, October 21, 2014, https://oreil.ly/p6QjX .

Companies  in  the  middle  of  the  spectrum  will  likely  benefit  from  generalized  ML infrastructure that is being increasingly standardized (see Figure 10-1). In this book, we'll focus on the infrastructure for the vast majority of ML applications at a reasonable scale.

Figure 10-1. Infrastructure requirements for companies at different production scales

![Image](output_content/DMLS_artifacts/image_000100_9f3786c9e889ebe756bc597474f02b67e9bc13f57c28b31c71c6967f921027f2.png)

In order to set up the right infrastructure for your needs, it's important to understand exactly what infrastructure means and what it consists of. According to Wikipedia, in the physical world, 'infrastructure is the set of fundamental facilities and systems that support the sustainable functionality of households and firms. ' 7 In the ML world, infrastructure is the set of fundamental facilities that support the development and maintenance of ML systems. What should be considered the 'fundamental facilities' varies greatly from company to company, as discussed earlier in this chapter. In this section, we will examine the following four layers:

Storage and compute

The storage layer is where data is collected and stored. The compute layer provides the compute needed to run your ML workloads such as training a model, computing features, generating features, etc.

## Resource management

Resource management comprises tools to schedule and orchestrate your workloads  to  make  the  most  out  of  your  available  compute  resources.  Examples  of tools in this category include Airflow, Kubeflow, and Metaflow.

7 Wikipedia, s.v. 'Infrastructure, ' https://oreil.ly/YaIk8 .

ML platform

This  provides  tools  to  aid  the  development  of  ML  applications  such  as  model stores,  feature  stores,  and  monitoring  tools.  Examples  of  tools  in  this  category include SageMaker and MLflow.

Development environment

This is usually referred to as the dev environment; it is where code is written and experiments are run. Code needs to be versioned and tested. Experiments need to be tracked.

These  four  different  layers  are  shown  in  Figure  10-2.  Data  and  compute  are  the essential resources needed for any ML project, and thus the storage and compute layer forms the infrastructural foundation for any company that wants to apply ML. This layer is also the most abstract to a data scientist. We'll discuss this layer first because these resources are the easiest to explain.

Figure 10-2. Different layers of infrastructure for ML

![Image](output_content/DMLS_artifacts/image_000101_68ac19005fdaa2ce3c48dabe66774f9a0b284b9cec358373597b1404240825a4.png)

The dev environment is what data scientists have to interact with daily, and therefore, it  is  the  least  abstract  to  them.  We'll  discuss  this  category  next,  then  we'll  discuss resource  management,  a  contentious  topic  among  data  scientists-people  are  still debating whether a data scientist needs to know about this layer or not. Because 'ML platform'  is  a  relatively  new  concept  with  its  different  components  still  maturing, we'll discuss this category last, after we've familiarized ourselves with all other categories. An ML platform requires up-front investment from a company, but if it's done right, it can make the life of data scientists across business use cases at that company so much easier.

Even if two companies have the exact same infrastructure needs, their resulting infrastructure  might  look  different  depending  on  their  approaches  to  build  versus  buy decisions-i.e., what they want to build in-house versus what they want to outsource to other companies. We'll discuss the build versus buy decisions in the last part of this chapter, where we'll also discuss the hope for standardized and unified abstractions for ML infrastructure.

Let's dive in!

## Storage and Compute

ML systems work with a lot of data, and this data needs to be stored somewhere. The storage layer is  where  data  is  collected  and  stored.  At  its  simplest  form,  the  storage layer can be a hard drive disk (HDD) or a solid state disk (SSD). The storage layer can be in one place, e.g., you might have all your data in Amazon S3 or in Snowflake, or spread out over multiple locations. 8 Your storage layer can be on-prem in a private data center or on the cloud. In the past, companies might have tried to manage their own  storage  layer.  However,  in  the  last  decade,  the  storage  layer  has  been  mostly commoditized and moved to the cloud. Data storage has become so cheap that most companies just store all the data they have without the cost. 9 We've covered the data layer intensively in Chapter 3, so in this chapter, we'll focus on the compute layer.

The compute layer refers to all the compute resources a company has access to and the mechanism to determine how these resources can be used. The amount of compute resources available determines the scalability of your workloads. You can think of the compute layer as the engine to execute your jobs. At its simplest form, the compute layer can just be a single CPU core or a GPU core that does all your computation. Its most common form is cloud compute managed by a cloud provider such as AWS Elastic Compute Cloud (EC2) or GCP.

The  compute  layer  can  usually  be  sliced  into  smaller  compute  units  to  be  used concurrently. For example, a CPU core might support two concurrent threads; each thread is used as a compute unit to execute its own job. Or multiple CPU cores might be joined together to form a larger compute unit to execute a larger job. A compute unit can be created for a specific short-lived job such as an AWS Step Function or a GCP Cloud Run-the unit will be eliminated after the job finishes. A compute unit can also be created to be more 'permanent,' aka without being tied to a job, like a virtual machine. A more permanent compute unit is sometimes called an 'instance. '

8 I've seen a company whose data is spread over Amazon Redshift and GCP BigQuery, and their engineers are not very happy about it.

9 We only discuss data storage here since we've discussed data systems in Chapter 2.

However,  the  compute  layer  doesn't  always  use  threads  or  cores  as  compute  units. There  are  compute  layers  that  abstract  away  the  notions  of  cores  and  use  other units  of  computation.  For  example,  computation  engines  like  Spark  and  Ray  use 'job'  as  their  unit,  and  Kubernetes  uses  'pod, '  a  wrapper  around  containers,  as  its smallest deployable unit. While you can have multiple containers in a pod, you can't independently start or stop different containers in the same pod.

To execute a job, you first need to load the required data into your compute unit's memory,  then  execute  the  required  operations-addition,  multiplication,  division, convolution, etc.-on that data. For example, to add two arrays, you will first need to load these two arrays into memory, and then perform addition on the two arrays. If  the  compute  unit  doesn't  have  enough  memory  to  load  these  two  arrays,  the operation will be impossible without an algorithm to handle out-of-memory computation. Therefore, a compute unit is mainly characterized by two metrics: how much memory it has and how fast it runs an operation.

The memory metric can be specified using units like GB, and it's generally straightforward to evaluate: a compute unit with 8 GB of memory can handle more data in memory than a compute unit with only 2 GB, and it is generally more expensive. 10 Some  companies  care  not  only  how  much  memory  a  compute  unit  has  but  also how fast it is to load data in and out of memory, so some cloud providers advertise their  instances  as  having  'high  bandwidth  memory'  or  specify  their  instances'  I/O bandwidth.

The  operation  speed  is  more  contentious.  The  most  common  metric  is  FLOPSfloating point operations per second. As the name suggests, this metric denotes the number  of  float  point  operations  a  compute  unit  can  run  per  second.  You  might see  a  hardware  vendor  advertising  that  their  GPUs  or  TPUs  or  IPUs  (intelligence processing units) have teraFLOPS (one trillion FLOPS) or another massive number of FLOPS.

However, this metric is contentious because, first, companies that measure this metric might  have  different  ideas  on  what  is  counted  as  an  operation.  For  example,  if  a machine fuses two operations into one and executes this fused operation, 11 does this count  as  one  operation  or  two?  Second,  just  because  a  compute  unit  is  capable  of doing a trillion FLOPS doesn't mean you'll be able to execute your job at the speed of a trillion FLOPS. The ratio of the number of FLOPS a job can run to the number of FLOPs a compute unit is capable of handling is called utilization. 12 If  an instance

10 As of writing this book, an ML workload typically requires between 4 GB and 8 GB of memory; 16 GB of memory is enough to handle most ML workloads.

11 See operation fusion in the section 'Model optimization' on page 216.

12 'What Is FLOP/s and Is It a Good Measure of Performance?,' Stack Overflow, last updated October 7, 2020, https://oreil.ly/M8jPP .

is capable of doing a million FLOPs and your job runs with 0.3 million FLOPS, that's a 30% utilization rate. Of course, you' d want to have your utilization rate as high as possible.  However,  it's  near  impossible  to  achieve  100%  utilization  rate.  Depending on the hardware backend and the application, the utilization rate of 50% might be considered good or bad. Utilization also depends on how fast you can load data into memory to perform the next operations-hence the importance of I/O bandwidth. 13

When  evaluating  a  new  compute  unit,  it's  important  to  evaluate  how  long  it  will take this compute unit to do common workloads. For example, MLPerf is a popular benchmark for hardware vendors to measure their hardware performance by showing how long it will take their hardware to train a ResNet-50 model on the ImageNet dataset or use a BERT-large model to generate predictions for the SQuAD dataset.

Because  thinking  about  FLOPS  is  not  very  useful,  to  make  things  easier,  when evaluating  compute  performance,  many  people  just  look  into  the  number  of  cores a  compute  unit  has.  So  you  might  use  an  instance  with  4  CPU  cores  and  8  GB  of memory. Keep in mind that AWS uses the concept of vCPU, which stands for virtual CPU and which, for practical purposes, can be thought of as half a physical core. 14 You can see the number of cores and memory offered by some AWS EC2 and GCP instances in Figure 10-3.

Figure 10-3. Examples of GPU and TPU instances available on AWS and GCP as of February 2022. Source: Screenshots of AWS and GCP websites

![Image](output_content/DMLS_artifacts/image_000102_aa6c089974620fa154ee54dc05a4de6f97091904c23cf0859a83600834d4b00c.png)

13 For readers interested in FLOPS and bandwidth and how to optimize them for deep learning models, I recommend the post 'Making Deep Learning Go Brrrr From First Principles' (He 2022).

14 According to Amazon, 'EC2 instances support multithreading, which enables multiple threads to run concurrently on a single CPU core. Each thread is represented as a virtual CPU (vCPU) on the instance. An instance has a default number of CPU cores, which varies according to instance type. For example, an m5.xlarge instance type has two CPU cores and two threads per core by default-four vCPUs in total' ('Optimize CPU Options,' Amazon Web Services, last accessed April 2020, https://oreil.ly/eeOtd ).

## Public Cloud Versus Private Data Centers

Like data storage, the compute layer is largely commoditized. This means that instead of  setting  up  their  own  data  centers  for  storage  and  compute,  companies  can  pay cloud  providers  like  AWS  and  Azure  for  the  exact  amount  of  compute  they  use. Cloud  compute  makes  it  extremely  easy  for  companies  to  start  building  without having to worry about the compute layer. It's especially appealing to companies that have variable-sized workloads. Imagine if your workloads need 1,000 CPU cores one day of the year and only 10 CPU cores the rest of the year. If you build your own data centers, you'll need to pay for 1,000 CPU cores up front. With cloud compute, you  only  need  to  pay  for  1,000  CPU  cores  one  day  of  the  year  and  10  CPU  cores the  rest  of  the  year.  It's  convenient  to  be  able  to  just  add  more  compute  or  shut down  instances  as  needed-most  cloud  providers  even  do  that  automatically  for you-reducing engineering operational overhead. This is especially useful in ML as data science workloads are bursty. Data scientists tend to run experiments a lot for a few weeks during development, which requires a surge of compute power. Later on, during production, the workload is more consistent.

Keep in mind that cloud compute is elastic but not magical. It doesn't actually have infinite compute. Most cloud providers offer limits on the compute resources you can use at a time. Some, but not all, of these limits can be raised through petitions. For example, as of writing this book, AWS EC2's largest instance is X1e with 128 vCPUs and almost 4 TB of memory. 15 Having a lot of compute resources doesn't mean that it' s always easy to use them, especially if you have to work with spot instances to save cost. 16

Due to the cloud's elasticity and ease of use, more and more companies are choosing to pay for the cloud over building and maintaining their own storage and compute layer.  Synergy  Research  Group's  research  shows  that  in  2020,  'enterprise  spending on cloud infrastructure services [grew] by 35% to reach almost $130 billion' while 'enterprise  spending  on  data  [centers]  dropped  by  6%  to  under  $90  billion, ' 17 as shown in Figure 10-4.

15 Which costs $26.688/hour.

16 On-demand instances are instances that are available when you request them. Spot instances are instances that are available when nobody else is using them. Cloud providers tend to offer spot instances at a discount compared to on-demand instances.

17 Synergy Research Group, '2020-The Year That Cloud Service Revenues Finally Dwarfed Enterprise Spending on Data Centers, ' March 18, 2021, https://oreil.ly/uPx94 .

Figure 10-4. In 2020, enterprise spending on cloud infrastructure services grew by 35% while spending on data centers dropped by 6%. Source: Adapted from an image by Synergy Research Group

![Image](output_content/DMLS_artifacts/image_000103_2b7de1155fa85d91436d5a26206939afd541037253a9e12ad45c57396512142b.png)

While  leveraging  the  cloud  tends  to  give  companies  higher  returns  than  building their  own  storage  and  compute  layers  early  on,  this  becomes  less  defensible  as  a company grows. Based on disclosed cloud infrastructure spending by public software companies,  the  venture  capital  firm  a16z  shows  that  cloud  spending  accounts  for approximately 50% cost of revenue of these companies. 18

The high cost of the cloud has prompted companies to start moving their workloads back to their own data centers, a process called 'cloud repatriation. ' Dropbox's S-1 filing  in  2018  shows  that  the  company  was  able  to  save  $75M  over  the  two  years prior to IPO due to their infrastructure optimization overhaul-a large chunk of it consisted of moving their workloads from public cloud to their own data centers. Is the  high  cost  of  cloud  unique  to  Dropbox  because  Dropbox  is  in  the  data  storage business? Not quite. In the aforementioned analysis, a16z estimated that 'across 50 of  the  top  public  software  companies  currently  utilizing  cloud  infrastructure,  an estimated $100B of market value is being lost among them due to cloud impact on margins-relative to running the infrastructure themselves. ' 19

While getting  started  with  the  cloud  is  easy,  moving  away  from  the  cloud  is  hard. Cloud repatriation requires nontrivial up-front investment in both commodities and

Sarah Wang and Martin Casado, 'The Cost of Cloud, a Trillion Dollar Paradox, ' a16z, https://oreil.ly/3nWU3 .

18 19 Wang and Casado, 'The Cost of Cloud.'

engineering  effort.  More  and  more  companies  are  following  a  hybrid  approach: keeping most of their workloads on the cloud but slowly increasing their investment in data centers.

## On Multicloud Strategy

Another way for companies to reduce their dependence on any single cloud provider is to follow a multicloud strategy: spreading their workloads on multiple cloud providers. 20 This allows companies to architect their systems so that they can be compatible with multiple clouds, enabling them to leverage the best and most cost-effective technologies available instead of being stuck with the services provided by a single cloud provider, a situation known as vendor lock-in. A 2019 study by Gartner shows that 81% of organizations are working with two or more public cloud providers. 21  A common pattern that I've seen for ML workloads is to do training on GCP or Azure, and deployment on AWS.

The multicloud strategy doesn't usually happen by choice. As Josh Wills, one of our early  reviewers,  put  it:  'Nobody  in  their  right  mind  intends  to  use  multicloud. '  It's incredibly hard to move data and orchestrate workloads across clouds.

Often,  multicloud  just  happens  because  different  parts  of  the  organization  operate independently,  and  each  part  makes  their  own  cloud  decision.  It  can  also  happen following an acquisition-the acquired team is already on a cloud different from the host organization, and migrating hasn't happened yet.

In my work, I've seen multicloud happen due to strategic investments. Microsoft and Google are big investors in the startup ecosystem, and several companies that I work with that were previously on AWS have moved to Azure/GCP after Microsoft/Google invested in them.

## Development Environment

The  dev  environment  is  where  ML  engineers  write  code,  run  experiments,  and interact  with  the  production  environment  where  champion  models  are  deployed and  challenger  models  evaluated.  The  dev  environment  consists  of  the  following components: IDE (integrated development environment), versioning, and CI/CD.

If you're a data scientist or ML engineer who writes code daily, you're probably very familiar with all these tools and might wonder what there is to say about them. In my experience, outside of a handful of tech companies, the dev environment is severely

20 Laurence Goasduff, 'Why Organizations Choose a Multicloud Strategy,' Gartner, May 7, 2019, https://oreil.ly/ZiqzQ .

21 Goasduff, 'Why Organizations Choose a Multicloud Strategy.'

underrated  and  underinvested  in  at  most  companies.  According  to  Ville  Tuulos  in his book Effective Data Science Infrastructure , 'you would be surprised to know how many companies have well-tuned, scalable production infrastructure but the question of how the code is developed, debugged, and tested in the first place is solved in an ad-hoc manner.' 22

He  suggested  that  'if  you  have  time  to  set  up  only  one  piece  of  infrastructure well, make it the development environment for data scientists. ' Because the dev environment is where engineers work, improvements in the dev environment translate directly into improvements in engineering productivity.

In this section, we'll first  cover  different  components of the dev environment, then we'll  discuss  the  standardization  of  the  dev  environment  before  we  discuss  how  to bring your changes from the dev environment to the production environment with containers.

## Dev Environment Setup
