
| I like   |   good |   food |   I like |   good food |   like food |
|----------|--------|--------|----------|-------------|-------------|
| 0 1      |      2 |      3 |        4 |           5 |           6 |

Feature engineering requires knowledge of domain-specific techniques-in this case, the domain is natural language processing (NLP) and the native language of the text. It tends to be an iterative process, which can be brittle. When I followed this method for one of my early NLP projects, I kept having to restart my process either because I had forgotten to apply one technique or because one technique I used turned out to be working poorly and I had to undo it.

However, much of this pain has been alleviated since the rise of deep learning. Instead of having to worry about lemmatization, punctuation, or stopword removal, you can just split your raw text into words (i.e., tokenization), create a vocabulary out of those words, and convert each of your words into one-shot vectors using this vocabulary. Your  model  will  hopefully  learn  to  extract  useful  features  from  this.  In  this  new method, much of feature engineering for text has been automated. Similar progress has been made for images too. Instead of having to manually extract features from raw images and input those features into your ML models, you can just input raw images directly into your deep learning models.

However,  an  ML  system  will  likely  need  data  beyond  just  text  and  images.  For example, when detecting whether a comment is spam or not, on top of the text in the comment itself, you might want to use other information about:

## The comment

How many upvotes/downvotes does it have?

## The user who posted this comment

When was this account created, how often do they post, and how many upvotes/ downvotes do they have?

## The thread in which the comment was posted

How many views does it have? Popular threads tend to attract more spam.

There  are  many  possible  features  to  use  in  your  model.  Some  of  them  are  shown in Figure 5-2. The process of choosing what information to use and how to extract this  information  into  a  format  usable  by  your  ML  models  is  feature  engineering. For complex tasks such as recommending videos for users to watch next on TikTok, the  number of features used can go up to millions. For domain-specific tasks such as  predicting  whether  a  transaction  is  fraudulent,  you  might  need  subject  matter expertise with banking and frauds to be able to come up with useful features.

Figure 5-2. Some of the possible features about a comment, a thread, or a user to be included in your model

![Image](output_content/DMLS_artifacts/image_000043_0b35f9d82020b81a2f940db0303a99870f7f174744baa651441ae60841768a2d.png)

## Common Feature Engineering Operations

Because of the importance and the ubiquity of feature engineering in ML projects, there have been many techniques developed to streamline the process. In this section, we  will  discuss  several  of  the  most  important  operations  that  you  might  want  to consider while engineering features from your data. They include handling missing values, scaling, discretization, encoding categorical features, and generating the oldschool but still  very  effective  cross  features  as  well  as  the  newer  and  exciting  positional features. This list is nowhere near being comprehensive, but it does comprise some of the most common and useful operations to give you a good starting point. Let's dive in!

## Handling Missing Values

One  of  the  first  things  you  might  notice  when  dealing  with  data  in  production is  that  some  values  are  missing.  However,  one  thing  that  many  ML  engineers  I've interviewed don't know is that not all types of missing values are equal. 2 To illustrate this point, consider the task of predicting whether someone is going to buy a house in the next 12 months. A portion of the data we have is in Table 5-2.

2 In my experience, how well a person handles missing values for a given dataset during interviews strongly correlates with how well they will do in their day-to-day jobs.

Table 5-2. Example data for predicting house buying in the next 12 months

|   ID | Age   | Gender   | Annual income   | Marital status   | Number of children   | Job      | Buy?   |
|------|-------|----------|-----------------|------------------|----------------------|----------|--------|
|    1 |       | A        | 150,000         |                  | 1                    | Engineer | No     |
|    2 | 27    | B        | 50,000          |                  |                      | Teacher  | No     |
|    3 |       | A        | 100,000         | Married          | 2                    |          | Yes    |
|    4 | 40    | B        |                 |                  | 2                    | Engineer | Yes    |
|    5 | 35    | B        |                 | Single           | 0                    | Doctor   | Yes    |
|    6 |       | A        | 50,000          |                  | 0                    | Teacher  | No     |
|    7 | 33    | B        | 60,000          | Single           |                      | Teacher  | No     |
|    8 | 20    | B        | 10,000          |                  |                      | Student  | No     |

There are three types of missing values. The official names for these types are a little bit confusing, so we'll go into detailed examples to mitigate the confusion.

Missing not at random (MNAR)

This  is  when  the  reason  a  value  is  missing  is  because  of  the  true  value  itself. In  this  example,  we  might  notice  that  some  respondents  didn't  disclose  their income. Upon investigation it may turn out that the income of respondents who failed to report tends to be higher than that of those who did disclose. The income values are missing for reasons related to the values themselves .

Missing at random (MAR)

This is when the reason a value is missing is not due to the value itself, but due to  another  observed  variable .  In  this  example,  we  might  notice  that  age  values are often missing for respondents of the gender ' A, ' which might be because the people of gender A in this survey don't like disclosing their age.

Missing completely at random (MCAR)

This is when there's no pattern in when the value is missing .  In this example, we might think that  the  missing  values  for  the  column  'Job'  might  be  completely random, not because of the job itself and not because of any other variable. People just forget to fill in that value sometimes for no particular reason. However, this type of missing is very rare. There are usually reasons why certain values are missing, and you should investigate.

When  encountering  missing  values,  you  can  either  fill  in  the  missing  values  with certain  values  (imputation)  or  remove  the  missing  values  (deletion).  We'll  go  over both.

## Deletion

When I ask candidates about how to handle missing values during interviews, many tend to prefer deletion, not because it's a better method, but because it's easier to do.

One way to delete is column deletion :  if  a  variable has too many missing values, just remove that variable. For example, in the example above, over 50% of the values for the  variable  'Marital  status'  are  missing,  so  you  might  be  tempted  to  remove  this variable from your model. The drawback of this approach is that you might remove important information and reduce the accuracy of your model. Marital status might be highly correlated to buying houses, as married couples are much more likely to be homeowners than single people. 3

Another way to delete is row deletion :  if  a  sample  has missing value(s), just remove that  sample.  This  method  can  work  when  the  missing  values  are  completely  at random (MCAR) and the number of examples with missing values is small, such as less  than  0.1%.  Y ou  don't  want  to  do  row  deletion  if  that  means  10%  of  your  data samples are removed.

However, removing rows of data can also remove important information that your model needs to make predictions, especially if the missing values are not at random (MNAR). For example, you don't want to remove samples of gender B respondents with  missing  income  because  the  fact  that  income  is  missing  is  information  itself (missing income might mean higher income, and thus, more correlated to buying a house) and can be used to make predictions.

On top of that, removing rows of data can create biases in your model, especially if the missing values are at random (MAR). For example, if you remove all examples missing  age  values  in  the  data  in  Table  5-2,  you  will  remove  all  respondents  with gender A from your data, and your model won't be able to make good predictions for respondents with gender A.

## Imputation

Even  though  deletion  is  tempting  because  it's  easy  to  do,  deleting  data  can  lead  to losing important information and introduce biases into your model. If you don't want to delete missing values, you will have to impute them, which means 'fill them with certain values. ' Deciding which 'certain values' to use is the hard part.

3 Rachel Bogardus Drew, '3 Facts About Marriage and Homeownership,' Joint Center for Housing Studies of Harvard University, December 17, 2014, https://oreil.ly/MWxFp .

One common practice is to fill in missing values with their defaults. For example, if the job is missing, you might fill it with an empty string '' . Another common practice is to fill in missing values with the mean, median, or mode (the most common value). For example, if the temperature value is missing for a data sample whose month value is July, it's not a bad idea to fill it with the median temperature of July.

Both practices work well in many cases, but sometimes they can cause hair-pulling bugs.  One  time,  in  one  of  the  projects  I  was  helping  with,  we  discovered  that  the model was spitting out garbage because the app's frontend no longer asked users to enter their age, so age values were missing, and the model filled them with 0. But the model never saw the age value of 0 during training, so it couldn't make reasonable predictions.

In  general,  you  want  to  avoid  filling  missing  values  with  possible  values,  such  as filling the missing number of children with 0-0 is a possible value for the number of children. It makes it hard to distinguish between people whose information is missing and people who don't have children.

Multiple techniques might be used at the same time or in sequence to handle missing values for a particular set of data. Regardless of what techniques you use, one thing is  certain:  there  is  no  perfect  way  to  handle  missing  values.  With  deletion,  you risk losing important information or accentuating biases. With imputation, you risk injecting your own bias into and adding noise to your data, or worse, data leakage. If you don't know what data leakage is, don't panic, we'll cover it in the section 'Data Leakage' on page 135.

## Scaling

Consider  the  task  of  predicting  whether  someone  will  buy  a  house  in  the  next  12 months, and the data shown in Table 5-2. The values of the variable Age in our data range from 20 to 40, whereas the values of the variable Annual Income range from 10,000  to  150,000.  When  we  input  these  two  variables  into  an  ML  model,  it  won't understand that 150,000 and 40 represent different things. It will just see them both as numbers, and because the number 150,000 is much bigger than 40, it might give it more importance, regardless of which variable is actually more useful for generating predictions.

Before  inputting  features  into  models,  it's  important  to  scale  them  to  be  similar ranges. This process is called feature scaling . This is one of the simplest things you can do that often results in a performance boost for your model. Neglecting to do so can cause your model to make gibberish predictions, especially with classical algorithms like gradient-boosted trees and logistic regression. 4

4 Feature scaling once boosted my model's performance by almost 10%.

An intuitive way to scale your features is to get them to be in the range [0, 1]. Given a variable x , its values can be rescaled to be in this range using the following formula:

<!-- formula-not-decoded -->

You can validate that if x is the maximum value, the scaled value x ′ will be 1. If x is the minimum value, the scaled value x ′ will be 0.

If  you  want  your  feature  to  be  in  an  arbitrary  range  [ a , b ]-empirically,  I  find  the range [-1, 1] to work better than the range [0, 1]-you can use the following formula:

<!-- formula-not-decoded -->

Scaling to an arbitrary range works well when you don't want to make any assumptions  about  your  variables.  If  you  think  that  your  variables  might  follow  a  normal distribution, it might be helpful to normalize them so that they have zero mean and unit variance. This process is called standardization :

<!-- formula-not-decoded -->

with x being the mean of variable x , and σ being its standard deviation.

In  practice,  ML  models  tend  to  struggle  with  features  that  follow  a  skewed  distribution.  To  help  mitigate  the  skewness,  a  technique  commonly  used  is  log  transformation:  apply  the  log  function  to  your  feature.  An  example  of  how  the  log transformation can make your data less skewed is shown in Figure 5-3. While this technique can yield performance gain in many cases, it doesn't work for all cases, and you should be wary of the analysis performed on log-transformed data instead of the original data. 5

5 Changyong Feng, Hongyue Wang, Naiji Lu, Tian Chen, Hua He, Ying Lu, and Xin M. Tu, 'LogTransformation and Its Implications for Data Analysis, ' Shanghai Archives of Psychiatry 26, no. 2 (April 2014): 105-9, https://oreil.ly/hHJjt .

Figure 5-3. In many cases, the log transformation can help reduce the skewness of your data

![Image](output_content/DMLS_artifacts/image_000044_c142681530d086a974d62768d465c3fb000973cd8bfbf88b768742fca92e73b1.png)

There  are  two  important  things  to  note  about  scaling.  One  is  that  it's  a  common source  of  data  leakage  (this  will  be  covered  in  greater  detail  in  the  section  'Data Leakage' on page 135). Another is that it often requires global statistics-you have to look at the entire or a subset of training data to calculate its min, max, or mean. During inference, you reuse the statistics you had obtained during training to scale new data. If the new data has changed significantly compared to the training, these statistics won't be very useful. Therefore, it's important to retrain your model often to account for these changes.

## Discretization

This  technique  is  included  in  this  book  for  completeness,  though  in  practice,  I've rarely  found  discretization  to  help.  Imagine  that  we've  built  a  model  with  the  data in  Table  5-2.  During  training,  our  model  has  seen  the  annual  income  values  of '150,000, ' '50,000, ' '100,000, ' and so on. During inference, our model encounters an example with an annual income of '9,000.50. '

Intuitively, we know that $9,000.50 a year isn't much different from $10,000/year, and we want our model to treat both of them the same way. But the model doesn't know that.  Our model only knows that 9,000.50 is different from 10,000, and it will treat them differently.

Discretization is the process of turning a continuous feature into a discrete feature. This  process  is  also  known  as  quantization  or  binning.  This  is  done  by  creating buckets for the given values. For annual income, you might want to group them into three buckets as follows:

- Lower income: less than $35,000/year
- Middle income: between $35,000 and $100,000/year
- Upper income: more than $100,000/year

Instead  of  having  to  learn  an  infinite  number  of  possible  incomes,  our  model  can focus  on  learning  only  three  categories,  which  is  a  much  easier  task  to  learn.  This technique is supposed to be more helpful with limited training data.

Even though, by definition, discretization is meant for continuous features, it can be used for discrete features too. The age variable is discrete, but it might still be useful to group the values into buckets such as follows:

- Less than 18
- Between 18 and 22
- Between 22 and 30
- Between 30 and 40
- Between 40 and 65
- Over 65

The  downside  is  that  this  categorization  introduces  discontinuities  at  the  category boundaries-$34,999 is now treated as completely different from $35,000, which is treated the same as $100,000. Choosing the boundaries of categories might not be all that easy. You can try to plot the histograms of the values and choose the boundaries that make sense. In general, common sense, basic quantiles, and sometimes subject matter expertise can help.

## Encoding Categorical Features

We've talked about how to turn continuous features into categorical features. In this section, we'll discuss how to best handle categorical features.

People who haven't worked with data in production tend to assume that categories are static ,  which means the categories don't change over time. This is true for many categories.  For  example,  age  brackets  and  income  brackets  are  unlikely  to  change, and  you  know  exactly  how  many  categories  there  are  in  advance.  Handling  these categories  is  straightforward.  Y ou  can  just  give  each  category  a  number  and  you're done.

However, in production, categories change. Imagine you're building a recommender system to predict what products users might want to buy from Amazon. One of the features you want to use is the product brand. When looking at Amazon's historical

data, you realize that there are a lot of brands. Even back in 2019, there were already over two million brands on Amazon! 6

The number of brands is overwhelming, but you think: 'I can still handle this. ' You encode each brand as a number, so now you have two million numbers, from 0 to 1,999,999,  corresponding  to  two  million  brands.  Your  model  does  spectacularly  on the historical test set, and you get approval to test it on 1% of today's traffic.

In production, your model crashes because it encounters a brand it hasn't seen before and therefore can't encode. New brands join Amazon all the time. To address this, you create a category UNKNOWN with the value of 2,000,000 to catch all the brands your model hasn't seen during training.

Your  model  doesn't  crash  anymore,  but  your  sellers  complain  that  their  new brands  are  not  getting  any  traffic.  It's  because  your  model  didn't  see  the  category UNKNOWN  in  the  train  set,  so  it  just  doesn't  recommend  any  product  of  the UNKNOWN brand. You fix this by encoding only the top 99% most popular brands and  encode  the  bottom  1%  brand  as  UNKNOWN.  This  way,  at  least  your  model knows how to deal with UNKNOWN brands.

Your model seems to work fine for about one hour, then the click-through rate on product recommendations plummets. Over the last hour, 20 new brands joined your site; some of them are new luxury brands, some of them are sketchy knockoff brands, some of them are established brands. However, your model treats them all the same way it treats unpopular brands in the training data.

This  isn't  an  extreme  example  that  only  happens  if  you  work  at  Amazon.  This problem happens quite a lot. For example, if you want to predict whether a comment is  spam, you might want to use the account that posted this comment as a feature, and  new  accounts  are  being  created  all  the  time.  The  same  goes  for  new  product types, new website domains, new restaurants, new companies, new IP addresses, and so on. If you work with any of them, you'll have to deal with this problem.

Finding a way to solve this problem turns out to be surprisingly difficult. You don't want to put them into a set of buckets because it can be really hard-how would you even go about putting new user accounts into different groups?

One solution to this problem is the hashing trick , popularized by the package Vowpal Wabbit developed at Microsoft. 7 The gist of this trick is that you use a hash function to generate a hashed value of each category. The hashed value will become the index of  that  category.  Because  you  can  specify  the  hash  space,  you  can  fix  the  number of  encoded  values  for  a  feature  in  advance,  without  having  to  know  how  many

6 'Two Million Brands on Amazon,' Marketplace Pulse , June 11, 2019, https://oreil.ly/zrqtd .

7 Wikipedia, s.v. 'Feature hashing, ' https://oreil.ly/tINTc .

categories  there  will  be.  For  example,  if  you  choose  a  hash  space  of  18  bits,  which corresponds to 2 18 = 262,144 possible hashed values, all the categories, even the ones that your model has never seen before, will be encoded by an index between 0 and 262,143.

One problem with hashed functions is  collision:  two  categories  being  assigned  the same  index.  However,  with  many  hash  functions,  the  collisions  are  random;  new brands can share an index with any of the existing brands instead of always sharing an index with unpopular brands, which is what happens when we use the preceding UNKNOWN category. The impact  of  colliding  hashed  features  is,  fortunately,  not that  bad.  In  research  done  by  Booking.com,  even  for  50%  colliding  features,  the performance loss is less than 0.5%, as shown in Figure 5-4. 8

Figure 5-4. A 50% collision rate only causes the log loss to increase less than 0.5%. Source: Lucas Bernardi

![Image](output_content/DMLS_artifacts/image_000045_ad2eaa0a7a97d827c226f1094a96f5575b659fec43c91156c590e628b1a031fb.png)

You  can  choose  a  hash  space  large  enough  to  reduce  the  collision.  You  can  also choose  a  hash  function  with  properties  that  you  want,  such  as  a  locality-sensitive hashing function where similar categories (such as websites with similar names) are hashed into values close to each other.

8 Lucas Bernardi, 'Don't Be Tricked by the Hashing Trick, ' Booking.com, January 10, 2018, https://oreil.ly/VZmaY .

Because it's a trick, it's often considered hacky by academics and excluded from ML curricula. But its wide adoption in the industry is a testimonial to how effective the trick is. It's essential to Vowpal Wabbit and it's part of the frameworks of scikit-learn, TensorFlow,  and  gensim.  It  can  be  especially  useful  in  continual  learning  settings where your model learns from incoming examples in production. We'll cover continual learning in Chapter 9.

## Feature Crossing

Feature  crossing  is  the  technique  to  combine  two  or  more  features  to  generate new features. This technique is useful to model the nonlinear relationships between features. For example, for the task of predicting whether someone will want to buy a house in the next 12 months, you suspect that there might be a nonlinear relationship between marital status and number of children, so you combine them to create a new feature 'marriage and children' as in Table 5-3.

Table 5-3. Example of how two features can be combined to create a new feature

| Marriage              | Single    | Married    | Single    | Single    | Married    |
|-----------------------|-----------|------------|-----------|-----------|------------|
| Children              | 0         | 2          | 1         | 0         | 1          |
| Marriage and children | Single, 0 | Married, 2 | Single, 1 | Single, 0 | Married, 1 |

Because feature crossing helps model nonlinear relationships between variables, it's essential  for  models  that  can't  learn  or  are  bad  at  learning  nonlinear  relationships, such as linear regression, logistic regression, and tree-based models. It's less important  in  neural  networks,  but  it  can  still  be  useful  because  explicit  feature  crossing occasionally helps neural networks learn nonlinear relationships faster. DeepFM and xDeepFM are the family of models that have successfully leveraged explicit feature interactions for recommender systems and click-through-rate prediction. 9

A caveat of feature crossing is that it can make your feature space blow up. Imagine feature  A  has  100  possible  values  and  feature  B  has  100  possible  features;  crossing these two features will result in a feature with 100 × 100 = 10,000 possible values. You will need a lot more data for models to learn all these possible values. Another caveat is  that  because  feature  crossing increases the number of features models use, it can make models overfit to the training data.

9 Huifeng Guo, Ruiming Tang, Yunming Ye, Zhenguo Li, and Xiuqiang He, 'DeepFM: A FactorizationMachine Based Neural Network for CTR Prediction,' Proceedings of the Twenty-Sixth International Joint Conference on Artificial Intelligence (IJCAI, 2017), https://oreil.ly/1Vs3v ; Jianxun Lian, Xiaohuan Zhou, Fuzheng Zhang, Zhongxia Chen, Xing Xie, and Guangzhong Sun, 'xDeepFM: Combining Explicit and Implicit Feature Interactions for Recommender Systems,' arXiv , 2018, https://oreil.ly/WFmFt .

## Discrete and Continuous Positional Embeddings

First  introduced  to  the  deep  learning  community  in  the  paper  ' Attention  Is  All You Need' (Vaswani et al. 2017), positional embedding has become a standard data engineering technique for many applications in both computer vision and NLP. We'll walk through an example to show why positional embedding is necessary and how to do it.

Consider the task of language modeling where you want to predict the next token (e.g.,  a  word,  character,  or  subword)  based  on  the  previous  sequence  of  tokens.  In practice,  a  sequence  length  can  be  up  to  512,  if  not  larger.  However,  for  simplicity, let's  use  words  as  our  tokens  and  use  the  sequence  length  of  8.  Given  an  arbitrary sequence of 8 words, such as 'Sometimes all I really want to do is, ' we want to predict the next word.

## Embeddings

An embedding is a vector that represents a piece of data. We call the set of all possible embeddings generated by the same algorithm for a type of data 'an embedding space. ' All embedding vectors in the same space are of the same size.

One of the most common uses of embeddings is word embeddings, where you can represent each word with a vector. However, embeddings for other types of data are increasingly popular. For example, ecommerce solutions like Criteo and Coveo have embeddings for products. 10 Pinterest has embeddings for images, graphs, queries, and even users. 11 Given that there are so many types of data with embeddings, there has been a lot of interest in creating universal embeddings for multimodal data.

If we use a recurrent neural network, it will process words in sequential order, which means the order of words is implicitly inputted. However, if we use a model like a transformer, words are processed in parallel, so words' positions need to be explicitly inputted  so  that  our  model  knows  the  order  of  these  words  ('a  dog  bites  a  child' is  very  different  from  'a  child  bites  a  dog').  We  don't  want  to  input  the  absolute positions,  0,  1,  2,  …,  7,  into  our  model  because  empirically,  neural  networks  don't work well with inputs that aren't unit-variance (that's why we scale our features, as discussed previously in the section 'Scaling' on page 126).

10 Flavian Vasile, Elena Smirnova, and Alexis Conneau, 'Meta-Prod2Vec-Product Embeddings Using SideInformation for Recommendation,' arXiv , July 25, 2016, https://oreil.ly/KDaEd ; 'Product Embeddings and Vectors, ' Coveo, https://oreil.ly/ShaSY .

11 Andrew Zhai, 'Representation Learning for Recommender Systems,' August 15, 2021, https://oreil.ly/OchiL .

If we rescale the positions to between 0 and 1, so 0, 1, 2, …, 7 become 0, 0.143, 0.286, …, 1, the differences between the two positions will be too small for neural networks to learn to differentiate.

A way to handle position embeddings is to treat it the way we' d treat word embedding. With word embedding, we use an embedding matrix with the vocabulary size as its number of columns, and each column is the embedding for the word at the index of that column. With position embedding, the number of columns is the number of positions. In our case, since we only work with the previous sequence size of 8, the positions go from 0 to 7 (see Figure 5-5).

The embedding size for positions is usually the same as the embedding size for words so  that  they  can  be  summed.  For  example,  the  embedding  for  the  word  'food'  at position 0 is the sum of the embedding vector for the word 'food' and the embedding  vector  for  position  0.  This  is  the  way  position  embeddings  are  implemented in  Hugging Face's BERT as of August 2021. Because the embeddings change as the model weights get updated, we say that the position embeddings are learned.

Figure 5-5. One way to embed positions is to treat them the way you'd treat word embeddings

![Image](output_content/DMLS_artifacts/image_000046_9fcd552f071fbb9a38ec52a71e4cabc627100bd48d981319b04b3e48dc804ce0.png)

Position  embeddings  can  also  be  fixed.  The  embedding  for  each  position  is  still a  vector  with S elements  ( S is  the  position  embedding  size),  but  each  element  is predefined  using  a  function,  usually  sine  and  cosine.  In  the  original  Transformer paper, if the element is at an even index, use sine. Else, use cosine. See Figure 5-6.

Figure 5-6. Example of fixed position embedding. H is the dimension of the outputs produced by the model.

![Image](output_content/DMLS_artifacts/image_000047_1178faf5d36a252cb698f66e3c06a0a28e21e6b1d4a4606a2ce37a3039808651.png)

Fixed  positional  embedding  is  a  special  case  of  what  is  known  as  Fourier  features. If positions in positional embeddings are discrete, Fourier features can also be continuous.  Consider  the  task  involving  representations  of  3D  objects,  such  as  a  teapot. Each  position  on  the  surface  of  the  teapot  is  represented  by  a  three-dimensional coordinate,  which  is  continuous.  When  positions  are  continuous,  it' d  be  very  hard to  build  an  embedding  matrix  with  continuous  column  indices,  but  fixed  position embeddings using sine and cosine functions still work.

The  following  is  the  generalized  format  for  the  embedding  vector  at  coordinate v , also  called  the  Fourier  features  of  coordinate v .  Fourier  features  have  been  shown to improve models' performance for tasks that take in coordinates (or positions) as inputs. If interested, you might want to read more about it in 'Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains' (Tancik et al. 2020).

<!-- formula-not-decoded -->

## Data Leakage

In July 2021, MIT Technology Review ran a provocative article titled 'Hundreds of AI Tools Have Been Built to Catch Covid. None of Them Helped.' These models were trained  to  predict  COVID-19  risks  from  medical  scans.  The  article  listed  multiple examples where ML models that performed well during evaluation failed to be usable in actual production settings.

In  one  example,  researchers  trained  their  model  on  a  mix  of  scans  taken  when patients  were  lying  down  and  standing  up.  'Because  patients  scanned  while  lying down were more likely to be seriously ill, the model learned to predict serious covid risk from a person's position. '

In some other cases, models were 'found to be picking up on the text font that certain hospitals used to label the scans. As a result, fonts from hospitals with more serious caseloads became predictors of covid risk. ' 12

Both of these are examples of data leakage. Data leakage refers to the phenomenon when a form of the label 'leaks' into the set of features used for making predictions, and this same information is not available during inference.

Data leakage is challenging because often the leakage is nonobvious. It's dangerous because it can cause your models to fail in an unexpected and spectacular way, even after extensive evaluation and testing. Let's go over another example to demonstrate what data leakage is.

Suppose  you  want  to  build  an  ML  model  to  predict  whether  a  CT  scan  of  a  lung shows signs of cancer. You obtained the data from hospital A, removed the doctors' diagnosis from the data, and trained your model. It did really well on the test data from hospital A, but poorly on the data from hospital B.

After extensive investigation, you learned that at hospital A, when doctors think that a patient has lung cancer, they send that patient to a more advanced scan machine, which  outputs  slightly  different  CT  scan  images.  Your  model  learned  to  rely  on the  information  on  the  scan  machine  used  to  make  predictions  on  whether  a  scan image shows signs of lung cancer. Hospital B sends the patients to different CT scan machines at random, so your model has no information to rely on. We say that labels are leaked into the features during training.

Data leakage can happen not only with newcomers to the field, but has also happened to  several  experienced  researchers  whose  work  I  admire,  and  in  one  of  my  own projects. Despite its prevalence, data leakage is rarely covered in ML curricula.

## Cautionary Tale: Data Leakage with Kaggle Competition

In  2020,  the  University  of  Liverpool  launched  an  Ion  Switching  competition  on Kaggle.  The  task  was  to  identify  the  number  of  ion  channels  open  at  each  time point. They synthesized test data from training data, and some people were able to reverse engineer and obtain test labels from the leak. 13 The two winning teams in this competition are the two teams that were able to exploit the leak, though they might have still been able to win without exploiting the leak. 14

12 Will Douglas Heaven, 'Hundreds of AI Tools Have Been Built to Catch Covid. None of Them Helped,' MIT Technology Review , July 30, 2021, https://oreil.ly/Ig1b1 .

13 Zidmie, 'The leak explained!' Kaggle, https://oreil.ly/1JgLj .

14 Addison Howard, 'Competition Recap-Congratulations to our Winners!' Kaggle, https://oreil.ly/wVUU4 .

## Common Causes for Data Leakage

In this section, we'll go over some common causes for data leakage and how to avoid them.

## Splitting time-correlated data randomly instead of by time

When I learned  ML  in  college,  I  was  taught  to  randomly  split  my  data  into  train, validation,  and  test  splits.  This  is  also  how  data  is  often  reportedly  split  in  ML research papers. However, this is also one common cause for data leakage.

In many cases, data is time-correlated, which means that the time the data is generated affects its label distribution. Sometimes, the correlation is obvious, as in the case of stock prices. To oversimplify it, the prices of similar stocks tend to move together. If  90%  of  the  tech  stocks  go  down  today,  it's  very  likely  the  other  10%  of  the  tech stocks  go  down  too.  When  building  models  to  predict  the  future  stock  prices,  you want to split your training data by time, such as training your model on data from the first six days and evaluating it on data from the seventh day. If you randomly split your data, prices from the seventh day will be included in your train split and leak into your model the condition of the market on that day. We say that the information from the future is leaked into the training process.

However, in many cases, the correlation is nonobvious. Consider the task of predicting whether someone will click on a song recommendation. Whether someone will listen to a song depends not only on their music taste but also on the general music trend  that  day.  If  an  artist  passes  away  one  day,  people  will  be  much  more  likely to  listen  to  that  artist.  By  including  samples  from  a  certain  day  in  the  train  split, information about the music trend that day will be passed into your model, making it easier for it to make predictions on other samples on that same day.

To prevent future information from leaking into the training process and allowing models to cheat during evaluation, split your data by time, instead of splitting randomly, whenever possible. For example, if you have data from five weeks, use the first four  weeks  for  the  train  split,  then  randomly  split  week  5  into  validation  and  test splits as shown in Figure 5-7.

Figure 5-7. Split data by time to prevent future information from leaking into the training process

![Image](output_content/DMLS_artifacts/image_000048_29e290f9fa3fce0f9fa7506d83ddce48da40b588931bf24c97a68d34d049d432.png)

## Scaling before splitting

As discussed in the section 'Scaling' on page 126, it's important to scale your features. Scaling requires global statistics-e.g., mean, variance-of your data. One common mistake is to use the entire training data to generate global statistics before splitting it  into  different  splits,  leaking  the  mean  and  variance  of  the  test  samples  into  the training  process,  allowing  a  model  to  adjust  its  predictions  for  the  test  samples. This information isn't available in production, so the model's performance will likely degrade.

To avoid this type of leakage, always split your data first before scaling, then use the statistics  from  the  train  split  to  scale  all  the  splits.  Some  even  suggest  that  we  split our data before any exploratory data analysis and data processing, so that we don't accidentally gain information about the test split.

## Filling in missing data with statistics from the test split

One common way to handle the missing values of a feature is to fill (input) them with the mean or median of all values present. Leakage might occur if the mean or median is  calculated  using  entire  data  instead  of  just  the  train  split.  This  type  of  leakage  is similar to the type of leakage caused by scaling, and it can be prevented by using only statistics from the train split to fill in missing values in all the splits.

## Poor handling of data duplication before splitting

If you have duplicates or near-duplicates in your data, failing to remove them before splitting your data might cause the same samples to appear in both train and validation/test splits. Data duplication is quite common in the industry, and has also been found in popular research datasets. For example, CIFAR-10 and CIFAR-100 are two popular datasets used for computer vision research. They were released in 2009, yet it was not until 2019 that Barz and Denzler discovered that 3.3% and 10% of the images from  the  test  sets  of  the  CIFAR-10  and  CIFAR-100  datasets  have  duplicates  in  the training set. 15

Data duplication can result from data collection or merging of different data sources.  A  2021 Nature article  listed  data  duplication  as  a  common  pitfall  when  using ML to  detect  COVID-19,  which  happened  because  'one  dataset  combined  several other datasets without realizing that one of the component datasets already contains another component.' 16 Data duplication can also happen because of data processingfor example, oversampling might result in duplicating certain examples.

To avoid this, always check for duplicates before splitting and also after splitting just to make sure. If you oversample your data, do it after splitting.

## Group leakage

A  group  of  examples  have  strongly  correlated  labels  but  are  divided  into  different splits.  For  example,  a  patient  might  have  two  lung  CT  scans  that  are  a  week  apart, which likely have the same labels on whether they contain signs of lung cancer, but one of them is in the train split and the second is in the test split. This type of leakage is common for objective detection tasks that contain photos of the same object taken milliseconds apart-some of them landed in the train split while others landed in the test split. It's hard avoiding this type of data leakage without understanding how your data was generated.

15 Björn Barz and Joachim Denzler, 'Do We Train on Test Data? Purging CIFAR of Near-Duplicates,' Journal of Imaging 6, no. 6 (2020): 41.

16 Michael Roberts, Derek Driggs, Matthew Thorpe, Julian Gilbey, Michael Yeung, Stephan Ursprung, Angelica I. Aviles-Rivero, et al. 'Common Pitfalls and Recommendations for Using Machine Learning to Detect and Prognosticate for COVID-19 Using Chest Radiographs and CT Scans,' Nature Machine Intelligence 3 (2021): 199-217, https://oreil.ly/TzbKJ .

## Leakage from data generation process

The example earlier  about  how  information  on  whether  a  CT  scan  shows  signs  of lung  cancer  is  leaked  via  the  scan  machine  is  an  example  of  this  type  of  leakage. Detecting  this  type  of  data  leakage  requires  a  deep  understanding  of  the  way  data is  collected. For example, it would be very hard to figure out that the model's poor performance in hospital B is due to its different scan machine procedure if you don't know about different scan machines or that the procedures at the two hospitals are different.

There's no foolproof way to avoid this type of leakage, but you can mitigate the risk by keeping track of the sources of your data and understanding how it is collected and  processed.  Normalize  your  data  so  that  data  from  different  sources  can  have the  same  means  and  variances.  If  different  CT  scan  machines  output  images  with different resolutions, normalizing all the images to have the same resolution would make it harder for models to know which image is from which scan machine. And don't forget to incorporate subject matter experts, who might have more contexts on how data is collected and used, into the ML design process!

## Detecting Data Leakage

Data leakage can happen during many steps, from generating, collecting, sampling, splitting,  and  processing  data  to  feature  engineering.  It's  important  to  monitor  for data leakage during the entire lifecycle of an ML project.

Measure the predictive power of each feature or a set of features with respect to the target variable (label). If a feature has unusually high correlation, investigate how this feature  is  generated  and  whether  the  correlation  makes  sense.  It's  possible  that  two features independently don't contain leakage, but two features together can contain leakage. For example, when building a model to predict how long an employee will stay at a company, the starting date and the end date separately doesn't tell us much about their tenure, but both together can give us that information.

Do ablation studies to measure how important a feature or a set of features is to your model. If removing a feature causes the model's performance to deteriorate significantly, investigate why that feature is so important. If you have a massive amount of features, say a thousand features, it might be infeasible to do ablation studies on every possible  combination  of  them,  but  it  can  still  be  useful  to  occasionally  do  ablation studies with a subset of features that you suspect the most. This is another example of how subject matter expertise can come in handy in feature engineering. Ablation studies can be run offline at your own schedule, so you can leverage your machines during downtime for this purpose.

Keep  an  eye  out  for  new  features  added  to  your  model.  If  adding  a  new  feature significantly improves your model's performance, either that feature is really good or that feature just contains leaked information about labels.

Be very careful every time you look at the test split. If you use the test split in any way other than to report a model's final performance, whether to come up with ideas for new features or to tune hyperparameters, you risk leaking information from the future into your training process.

## Engineering Good Features

Generally,  adding  more  features  leads  to  better  model  performance.  In  my  experience,  the  list  of  features  used  for  a  model  in  production  only  grows  over  time. However, more features doesn't always mean better model performance. Having too many  features  can  be  bad  both  during  training  and  serving  your  model  for  the following reasons:

- The more features you have, the more opportunities there are for data leakage.
- Too many features can cause overfitting.
- Too  many  features  can  increase  memory  required  to  serve  a  model,  which,  in turn, might require you to use a more expensive machine/instance to serve your model.
- Too many features can increase inference latency when doing online prediction, especially  if  you  need  to  extract  these  features  from  raw  data  for  predictions online. We'll go deeper into online prediction in Chapter 7.
- Useless features become technical debts. Whenever your data pipeline changes, all the affected features need to be adjusted accordingly. For example, if one day your  application  decides  to  no  longer  take  in  information  about  users'  age,  all features that use users' age need to be updated.

In  theory,  if  a  feature  doesn't  help  a  model  make  good  predictions,  regularization techniques like L1 regularization should reduce that feature's weight to 0. However, in practice, it might help models learn faster if the features that are no longer useful (and even possibly harmful) are removed, prioritizing good features.

You can store removed features to add them back later. You can also just store general feature definitions to reuse and share across teams in an organization. When talking about feature definition management, some people might think of feature stores as the solution. However, not all feature stores manage feature definitions. We'll discuss feature stores further in Chapter 10.

There are two factors you might want to consider when evaluating whether a feature is good for a model: importance to the model and generalization to unseen data.

## Feature Importance

There are many different methods for measuring a feature's importance. If you use a  classical  ML  algorithm  like  boosted  gradient  trees,  the  easiest  way  to  measure the importance of your features is to use built-in feature importance functions implemented by XGBoost. 17 For  more  model-agnostic  methods,  you  might  want  to  look into  SHAP  (SHapley  Additive  exPlanations). 18 InterpretML  is  a  great  open  source package that leverages feature importance to help you understand how your model makes predictions.

The exact algorithm for feature importance measurement is complex, but intuitively, a feature's importance to a model is measured by how much that model's performance deteriorates if that feature or a set of features containing that feature is removed from the model. SHAP is great because it not only measures a feature's importance to an entire model, it also measures each feature's contribution to a model's specific prediction. Figures 5-8 and 5-9 show how SHAP can help you understand the contribution of each feature to a model's predictions.

17 With XGBoost function get\_score .

18 A great open source Python package for calculating SHAP can be found on GitHub.

Figure 5-8. How much each feature contributes to a model's single prediction, measured by SHAP. The value LSTAT = 4.98 contributes the most to this specific prediction. Source: Scott Lundberg 19

![Image](output_content/DMLS_artifacts/image_000049_5bd1de07a1a49f56adec37be85f3151eb41862e4e7de4ff799bf0f499048767f.png)

Figure 5-9. How much each feature contributes to a model, measured by SHAP . The feature LSTAT has the highest importance. Source: Scott Lundberg

![Image](output_content/DMLS_artifacts/image_000050_681c314ebf3a3e69e6e012a8031fa1387f6349f6e36138d3b6d16ca36db02b36.png)

19 Scott Lundberg, SHAP (SHapley Additive exPlanations), GitHub repository, last accessed 2021, https://oreil.ly/c8qqE .

|

Often, a small number of features accounts for a large portion of your model's feature importance. When measuring feature importance for a click-through rate prediction model, the ads team at Facebook found out that the top 10 features are responsible for about half of the model's total feature importance, whereas the last 300 features contribute less than 1% feature importance, as shown in Figure 5-10. 20

Figure 5-10. Boosting feature importance. X-axis corresponds to the number of features. Feature importance is in log scale. Source: He et al.

![Image](output_content/DMLS_artifacts/image_000051_bcde450ed0d6144579194e1bca1700d63098aad48b43e8313328f0cabfba44d7.png)

Not only good for choosing the right features, feature importance techniques are also great for interpretability as they help you understand how your models work under the hood.

## Feature Generalization

Since the goal of an ML model is to make correct predictions on unseen data, features used  for  the  model  should  generalize  to  unseen  data.  Not  all  features  generalize equally.  For  example,  for  the  task  of  predicting  whether  a  comment  is  spam,  the identifier  of  each  comment  is  not  generalizable  at  all  and  shouldn't  be  used  as  a feature  for  the  model.  However,  the  identifier  of  the  user  who  posts  the  comment, such as username, might still be useful for a model to make predictions.

20 Xinran He, Junfeng Pan, Ou Jin, Tianbing Xu, Bo Liu, Tao Xu, Yanxin Shi, et al., 'Practical Lessons from Predicting Clicks on Ads at Facebook, ' in ADKDD '14: Proceedings of the Eighth International Workshop on Data Mining for Online Advertising (August 2014): 1-9, https://oreil.ly/dHXeC .

Measuring feature generalization is a lot less scientific than measuring feature importance, and it requires both intuition and subject matter expertise on top of statistical knowledge. Overall, there are two aspects you might want to consider with regards to generalization: feature coverage and distribution of feature values.

Coverage is the percentage of the samples that has values for this feature in the dataso the fewer values that are missing, the higher the coverage. A rough rule of thumb is that if this feature appears in a very small percentage of your data, it's not going to be very generalizable. For example, if you want to build a model to predict whether someone will buy a house in the next 12 months and you think that the number of children someone has will be a good feature, but you can only get this information for 1% of your data, this feature might not be very useful.

This  rule  of  thumb  is  rough  because  some  features  can  still  be  useful  even  if  they are missing in most of your data. This is especially true when the missing values are not at random, which means having the feature or not might be a strong indication of  its  value.  For  example,  if  a  feature  appears  only  in  1%  of  your  data,  but  99%  of the examples with this feature have POSITIVE labels, this feature is useful and you should use it.

Coverage of a feature can differ wildly between different slices of data and even in the same slice of data over time. If the coverage of a feature differs a lot between the train and test split (such as it appears in 90% of the examples in the train split but only in 20% of the examples in the test split), this is an indication that your train and test splits don't come from the same distribution. You might want to investigate whether the way you split your data makes sense and whether this feature is a cause for data leakage.

For the feature values that are present, you might want to look into their distribution. If the set of values that appears in the seen data (such as the train split) has no overlap with  the  set  of  values  that  appears  in  the  unseen  data  (such  as  the  test  split),  this feature might even hurt your model's performance.

As a concrete example, imagine you want to build a model to estimate the time it will  take  for  a  given  taxi  ride.  Y ou  retrain  this  model  every  week,  and  you  want  to use  the  data  from  the  last  six  days  to  predict  the  ETAs  (estimated  time  of  arrival) for  today.  One  of  the  features  is  DAY\_OF\_THE\_WEEK,  which  you  think  is  useful because the traffic on weekdays is usually worse than on the weekend. This feature coverage  is  100%,  because  it's  present  in  every  feature.  However,  in  the  train  split, the values for this feature are Monday to Saturday, whereas in the test split, the value for this feature is Sunday. If you include this feature in your model without a clever scheme to encode the days, it won't generalize to the test split, and might harm your model's performance.

On the other hand, HOUR\_OF\_THE\_DAY is a great feature, because the time in the day affects  the  traffic  too,  and  the  range  of  values  for  this  feature  in  the  train  split overlaps with the test split 100%.

When considering a feature's  generalization,  there's  a  trade-off  between  generalization  and  specificity.  Y ou  might  realize  that  the  traffic  during  an  hour  only  changes depending  on  whether  that  hour  is  the  rush  hour.  So  you  generate  the  feature IS\_RUSH\_HOUR and set it to 1 if the hour is between 7 a.m. and 9 a.m. or between 4  p.m.  and  6  p.m.  IS\_RUSH\_HOUR  is  more  generalizable  but  less  specific  than HOUR\_OF\_THE\_DAY.  Using  IS\_RUSH\_HOUR  without  HOUR\_OF\_THE\_DAY might cause models to lose important information about the hour.

## Summary

Because the success of today's ML systems still depends on their features, it's important for organizations interested in using ML in production to invest time and effort into feature engineering.

How to engineer good features is a complex question with no foolproof answers. The best way to learn is through experience: trying out different features and observing how they affect your models' performance. It's also possible to learn from experts. I find it extremely useful to read about how the winning teams of Kaggle competitions engineer their features to learn more about their techniques and the considerations they went through.

Feature  engineering  often  involves  subject  matter  expertise,  and  subject  matter experts  might  not  always  be  engineers,  so  it's  important  to  design  your  workflow in a way that allows nonengineers to contribute to the process.

Here is a summary of best practices for feature engineering:

- Split data by time into train/valid/test splits instead of doing it randomly.
- If you oversample your data, do it after splitting.
- Scale and normalize your data after splitting to avoid data leakage.
- Use statistics  from  only  the  train  split,  instead  of  the  entire  data,  to  scale  your features and handle missing values.

- Understand  how  your  data  is  generated,  collected,  and  processed.  Involve domain experts if possible.
- Keep track of your data's lineage.
- Understand feature importance to your model.
- Use features that generalize well.
- Remove no longer useful features from your models.

With a set of good features, we'll move to the next part of the workflow: training ML models. Before we move on, I just want to reiterate that moving to modeling doesn't mean we're done with handling data or feature engineering. We are never done with data and features. In most real-world ML projects, the process of collecting data and feature engineering goes on as long as your models are in production. We need to use new, incoming data to continually improve models, which we'll cover in Chapter 9.

## CHAPTER 6 Model Development and Offline Evaluation

In  Chapter  4,  we  discussed  how  to  create  training  data  for  your  model,  and  in Chapter 5, we discussed how to engineer features from that training data. With the initial  set  of  features,  we'll  move  to  the  ML  algorithm part of ML systems. For me, this has always been the most fun step, as it allows me to play around with different algorithms and techniques, even the latest ones. This is also the first step where I can see all  the  hard work I've put into data and feature engineering transformed into a system whose outputs (predictions) I can use to evaluate the success of my effort.

To build an ML model, we first need to select the ML model to build. There are so many  ML  algorithms  out  there,  with  more  actively  being  developed.  This  chapter starts with six tips for selecting the best algorithms for your task.

The section  that  follows  discusses  different  aspects  of  model  development,  such  as debugging, experiment tracking and versioning, distributed training, and AutoML.

Model development is an iterative process. After each iteration, you'll want to compare  your  model's  performance  against  its  performance  in  previous  iterations  and evaluate how suitable this iteration is for production. The last section of this chapter is dedicated to how to evaluate your model before deploying it to production, covering  a  range  of  evaluation  techniques  including  perturbation  tests,  invariance  tests, model calibration, and slide-based evaluation.

I expect that most readers already have an understanding of common ML algorithms such  as  linear  models,  decision  trees, k -nearest  neighbors,  and  different  types  of neural networks. This chapter will discuss techniques surrounding these algorithms but  won't  go  into  details  of  how  they  work.  Because  this  chapter  deals  with  ML algorithms, it requires a lot more ML knowledge than other chapters. If you're not familiar with them, I recommend taking an online course or reading a book on ML algorithms before reading this chapter. Readers wanting a quick refresh on basic ML

concepts  might  find  helpful  the  section  'Basic  ML  Reviews'  in  the  book's  GitHub repository.

## Model Development and Training

In  this  section,  we'll  discuss  necessary  aspects  to  help  you  develop  and  train  your model,  including  how  to  evaluate  different  ML  models  for  your  problem,  creating ensembles of models, experiment tracking and versioning, and distributed training, which is necessary for the scale at which models today are usually trained at. We'll end this section with the more advanced topic of AutoML-using ML to automatically choose a model best for your problem.

## Evaluating ML Models

There  are  many  possible  solutions  to  any  given  problem.  Given  a  task  that  can leverage ML in its solution, you might wonder what ML algorithm you should use for it. For example, should you start with logistic regression, an algorithm that you're already familiar with? Or should you try out a new fancy model that is supposed to be the new state of the art for your problem? A more senior colleague mentioned that gradient-boosted trees have always worked for her for this task in the past-should you listen to her advice?

If you had unlimited time and compute power, the rational thing to do would be to try  all  possible  solutions  and  see  what  is  best  for  you.  However,  time  and  compute power  are  limited  resources,  and  you  have  to  be  strategic  about  what  models  you select.

When  talking  about  ML  algorithms,  many  people  think  in  terms  of  classical  ML algorithms versus neural networks. There are a lot of interests and media coverage for neural networks, especially deep learning, which is understandable given that most of the AI progress in the last decade happened due to neural networks getting bigger and deeper.

These  interests  and  coverage  might  give  off  the  impression  that  deep  learning  is replacing  classical  ML  algorithms.  However,  even  though  deep  learning  is  finding more  use  cases  in  production,  classical  ML  algorithms  are  not  going  away.  Many recommender  systems  still  rely  on  collaborative  filtering  and  matrix  factorization. Tree-based algorithms, including gradient-boosted trees, still power many classification tasks with strict latency requirements.

Even in applications where neural networks are deployed, classic ML algorithms are still being used in tandem. For example, neural networks and decision trees might be used together in an ensemble. A k-means clustering model might be used to extract features  to  input  into  a  neural  network.  Vice  versa,  a  pretrained  neural  network

(like BERT or GPT-3) might be used to generate embeddings to input into a logistic regression model.

When  selecting  a  model  for  your  problem,  you  don't  choose  from  every  possible model out there, but usually focus on a set of models suitable for your problem. For example,  if  your  boss  tells  you  to  build  a  system  to  detect  toxic  tweets,  you  know that  this  is  a  text  classification  problem-given  a  piece  of  text,  classify  whether  it's toxic or not-and common models for text classification include naive Bayes, logistic regression, recurrent neural networks, and transformer-based models such as BERT, GPT, and their variants.

If  your  client  wants  you  to  build  a  system  to  detect  fraudulent  transactions,  you know that this is the classic abnormality detection problem-fraudulent transactions are  abnormalities  that  you  want  to  detect-and  common  algorithms  for  this  problem are many, including k -nearest neighbors, isolation forest, clustering, and neural networks.

Knowledge of common ML tasks and the typical approaches to solve them is essential in this process.

Different types of algorithms require different numbers of labels as well as different amounts  of  compute  power.  Some  take  longer  to  train  than  others,  whereas  some take  longer  to  make  predictions.  Non-neural  network  algorithms  tend  to  be  more explainable (e.g., what features contributed the most to an email being classified as spam) than neural networks.

When considering what model to use, it's important to consider not only the model's performance,  measured  by  metrics  such  as  accuracy,  F1  score,  and  log  loss,  but also  its  other  properties,  such  as  how  much  data,  compute,  and  time  it  needs  to train, what's its inference latency, and interpretability. For example, a simple logistic regression model might have lower accuracy than a complex neural network, but it requires less labeled data to start, it's much faster to train, it's much easier to deploy, and it's also much easier to explain why it's making certain predictions.

Comparing  ML  algorithms  is  out  of  the  scope  of  this  book.  No  matter  how  good a  comparison  is,  it  will  be  outdated  as  soon  as  new  algorithms  come  out.  Back  in 2016,  LSTM-RNNs were all the rage and the backbone of the architecture seq2seq (Sequence-to-Sequence) that powered many NLP tasks from machine translation to text  summarization  to  text  classification.  However,  just  two  years  later,  recurrent architectures were largely replaced by transformer architectures for NLP tasks.

To  understand  different  algorithms,  the  best  way  is  to  equip  yourself  with  basic ML  knowledge  and  run  experiments  with  the  algorithms  you're  interested  in.  To keep up to date with so many new ML techniques and models, I find it helpful to monitor trends at major ML conferences such as NeurIPS, ICLR, and ICML, as well as following researchers whose work has a high signal-to-noise ratio on Twitter.

## Six tips for model selection

Without getting into specifics of different algorithms, here are six tips that might help you decide what ML algorithms to work on next.

Avoid the state-of-the-art trap. While  helping  companies  as  well  as  recent  graduates get  started  in  ML,  I  usually  have  to  spend  a  nontrivial  amount  of  time  steering them away from jumping straight into state-of-the-art models. I can see why people want  state-of-the-art  models.  Many  believe  that  these  models  would  be  the  best solutions  for  their  problems-why  try  an  old  solution  if  you  believe  that  a  newer and superior solution exists? Many business leaders also want to use state-of-the-art models because they want to make their businesses appear cutting edge. Developers might also be more excited getting their hands on new models than getting stuck into the same old things over and over again.

Researchers  often  only  evaluate  models  in  academic  settings,  which  means  that  a model being state of the art often means that it  performs better than existing models on some static datasets .  It  doesn't mean that this model will be fast enough or cheap enough  for you to  implement.  It  doesn't  even  mean  that  this  model  will  perform better than other models on your data.

While it's essential to stay up to date with new technologies and beneficial to evaluate them  for  your  business,  the  most  important  thing  to  do  when  solving  a  problem is  finding  solutions  that  can  solve  that  problem.  If  there's  a  solution  that  can  solve your problem that is much cheaper and simpler than state-of-the-art models, use the simpler solution.

Start with the simplest models. Zen  of  Python  states  that  'simple  is  better  than  complex, ' and this principle is applicable to ML as well. Simplicity serves three purposes. First,  simpler  models  are  easier  to  deploy,  and  deploying  your  model  early  allows you to validate that your prediction pipeline is consistent with your training pipeline. Second, starting with something simple and adding more complex components stepby-step makes it easier to understand your model and debug it. Third, the simplest model serves as a baseline to which you can compare your more complex models.

Simplest models are not always the same as models with the least effort. For example, pretrained  BERT  models  are  complex,  but  they  require  little  effort  to  get  started with,  especially  if  you  use  a  ready-made  implementation  like  the  one  in  Hugging Face's  Transformer.  In  this  case,  it's  not  a  bad  idea  to  use  the  complex  solution, given that the community around this solution is well developed enough to help you get  through  any  problems  you  might  encounter.  However,  you  might  still  want  to experiment with simpler solutions to ensure that pretrained BERT is indeed better than those simpler solutions for your problem. Pretrained BERT might be low effort to start with, but it can be quite high effort to improve upon. Whereas if you start with a simpler model, there'll be a lot of room for you to improve upon your model.

Avoid human biases in selecting models. Imagine an engineer on your team is assigned the task of evaluating which model is better for your problem: a gradient-boosted tree or a pretrained BERT model. After two weeks, this engineer announces that the best BERT model outperforms the best gradient-boosted tree by 5%. Your team decides to go with the pretrained BERT model.

A  few  months  later,  however,  a  seasoned  engineer  joins  your  team.  She  decides to  look  into  gradient-boosted  trees  again  and  finds  out  that  this  time,  the  best gradient-boosted tree outperforms the pretrained BERT model you currently have in production. What happened?

There are a lot of human biases in evaluating models. Part of the process of evaluating an  ML  architecture  is  to  experiment  with  different  features  and  different  sets  of hyperparameters to find the best model of that architecture. If an engineer is more excited about an architecture, they will likely spend a lot more time experimenting with it, which might result in better-performing models for that architecture.

When comparing different architectures, it's important to compare them under comparable setups. If you run 100 experiments for an architecture, it's not fair to only run a  couple of experiments for the architecture you're evaluating it against. You might need to run 100 experiments for the other architecture too.
