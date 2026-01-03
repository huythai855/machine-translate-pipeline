
![Image](output_content/DMLS_artifacts/image_000013_fbac9f8fa7e9c13ad9128d75babc0400d01797bdcbd5cbaf5924d59465619c34.png)

## Classification versus regression

Classification models classify inputs into different categories. For example, you want to  classify  each  email  to  be  either  spam  or  not  spam.  Regression  models  output  a continuous value. An example is a house prediction model that outputs the price of a given house.

A regression model can easily be framed as a classification model and vice versa. For example, house prediction can become a classification task if we quantize the house prices into buckets such as under $100,000, $100,000-$200,000, $200,000-$500,000, and so forth and predict the bucket the house should be in.

The email classification model can become a regression model if we make it output values between 0 and 1, and decide on a threshold to determine which values should be  SPAM  (for  example,  if  the  value  is  above  0.5,  the  email  is  spam),  as  shown  in Figure 2-4.

Figure 2-4. The email classification task can also be framed as a regression task

![Image](output_content/DMLS_artifacts/image_000014_72c5b3fb431044c1f307dd54b927381185fc1dab795b067245a1593aa7fd5c56.png)

## Binary versus multiclass classification

Within classification problems, the fewer classes there are to classify, the simpler the problem is.  The  simplest  is binary  classification ,  where  there  are  only  two  possible classes.  Examples  of  binary  classification  include  classifying  whether  a  comment  is toxic, whether a lung scan shows signs of cancer, whether a transaction is fraudulent. It' s  unclear  whether  this  type  of  problem  is  common  in  the  industry  because  they are  common  in  nature  or  simply  because  ML  practitioners  are  most  comfortable handling them.

When there are more than two classes, the problem becomes multiclass classification . Dealing with binary classification problems is much easier than dealing with multiclass problems. For example, calculating F1 and visualizing confusion matrices are a lot more intuitive when there are only two classes.

When the  number  of  classes  is  high,  such  as  disease  diagnosis  where  the  number of  diseases  can  go  up  to  thousands  or  product  classifications  where  the  number  of products  can  go  up  to  tens  of  thousands,  we  say  the  classification  task  has high cardinality . High cardinality problems can be very challenging. The first challenge is in data collection. In my experience, ML models typically need at least 100 examples for each class to learn to classify that class. So if you have 1,000 classes, you already need at least 100,000 examples. The data collection can be especially difficult for rare classes. When you have thousands of classes, it's likely that some of them are rare.

When the number of classes is large, hierarchical  classification  might  be  useful.  In hierarchical classification, you have a classifier to first classify each example into one of the large groups. Then you have another classifier to classify this example into one of the subgroups. For example, for product classification, you can first classify each product into one of the four main categories: electronics, home and kitchen, fashion, or pet supplies. After a product has been classified into a category, say fashion, you can use another classifier to put this product into one of the subgroups: shoes, shirts, jeans, or accessories.

## Multiclass versus multilabel classification

In  both  binary  and  multiclass  classification,  each  example  belongs  to  exactly  one class. When an example can belong to multiple classes, we have a multilabel classification problem.  For  example,  when  building  a  model  to  classify  articles  into  four topics-tech, entertainment, finance, and politics-an article can be in both tech and finance.

There are two major approaches to multilabel classification problems. The first is to treat  it  as  you  would  a  multiclass  classification.  In  multiclass  classification,  if  there are four possible classes [tech, entertainment, finance, politics] and the label for an example  is  entertainment,  you  represent  this  label  with  the  vector  [0,  1,  0,  0].  In multilabel classification, if an example has both labels entertainment and finance, its label will be represented as [0, 1, 1, 0].

The second approach is to turn it into a set of binary classification problems. For the article classification problem, you can have four models corresponding to four topics, each model outputting whether an article is in that topic or not.

Out of all task types, multilabel classification is usually the one that I've seen companies  having  the  most  problems  with.  Multilabel  means  that  the  number  of  classes an  example  can  have  varies  from  example  to  example.  First,  this  makes  it  difficult for label annotation since it increases the label multiplicity problem that we discuss in  Chapter  4.  For  example,  an  annotator  might  believe  an  example  belongs  to  two classes while another annotator might believe the same example to belong in only one class, and it might be difficult resolving their disagreements.

Second, this varying number of classes makes it hard to extract predictions from raw probability.  Consider  the  same  task  of  classifying  articles  into  four  topics.  Imagine that, given an article, your model outputs this raw probability distribution: [0.45, 0.2, 0.02, 0.33]. In the multiclass setting, when you know that an example can belong to only one category, you simply pick the category with the highest probability, which is  0.45  in  this  case.  In  the  multilabel  setting,  because  you  don't  know  how  many categories  an  example  can  belong  to,  you  might  pick  the  two  highest  probability categories  (corresponding  to  0.45  and  0.33)  or  three  highest  probability  categories (corresponding to 0.45, 0.2, and 0.33).

## Multiple ways to frame a problem

Changing the way you frame your problem might make your problem significantly harder or easier. Consider the task of predicting what app a phone user wants to use next.  A  naive  setup  would  be  to  frame  this  as  a  multiclass  classification  task-use the user's and environment's features (user demographic information, time, location, previous apps used) as input, and output a probability distribution for every single app on the user's phone. Let N be the number of apps you want to consider recommending to  a  user.  In  this  framing,  for  a  given  user  at  a  given  time,  there  is  only one prediction  to  make,  and  the  prediction  is  a  vector  of  the  size N .  This  setup  is visualized in Figure 2-5.

Figure 2-5. Given the problem of predicting the app a user will most likely open next, you can frame it as a classification problem. The input is the user's features and environment's features. The output is a distribution over all apps on the phone.

![Image](output_content/DMLS_artifacts/image_000015_d69c9c46a982fa7fc8e0c2bca6fb122a51c84c54acd2f9f001537a6ed607d81f.png)

This  is  a  bad  approach  because  whenever  a  new  app  is  added,  you  might  have  to retrain your model from scratch, or at least retrain all the components of your model whose number of parameters depends on N .  A better approach is to frame this as a regression task. The input is the user's, the environment's, and the app's features. The output is  a  single  value  between  0  and  1;  the  higher  the  value,  the  more  likely  the user will open the app given the context. In this framing, for a given user at a given time, there are N predictions to make, one for each app, but each prediction is just a number. This improved setup is visualized in Figure 2-6.

Figure 2-6. Given the problem of predicting the app a user will most likely open next, you can frame it as a regression problem. The input is the user's features, environment's features, and an app's features. The output is a single value between 0 and 1 denoting how likely the user will be to open the app given the context.

![Image](output_content/DMLS_artifacts/image_000016_3655e8f939ed8de55088da625a4781f57cd26cfafce0be8804bc344a72fb8087.png)

In this new framing, whenever there's a new app you want to consider recommending to  a  user,  you  simply  need  to  use  new  inputs  with  this  new  app's  feature  instead  of having to retrain your model or part of your model from scratch.

## Objective Functions

To learn, an ML model needs an objective function to guide the learning process. 12 An objective function is also called a loss function, because the objective of the learning process is usually to minimize (or optimize) the loss caused by wrong predictions. For supervised ML, this loss can be computed by comparing the model's outputs with the ground truth labels using a measurement like root mean squared error (RMSE) or cross entropy.

To illustrate this point, let's again go back to the previous task of classifying articles into  four  topics  [tech,  entertainment,  finance,  politics].  Consider  an  article  that belongs to the politics class, e.g., its ground truth label is [0, 0, 0, 1]. Imagine that, given  this  article,  your  model  outputs  this  raw  probability  distribution:  [0.45,  0.2, 0.02,  0.33].  The  cross  entropy  loss  of  this  model,  given  this  example,  is  the  cross entropy of [0.45, 0.2, 0.02, 0.33] relative to [0, 0, 0, 1]. In Python, you can calculate cross entropy with the following code:

12 Note that objective functions are mathematical functions, which are different from the business and ML objectives we discussed earlier in this chapter.

```
import numpy as np def cross_entropy(p, q): return -sum([p[i] * np.log(q[i]) for i in range(len(p))]) p = [0, 0, 0, 1] q = [0.45, 0.2, 0.02, 0.33] cross_entropy(p, q)
```

Choosing an objective function is usually straightforward, though not because objective  functions  are  easy.  Coming  up  with  meaningful  objective  functions  requires algebra knowledge, so most ML engineers just use common loss functions like RMSE or MAE (mean absolute error) for regression, logistic loss (also log loss) for binary classification, and cross entropy for multiclass classification.

## Decoupling objectives

Framing ML problems can be tricky when you want to minimize multiple objective functions. Imagine you're building a system to rank items on users' newsfeeds. Your original goal is to maximize users' engagement. You want to achieve this goal through the following three objectives:

- Filter out spam
- Filter out NSFW content
- Rank posts by engagement: how likely users will click on it

However, you quickly learned that optimizing for users' engagement alone can lead to questionable ethical concerns. Because extreme posts tend to get more engagements, your  algorithm  learned  to  prioritize  extreme  content. 13 Y ou  want  to  create  a  more wholesome  newsfeed.  So  you  have  a  new  goal:  maximize  users'  engagement  while minimizing the spread of extreme views and misinformation. To obtain this goal, you add two new objectives to your original plan:

- Filter out spam
- Filter out NSFW content
- Filter out misinformation
- Rank posts by quality
- Rank posts by engagement: how likely users will click on it

13 Joe Kukura, 'Facebook Employee Raises Powered by 'Really Dangerous' Algorithm That Favors Angry Posts,' SFist , September 24, 2019, https://oreil.ly/PXtGi ; Kevin Roose, 'The Making of a YouTube Radical,' New York Times , June 8, 2019, https://oreil.ly/KYqzF .

|

Now two objectives are in conflict with each other. If a post is engaging but it's of questionable quality, should that post rank high or low?

An objective is represented by an objective function. To rank posts by quality, you first need to predict posts' quality, and you want posts' predicted quality to be as close to their actual quality as possible. Essentially, you want to minimize quality\_loss : the difference between each post's predicted quality and its true quality. 14

Similarly, to rank posts by engagement, you first need to predict the number of clicks each  post  will  get.  Y ou  want  to  minimize engagement\_loss :  the  difference  between each post's predicted clicks and its actual number of clicks.

One approach is to combine these two losses into one loss and train one model to minimize that loss:

loss = ɑ quality\_loss + β engagement\_loss

You can randomly test out different values of α and β to  find  the  values  that  work best. If you want to be more systematic about tuning these values, you can check out Pareto optimization, 'an area of multiple criteria decision making that is concerned with mathematical optimization problems involving more than one objective function to be optimized simultaneously. ' 15

A problem with this approach is that each time you tune α and β -for example, if the quality of your users' newsfeeds goes up but users' engagement goes down, you might want to decrease α and increase β -you'll have to retrain your model.

Another approach is to train two different models, each optimizing one loss. So you have two models:

quality\_model

Minimizes quality\_loss and outputs the predicted quality of each post engagement\_model

Minimizes engagement\_loss and outputs the predicted number of clicks of each post

14 For simplicity, let's pretend for now that we know how to measure a post's quality.

15 Wikipedia, s.v. 'Pareto optimization, ' https://oreil.ly/NdApy . While you're at it, you might also want to read Jin and Sendhoff's great paper on applying Pareto optimization for ML, in which the authors claimed that 'machine learning is inherently a multiobjective task' (Yaochu Jin and Bernhard Sendhoff, 'Pareto-Based Multiobjective Machine Learning: An Overview and Case Studies,' IEEE Transactions on Systems, Man, and Cybernetics-Part C: Applications and Reviews 38, no. 3 [May 2008], https://oreil.ly/f1aKk ).

You can combine the models' outputs and rank posts by their combined scores:

ɑ quality\_score + β engagement\_score

Now you can tweak α and β without retraining your models!

In  general,  when  there  are  multiple  objectives,  it's  a  good  idea  to  decouple  them first because it makes model development and maintenance easier. First, it's easier to tweak  your  system  without  retraining  models,  as  previously  explained.  Second,  it's easier  for  maintenance  since  different  objectives  might  need  different  maintenance schedules.  Spamming  techniques  evolve  much  faster  than  the  way  post  quality  is perceived, so spam filtering systems need updates at a much higher frequency than quality-ranking systems.

## Mind Versus Data

Progress in the last decade shows that the success of an ML system depends largely on the data it was trained on. Instead of focusing on improving ML algorithms, most companies focus on managing and improving their data. 16

Despite the success of models using massive amounts of data, many are skeptical of the  emphasis  on  data  as  the  way  forward.  In  the  last  five  years,  at  every  academic conference I attended, there were always some public debates on the power of mind versus data. Mind might be disguised as inductive biases or intelligent architectural designs. Data might be grouped together with computation since more data tends to require more computation.

In  theory,  you  can  both  pursue  architectural  designs  and  leverage  large  data  and computation, but spending time on one often takes time away from another. 17

In  the  mind-over-data  camp,  there's  Dr.  Judea  Pearl,  a  Turing  Award  winner  best known for  his  work  on  causal  inference  and  Bayesian  networks.  The  introduction to his book The Book of Why is  entitled 'Mind over Data, ' in which he emphasizes: 'Data is profoundly dumb.' In one of his more controversial posts on Twitter in 2020, he expressed his strong opinion against ML approaches that rely heavily on data and warned that data-centric ML people might be out of a job in three to five years: 'ML will not be the same in 3-5 years, and ML folks who continue to follow the current data-centric paradigm will find themselves outdated, if not jobless. Take note. ' 18

16 Anand Rajaraman, 'More Data Usually Beats Better Algorithms,' Datawocky , March 24, 2008, https://oreil.ly/wNwhV .

17 Rich Sutton, 'The Bitter Lesson, ' March 13, 2019, https://oreil.ly/RhOp9 .

18 Tweet by Dr. Judea Pearl (@yudapearl), September 27, 2020, https://oreil.ly/wFbHb .

There's also a milder opinion from Professor Christopher Manning, director of the Stanford  Artificial  Intelligence  Laboratory,  who  argued  that  huge  computation  and a  massive  amount  of  data  with  a  simple  learning  algorithm  create  incredibly  bad learners.  The  structure  allows  us  to  design  systems  that  can  learn  more  from  less data. 19

Many people in ML today are in the data-over-mind camp. Professor Richard Sutton, a  professor  of  computing  science  at  the  University  of  Alberta  and  a  distinguished research  scientist  at  DeepMind,  wrote  a  great  blog  post  in  which  he  claimed  that researchers who chose to pursue intelligent designs over methods that leverage computation  will  eventually  learn  a  bitter  lesson:  'The  biggest  lesson  that  can  be  read from 70 years of AI research is that general methods that leverage computation are ultimately the most effective, and by a large margin.… Seeking an improvement that makes  a  difference  in  the  shorter  term,  researchers  seek  to  leverage  their  human knowledge  of  the  domain,  but  the  only  thing  that  matters  in  the  long  run  is  the leveraging of computation. ' 20

When asked how Google Search was doing so well, Peter Norvig, Google's director of search quality, emphasized the importance of having a large amount of data over intelligent algorithms in their success: 'We don't have better algorithms. We just have more data.' 21

Dr.  Monica  Rogati,  former  VP  of  data  at  Jawbone,  argued  that  data  lies  at  the foundation of data science, as shown in Figure 2-7. If you want to use data science, a discipline of which ML is a part of, to improve your products or processes, you need to start with building out your data, both in terms of quality and quantity. Without data, there's no data science.

The debate isn't about whether finite data is necessary, but whether it's sufficient. The term finite here is important, because if we had infinite data, it might be possible for us to look up the answer. Having a lot of data is different from having infinite data.

19 'Deep Learning and Innate Priors' (Chris Manning versus Yann LeCun debate), February 2, 2018, video, 1:02:55, https://oreil.ly/b3hb1 .

20 Sutton, 'The Bitter Lesson. '

21 Alon Halevy, Peter Norvig, and Fernando Pereira, 'The Unreasonable Effectiveness of Data, ' IEEE Computer Society , March/April 2009, https://oreil.ly/WkN6p .

Figure 2-7. The data science hierarchy of needs. Source: Adapted from an image by Monica Rogati 22

![Image](output_content/DMLS_artifacts/image_000017_ecbcb53dd5c502e076dead54a1e94566a61381608b8a3a7add57e884d6de011c.png)

Regardless  of  which  camp  will  prove  to  be  right  eventually,  no  one  can  deny  that data is essential, for now. Both the research and industry trends in the recent decades show the success of ML relies more and more on the quality and quantity of data. Models are getting  bigger  and  using  more  data.  Back  in  2013,  people  were  getting excited when the One Billion Word Benchmark for Language Modeling was released, which contains 0.8 billion tokens. 23 Six years later, OpenAI's GPT-2 used a dataset of 10 billion tokens. And another year later, GPT-3 used 500 billion tokens. The growth rate of the sizes of datasets is shown in Figure 2-8.

22 Monica Rogati, 'The AI Hierarchy of Needs,' Hackernoon Newsletter , June 12, 2017, https://oreil.ly/3nxJ8 .

23 Ciprian Chelba, Tomas Mikolov, Mike Schuster, Qi Ge, Thorsten Brants, Phillipp Koehn, and Tony Robinson, 'One Billion Word Benchmark for Measuring Progress in Statistical Language Modeling,' arXiv , December 11, 2013, https://oreil.ly/1AdO6 .

Figure 2-8. The size of the datasets (log scale) used for language models over time

![Image](output_content/DMLS_artifacts/image_000018_5e74b6786479900c2fbe16068a07b1f0a459293e0e2356a2b22c6295158df446.png)

Even  though  much  of  the  progress  in  deep  learning  in  the  last  decade  was  fueled by  an  increasingly  large  amount  of  data,  more  data  doesn't  always  lead  to  better performance for your model. More data at lower quality, such as data that is outdated or data with incorrect labels, might even hurt your model's performance.

## Summary

I hope that this chapter has given you an introduction to ML systems design and the considerations we need to take into account when designing an ML system.

Every project must start with why this project needs to happen, and ML projects are no exception. We started the chapter with an assumption that most businesses don't care about ML metrics unless they can move business metrics. Therefore, if an ML system is built for a business, it must be motivated by business objectives, which need to be translated into ML objectives to guide the development of ML models.

Before  building  an  ML  system,  we  need  to  understand  the  requirements  that  the system needs to meet to be considered a good system. The exact requirements vary from use case to use case, and in this chapter, we focused on the four most general requirements:  reliability,  scalability,  maintainability,  and  adaptability.  Techniques  to satisfy each of these requirements will be covered throughout the book.

Building an ML system isn't a one-off task but an iterative process. In this chapter, we discussed the iterative process to develop an ML system that met those preceding requirements.

We ended the chapter on a philosophical discussion of the role of data in ML systems. There are still many people who believe that having intelligent algorithms will eventually trump having a large amount of data. However, the success of systems including AlexNet, BERT, and GPT showed that the progress of ML in the last decade relies on having access to a large amount of data. 24 Regardless of whether data can overpower intelligent design, no one can deny the importance of data in ML. A nontrivial part of this book will be devoted to shedding light on various data questions.

Complex ML systems are made up of simpler building blocks. Now that we've covered  the  high-level  overview  of  an  ML  system  in  production,  we'll  zoom  in  to  its building  blocks  in  the  following  chapters,  starting  with  the  fundamentals  of  data engineering in the next chapter. If any of the challenges mentioned in this chapter seem  abstract  to  you,  I  hope  that  specific  examples  in  the  following  chapters  will make them more concrete.

24 Alex Krizhevsky, Ilya Sutskever, and Geoffrey E Hinton, 'ImageNet Classification with Deep Convolutional Neural Networks,' in Advances in Neural Information Processing Systems , vol. 25, ed. F. Pereira, C.J. Burges, L. Bottou, and K.Q. Weinberger (Curran Associates, 2012), https://oreil.ly/MFYp9 ; Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova, 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,' arXiv , 2019, https://oreil.ly/TN8fN ; 'Better Language Models and Their Implications, ' OpenAI blog, February 14, 2019, https://oreil.ly/SGV7g .

## CHAPTER 3 Data Engineering Fundamentals

The  rise  of  ML  in  recent  years  is  tightly  coupled  with  the  rise  of  big  data.  Large data  systems,  even  without  ML,  are  complex.  If  you  haven't  spent  years  and  years working with them, it's easy to get lost in acronyms. There are many challenges and possible  solutions  that  these  systems  generate.  Industry  standards,  if  there  are  any, evolve quickly as new tools come out and the needs of the industry expand, creating a dynamic and ever-changing environment. If you look into the data stack for different tech companies, it might seem like each is doing its own thing.

In this chapter, we'll cover the basics of data engineering that will, hopefully, give you a steady piece of land to stand on as you explore the landscape for your own needs. We'll start with different sources of data that you might work with in a typical ML project.  We'll  continue  to  discuss  the  formats  in  which  data  can  be  stored.  Storing data is only interesting if you intend on retrieving that data later. To retrieve stored data, it's important to know not only how it's formatted but also how it's structured. Data models define how the data stored in a particular data format is structured.

If  data  models  describe  the  data  in  the  real  world,  databases  specify  how  the  data should  be  stored  on  machines.  We'll  continue  to  discuss  data  storage  engines, also  known  as  databases,  for  the  two  major  types  of  processing:  transactional  and analytical.

When working with data in production, you usually work with data across multiple processes  and  services.  For  example,  you  might  have  a  feature  engineering  service that  computes features  from  raw  data,  and  a  prediction  service  to  generate  predictions based on computed features. This means that you'll have to pass computed features from the feature engineering service to the prediction service. In the following section of the chapter, we'll discuss different modes of data passing across processes.

During  the  discussion  of  different  modes  of  data  passing,  we'll  learn  about  two distinct types of data: historical data in data storage engines, and streaming data in real-time  transports.  These  two  different  types  of  data  require  different  processing paradigms, which we'll discuss in the section 'Batch Processing Versus Stream Processing' on page 78.

Knowing how to collect, process, store, retrieve, and process an increasingly growing amount of data is essential to people who want to build ML systems in production. If  you're  already  familiar  with  data  systems,  you  might  want  to  move  directly  to Chapter 4 to learn more about how to sample and generate labels to create training data. If you want to learn more about data engineering from a systems perspective, I  recommend Martin Kleppmann's excellent book Designing Data-Intensive Applications (O'Reilly, 2017).

## Data Sources

An ML system can work with data from many different sources. They have different characteristics,  can  be  used  for  different  purposes,  and  require  different  processing methods. Understanding the sources your data comes from can help you use your data  more  efficiently.  This  section  aims  to  give  a  quick  overview  of  different  data sources to those unfamiliar with data in production. If you've already worked with ML in production for a while, feel free to skip this section.

One  source  is user  input  data ,  data  explicitly  input  by  users.  User  input  can  be text,  images,  videos,  uploaded  files,  etc.  If  it's  even  remotely  possible  for  users  to input wrong data, they are going to do it. As a result, user input data can be easily malformatted.  Text  might  be  too  long  or  too  short.  Where  numerical  values  are expected, users might accidentally enter text. If you let users upload files, they might upload files in the wrong formats. User input data requires more heavy-duty checking and processing.

On top of that, users also have little patience. In most cases, when we input data, we expect to get results back immediately. Therefore, user input data tends to require fast processing.

Another  source  is system-generated  data .  This  is  the  data  generated  by  different components of your systems, which include various types of logs and system outputs such as model predictions.

Logs can record the state and significant events of the system, such as memory usage, number of instances, services called, packages used, etc. They can record the results of different jobs, including large batch jobs for data processing and model training. These types of logs provide visibility into how the system is doing. The main purpose of this visibility is for debugging and potentially improving the application. Most of the  time,  you  don't  have  to  look  at  these  types  of  logs,  but  they  are  essential  when something is on fire.

Because  logs  are  system  generated,  they  are  much  less  likely  to  be  malformatted the way user input data is. Overall, logs don't need to be processed as soon as they arrive, the way you would want to process user input data. For many use cases, it's acceptable  to  process  logs  periodically,  such  as  hourly  or  even  daily.  However,  you might still want to process your logs fast to be able to detect and be notified whenever something interesting happens. 1

Because debugging ML systems is hard, it's a common practice to log everything you can. This means that your volume of logs can grow very, very quickly. This leads to two problems. The first is that it can be hard to know where to look because signals are lost in the noise. There have been many services that process and analyze logs, such as Logstash, Datadog, Logz.io, etc. Many of them use ML models to help you process and make sense of your massive number of logs.

The second problem is how to store a rapidly growing number of logs. Luckily, in most cases, you only have to store logs for as long as they are useful and can discard them when they are no longer relevant for you to debug your current system. If you don't have to access your logs frequently, they can also be stored in low-access storage that costs much less than higher-frequency-access storage. 2

The system also generates data to record users' behaviors, such as clicking, choosing a suggestion, scrolling, zooming, ignoring a pop-up, or spending an unusual amount of time on certain pages. Even though this is system-generated data, it's still considered part of user data and might be subject to privacy regulations. 3

1 'Interesting' in production usually means catastrophic, such as a crash or when your cloud bill hits an astronomical amount.

2 As of November 2021, AWS S3 Standard, the storage option that allows you to access your data with the latency of milliseconds, costs about five times more per GB than S3 Glacier, the storage option that allows you to retrieve your data with a latency from between 1 minute to 12 hours.

3 An ML engineer once mentioned to me that his team only used users' historical product browsing and purchases to make recommendations on what they might like to see next. I responded: 'So you don't use personal data at all?' He looked at me, confused. 'If you meant demographic data like users' age, location, then no, we don't. But I' d say that a person's browsing and purchasing activities are extremely personal. '

There are also internal databases , generated by various services and enterprise applications  in  a  company.  These  databases  manage  their  assets  such  as  inventory,  customer relationship,  users,  and  more.  This  kind  of  data  can  be  used  by  ML  models directly or by various components of an ML system. For example, when users enter a  search  query  on  Amazon,  one  or  more  ML  models  process  that  query  to  detect its  intention-if  someone  types  in  'frozen, '  are  they  looking  for  frozen  foods  or Disney's Frozen franchise?-then  Amazon needs to check its  internal  databases  for the availability of these products before ranking them and showing them to users.

Then there's the wonderfully weird world of third-party data .  First-party data is the data that your company already collects about your users or customers. Second-party data  is  the  data  collected  by  another  company  on  their  own  customers  that  they make available  to  you,  though  you'll  probably  have  to  pay  for  it.  Third-party  data companies collect data on the public who aren't their direct customers.

The rise  of  the  internet  and  smartphones  has  made  it  much  easier  for  all  types  of data to be collected. It used to be especially easy with smartphones since each phone used to have a unique advertiser ID-iPhones with Apple's Identifier for Advertisers (IDFA)  and  Android  phones  with  their  Android  Advertising  ID  (AAID)-which acted as a unique ID to aggregate all activities on a phone. Data from apps, websites, check-in services, etc. are collected and (hopefully) anonymized to generate activity history for each person.

Data of all kinds can be bought, such as social media activities, purchase history, web browsing habits, car rentals, and political leaning for different demographic groups getting as granular as men, age 25-34, working in tech, living in the Bay Area. From this data, you can infer information such as people who like brand A also like brand B.  This  data  can  be  especially  helpful  for  systems  such  as  recommender systems to generate results relevant to users' interests. Third-party data is usually sold after being cleaned and processed by vendors.

However,  as  users  demand  more  data  privacy,  companies  have  been  taking  steps to  curb  the  usage  of  advertiser  IDs.  In  early  2021,  Apple  made  their  IDFA  opt-in. This  change  has  reduced  significantly  the  amount  of  third-party  data  available  on iPhones, forcing many companies to focus more on first-party data. 4 To  fight  back this change, advertisers have been investing in workarounds. For example, the China Advertising  Association,  a  state-supported  trade  association  for  China's  advertising industry,  invested  in  a  device  fingerprinting  system  called  CAID  that  allowed  apps like TikTok and Tencent to keep tracking iPhone users. 5

4 John Koetsier, ' Apple Just Crippled IDFA, Sending an $80 Billion Industry Into Upheaval, ' Forbes , June 24, 2020, https://oreil.ly/rqPX9 .

5 Patrick McGee and Yuan Yang, 'TikTok Wants to Keep Tracking iPhone Users with State-Backed Workaround,' Ars Technica , March 16, 2021, https://oreil.ly/54pkg .

## Data Formats

Once you have data, you might want to store it (or 'persist' it, in technical terms). Since your data comes from multiple sources with different access patterns, 6 storing your data isn't always straightforward and, for some cases, can be costly. It's important to think about how the data will be used in the future so that the format you use will make sense. Here are some of the questions you might want to consider:

- How do I store multimodal data, e.g., a sample that might contain both images and texts?
- Where do I store my data so that it's cheap and still fast to access?
- How do I store complex models so that they can be loaded and run correctly on different hardware?

The process of converting a data structure or object state into a format that can be stored  or  transmitted  and  reconstructed  later  is data  serialization .  There  are  many, many  data  serialization  formats.  When  considering  a  format  to  work  with,  you might  want  to  consider  different  characteristics  such  as  human  readability,  access patterns, and whether it's based on text or binary, which influences the size of its files. Table 3-1 consists of just a few of the common formats that you might encounter in your work. For a more comprehensive list, check out the wonderful Wikipedia page 'Comparison of Data-Serialization Formats'.

Table 3-1. Common data formats and where they are used

| Format   | Binary/Text    | Human-readable   | Example use cases             |
|----------|----------------|------------------|-------------------------------|
| JSON     | Text           | Yes              | Everywhere                    |
| CSV      | Text           | Yes              | Everywhere                    |
| Parquet  | Binary         | No               | Hadoop, Amazon Redshift       |
| Avro     | Binary primary | No               | Hadoop                        |
| Protobuf | Binary primary | No               | Google, TensorFlow (TFRecord) |
| Pickle   | Binary         | No               | Python, PyTorch serialization |

We'll go over a few of these formats, starting with JSON. We'll also go over the two formats that are common and represent two distinct paradigms: CSV and Parquet.

6 ' Access pattern' means the pattern in which a system or program reads or writes data.

## JSON

JSON, JavaScript Object Notation, is everywhere. Even though it was derived from JavaScript,  it's  language-independent-most  modern  programming  languages  can generate and parse JSON. It's human-readable. Its key-value pair paradigm is simple but  powerful,  capable  of  handling  data  of  different  levels  of  structuredness.  For example, your data can be stored in a structured format like the following:

```
{ "firstName" : "Boatie", "lastName" : "McBoatFace", "isVibing" : true , "age" : 12, "address" : { "streetAddress" : "12 Ocean Drive", "city" : "Port Royal", "postalCode" : "10021-3100" } }
```

The same data can also be stored in an unstructured blob of text like the following:

```
{ "text" : "Boatie McBoatFace, aged 12, is vibing, at 12 Ocean Drive, Port Royal, 10021-3100" }
```

Because  JSON  is  ubiquitous,  the  pain  it  causes  can  also  be  felt  everywhere.  Once you've  committed  the  data  in  your  JSON  files  to  a  schema,  it's  pretty  painful  to retrospectively go back to change the schema. JSON files are text files, which means they take up a lot of space, as we'll see in the section 'Text Versus Binary Format' on page 57.

## Row-Major Versus Column-Major Format

The  two  formats  that  are  common  and  represent  two  distinct  paradigms  are  CSV and Parquet. CSV (comma-separated values) is row-major, which means consecutive elements in a row are stored next to each other in memory. Parquet is column-major, which means consecutive elements in a column are stored next to each other.

Because modern computers process sequential data more efficiently than nonsequential  data,  if  a  table  is  row-major,  accessing  its  rows  will  be  faster  than  accessing  its columns in expectation.  This  means  that  for  row-major  formats,  accessing  data  by rows is expected to be faster than accessing data by columns.

|

Imagine we have a dataset of 1,000 examples, and each example has 10 features. If we consider each example as a row and each feature as a column, as is often the case in ML, then the row-major formats like CSV are better for accessing examples, e.g., accessing  all  the  examples  collected  today.  Column-major  formats  like  Parquet  are better for accessing features, e.g., accessing the timestamps of all your examples. See Figure 3-1.

Figure 3-1. Row-major versus column-major formats

![Image](output_content/DMLS_artifacts/image_000019_83a27384e4da2f1dd06709c436f3bcf7216735f53a084d60ea6c0ffa4748798d.png)

Column-major formats allow flexible column-based reads, especially if your data is large  with  thousands,  if  not  millions,  of  features.  Consider  if  you  have  data  about ride-sharing transactions that has 1,000 features but you only want 4 features: time, location, distance, price. With column-major formats, you can read the four columns corresponding  to  these  four  features  directly.  However,  with  row-major  formats,  if you don't know the sizes of the rows, you will have to read in all columns then filter down to these four columns. Even if you know the sizes of the rows, it can still be slow as you'll have to jump around the memory, unable to take advantage of caching.

Row-major formats allow faster data writes. Consider the situation when you have to keep adding new individual examples to your data. For each individual example, it' d be much faster to write it to a file where your data is already in a row-major format.

Overall, row-major formats are better when you have to do a lot of writes, whereas column-major ones are better when you have to do a lot of column-based reads.

## NumPy Versus pandas

One subtle point that a lot of people don't pay attention to, which leads to misuses of pandas, is that this library is built around the columnar format.

pandas is built  around  DataFrame, a concept inspired by R's Data Frame, which is column-major. A DataFrame is a two-dimensional table with rows and columns.

In NumPy, the major order can be specified. When an ndarray is  created,  it's  rowmajor by default if you don't specify the order. People coming to pandas from NumPy tend to treat DataFrame the way they would ndarray ,  e.g.,  trying  to  access  data  by rows, and find DataFrame slow.

In the left panel of Figure 3-2, you can see that accessing a DataFrame by row is so much slower than accessing the same DataFrame by column. If you convert this same DataFrame to a NumPy ndarray , accessing a row becomes much faster, as you can see in the right panel of the figure. 7

Figure 3-2. (Left) Iterating a pandas DataFrame by column takes 0.07 seconds but iterating the same DataFrame by row takes 2.41 seconds. (Right) When you convert the same DataFrame into a NumPy ndarray , accessing its rows becomes much faster.

7 For more pandas quirks, check out my Just pandas Things GitHub repository.

|

![Image](output_content/DMLS_artifacts/image_000020_24e27f4eb1fcd892e9d3ff25ee5e70cbfdbdd2f7264af04bb48660726d9f18a2.png)

I  use  CSV  as  an  example  of  the  row-major  format  because  it's popular  and  generally  recognizable  by  everyone  I've  talked  to  in tech.  However,  some  of  the  early  reviewers  of  this  book  pointed out that they believe CSV to be a horrible data format. It serializes nontext characters poorly. For example, when you write float values to a CSV file, some precision might be lost-0.12345678901232323 could  be  arbitrarily  rounded  up  as  '0.12345678901'-as  complained  about  in  a  Stack  Overflow  thread  and  Microsoft  Community thread.  People  on  Hacker  News  have  passionately  argued against using CSV .

## Text Versus Binary Format

CSV  and  JSON  are  text  files,  whereas  Parquet  files  are  binary  files.  Text  files  are files  that  are  in  plain  text,  which  usually  means  they  are  human-readable.  Binary files are the catchall that refers to all nontext files. As the name suggests, binary files are typically files that contain only 0s and 1s, and are meant to be read or used by programs that know how to interpret the raw bytes. A program has to know exactly how the data inside the binary file is laid out to make use of the file. If you open text files  in  your text editor (e.g., VS Code, Notepad), you'll be able to read the texts in them. If you open a binary file in your text editor, you'll see blocks of numbers, likely in hexadecimal values, for corresponding bytes of the file.

Binary  files  are  more  compact.  Here's  a  simple  example  to  show  how  binary  files can save space compared to text files. Consider that you want to store the number 1000000 . If you store it in a text file, it'll require 7 characters, and if each character is 1 byte, it'll require 7 bytes. If you store it in a binary file as int32, it'll take only 32 bits or 4 bytes.

As an illustration, I use interviews.csv , which is a CSV file (text format) of 17,654 rows and 10 columns. When I converted it to a binary format (Parquet), the file size went from 14 MB to 6 MB, as shown in Figure 3-3.

AWS recommends using the Parquet format because 'the Parquet format is up to 2x faster to unload and consumes up to 6x less storage in Amazon S3, compared to text formats. ' 8

8 ' Announcing Amazon Redshift Data Lake Export: Share Data in Apache Parquet Format,' Amazon AWS, December 3, 2019, https://oreil.ly/ilDb6 .

Figure 3-3. When stored in CSV format, my interview file is 14 MB. But when stored in Parquet, the same file is 6 MB.

![Image](output_content/DMLS_artifacts/image_000021_b12dba88e69a7dcbd4648d1a04937fcebb8caaa5fbebdfeba813ca27c6d21539.png)

## Data Models

Data  models  describe  how  data  is  represented.  Consider  cars  in  the  real  world.  In a  database,  a  car  can  be  described  using  its  make,  its  model,  its  year,  its  color,  and its price. These attributes make up a data model for cars. Alternatively, you can also describe a car using its owner, its license plate, and its history of registered addresses. This is another data model for cars.

How you choose to represent data not only affects the way your systems are built, but also the problems your systems can solve. For example, the way you represent cars in the first data model makes it easier for people looking to buy cars, whereas the second data model makes it easier for police officers to track down criminals.

In this section, we'll study two types of models that seem opposite to each other but are actually converging: relational models and NoSQL models. We'll go over examples to show the types of problems each model is suited for.

## Relational Model

Relational models are among the most persistent ideas in computer science. Invented by  Edgar  F.  Codd  in  1970, 9 the  relational  model  is  still  going  strong  today,  even getting more popular. The idea is simple but powerful. In this model, data is organized  into  relations;  each  relation  is  a  set  of  tuples.  A  table  is  an  accepted  visual representation  of  a  relation,  and  each  row  of  a  table  makes  up  a  tuple, 10 as  shown in Figure 3-4. Relations are unordered. You can shuffle the order of the rows or the order of the columns in a relation and it's still the same relation. Data following the relational model is usually stored in file formats like CSV or Parquet.

Figure 3-4. In a relation, the order of neither the rows nor the columns matters

![Image](output_content/DMLS_artifacts/image_000022_1a5a7b7b11f3f6540a16100a71913a62eed4f28d76c09b892c94da0fda98fa29.png)

It' s  often  desirable  for  relations  to  be  normalized.  Data  normalization  can  follow normal forms such as the first normal form (1NF), second normal form (2NF), etc., and readers interested can read more about it on Wikipedia. In this book, we'll go through an example to show how normalization works and how it can reduce data redundancy and improve data integrity.

Consider the relation Book shown in Table 3-2. There are a lot of duplicates in this data.  For  example,  rows  1  and  2  are  nearly  identical,  except  for  format  and  price. If the publisher information changes-for example, its name changes from 'Banana

9 Edgar F. Codd, ' A Relational Model of Data for Large Shared Data Banks, ' Communications of the ACM 13, no. 6 (June 1970): 377-87.

10 For detail-oriented readers, not all tables are relations.

Press' to 'Pineapple Press'-or its country changes, we'll have to update rows 1, 2, and 4.  If  we  separate  publisher  information  into  its  own  table,  as  shown  in  Tables 3-3  and  3-4,  when  a  publisher's  information  changes,  we  only  have  to  update  the Publisher relation. 11 This practice allows us to standardize spelling of the same value across  different  columns.  It  also  makes  it  easier  to  make  changes  to  these  values, either because these values change or when you want to translate them into different languages.

Table 3-2. Initial Book relation

| Title           | Author         | Format    | Publisher    | Country   | Price   |
|-----------------|----------------|-----------|--------------|-----------|---------|
| Harry Potter    | J.K. Rowling   | Paperback | Banana Press | UK        | $20     |
| Harry Potter    | J.K. Rowling   | E-book    | Banana Press | UK        | $10     |
| Sherlock Holmes | Conan Doyle    | Paperback | Guava Press  | US        | $30     |
| The Hobbit      | J.R.R. Tolkien | Paperback | Banana Press | UK        | $30     |
| Sherlock Holmes | Conan Doyle    | Paperback | Guava Press  | US        | $15     |

Table 3-3. Updated Book relation

| Title           | Author         | Format    |   Publisher ID | Price   |
|-----------------|----------------|-----------|----------------|---------|
| Harry Potter    | J.K. Rowling   | Paperback |              1 | $20     |
| Harry Potter    | J.K. Rowling   | E-book    |              1 | $10     |
| Sherlock Holmes | Conan Doyle    | Paperback |              2 | $30     |
| The Hobbit      | J.R.R. Tolkien | Paperback |              1 | $30     |
| Sherlock Holmes | Conan Doyle    | Paperback |              2 | $15     |

Table 3-4. Publisher relation

|   Publisher ID | Publisher    | Country   |
|----------------|--------------|-----------|
|              1 | Banana Press | UK        |
|              2 | Guava Press  | US        |

One major downside of normalization is that your data is now spread across multiple relations. You can join the data from different relations back together, but joining can be expensive for large tables.

Databases  built  around  the  relational  data  model  are  relational  databases.  Once you've  put  data  in  your  databases,  you'll  want  a  way  to  retrieve  it.  The  language that  you  can  use  to  specify  the  data  that  you  want  from  a  database  is  called  a query  language .  The  most  popular  query  language  for  relational  databases  today  is SQL. Even though inspired by the relational model, the data model behind SQL has deviated  from  the  original  relational  model.  For  example,  SQL  tables  can  contain

11 You can further normalize the Book relation, such as separating format into a separate relation.

row duplicates, whereas true relations can't contain duplicates. However, this subtle difference has been safely ignored by most people.

The  most  important  thing  to  note  about  SQL  is  that  it's  a  declarative  language,  as opposed to Python, which is an imperative language. In the imperative paradigm, you specify the steps needed for an action and the computer executes these steps to return the outputs. In the declarative paradigm, you specify the outputs you want, and the computer figures out the steps needed to get you the queried outputs.

With an SQL database, you specify the pattern of data you want-the tables you want the data from, the conditions the results must meet, the basic data transformations such as join,  sort,  group,  aggregate,  etc.-but  not  how  to  retrieve  the  data.  It  is  up to  the  database  system  to  decide  how  to  break  the  query  into  different  parts,  what methods to use to execute each part of the query, and the order in which different parts of the query should be executed.

With  certain  added  features,  SQL  can  be  Turing-complete,  which  means  that,  in theory,  SQL  can  be  used  to  solve  any  computation  problem  (without  making  any guarantee about the time or memory required). However, in practice, it's not always easy to write a query to solve a specific task, and it's not always feasible or tractable to execute a query. Anyone working with SQL databases might have nightmarish memories  of  painfully  long  SQL  queries  that  are  impossible  to  understand  and  nobody dares to touch for fear that things might break. 12

Figuring  out  how  to  execute  an  arbitrary  query  is  the  hard  part,  which  is  the  job of  query  optimizers.  A  query  optimizer  examines  all  possible  ways  to  execute  a query and finds the fastest way to do so. 13 It' s  possible  to  use  ML to improve query optimizers  based  on  learning  from  incoming  queries. 14 Query  optimization  is  one of  the  most  challenging  problems  in  database  systems,  and  normalization  means that  data  is  spread  out  on  multiple  relations,  which  makes  joining  it  together  even harder. Even though developing a query optimizer is hard, the good news is that you generally only need one query optimizer and all your applications can leverage it.

12 Greg Kemnitz, a coauthor of the original Postgres paper, shared on Quora that he once wrote a reporting SQL query that was 700 lines long and visited 27 different tables in lookups or joins. The query had about 1,000 lines of comments to help him remember what he was doing. It took him three days to compose, debug, and tune.

13 Yannis E. Ioannidis, 'Query Optimization, ' ACM Computing Surveys (CSUR) 28, no. 1 (1996): 121-23, https://oreil.ly/omXMg

14 Ryan Marcus et al., 'Neo: A Learned Query Optimizer,' arXiv preprint arXiv:1904.03711 (2019), https://oreil.ly/wHy6p .

## From Declarative Data Systems to Declarative ML Systems

Possibly inspired by the success of declarative data systems, many people have looked forward  to  declarative  ML. 15 With  a  declarative  ML  system,  users  only  need  to declare  the  features'  schema  and  the  task,  and  the  system  will  figure  out  the  best model to perform that task with the given features. Users won't have to write code to  construct,  train,  and  tune  models.  Popular  frameworks  for  declarative  ML  are Ludwig,  developed  at  Uber,  and  H2O  AutoML.  In  Ludwig,  users  can  specify  the model structure-such as the number of fully connected layers and the number of hidden units-on top of the features' schema and output. In H2O AutoML, you don't need to specify the model structure or hyperparameters. It experiments with multiple model architectures and picks out the best model given the features and the task.

Here is an example to show how H2O AutoML works. You give the system your data (inputs and outputs) and specify the number of models you want to experiment. It'll experiment with that number of models and show you the best-performing model:

```
# Identify predictors and response
```

```
x = train.columns y = "response" x.remove(y) # For binary classification, response should be a factor train[y] = train[y].asfactor() test[y] = test[y].asfactor() # Run AutoML for 20 base models aml = H2OAutoML(max_models=20, seed=1) aml.train(x=x, y=y, training_frame=train) # Show the best-performing models on the AutoML Leaderboard lb = aml.leaderboard # Get the best-performing model aml.leader
```

While declarative ML can be useful in many cases, it leaves unanswered the biggest challenges with ML in production. Declarative ML systems today abstract away the model  development  part,  and  as  we'll  cover  in  the  next  six  chapters,  with  models being  increasingly  commoditized,  model  development  is  often  the  easier  part.  The hard  part  lies  in  feature  engineering,  data  processing,  model  evaluation,  data  shift detection, continual learning, and so on.

15 Matthias Boehm, Alexandre V. Evfimievski, Niketan Pansare, and Berthold Reinwald, 'Declarative Machine Learning-A Classification of Basic Properties and Types, ' arXiv , May 19, 2016, https://oreil.ly/OvW07 .

|

## NoSQL

The  relational  data  model  has  been  able  to  generalize  to  a  lot  of  use  cases,  from ecommerce to finance to social networks. However, for certain use cases, this model can  be  restrictive.  For  example,  it  demands  that  your  data  follows  a  strict  schema, and schema management is painful. In a survey by Couchbase in 2014, frustration with schema management was the #1 reason for the adoption of their nonrelational database. 16 It  can  also  be  difficult  to  write  and  execute  SQL  queries  for  specialized applications.

The latest movement against the relational data model is NoSQL. Originally started as a hashtag for a meetup to discuss nonrelational databases, NoSQL has been retroactively reinterpreted as Not Only SQL, 17 as many NoSQL data systems also support relational models. Two major types of nonrelational models are the document model and the graph model. The document model targets use cases where data comes in self-contained documents and relationships between one document and another are rare.  The  graph  model  goes  in  the  opposite  direction,  targeting  use  cases  where relationships between data items are common and important. We'll examine each of these two models, starting with the document model.

## Document model

The document model is built around the concept of 'document.' A document is often a  single  continuous  string,  encoded  as  JSON,  XML,  or  a  binary  format  like  BSON (Binary JSON). All documents in a document database are assumed to be encoded in the same format. Each document has a unique key that represents that document, which can be used to retrieve it.

A collection of documents could be considered analogous to a table in a relational database, and a document analogous to a row. In fact, you can convert a relation into a  collection of documents that way. For example, you can convert the book data in Tables 3-3 and 3-4 into three JSON documents as shown in Examples 3-1, 3-2, and 3-3. However, a collection of documents is much more flexible than a table. All rows in a table must follow the same schema (e.g., have the same sequence of columns), while documents in the same collection can have completely different schemas.

16 James Phillips, 'Surprises in Our NoSQL Adoption Survey,' Couchbase , December 16, 2014, https://oreil.ly/ueyEX .

17 Martin Kleppmann, Designing Data-Intensive Applications (Sebastopol, CA: O'Reilly, 2017).

## Example 3-1. Document 1: harry\_potter.json

```
{ "Title" : "Harry Potter", "Author" : "J .K. Rowling", "Publisher" : "Banana Press", "Country" : "UK", "Sold as" : [ { "Format" : "Paperback", "Price" : "$20"}, { "Format" : "E-book", "Price" : "$10"} ] } Example 3-2. Document 2: sherlock_holmes.json { "Title" : "Sherlock Holmes", "Author" : "Conan Doyle", "Publisher" : "Guava Press", "Country" : "US", "Sold as" : [ { "Format" : "Paperback", "Price" : "$30"}, { "Format" : "E-book", "Price" : "$15"} ] } Example 3-3. Document 3: the_hobbit.json { "Title" : "The Hobbit", "Author" : "J.R.R. Tolkien", "Publisher" : "Banana Press", "Country" : "UK", "Sold as" : [ { "Format" : "Paperback", "Price" : "$30"}, ] }
```

Because the document model doesn't enforce a schema, it's often referred to as schemaless. This is misleading because, as discussed previously, data stored in documents will  be  read  later.  The  application  that  reads  the  documents  usually  assumes  some kind of structure of the documents. Document databases just shift the responsibility of  assuming  structures  from  the  application  that  writes  the  data  to  the  application that reads the data.

The document model has better locality than the relational model. Consider the book data  example  in  Tables  3-3  and  3-4  where  the  information  about  a  book  is  spread across both the Book table and the Publisher table (and potentially also the Format table).  To  retrieve  information  about  a  book,  you'll  have  to  query  multiple  tables.

|

In the document model, all information about a book can be stored in a document, making it much easier to retrieve.

However, compared to the relational model, it's harder and less efficient to execute joins across documents compared to across tables. For example, if you want to find all books whose prices are below $25, you'll have to read all documents, extract the prices, compare them to $25, and return all the documents containing the books with prices below $25.

Because  of  the  different  strengths  of  the  document  and  relational  data  models,  it's common to use both models for different tasks in the same database systems. More and more database systems, such as PostgreSQL and MySQL, support them both.

## Graph model

The graph model is built around the concept of a 'graph. ' A graph consists of nodes and edges, where the edges represent the relationships between the nodes. A database that uses graph structures to store its data is called a graph database. If in document databases, the content of each document is the priority, then in graph databases, the relationships between data items are the priority.

Because the relationships are modeled explicitly in graph models, it's faster to retrieve data based on relationships. Consider an example of a graph database in Figure 3-5. The data from this example could potentially come from a simple social network. In this graph, nodes can be of different data types: person, city, country, company, etc.

Figure 3-5. An example of a simple graph database

![Image](output_content/DMLS_artifacts/image_000023_bc6130c11892150f5709c1199224b120ce59e2931f022519475d9da826a95282.png)

Imagine you want to find everyone who was born in the USA. Given this graph, you can  start  from  the  node  USA  and  traverse  the  graph  following  the  edges  'within' and 'born\_in' to find all the nodes of the type 'person. ' Now, imagine that instead of using the graph model to represent this data, we use the relational model. There' d be no easy way to write an SQL query to find everyone who was born in the USA,

especially  given  that  there  are  an  unknown  number  of  hops  between country and person -there are three hops between Zhenzhong Xu and USA while there are only two hops between Chloe He and USA. Similarly, there'd be no easy way for this type of query with a document database.

Many queries that are easy to do in one data model are harder to do in another data model. Picking the right data model for your application can make your life so much easier.

## Structured Versus Unstructured Data

Structured data follows a predefined data model, also known as a data schema. For example, the data model might specify that each data item consists of two values: the first value, 'name, ' is a string of at most 50 characters, and the second value, 'age, ' is an 8-bit integer in the range between 0 and 200. The predefined structure makes your data easier to analyze. If you want to know the average age of people in the database, all you have to do is to extract all the age values and average them out.

The disadvantage of structured data is that you have to commit your data to a predefined schema. If your schema changes, you'll have to retrospectively update all your data,  often  causing  mysterious bugs in the process. For example, you've never kept your  users'  email  addresses  before  but  now  you  do,  so  you  have  to  retrospectively update email information to all previous users. One of the strangest bugs one of my colleagues  encountered  was  when  they  could  no  longer  use  users'  ages  with  their transactions, and their data schema replaced all the null ages with 0, and their ML model thought the transactions were made by people 0 years old. 18

Because  business  requirements  change  over  time,  committing  to  a  predefined  data schema  can  become  too  restricting.  Or  you  might  have  data  from  multiple  data sources  that  are  beyond  your  control,  and  it's  impossible  to  make  them  follow  the same schema. This is where unstructured data becomes appealing. Unstructured data doesn't adhere to a predefined data schema. It's usually text but can also be numbers, dates, images, audio, etc. For example, a text file of logs generated by your ML model is unstructured data.

Even  though  unstructured  data  doesn't  adhere  to  a  schema,  it  might  still  contain intrinsic  patterns  that  help  you  extract  structures.  For  example,  the  following  text is  unstructured,  but  you  can  notice  the  pattern  that  each  line  contains  two  values separated by a comma, the first value is textual, and the second value is numerical. However, there is no guarantee that all lines must follow this format. You can add a new line to that text even if that line doesn't follow this format.

18 In this specific example, replacing the null age values with -1 solved the problem.

Lisa, 43 Jack, 23 Huyen, 59

Unstructured data also allows for more flexible storage options. For example, if your storage follows a schema, you can only store data following that schema. But if your storage doesn't follow a schema, you can store any type of data. You can convert all your data, regardless of types and formats, into bytestrings and store them together.

A repository for storing structured data is called a data warehouse. A repository for storing  unstructured  data  is  called  a  data  lake.  Data  lakes  are  usually  used  to  store raw  data  before  processing.  Data  warehouses  are  used  to  store  data  that  has  been processed  into  formats  ready  to  be  used.  Table  3-5  shows  a  summary  of  the  key differences between structured and unstructured data.

Table 3-5. The key differences between structured and unstructured data
