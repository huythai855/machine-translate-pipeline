
## Human baseline

In many cases, the goal of ML is to automate what would have been otherwise done by humans, so it's useful to know how your model performs compared to human experts. For example, if you work on a self-driving system, it's crucial to measure your system's progress compared to human drivers, because otherwise

you might never be able to convince your users to trust this system. Even if your system isn't meant to replace human experts and only to aid them in improving their productivity, it's still important to know in what scenarios this system would be useful to humans.

Existing solutions

In  many  cases,  ML  systems  are  designed  to  replace  existing  solutions,  which might be business logic with a lot of if/else statements or third-party solutions. It' s  crucial  to  compare  your  new  model  to  these  existing  solutions.  Y our  ML model  doesn't  always  have  to  be  better  than  existing  solutions  to  be  useful.  A model whose performance is a  little  bit  inferior  can  still  be  useful  if  it's  much easier or cheaper to use.

When evaluating a model, it's important to differentiate between 'a good system' and 'a useful system. ' A good system isn't necessarily useful, and a bad system isn't necessarily  useless.  A  self-driving  vehicle  might be good if it's a significant improvement from previous self-driving systems, but it might not be useful if it doesn't perform at least as well as human drivers. In some cases, even if an ML system drives better than an average human, people might still not trust it, which renders it not useful. On the other hand, a system that predicts what word a user will type next on their phone might be considered bad if it's much worse than a native speaker. However, it might still be useful if its predictions can help users type faster some of the time.

## Evaluation Methods

In  academic  settings,  when  evaluating  ML  models,  people  tend  to  fixate  on  their performance metrics. However, in production, we also want our models to be robust, fair, calibrated, and overall make sense. We'll introduce some evaluation methods that help with measuring these characteristics of a model.

## Perturbation tests

A  group  of  my  students  wanted  to  build  an  app  to  predict  whether  someone  has COVID-19 through their cough. Their best model worked great on the training data, which consisted of two-second long cough segments collected by hospitals. However, when they deployed it to actual users, this model's predictions were close to random.

One of the reasons is  that  actual  users'  coughs  contain  a  lot  of  noise  compared  to the coughs collected in hospitals. Users' recordings might contain background music or nearby chatter. The microphones they use are of varying quality. They might start recording  their  coughs  as  soon  as  recording  is  enabled  or  wait  for  a  fraction  of  a second.

Ideally, the inputs used to develop your model should be similar to the inputs your model will have to work with in production, but it's not possible in many cases. This

is especially true when data collection is expensive or difficult and the best available data you have access to for training is still very different from your real-world data. The inputs your models have to work with in production are often noisy compared to  inputs  in  development. 41 The  model  that  performs  best  on  training  data  isn't necessarily the model that performs best on noisy data.

To  get  a  sense  of  how  well  your  model  might  perform  with  noisy  data,  you  can make small changes to your test splits to see how these changes affect your model's performance. For the task of predicting whether someone has COVID-19 from their cough, you could randomly add some background noise or randomly clip the testing clips to simulate the variance in your users' recordings. You might want to choose the model that works best on the perturbed data instead of the one that works best on the clean data.

The  more  sensitive  your  model  is  to  noise,  the  harder  it  will  be  to  maintain  it, since if your users' behaviors change just slightly, such as they change their phones, your  model's  performance  might  degrade.  It  also  makes  your  model  susceptible  to adversarial attack.

## Invariance tests

A Berkeley study found that between 2008 and 2015, 1.3 million creditworthy Black and  Latino  applicants  had  their  mortgage  applications  rejected  because  of  their races. 42 When  the  researchers  used  the  income  and  credit  scores  of  the  rejected applications but deleted the race-identifying features, the applications were accepted.

Certain  changes  to  the  inputs  shouldn't  lead  to  changes  in  the  output.  In  the  preceding  case,  changes  to  race  information  shouldn't  affect  the  mortgage  outcome. Similarly, changes to applicants' names shouldn't affect their resume screening results nor should someone's gender affect how much they should be paid. If these happen, there are biases in your model, which might render it unusable no matter how good its performance is.

To avoid these biases, one solution is to do the same process that helped the Berkeley researchers  discover  the  biases:  keep  the  inputs  the  same  but  change  the  sensitive information  to  see  if  the  outputs  change.  Better,  you  should  exclude  the  sensitive information from the features used to train the model in the first place. 43

41 Other examples of noisy data include images with different lighting or texts with accidental typos or intentional text modifications such as typing 'long' as 'loooooong. '

42 Khristopher J. Brooks, 'Disparity in Home Lending Costs Minorities Millions, Researchers Find, ' CBS News , November 15, 2019, https://oreil.ly/TMPVl .

43 It might also be mandated by law to exclude sensitive information from the model training process.

## Directional expectation tests

Certain changes to the inputs should, however, cause predictable changes in outputs. For  example,  when  developing  a  model  to  predict  housing  prices,  keeping  all  the features the same but increasing the lot size shouldn't decrease the predicted price, and decreasing the square footage shouldn't increase it. If the outputs change in the opposite expected direction, your model might not be learning the right thing, and you need to investigate it further before deploying it.

## Model calibration

Model  calibration  is  a  subtle  but  crucial  concept  to  grasp.  Imagine  that  someone makes a prediction that something will happen with a probability of 70%. What this prediction means is that out of all the times this prediction is made, the predicted outcome matches the actual outcome 70% of the time. If a model predicts that team A  will  beat  team  B  with  a  70%  probability,  and  out  of  the  1,000  times  these  two teams play together, team A only wins 60% of the time, then we say that this model isn't  calibrated.  A  calibrated  model  should  predict  that  team  A  wins  with  a  60% probability.

Model calibration is often overlooked by ML practitioners, but it's one of the most important properties of any predictive system. To quote Nate Silver in his book The Signal and the Noise ,  calibration  is  'one  of  the  most  important  tests  of  a  forecastI would argue that it is the single most important one. '

We'll walk through two examples to show why model calibration is important. First, consider  the  task  of  building  a  recommender  system  to  recommend  what  movies users will likely watch next. Suppose user A watches romance movies 80% of the time and comedy 20% of the time. If your recommender system shows exactly the movies A will most likely watch, the recommendations will consist of only romance movies because A is much more likely to watch romance than any other type of movies. You might want a more calibrated system whose recommendations are representative of users' actual watching habits. In this case, they should consist of 80% romance and 20% comedy. 44

Second, consider the task of building a model to predict how likely it is that a user will  click  on  an  ad.  For  the  sake  of  simplicity,  imagine  that  there  are  only  two  ads, ad  A  and  ad  B.  Y our  model  predicts  that  this  user  will  click  on  ad  A  with  a  10% probability  and  on  ad  B  with  an  8%  probability.  Y ou  don't  need  your  model  to  be calibrated to rank ad A above ad B. However, if you want to predict how many clicks your ads will get, you'll need your model to be calibrated. If your model predicts that a user will click on ad A with a 10% probability but in reality the ad is only clicked on

44 For more information on calibrated recommendations, check out the paper 'Calibrated Recommendations' by Harald Steck in 2018 based on his work at Netflix.

5% of the time, your estimated number of clicks will be way off. If you have another model that gives the same ranking but is better calibrated, you might want to consider the better calibrated one.

To measure a model's calibration, a simple method is counting: you count the number of times your model outputs the probability X and the frequency Y of that prediction coming true, and plot X against Y .  The  graph  for  a  perfectly  calibrated  model  will have X equal Y at  all  data  points.  In  scikit-learn,  you can plot the calibration curve of a binary classifier with the method sklearn.calibration.calibration\_curve , as shown in Figure 6-11.

Figure 6-11. The calibration curves of different models on a toy task. The logistic regression model is the best calibrated model because it directly optimizes logistic loss. Source: scikit-learn

![Image](output_content/DMLS_artifacts/image_000063_2f4f67ff6218353102fd07ff22cb87b09287ebac798c2ecd17d8f12fab17ffc1.png)

To calibrate your models, a common method is Platt scaling, which is implemented in scikit-learn with sklearn.calibration.CalibratedClassifierCV .  Another good open source implementation by Geoff Pleiss can be found on GitHub. For readers who  want  to  learn  more  about  the  importance  of  model  calibration  and  how  to calibrate neural networks, Lee Richardson and Taylor Pospisil have an excellent blog post based on their work at Google.

## Confidence measurement

Confidence  measurement  can  be  considered  a  way  to  think  about  the  usefulness threshold  for  each  individual  prediction.  Indiscriminately  showing  all  a  model's predictions  to  users,  even  the  predictions  that  the  model  is  unsure  about,  can,  at best,  cause  annoyance  and  make  users  lose  trust  in  the  system,  such  as  an  activity detection system on your smartwatch that thinks you're running even though you're just  walking  a  bit  fast.  At  worst,  it  can  cause  catastrophic  consequences,  such  as  a predictive policing algorithm that flags an innocent person as a potential criminal.

If  you only want to show the predictions that your model is certain about, how do you measure that certainty? What is the certainty threshold at which the predictions should be shown? What do you want to do with predictions below that thresholddiscard them, loop in humans, or ask for more information from users?

While most other metrics measure the system's performance on average, confidence measurement  is  a  metric  for  each  individual  sample.  System-level  measurement  is useful to get a sense of overall performance, but sample-level metrics are crucial when you care about your system's performance on every sample.

## Slice-based evaluation

Slicing  means  to  separate  your  data  into  subsets  and  look  at  your  model's  performance on each subset separately. A common mistake that I've seen in many companies is  that  they  are  focused  too  much on coarse-grained metrics like overall F1 or accuracy on the entire data and not enough on sliced-based metrics. This can lead to two problems.

One  is  that  their  model  performs  differently  on  different  slices  of  data  when  the model  should  perform  the  same.  For  example,  their  data  has  two  subgroups,  one majority and one minority, and the majority subgroup accounts for 90% of the data:

- Model A achieves 98% accuracy on the majority subgroup but only 80% on the minority subgroup, which means its overall accuracy is 96.2%.
- Model B achieves 95% accuracy on the majority and 95% on the minority, which means its overall accuracy is 95%.

These two models are compared in Table 6-3. Which model would you choose?

Table 6-3. Two models' performance on the majority and minority subgroups

|         | Majority accuracy   | Minority accuracy   | Overall accuracy   |
|---------|---------------------|---------------------|--------------------|
| Model A | 98%                 | 80%                 | 96.2%              |
| Model B | 95%                 | 95%                 | 95%                |

If  a  company  focuses  only  on  overall  metrics,  they  might  go  with  model  A.  They might be very happy with this model's high accuracy until, one day, their end users discover that this model is biased against the minority subgroup because the minority  subgroup  happens  to  correspond  to  an  underrepresented  demographic  group. 45 The  focus  on  overall  performance  is  harmful  not  only  because  of  the  potential public  backlash,  but  also  because  it  blinds  the  company  to  huge  potential  model improvements.  If  the  company  sees  the  two  models'  slice-based  performance,  they might follow different strategies. For example, they might decide to improve model A's  performance  on  the  minority  subgroup,  which  leads  to  improving  this  model's performance overall. Or they might keep both models the same but now have more information to make a better-informed decision on which model to deploy.

Another problem is that their  model  performs  the  same  on  different  slices  of  data when the model should perform differently. Some subsets of data are more critical. For example, when you build a model for user churn prediction (predicting when a user will cancel a subscription or a service), paid users are more critical than nonpaid users.  Focusing  on  a  model's  overall  performance  might  hurt  its  performance  on these critical slices.

A  fascinating  and  seemingly  counterintuitive  reason  why  slice-based  evaluation  is crucial  is  Simpson's  paradox,  a  phenomenon  in  which  a  trend  appears  in  several groups of data but disappears or reverses when the groups are combined. This means that  model  B  can  perform  better  than  model  A  on  all  data  together,  but  model  A performs better than model B on each subgroup separately. Consider model A 's and model  B's  performance  on  group  A  and  group  B  as  shown  in  Table  6-4.  Model A  outperforms  model  B  for  both  group  A  and  B,  but  when  combined,  model  B outperforms model A.

Table 6-4. An example of Simpson's paradox a

|         | Group A       | Group B       | Overall       |
|---------|---------------|---------------|---------------|
| Model A | 93% (81/87)   | 73% (192/263) | 78% (273/350) |
| Model B | 87% (234/270) | 69% (55/80)   | 83% (289/350) |

a Numbers from Charig et al.'s kidney stone treatment study in 1986: C. R. Charig, D. R. Webb, S. R. Payne, and J. E. Wickham, 'Comparison of Treatment of Renal Calculi by Open Surgery, Percutaneous Nephrolithotomy, and Extracorporeal Shockwave Lithotripsy,' British Medical Journal (Clinical Research Edition) 292, no. 6524 (March 1986): 879-82, https://oreil.ly/X8oWr .

45 Maggie Zhang, 'Google Photos Tags Two African-Americans As Gorillas Through Facial Recognition Software,' Forbes , July 1, 2015, https://oreil.ly/VYG2j .

Simpson's  paradox  is  more  common  than  you' d  think.  In  1973,  Berkeley  graduate statistics showed that the admission rate for men was much higher than for women, which caused people to suspect biases against women. However, a closer look into individual  departments  showed  that  the  admission  rates  for  women  were  actually higher than those for men in four out of six departments, 46 as shown in Table 6-5.

Table 6-5. Berkeley's 1973 graduate admission data a

| Department   | All Applicants   | Admitted   | Men Applicants   | Admitted   | Women Applicants   | Admitted   |
|--------------|------------------|------------|------------------|------------|--------------------|------------|
| A            | 933              | 64%        | 825              | 62%        | 108                | 82%        |
| B            | 585              | 63%        | 560              | 63%        | 25                 | 68%        |
| C            | 918              | 35%        | 325              | 37%        | 593                | 34%        |
| D            | 792              | 34%        | 417              | 33%        | 375                | 35%        |
| E            | 584              | 25%        | 191              | 28%        | 393                | 24%        |
| F            | 714              | 6%         | 373              | 6%         | 341                | 7%         |
| Total        | 12,763           | 41%        | 8,442            | 44%        | 4,321              | 35%        |

a Data from Bickel et al. (1975)

Regardless of whether you'll actually encounter this paradox, the point here is that aggregation can conceal and contradict actual situations. To make informed decisions regarding what model to choose, we need to take into account its performance not only on the entire data, but also on individual slices. Slice-based evaluation can give you insights to improve your model's performance both overall and on critical data and help detect potential biases. It might also help reveal non-ML problems. Once, our  team  discovered  that  our  model  performed  great  overall  but  very  poorly  on traffic from mobile users. After investigating, we realized that it was because a button was half hidden on small screens (e.g., phone screens).

Even when you don't think slices matter, understanding how your model performs in a  more fine-grained way can give you confidence in your model to convince other stakeholders, like your boss or your customers, to trust your ML models.

To track your model's performance on critical slices, you' d first need to know what your critical slices are. Y ou might wonder how to discover critical slices in your data. Slicing is, unfortunately, still more of an art than a science, requiring intensive data exploration and analysis. Here are the three main approaches:

46 P. J. Bickel, E. A. Hammel, and J. W . O'Connell, 'Sex Bias in Graduate Admissions: Data from Berkeley, ' Science 187 (1975): 398-404, https://oreil.ly/TeR7E .

Heuristics-based

Slice  your  data  using  domain  knowledge  you  have  of  the  data  and  the  task  at hand. For example, when working with web traffic, you might want to slice your data along dimensions like mobile versus desktop, browser type, and locations. Mobile users might behave very differently from desktop users. Similarly, internet users in different geographic locations might have different expectations on what a website should look like. 47

Error analysis

Manually go through misclassified examples and find patterns among them. We discovered our model's problem with mobile users when we saw that most of the misclassified examples were from mobile users.

Slice finder

There  has  been  research  to  systemize  the  process  of  finding  slices,  including Chung  et  al. 's  'Slice  Finder:  Automated  Data  Slicing  for  Model  Validation'  in 2019 and covered in Sumyea Helal's 'Subgroup Discovery Algorithms: A Survey and Empirical Evaluation'  (2016).  The  process  generally  starts  with  generating slice  candidates  with  algorithms  such  as  beam  search,  clustering,  or  decision, then pruning out clearly bad candidates for slices, and then ranking the candidates that are left.

Keep  in  mind  that  once  you  have  discovered  these  critical  slices,  you  will  need sufficient, correctly labeled data for each of these slices for evaluation. The quality of your evaluation is only as good as the quality of your evaluation data.

## Summary

In  this  chapter,  we've  covered  the  ML  algorithm  part  of  ML  systems,  which  many ML practitioners consider to be the most fun part of an ML project lifecycle. With the initial models, we can bring to life (in the form of predictions) all our hard work in data and feature engineering, and can finally evaluate our hypothesis (i.e., we can predict the outputs given the inputs).

We started with how to select ML models best suited for our tasks. Instead of going into  pros  and  cons  of  each  individual  model  architecture-which  is  a  fool's  errand given  the  growing  pools  of  existing  models-the  chapter  outlined  the  aspects  you need  to  consider  to  make  an  informed  decision  on  which  model  is  best  for  your objectives, constraints, and requirements.

47 For readers interested in learning more about UX design across cultures, Jenny Shen has a great post.

We then continued to cover different aspects of model development. We covered not only  individual  models  but  also  ensembles  of  models,  a  technique  widely  used  in competitions and leaderboard-style research.

During  the  model  development  phase,  you  might  experiment  with  many  different models.  Intensive  tracking  and  versioning  of  your  many  experiments  are  generally agreed to be important, but many ML engineers still skip it because doing it might feel like a chore. Therefore, having tools and appropriate infrastructure to automate the tracking and versioning process is essential. We'll cover tools and infrastructure for ML production in Chapter 10.

As models today are getting bigger and consuming more data, distributed training is becoming an essential skill for ML model developers, and we discussed techniques for  parallelism  including  data  parallelism,  model  parallelism,  and  pipeline  parallelism. Making your models work on a large distributed system, like the one that runs models with hundreds of millions, if not billions, of parameters, can be challenging and require specialized system engineering expertise.

We  ended  the  chapter  with  how  to  evaluate  your  models  to  pick  the  best  one  to deploy. Evaluation metrics don't mean much unless you have a baseline to compare them  to,  and  we  covered  different  types  of  baselines  you  might  want  to  consider for  evaluation.  We  also  covered  a  range  of  evaluation  techniques  necessary  to sanity  check  your  models  before  further  evaluating  your  models  in  a  production environment.

Often, no matter how good your offline evaluation of a model is, you still can't be sure of  your model's performance in production until that model has been deployed. In the next chapter, we'll go over how to deploy a model.

## CHAPTER 7 Model Deployment and Prediction Service

In Chapters 4 through 6, we have discussed the considerations for developing an ML model, from creating training data, extracting features, and developing the model to crafting metrics to evaluate this model. These considerations constitute the logic of the model-instructions on how to go from raw data into an ML model, as shown in Figure 7-1. Developing this logic requires both ML knowledge and subject matter expertise. In many companies, this is the part of the process that is done by the ML or data science teams.

Figure 7-1. Different aspects that make up the ML model logic

![Image](output_content/DMLS_artifacts/image_000064_8866580a53b693c6fc8d9b7f533029265f32684b455f9e05532dfbb4edb8ef88.png)

In  this  chapter,  we'll  discuss  another  part  in  the  iterative  process:  deploying  your model.  'Deploy'  is  a  loose  term  that  generally  means  making  your  model  running  and  accessible.  During  model  development,  your  model  usually  runs  in  a

development environment. 1 To be deployed, your model will have to leave the development  environment.  Your  model  can  be  deployed  to  a  staging  environment  for testing or to a production environment to be used by your end users. In this chapter, we focus on deploying models to production environments.

Before  we  move  forward,  I  want  to  emphasize  that  production  is  a  spectrum.  For some  teams,  production  means  generating  nice  plots  in  notebooks  to  show  to  the business  team.  For  other  teams,  production  means  keeping  your  models  up  and running  for  millions  of  users  a  day.  If  your  work  is  in  the  first  scenario,  your production environment is similar to the development environment, and this chapter is less relevant for you. If your work is closer to the second scenario, read on.

I  once read somewhere on the internet: deploying is easy if you ignore all the hard parts. If you want to deploy a model for your friends to play with, all you have to do is to wrap your predict function in a POST request endpoint using Flask or FastAPI, put  the  dependencies  this  predict  function  needs  to  run  in  a  container, 2 and  push your model and its associated container to a cloud service like AWS or GCP to expose the endpoint:

```
# Example of how to use FastAPI to turn your predict function # into a POST endpoint @app.route('/predict', methods=['POST']) def predict(): X = request.get_json()['X'] y = MODEL.predict(X).tolist() return json.dumps({'y': y}), 200
```

You can use this exposed endpoint for downstream applications: e.g., when an application receives a prediction request from a user, this request is sent to the exposed endpoint, which returns a prediction. If you're familiar with the necessary tools, you can have a functional deployment in an hour. My students, after a 10-week course, were all able to deploy an ML application as their final projects even though few have had deployment experience before. 3

The  hard  parts  include  making  your  model  available  to  millions  of  users  with  a latency of milliseconds and 99% uptime, setting up the infrastructure so that the right person can be immediately notified when something goes wrong, figuring out what went wrong, and seamlessly deploying the updates to fix what's wrong.

1 We'll cover development environments in detail in Chapter 10.

2 We'll go more into containers in Chapter 9.

3 CS 329S: Machine Learning Systems Design at Stanford; you can see the project demos on YouTube.

|

In  many  companies,  the  responsibility  of  deploying  models  falls  into  the  hands  of the  same  people  who  developed  those  models.  In  many  other  companies,  once  a model is ready to be deployed, it will be exported and handed off to another team to  deploy  it.  However,  this  separation  of  responsibilities  can  cause  high  overhead communications across  teams  and  make  it  slow  to  update  your  model.  It  also  can make  it  hard  to  debug  should  something  go  wrong.  We'll  discuss  more  on  team structures in Chapter 11.

![Image](output_content/DMLS_artifacts/image_000065_c9d83111a5913311a1b9128aca37cc4ad6ea2ba62beebaded4d3a78ebf639023.png)

Exporting a model means converting this model into a format that can be used by another application. Some people call this process 'serialization. ' 4 There are two parts of a model that you can export: the model definition and the model's parameter values. The model definition defines the structure of your model, such as how many hidden layers it has and how many units in each layer. The parameter  values  provide  the  values  for  these  units  and  layers.  Usually, these two parts are exported together.

In TensorFlow 2, you might use tf.keras.Model.save() to export your model into TensorFlow's SavedModel format. In PyTorch, you might use torch.onnx.export() to export your model into ONNX format.

Regardless  of  whether  your  job  involves  deploying  ML  models,  being  cognizant  of how your models are used can give you an understanding of their constraints and help you tailor them to their purposes.

In this chapter, we'll start off with some common myths about ML deployment that I've  often  heard  from  people  who  haven't  deployed  ML  models.  We'll  then  discuss the two main ways a model generates and serves its predictions to users: online prediction and batch prediction. The process of generating predictions is called inference .

We'll  continue  with  where  the  computation  for  generating  predictions  should  be done: on the device (also referred to as the edge) and the cloud. How a model serves and computes the predictions influences how it should be designed, the infrastructure it requires, and the behaviors that users encounter.

4 See the discussion on 'data serialization' in the section 'Data Formats' on page 53.

If  you  come  from  an  academic  background,  some  of  the  topics  discussed  in  this chapter might be outside your comfort zone. If an unfamiliar term comes up, take a moment to look it up. If a section becomes too dense, feel free to skip it. This chapter is  modular,  so  skipping  a  section  shouldn't  affect  your  understanding  of  another section.

## Machine Learning Deployment Myths

As  discussed  in  Chapter  1,  deploying  an  ML  model  can  be  very  different  from deploying  a  traditional  software  program.  This  difference  might  cause  people  who have never deployed a model before to either dread the process or underestimate how much time and effort it will take. In this section, we'll debunk some of the common myths about the deployment process, which will, hopefully, put you in a good state of mind to begin the process. This section will be most helpful to people with little to no deploying experience.

## Myth 1: You Only Deploy One or Two ML Models at a Time

When doing academic projects, I was advised to choose a small problem to focus on, which usually led to a single model. Many people from academic backgrounds I've talked to tend to also think of ML production in the context of a single model. Subsequently, the infrastructure they have in mind doesn't work for actual applications, because it can only support one or two models.

In  reality,  companies  have  many,  many  ML  models.  An  application  might  have many different features, and each feature might require its own model. Consider a ride-sharing app like Uber. It needs a model to predict each of the following elements: ride demand, driver availability, estimated time of arrival, dynamic pricing, fraudulent transaction, customer churn, and more. Additionally, if this app operates in 20 countries,  until  you  can  have  models  that  generalize  across  different  user-profiles, cultures, and languages, each country would need its own set of models. So with 20 countries and 10 models for each country, you already have 200 models. Figure 7-2 shows a wide range of the tasks that leverage ML at Netflix.

Figure 7-2. Different tasks that leverage ML at Netflix. Source: Ville Tuulos 5

![Image](output_content/DMLS_artifacts/image_000066_ab7f5458f376401fafd8abc3c282bb6a54e8041b56d2ab5cd0d02977ecc22b46.png)

In fact, Uber has thousands of models in production. 6 At any given moment, Google has thousands of models training concurrently with hundreds of billions parameters in  size. 7 Booking.com  has  150+  models. 8 A  2021  study  by  Algorithmia  shows  that among organizations with over 25,000 employees, 41% have more than 100 models in production. 9

## Myth 2: If We Don't Do Anything, Model Performance Remains the Same

Software  doesn't  age  like  fine  wine.  It  ages  poorly.  The  phenomenon  in  which  a software  program  degrades  over  time  even  if  nothing  seems  to  have  changed  is known as 'software rot' or 'bit rot. '

5 Ville Tuulos, 'Human-Centric Machine Learning Infrastructure @Netflix,' InfoQ, 2018, video, 49:11, https://oreil.ly/j4Hfx .

6 Wayne Cunningham, 'Science at Uber: Powering Machine Learning at Uber,' Uber Engineering Blog , September 10, 2019, https://oreil.ly/WfaCF .

7 Daniel Papasian and Todd Underwood, 'OpML '20-How ML Breaks: A Decade of Outages for One Large ML Pipeline,' Google, 2020, video, 19:06, https://oreil.ly/HjQm0 .

8 Lucas Bernardi, Themistoklis Mavridis, and Pablo Estevez, '150 Successful Machine Learning Models: 6 Lessons Learned at Booking.com,' KDD '19: Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery &amp; Data Mining (July 2019): 1743-51, https://oreil.ly/Ea1Ke .

9 '2021 Enterprise Trends in Machine Learning,' Algorithmia, https://oreil.ly/9kdcw .

|

ML systems aren't immune to it. On top of that, ML systems suffer from what are known as data distribution shifts, when the data distribution your model encounters in production is different from the data distribution it was trained on. 10 Therefore, an ML model tends to perform best right after training and to degrade over time.

## Myth 3: You Won't Need to Update Your Models as Much

People  tend  to  ask  me:  'How  often should I  update  my  models?'  It's  the  wrong question to ask. The right question should be: 'How often can I update my models?'

Since a model's performance decays over time, we want to update it as fast as possible. This is an area of ML where we should learn from existing DevOps best practices. Even  back  in  2015,  people  were  already  constantly  pushing  out  updates  to  their systems. Etsy deployed 50 times/day, Netflix thousands of times per day, AWS every 11.7 seconds. 11

While many companies still only update their models once a month, or even once a quarter, Weibo's iteration cycle for updating some of their ML models is 10 minutes. 12 I've heard similar numbers at companies like Alibaba and ByteDance (the company behind TikTok).

In  the  words  of  Josh  Wills,  a  former  staff  engineer  at  Google  and  director  of  data engineering at Slack, 'We're always trying to bring new models into production just as fast as humanly possible. ' 13

We'll discuss more on the frequency to retrain your models in Chapter 9.

## Myth 4: Most ML Engineers Don't Need to Worry About Scale

What 'scale'  means  varies  from  application  to  application,  but  examples  include  a system that serves hundreds of queries per second or millions of users a month.

You  might  argue  that,  if  so,  only  a  small  number  of  companies  need  to  worry about  it.  There  is  only  one  Google,  one  Facebook,  one  Amazon.  That's  true,  but  a small  number  of  large  companies  employ  the  majority  of  the  software  engineering workforce. According to the Stack Overflow Developer Survey 2019, more than half of the respondents worked for a company of at least 100 employees (see Figure 7-3). This isn't a perfect correlation, but a company of 100 employees has a good chance of serving a reasonable number of users.

10 We'll discuss data distribution shifts further in Chapter 8.

11 Christopher Null, '10 Companies Killing It at DevOps, ' TechBeacon , 2015, https://oreil.ly/JvNwu .

12 Qian Yu, 'Machine Learning with Flink in Weibo,' QCon 2019, video, 17:57, https://oreil.ly/RcTMv .

13 Josh Wills, 'Instrumentation, Observability and Monitoring of Machine Learning Models, ' InfoQ 2019, https://oreil.ly/5Ot5m .

Figure 7-3. The distribution of the size of companies where software engineers work. Source: Adapted from an image by Stack Overflow 14

![Image](output_content/DMLS_artifacts/image_000067_d1fa94b42a3573d280cd1fa9928a6366044781652d3fee6ca3de9f65af7d9de0.png)

I couldn't find a survey for ML-specific roles, so I asked on Twitter and found similar results. This means that if you're looking for an ML-related job in the industry, you'll likely  work  for  a  company  of  at  least  100  employees,  whose  ML  applications  likely need to be scalable. Statistically speaking, an ML engineer should care about scale.

## Batch Prediction Versus Online Prediction

One fundamental decision you'll have to make that will affect both your end users and developers working on your system is how it generates and serves its predictions to  end  users:  online  or  batch.  The  terminologies  surrounding  batch  and  online prediction  are  still  quite  confusing  due  to  the  lack  of  standardized  practices  in  the industry. I'll do my best to explain the nuances of each term in this section. If you find any of the terms mentioned here too confusing, feel free to ignore them for now. If  you  forget  everything else,  there  are  three  main  modes of prediction that I hope you'll remember:

- Batch prediction, which uses only batch features.
- Online prediction that uses only batch features (e.g., precomputed embeddings).
- Online prediction that uses both batch features and streaming features. This is also known as streaming prediction.

14 'Developer Survey Results, ' Stack Overflow, 2019, https://oreil.ly/guYIq .

Online prediction is when predictions are generated and returned as soon as requests for  these  predictions  arrive.  For  example,  you  enter  an  English  sentence  into  Google  Translate  and  get  back  its  French  translation  immediately.  Online  prediction  is also  known  as on-demand  prediction .  Traditionally,  when  doing  online  prediction, requests are sent to the prediction service via RESTful APIs (e.g., HTTP requestssee  'Data  Passing  Through  Services'  on  page  73).  When  prediction  requests  are sent  via  HTTP requests, online prediction is also known as synchronous prediction : predictions are generated in synchronization with requests.

Batch prediction is when predictions are generated periodically or whenever triggered. The predictions are stored somewhere, such as in SQL tables or an in-memory database, and retrieved as needed. For example, Netflix might generate movie recommendations for all of its users every four hours, and the precomputed recommendations are fetched and shown to users when they log on to Netflix. Batch prediction is also known  as asynchronous  prediction :  predictions  are  generated  asynchronously  with requests.

![Image](output_content/DMLS_artifacts/image_000068_7a105d04a83c1098fd5ba69cd732ac6fd046a2147fac6f3ee1a524c6f51580fc.png)

## Terminology Confusion

The terms 'online prediction' and 'batch prediction' can be confusing. Both can make predictions for multiple samples (in batch) or one sample at a time. To avoid this confusion, people sometimes prefer the terms 'synchronous prediction' and 'asynchronous prediction. ' However, this distinction isn't perfect either, because when online prediction leverages a real-time transport to send prediction requests to your model, the requests and predictions technically are asynchronous.

Figure 7-4 shows a simplified architecture for batch prediction, and Figure 7-5 shows a simplified version of online prediction using only batch features. We'll go over what it means to use only batch features next.

Figure 7-4. A simplified architecture for batch prediction

![Image](output_content/DMLS_artifacts/image_000069_5a320fd1b52f2f1aaf5ea67415b3b70eac610fd62ab62da4a7384f17dd567c3c.png)

Figure 7-5. A simplified architecture for online prediction that uses only batch features

![Image](output_content/DMLS_artifacts/image_000070_7a5a63842d658615d4dfbcd406f2546b500bfb6c5b4c038c3d57c1d81d7dfa49.png)

As discussed in Chapter 3, features computed from historical data, such as data in databases and data warehouses, are batch features . Features computed from streaming data-data in real-time transports-are streaming features .  In  batch prediction, only batch features are used. In online prediction, however, it's possible to use both batch features and streaming features. For example, after a user puts in an order on DoorDash, they might need the following features to estimate the delivery time:

## Batch features

The mean preparation time of this restaurant in the past

## Streaming features

In the last 10 minutes, how many other orders they have, and how many delivery people are available

![Image](output_content/DMLS_artifacts/image_000071_f6c95567efe149f9eb0a07deb436a73e03b8720f6ebdd4de84f514a6d60c099c.png)

## Streaming Features Versus Online Features

I've heard the terms 'streaming features' and 'online features' used interchangeably.  They  are  actually  different.  Online  features  are more general, as they refer to any feature used for online prediction, including batch features stored in memory.

A very common type of batch feature used for online prediction, especially  session-based  recommendations,  is  item  embeddings. Item  embeddings  are  usually  precomputed  in  batch  and  fetched whenever  they  are  needed  for  online  prediction.  In  this  case, embeddings can be considered online features  but  not  streaming features.

Streaming  features  refer  exclusively  to  features  computed  from streaming data.

A simplified architecture for online prediction that uses both streaming features and batch features is shown in Figure 7-6. Some companies call this kind of prediction 'streaming  prediction'  to  distinguish  it  from  the  kind  of  online  prediction  that doesn't use streaming features.

Figure 7-6. A simplified architecture for online prediction that uses both batch features and streaming features

![Image](output_content/DMLS_artifacts/image_000072_8c8c0fa6306760375ea8d5c012ccdbfe1f49544ff353b2c6a3bcd6cde959581e.png)

However, online prediction and batch prediction don't have to be mutually exclusive. One  hybrid  solution  is  that  you  precompute  predictions  for  popular  queries,  then generate  predictions  online  for  less  popular  queries.  Table  7-1  summarizes  the  key points to consider for online prediction and batch prediction.

Table 7-1. Some key differences between batch prediction and online prediction

|               | Batch prediction (asynchronous)                                                                 | Online prediction (synchronous)                                                             |
|---------------|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Frequency     | Periodical, such as every four hours                                                            | As soon as requests come                                                                    |
| Useful for    | Processing accumulated data when you don't need immediate results (such as recommender systems) | When predictions are needed as soon as a data sample is generated (such as fraud detection) |
| Optimized for | High throughput                                                                                 | Low latency                                                                                 |

In many applications, online prediction and batch prediction are used side by side for different use cases. For example, food ordering apps like DoorDash and UberEats use batch prediction to generate restaurant recommendations-it'd take too long to generate  these  recommendations  online  because  there  are  many  restaurants.  However, once  you  click  on  a  restaurant,  food  item  recommendations  are  generated  using online prediction.

Many  people  believe  that  online  prediction  is  less  efficient,  both  in  terms  of  cost and  performance,  than  batch  prediction  because  you  might  not  be  able  to  batch inputs together and leverage vectorization or other optimization techniques. This is not necessarily true, as we already discussed in the section 'Batch Processing Versus Stream Processing' on page 78.

Also,  with  online  prediction,  you  don't  have  to  generate  predictions  for  users  who aren't visiting your site. Imagine you run an app where only 2% of your users log in daily-e.g., in 2020, Grubhub had 31 million users and 622,000 daily orders. 15 If you generate predictions for every user each day, the compute used to generate 98% of your predictions will be wasted.

## From Batch Prediction to Online Prediction

To  people  coming  to  ML  from  an  academic  background,  the  more  natural  way  to serve predictions is probably online. You give your model an input and it generates a prediction as soon as it receives that input. This is likely how most people interact with their models while prototyping. This is also likely easier to do for most companies  when first  deploying  a  model.  You  export  your  model,  upload  the  exported model  to  Amazon  SageMaker  or  Google  App  Engine,  and  get  back  an  exposed endpoint. 16 Now, if you send a request that contains an input to that endpoint, it will send back a prediction generated on that input.

A problem with online prediction is that your model might take too long to generate predictions.  Instead  of  generating  predictions  as  soon  as  they  arrive,  what  if  you compute  predictions  in  advance  and  store  them  in  your  database,  and  fetch  them when requests arrive? This is exactly what batch prediction does. With this approach, you  can  generate  predictions  for  multiple  inputs  at  once,  leveraging  distributed techniques to process a high volume of samples efficiently.

15 David Curry, 'Grubhub Revenue and Usage Statistics (2022),' Business of Apps, January 11, 2022, https://oreil.ly/jX43M ; ' Average Number of Grubhub Orders per Day Worldwide from 2011 to 2020,' Statista, https://oreil.ly/Tu9fm .

16 The URL of the entry point for a service, which, in this case, is the prediction service of your ML model.

Because the predictions are precomputed, you don't have to worry about how long it'll  take  your  models to generate predictions. For this reason, batch prediction can also be seen as a trick to reduce the inference latency of more complex models-the time it takes to retrieve a prediction is usually less than the time it takes to generate it.

Batch prediction is good for when you want to generate a lot of predictions and don't need the results immediately. You don't have to use all the predictions generated. For example, you can make predictions for all customers on how likely they are to buy a new product, and reach out to the top 10%.

However,  the  problem  with  batch  prediction  is  that  it  makes  your  model  less responsive  to  users'  change  preferences.  This  limitation  can  be  seen  even  in  more technologically  progressive  companies  like  Netflix.  Say  you've  been  watching  a  lot of horror movies lately, so when you first log in to Netflix, horror movies dominate recommendations. But you're feeling bright today, so you search 'comedy' and start browsing the comedy category. Netflix should learn and show you more comedy in your list of their recommendations, right? As of writing this book, it can't update the list  until  the  next batch of recommendations is generated, but I have no doubt that this limitation will be addressed in the near future.

Another problem with batch prediction is that you need to know what requests to generate predictions for in advance. In the case of recommending movies for users, you know in advance how many users to generate recommendations for. 17 However, for  cases  when  you  have  unpredictable  queries-if  you  have  a  system  to  translate from English to French, it might be impossible to anticipate every possible English text  to  be  translated-you  need  to  use  online  prediction  to  generate  predictions  as requests arrive.

In the Netflix example, batch prediction causes mild inconvenience (which is tightly coupled  with  user  engagement  and  retention),  not  catastrophic  failures.  There  are many applications where batch prediction would lead to catastrophic failures or just wouldn't work. Examples where online prediction is crucial include high-frequency trading,  autonomous vehicles, voice assistants, unlocking your phone using face or fingerprints, fall detection for elderly care, and fraud detection. Being able to detect a fraudulent transaction that happened three hours ago is still better than not detecting it at all, but being able to detect it in real time can prevent the fraudulent transaction from going through.

17 If a new user joins, you can give them some generic recommendations.

Batch prediction is a workaround for when online prediction isn't cheap enough or isn't fast enough. Why generate one million predictions in advance and worry about storing and retrieving them if you can generate each prediction as needed at the exact same cost and same speed?

As  hardware  becomes  more  customized  and  powerful  and  better  techniques  are being developed to allow faster, cheaper online predictions, online prediction might become the default.

In  recent  years,  companies  have  made  significant  investments  to  move  from  batch prediction to online prediction. To overcome the latency challenge of online prediction, two components are required:

- A (near) real-time pipeline that can work with incoming data, extract streaming features (if needed), input them into a model, and return a prediction in near real time.  A  streaming  pipeline  with  real-time  transport  and  a  stream  computation engine can help with that.
- A model that can generate predictions at a speed acceptable to its end users. For most consumer apps, this means milliseconds.

We've discussed stream processing in Chapter 3. We'll continue discussing the unification of the stream pipeline with the batch pipeline in the next section. Then we'll discuss how to speed up inference in the section 'Model optimization' on page 216.

## Unifying Batch Pipeline and Streaming Pipeline

Batch prediction is largely a product of legacy systems. In the last decade, big data processing has been dominated by batch systems like MapReduce and Spark, which allow us to periodically process a large amount of data very efficiently. When companies started with ML, they leveraged their existing batch systems to make predictions. When these companies want to  use  streaming  features  for  their  online  prediction, they need to build a separate streaming pipeline. Let's go through an example to make this more concrete.

Imagine  you  want  to  build  a  model  to  predict  arrival  time  for  an  application  like Google  Maps.  The  prediction  is  continually  updated  as  a  user's  trip  progresses.  A feature you might want to use is the average speed of all the cars in your path in the last  five  minutes.  For  training,  you  might  use  data  from  the  last  month.  To  extract this  feature  from  your  training  data,  you  might  want  to  put  all  your  data  into  a dataframe  to  compute  this  feature  for  multiple  training  samples  at  the  same  time. During inference, this feature will be continually computed on a sliding window. This means that in training this feature is computed in batch, whereas during inference this feature is computed in a streaming process.

Having  two  different  pipelines  to  process  your  data  is  a  common  cause  for  bugs in  ML  production.  One  cause  for  bugs  is  when  the  changes  in  one  pipeline  aren't correctly  replicated  in  the  other,  leading  to  two  pipelines  extracting  two  different sets  of  features.  This  is  especially  common  if  the  two  pipelines  are  maintained  by two different teams, such as the ML team maintains the batch pipeline for training while the deployment team maintains the stream pipeline for inference, as shown in Figure 7-7.

Figure 7-7. Having two different pipelines for training and inference is a common source for bugs for ML in production

![Image](output_content/DMLS_artifacts/image_000073_f9241ff91a3a1fc6f1e04d8e94689a3947a803f97bf5130d51692a1bf7a3f756.png)

Figure 7-8 shows a more detailed but also more complex feature of the data pipeline for  ML  systems  that  do  online  prediction.  The  boxed  element  labeled  Research  is what people are often exposed to in an academic environment.

Figure 7-8. A data pipeline for ML systems that do online prediction

![Image](output_content/DMLS_artifacts/image_000074_3dcd24803aa290b977ca090bf41682a778ea3eddd5fc52c49b2103112f2bd05e.png)

Building infrastructure to unify stream processing and batch processing has become a popular topic in recent years for the ML community. Companies including Uber and Weibo have made major infrastructure overhauls to unify their batch and stream processing pipelines by using a stream processor like Apache Flink. 18 Some companies use feature stores to ensure the consistency between the batch features used during training and the streaming features used in prediction. We'll discuss feature stores in Chapter 10.

18 Shuyi Chean and Fabian Hueske, 'Streaming SQL to Unify Batch &amp; Stream Processing w/ Apache Flink @Uber,' InfoQ , https://oreil.ly/XoaNu ; Yu, 'Machine Learning with Flink in Weibo. '

## Model Compression

We've talked about a streaming pipeline that allows an ML system to extract streaming  features  from  incoming  data  and  input  them  into  an  ML  model  in  (near)  real time. However, having a near (real-time) pipeline isn't enough for online prediction. In the next section, we'll discuss techniques for fast inference for ML models.

If the model you want to deploy takes too long to generate predictions, there are three main approaches to reduce its inference latency: make it do inference faster, make the model smaller, or make the hardware it's deployed on run faster.

The process of making a model smaller is called model compression, and the process to  make  it  do  inference  faster  is  called  inference  optimization.  Originally,  model compression  was  to  make  models  fit  on  edge  devices.  However,  making  models smaller often makes them run faster.

We'll discuss inference optimization in the section 'Model optimization' on page 216, and we'll discuss the landscape for hardware backends being developed specifically for running ML models faster in the section 'ML on the Cloud and on the Edge' on page 212. Here, we'll discuss model compression.

The  number  of  research  papers  on  model  compression  is  growing.  Off-the-shelf utilities are proliferating. As of April 2022, Awesome Open Source has a list of 'The Top 168 Model Compression Open Source Projects', and that list is growing. While there are many new techniques being developed, the four types of techniques that you might come across the most often are low-rank optimization, knowledge distillation, pruning, and quantization. Readers interested in a comprehensive review might want to check out Cheng et al. 's 'Survey of Model Compression and Acceleration for Deep Neural Networks,' which was updated in 2020. 19

## Low-Rank Factorization

The  key  idea  behind low-rank  factorization is  to  replace  high-dimensional  tensors with  lower-dimensional  tensors. 20 One  type  of  low-rank  factorization  is compact convolutional  filters, where  the  over-parameterized  (having  too  many  parameters) convolution filters are replaced with compact blocks to both reduce the number of parameters and increase speed.

19 Yu Cheng, Duo Wang, Pan Zhou, and Tao Zhang, ' A Survey of Model Compression and Acceleration for Deep Neural Networks,' arXiv , June 14, 2020, https://oreil.ly/1eMho .

20 Max Jaderberg, Andrea Vedaldi, and Andrew Zisserman, 'Speeding up Convolutional Neural Networks with Low Rank Expansions,' arXiv , May 15, 2014, https://oreil.ly/4Vf4s .

For example, by using a number of strategies including replacing 3 × 3 convolution with 1 × 1 convolution, SqueezeNets achieves AlexNet-level accuracy on ImageNet with 50 times fewer parameters. 21

Similarly, MobileNets decomposes the standard convolution of size K × K × C into a depthwise convolution ( K × K × 1) and a pointwise convolution (1 × 1 × C ), with K being the kernel size and C being the number of channels. This means that each new convolution uses only K 2 + C instead of K 2 C parameters. If K = 3, this means an eight to nine times reduction in the number of parameters (see Figure 7-9). 22

Figure 7-9. Compact convolutional filters in MobileNets. The standard convolutional filters in (a) are replaced by depthwise convolution in (b) and pointwise convolution in (c) to build a depthwise separable filter. Source: Adapted from an image by Howard et al.

![Image](output_content/DMLS_artifacts/image_000075_c42f9d4934c90a511353bdd6767cecea0429bcf96c87b12b74cb33ba7e9b6ee1.png)

This method has been used to develop smaller models with significant acceleration compared  to  standard  models.  However,  it  tends  to  be  specific  to  certain  types of  models  (e.g.,  compact  convolutional  filters  are  specific  to  convolutional  neural

21 Forrest N. Iandola, Song Han, Matthew W . Moskewicz, Khalid Ashraf, William J. Dally, and Kurt Keutzer, 'SqueezeNet: AlexNet-Level Accuracy with 50x Fewer Parameters and &lt;0.5MB Model Size,' arXiv , November 4, 2016, https://oreil.ly/xs3mi .

22 Andrew G. Howard, Menglong Zhu, Bo Chen, Dmitry Kalenichenko, Weijun Wang, Tobias Weyand, Marco Andreetto, and Hartwig Adam, 'MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications, ' arXiv , April 17, 2017, https://oreil.ly/T84fD .

networks) and requires a lot of architectural knowledge to design, so it's not widely applicable to many use cases yet.

## Knowledge Distillation

Knowledge  distillation is  a  method  in  which  a  small  model  (student)  is  trained  to mimic a larger model or ensemble of models (teacher). The smaller model is what you'll deploy. Even though the student is often trained after a pretrained teacher, both may also be trained at the same time. 23 One example of a distilled network used in production  is  DistilBERT,  which  reduces  the  size  of  a  BERT  model  by  40%  while retaining 97% of its language understanding capabilities and being 60% faster. 24

The  advantage  of  this  approach  is  that  it  can  work  regardless  of  the  architectural differences between the teacher and the student networks. For example, you can get a  random forest as the student and a transformer as the teacher. The disadvantage of this approach is that it's highly dependent on the availability of a teacher network. If  you  use  a  pretrained  model  as  the  teacher  model,  training  the  student  network will  require  less  data  and  will  likely  be  faster.  However,  if  you  don't  have  a  teacher available,  you'll  have  to  train  a  teacher  network  before  training  a  student  network, and  training  a  teacher  network  will  require  a  lot  more  data  and  take  more  time to  train.  This  method is also sensitive to applications and model architectures, and therefore hasn't found wide usage in production.

## Pruning

Pruning was a method originally used for decision trees where you remove sections of a tree that are uncritical and redundant for classification. 25 As neural networks gained wider adoption, people started to realize that neural networks are over-parameterized and began to find ways to reduce the workload caused by the extra parameters.

Pruning,  in  the  context  of  neural  networks,  has  two  meanings.  One  is  to  remove entire nodes of a neural network, which means changing its architecture and reducing its number of parameters. The more common meaning is to find parameters least useful to predictions and set them to 0. In this case, pruning doesn't reduce the total number of parameters, only the number of nonzero parameters. The architecture of the neural network remains the same. This helps with reducing the size of a model because pruning makes a neural network more sparse, and sparse architecture tends to  require  less  storage  space  than  dense  structure.  Experiments  show  that  pruning

23 Geoffrey Hinton, Oriol Vinyals, and Jeff Dean, 'Distilling the Knowledge in a Neural Network, ' arXiv , March 9, 2015, https://oreil.ly/OJEPW .

24 Victor Sanh, Lysandre Debut, Julien Chaumond, and Thomas Wolf, 'DistilBERT, a Distilled Version of BERT: Smaller, Faster, Cheaper and Lighter, ' arXiv , October 2, 2019, https://oreil.ly/mQWBv .

25 Hence the name 'pruning.'

techniques  can  reduce  the  nonzero  parameter  counts  of  trained  networks  by  over 90%, decreasing storage requirements and improving computational performance of inference without compromising overall accuracy. 26 In Chapter 11, we'll discuss how pruning can introduce biases into your model.

While it's  generally  agreed  that  pruning  works, 27 there  have  been  many  discussions on the actual value of pruning. Liu et al. argued that the main value of pruning isn't in the inherited 'important weights' but in the pruned architecture itself. 28 In some cases,  pruning  can  be  useful  as  an  architecture  search  paradigm,  and  the  pruned architecture should be retrained from scratch as a dense model. However, Zhu et al. showed that the large sparse model after pruning outperformed the retrained dense counterpart. 29

## Quantization

Quantization is  the  most  general  and  commonly  used  model compression method. It' s straightforward to do and generalizes over tasks and architectures.

Quantization reduces a model's size by using fewer bits to represent its parameters. By  default,  most  software  packages  use  32  bits  to  represent  a  float  number  (single precision floating point). If a model has 100M parameters and each requires 32 bits to store, it'll take up 400 MB. If we use 16 bits to represent a number, we'll reduce the memory footprint by half. Using 16 bits to represent a float is called half precision.

Instead  of  using  floats,  you  can  have  a  model  entirely  in  integers;  each  integer takes  only  8  bits  to  represent.  This  method  is  also  known  as  'fixed  point. '  In  the extreme case, some have attempted the 1-bit representation of each weight (binary weight neural networks), e.g., BinaryConnect and XNOR-Net. 30 The  authors  of  the XNOR-Net paper spun off Xnor.ai, a startup that focused on model compression. In early 2020, it was acquired by Apple for a reported $200M. 31

26 Jonathan Frankle and Michael Carbin, 'The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks,' ICLR 2019, https://oreil.ly/ychdl .

27 Davis Blalock, Jose Javier Gonzalez Ortiz, Jonathan Frankle, and John Guttag, 'What Is the State of Neural Network Pruning?' arXiv , March 6, 2020, https://oreil.ly/VQsC3 .

28 Zhuang Liu, Mingjie Sun, Tinghui Zhou, Gao Huang, and Trevor Darrell, 'Rethinking the Value of Network Pruning,' arXiv , March 5, 2019, https://oreil.ly/mB4IZ .

29 Michael Zhu and Suyog Gupta, 'To Prune, or Not to Prune: Exploring the Efficacy of Pruning for Model Compression,' arXiv , November 13, 2017, https://oreil.ly/KBRjy .

30 Matthieu Courbariaux, Yoshua Bengio, and Jean-Pierre David, 'BinaryConnect: Training Deep Neural Networks with Binary Weights During Propagations,' arXiv , November 2, 2015, https://oreil.ly/Fwp2G ; Mohammad Rastegari, Vicente Ordonez, Joseph Redmon, and Ali Farhadi, 'XNOR-Net: ImageNet Classification Using Binary Convolutional Neural Networks,' arXiv , August 2, 2016, https://oreil.ly/gr3Ay .

31 Alan Boyle, Taylor Soper, and Todd Bishop, 'Exclusive: Apple Acquires Xnor.ai, Edge AI Spin-out from Paul Allen's AI2, for Price in $200M Range, ' GeekWire , January 15, 2020, https://oreil.ly/HgaxC .

Quantization not only reduces memory footprint but also improves the computation speed. First, it allows us to increase our batch size. Second, less precision speeds up computation,  which  further  reduces  training  time  and  inference  latency.  Consider the addition of two numbers. If we perform the addition bit by bit, and each takes x nanoseconds, it'll take 32 x nanoseconds for 32-bit numbers but only 16 x nanoseconds for 16-bit numbers.

There  are  downsides  to  quantization.  Reducing  the  number  of  bits  to  represent your  numbers  means  that  you  can  represent  a  smaller  range  of  values.  For  values outside that range, you'll have to round them up and/or scale them to be in range. Rounding numbers leads to rounding errors, and small rounding errors can lead to big performance changes. You also run the risk of rounding/scaling your numbers to under-/overflow and rendering it to 0. Efficient rounding and scaling is nontrivial to implement at a low level, but luckily, major frameworks have this built in.

Quantization  can  either  happen  during  training  (quantization  aware  training), 32 where  models  are  trained  in  lower  precision,  or  post-training,  where  models  are trained  in  single-precision  floating  point  and  then  quantized  for  inference.  Using quantization during training means that you can use less memory for each parameter, which allows you to train larger models on the same hardware.

Recently, low-precision training has become increasingly popular, with support from most modern training hardware. NVIDIA introduced Tensor Cores, processing units that support mixed-precision training. 33 Google TPUs (tensor processing units) also support  training  with  Bfloat16  (16-bit  Brain  Floating  Point  Format),  which  the company  dubbed  'the  secret  to  high  performance  on  Cloud  TPUs. ' 34 Training  in fixed-point is not yet as popular but has had a lot of promising results. 35

Fixed-point  inference  has  become  a  standard  in  the  industry.  Some  edge  devices  only  support  fixed-point  inference.  Most  popular  frameworks  for  on-device ML  inference-Google's  TensorFlow  Lite,  Facebook's  PyTorch  Mobile,  NVIDIA 's TensorRT-offer post-training quantization for free with a few lines of code.
