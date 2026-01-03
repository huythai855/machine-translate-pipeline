
| Structured data                             | Unstructured data                                                                                                      |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Schema clearly defined                      | Data doesn't have to follow a schema                                                                                   |
| Easy to search and analyze                  | Fast arrival                                                                                                           |
| Can only handle data with a specific schema | Can handle data from any source                                                                                        |
| Schema changes will cause a lot of troubles | No need to worry about schema changes (yet), as the worry is shifted to the downstream applications that use this data |
| Stored in data warehouses                   | Stored in data lakes                                                                                                   |

## Data Storage Engines and Processing

Data  formats  and  data  models  specify  the  interface  for  how  users  can  store  and retrieve  data.  Storage  engines,  also  known  as  databases,  are  the  implementation  of how data is stored and retrieved on machines. It's useful to understand different types of  databases  as  your  team  or  your  adjacent  team  might  need  to  select  a  database appropriate for your application.

Typically, there are two types of workloads that databases are optimized for, transactional processing and analytical processing, and there's a big difference between them, which we'll cover in this section. We will then cover the basics of the ETL (extract, transform,  load)  process  that  you  will  inevitably  encounter  when  building  an  ML system in production.

## Transactional and Analytical Processing

Traditionally,  a  transaction  refers  to  the  action  of  buying  or  selling  something.  In the  digital  world,  a  transaction  refers  to  any  kind  of  action:  tweeting,  ordering  a ride  through  a  ride-sharing  service,  uploading  a  new  model,  watching  a  YouTube video, and so on. Even though these different transactions involve different types of

data,  the  way  they're  processed  is  similar  across  applications.  The  transactions  are inserted as they are generated, and occasionally updated when something changes, or deleted when they are no longer needed. 19 This type of processing is known as online transaction processing (OLTP).

Because these transactions often involve users, they need to be processed fast (low latency) so that they don't keep users waiting. The processing method needs to have high  availability-that  is,  the  processing  system  needs  to  be  available  any  time  a user  wants  to  make  a  transaction.  If  your  system  can't  process  a  transaction,  that transaction won't go through.

Transactional  databases  are  designed  to  process  online  transactions  and  satisfy  the low  latency,  high  availability  requirements.  When  people  hear  transactional  databases, they usually think of ACID (atomicity, consistency, isolation, durability). Here are their definitions for those needing a quick reminder:

Atomicity

To  guarantee  that  all  the  steps  in  a  transaction  are  completed  successfully  as a  group.  If  any  step  in  the  transaction  fails,  all  other  steps  must  fail  also.  For example, if a user's payment fails, you don't want to still assign a driver to that user.

Consistency

To  guarantee  that  all  the  transactions  coming  through  must  follow  predefined rules. For example, a transaction must be made by a valid user.

Isolation

To  guarantee  that  two  transactions  happen  at  the  same  time  as  if  they  were isolated. Two users accessing the same data won't change it at the same time. For example, you don't want two users to book the same driver at the same time.

Durability

To guarantee that once a transaction has been committed, it will remain committed even in the case of a system failure. For example, after you've ordered a ride and your phone dies, you still want your ride to come.

However, transactional databases don't necessarily need to be ACID, and some developers find ACID to be too restrictive. According to Martin Kleppmann, 'systems that do not meet the ACID criteria are sometimes called BASE, which stands for B asically A vailable, S oft  state,  and E ventual  consistency.  This  is  even  more  vague  than  the definition of ACID. ' 20

19 This paragraph, as well as many parts of this chapter, is inspired by Martin Kleppmann's Designing DataIntensive Applications .

20 Kleppmann, Designing Data-Intensive Applications .

Because each transaction is often processed as a unit separately from other transactions, transactional databases are often row-major. This also means that transactional databases might not be efficient for questions such as 'What's the average price for all the rides in September in San Francisco?' This kind of analytical question requires aggregating  data  in  columns  across  multiple  rows  of  data.  Analytical  databases  are designed  for  this  purpose.  They  are  efficient  with  queries  that  allow  you  to  look at  data  from  different  viewpoints.  We  call  this  type  of  processing online  analytical processing (OLAP).

However,  both  the  terms  OLTP  and  OLAP  have  become  outdated,  as  shown  in Figure 3-6, for three reasons. First, the separation of transactional and analytical databases was due to limitations of technology-it was hard to have databases that could handle both transactional and analytical queries efficiently. However, this separation is  being  closed.  Today,  we  have  transactional  databases  that  can  handle  analytical queries,  such  as  CockroachDB.  We  also  have  analytical  databases  that  can  handle transactional queries, such as Apache Iceberg and DuckDB.

Figure 3-6. OLAP and OLTP are outdated terms, as of 2021, according to Google Trends

![Image](output_content/DMLS_artifacts/image_000024_c3e5ccbeba1c4fc45b736360ef13d28ce31e6fe2b6e4ecd46d47560bdb328f22.png)

Second,  in  the  traditional  OLTP  or  OLAP  paradigms,  storage  and  processing are  tightly  coupled-how  data  is  stored  is  also  how  data  is  processed.  This  may result  in  the  same  data  being  stored  in  multiple  databases  and  using  different  processing  engines  to  solve  different  types  of  queries.  An  interesting  paradigm  in  the last decade has been to decouple storage from processing (also known as compute), as  adopted  by  many  data  vendors  including  Google's  BigQuery,  Snowflake,  IBM,

and  Teradata. 21 In  this  paradigm,  the  data  can  be  stored  in  the  same  place,  with  a processing layer on top that can be optimized for different types of queries.

Third, 'online' has become an overloaded term that can mean many different things. Online  used  to  just  mean  'connected  to  the  internet. '  Then,  it  grew  to  also  mean 'in  production'-we say a feature is online after  that  feature  has  been  deployed  in production.

In  the  data  world  today, online might  refer  to  the  speed  at  which  your  data  is processed and made available: online, nearline, or offline. According to Wikipedia, online  processing  means  data  is  immediately  available  for  input/output.  Nearline, which is short for near-online, means data is not immediately available but can be made online quickly without human intervention. Offline means data is not immediately available and requires some human intervention to become online. 22

## ETL: Extract, Transform, and Load

In the early days of the relational data model, data was mostly structured. When data is extracted from different sources, it's first transformed into the desired format before being loaded into the target destination such as a database or a data warehouse. This process is called ETL , which stands for extract, transform, and load.

Even before ML, ETL was all the rage in the data world, and it's still relevant today for ML applications. ETL refers to the general purpose processing and aggregating of data into the shape and the format that you want.

Extract is extracting the data you want from all your data sources. Some of them will be corrupted or malformatted. In the extracting phase, you need to validate your data and reject the data that doesn't meet your requirements. For rejected data, you might have to notify the sources. Since this is the first step of the process, doing it correctly can save you a lot of time downstream.

Transform is the meaty part of the process, where most of the data processing is done. You might want to join data from multiple sources and clean it. You might want to standardize the value ranges (e.g., one data source might use 'Male' and 'Female' for genders, but another uses 'M' and 'F' or '1' and '2'). You can apply operations such as transposing, deduplicating, sorting, aggregating, deriving new features, more data validating, etc.

21 Tino Tereshko, 'Separation of Storage and Compute in BigQuery,' Google Cloud blog, November 29, 2017, https://oreil.ly/utf7z ; Suresh H., 'Snowflake Architecture and Key Concepts: A Comprehensive Guide,' Hevo blog, January 18, 2019, https://oreil.ly/GyvKl ; Preetam Kumar, 'Cutting the Cord: Separating Data from Compute in Your Data Lake with Object Storage,' IBM blog, September 21, 2017, https://oreil.ly/ Nd3xD ; 'The Power of Separating Cloud Compute and Cloud Storage,' Teradata, last accessed April 2022, https://oreil.ly/f82gP .

22 Wikipedia, s.v. 'Nearline storage, ' last accessed April 2022, https://oreil.ly/OCmiB .

Load is deciding how and how often to load your transformed data into the target destination, which can be a file, a database, or a data warehouse.

The  idea  of  ETL  sounds  simple  but  powerful,  and  it's  the  underlying  structure  of the  data  layer  at  many  organizations.  An  overview  of  the  ETL  process  is  shown  in Figure 3-7.

Figure 3-7. An overview of the ETL process

![Image](output_content/DMLS_artifacts/image_000025_39ae89311cf41f2e84708431ee0a5aa450c29933e2e1502577b1b4abe63dc4fd.png)

When the internet first became ubiquitous and hardware had just become so much more powerful, collecting data suddenly became so much easier. The amount of data grew rapidly. Not only that, but the nature of data also changed. The number of data sources expanded, and data schemas evolved.

Finding  it  difficult  to  keep  data  structured,  some  companies  had  this  idea:  'Why not just store all data in a data lake so we don't have to deal with schema changes? Whichever application needs data can just pull out raw data from there and process it. ' This process of loading data into storage first then processing it later is sometimes called ELT (extract, load, transform). This paradigm allows for the fast arrival of data since there's little processing needed before data is stored.

However, as data keeps on growing, this idea becomes less attractive. It's inefficient to  search  through  a  massive  amount  of  raw  data  for  the  data  that  you  want. 23 At  the  same  time,  as  companies  switch  to  running  applications  on  the  cloud

23 In the first draft of this book, I had cost as a reason why you shouldn't store everything. However, as of today, storage has become so cheap that the storage cost is rarely a problem.

and infrastructures become standardized, data structures also become standardized. Committing data to a predefined schema becomes more feasible.

As  companies  weigh  the  pros  and  cons  of  storing  structured  data  versus  storing unstructured data, vendors evolve to offer hybrid solutions that combine the flexibility of data lakes and the data management aspect of data warehouses. For example, Databricks and Snowflake both provide data lakehouse solutions.

## Modes of Dataflow

In  this  chapter,  we've  been  discussing  data  formats,  data  models,  data  storage,  and processing for data used within the context of a single process. Most of the time, in production, you don't have a single process but multiple. A question arises: how do we pass data between different processes that don't share memory?

When data is passed from one process to another, we say that the data flows from one process  to  another,  which  gives  us  a  dataflow.  There  are  three  main  modes  of dataflow:

- Data passing through databases
- Data passing through services using requests such as the requests provided by REST and RPC APIs (e.g., POST/GET requests)
- Data  passing  through  a  real-time  transport  like  Apache  Kafka  and  Amazon Kinesis

We'll go over each of them in this section.

## Data Passing Through Databases

The easiest way to pass data between two processes is through databases, which we've discussed  in  the  section  'Data  Storage  Engines  and  Processing'  on  page  67.  For example, to pass data from process A to process B, process A can write that data into a database, and process B simply reads from that database.

This  mode,  however,  doesn't  always  work  because  of  two  reasons.  First,  it  requires that both processes must be able to access the same database. This might be infeasible, especially if the two processes are run by two different companies.

Second,  it  requires  both  processes  to  access  data  from  databases,  and  read/write from databases can be slow, making it unsuitable for applications with strict latency requirements-e.g., almost all consumer-facing applications.

## Data Passing Through Services

One  way  to  pass  data  between  two  processes  is  to  send  data  directly  through  a network that connects these two processes. To pass data from process B to process A, process A first sends a request to process B that specifies the data A needs, and B returns the requested data through the same network. Because processes communicate through requests, we say that this is request-driven .

This mode of data passing is tightly coupled with the service-oriented architecture. A service is a process that can be accessed remotely, e.g., through a network. In this example, B is exposed to A as a service that A can send requests to. For B to be able to request data from A, A will also need to be exposed to B as a service.

Two services in communication with each other can be run by different companies in  different  applications.  For  example,  a  service  might  be  run  by  a  stock  exchange that  keeps  track  of  the  current  stock  prices.  Another  service  might  be  run  by  an investment firm that requests the current stock prices and uses them to predict future stock prices.

Two  services  in  communication  with  each  other  can  also  be  parts  of  the  same application. Structuring different components of your application as separate services allows  each  component  to  be  developed,  tested,  and  maintained  independently  of one another. Structuring an application as separate services gives you a microservice architecture.

To put the microservice architecture in  the  context  of  ML  systems,  imagine  you're an  ML  engineer  working  on  the  price  optimization  problem  for  a  company  that owns a ride-sharing application like Lyft. In reality, Lyft has hundreds of services in its  microservice architecture, but for the sake of simplicity, let's consider only three services:

## Driver management service

Predicts how many drivers will be available in the next minute in a given area.

## Ride management service

Predicts how many rides will be requested in the next minute in a given area.

## Price optimization service

Predicts  the  optimal  price  for  each  ride.  The  price  for  a  ride  should  be  low enough for riders to be willing to pay, yet high enough for drivers to be willing to drive and for the company to make a profit.

Because the price depends on supply (the available drivers) and demand (the requested  rides),  the  price  optimization  service  needs  data  from  both  the  driver  management  and  ride  management  services.  Each  time  a  user  requests  a  ride,  the  price optimization service requests the predicted number of rides and predicted number of drivers to predict the optimal price for this ride. 24

The most popular styles of requests used for passing data through networks are REST (representational  state  transfer)  and  RPC  (remote  procedure  call).  Their  detailed analysis  is  beyond  the  scope  of  this  book,  but  one  major  difference  is  that  REST was designed for requests over networks, whereas RPC 'tries to make a request to a  remote  network  service  look  the  same  as  calling  a  function  or  method  in  your programming language . ' Because of this, 'REST seems to be the predominant style for public APIs. The main focus of RPC frameworks is on requests between services owned by the same organization, typically within the same data center. ' 25

Implementations of a REST architecture are said to be RESTful. Even though many people think of REST as HTTP, REST doesn't exactly mean HTTP because HTTP is just an implementation of REST. 26

## Data Passing Through Real-Time Transport

To understand the motivation for real-time transports, let's go back to the preceding example of the ride-sharing app with three simple services: driver management, ride management, and price optimization. In the last section, we discussed how the price optimization  service  needs  data  from  the  ride  and  driver  management  services  to predict the optimal price for each ride.

Now, imagine that the driver management service also needs to know the number of rides  from the ride management service to know how many drivers to mobilize. It also  wants  to  know  the  predicted  prices  from  the  price  optimization  service  to  use them  as  incentives  for  potential  drivers  (e.g.,  if  you  get  on  the  road  now  you  can get a 2x surge charge). Similarly, the ride management service might also want data from the driver management and price optimization services. If we pass data through services  as  discussed  in  the  previous  section,  each  of  these  services  needs  to  send requests to the other two services, as shown in Figure 3-8.

24 In practice, the price optimization might not have to request the predicted number of rides/drivers every time it has to make a price prediction. It's a common practice to use the cached predicted number of rides/drivers and request new predictions every minute or so.

25 Kleppmann, Designing Data-Intensive Applications .

26 Tyson Trautmann, 'Debunking the Myths of RPC and REST,' Ethereal Bits , December 4, 2012 (accessed via the Internet Archive), https://oreil.ly/4sUrL .

Figure 3-8. In the request-driven architecture, each service needs to send requests to two other services

![Image](output_content/DMLS_artifacts/image_000026_fb5d60cd97346ffcc68ba59674d699860dc2dab1eb15c441f9d564bc919fcbe1.png)

With only three services, data passing is already getting complicated. Imagine having hundreds,  if  not  thousands  of  services  like  what  major  internet  companies  have. Interservice  data  passing  can  blow  up  and  become  a  bottleneck,  slowing  down  the entire system.

Request-driven  data  passing  is  synchronous:  the  target  service  has  to  listen  to  the request for the request to go through. If the price optimization service requests data from the driver management service and the driver management service is down, the price optimization service will keep resending the request until it times out. And if the price optimization service is down before it receives a response, the response will be lost. A service that is down can cause all services that require data from it to be down.

What  if  there's  a  broker  that  coordinates  data  passing  among  services?  Instead  of having services request data directly from each other and creating a web of complex interservice data passing, each service only has to communicate with the broker, as shown in Figure 3-9. For example, instead of having other services request the driver management services for the predicted number of drivers for the next minute, what if  whenever  the  driver  management  service  makes  a  prediction,  this  prediction  is broadcast to  a  broker?  Whichever  service  wants  data  from  the  driver  management service  can  check  that  broker  for  the  most  recent  predicted  number  of  drivers. Similarly, whenever the price optimization service makes a prediction about the surge charge for the next minute, this prediction is broadcast to the broker.

Figure 3-9. With a broker, a service only has to communicate with the broker instead of with other services

![Image](output_content/DMLS_artifacts/image_000027_32081bde660e16d1835d0be6acf9533a267d96526e4bce4c22ad0e391a470f35.png)

Technically,  a  database  can  be  a  broker-each  service  can  write  data  to  a  database and  other  services  that  need  the  data  can  read  from  that  database.  However,  as mentioned in the section 'Data Passing Through Databases' on page 72, reading and writing from databases are too slow for applications with strict latency requirements. Instead of using databases to broker data, we use in-memory storage to broker data. Real-time transports can be thought of as in-memory storage for data passing among services.

A piece of data broadcast to a real-time transport is called an event. This architecture is,  therefore,  also  called event-driven .  A  real-time  transport  is  sometimes  called  an event bus.

Request-driven architecture works well for systems that rely more on logic than on data. Event-driven architecture works better for systems that are data-heavy.

The two most common types of real-time transports are pubsub, which is short for publish-subscribe, and message queue. In the pubsub model, any service can publish to different topics in a real-time transport, and any service that subscribes to a topic can read all the events in that topic. The services that produce data don't care about what services consume their data. Pubsub solutions often have a retention policydata will be retained in the real-time transport for a certain period of time (e.g., seven days) before being deleted or moved to a permanent storage (like Amazon S3). See Figure 3-10.

Figure 3-10. Incoming events are stored in in-memory storage before being discarded or moved to more permanent storage

![Image](output_content/DMLS_artifacts/image_000028_01b2667d277b7cda0e1188c05c1274ebe98bb21ca26f09e05836bd4dc169b7f6.png)

In  a  message  queue  model,  an  event  often  has  intended  consumers  (an  event  with intended consumers is called a message), and the message queue is responsible for getting the message to the right consumers.

Examples of pubsub solutions are Apache Kafka and Amazon Kinesis. 27 Examples of message queues are Apache RocketMQ and RabbitMQ. Both paradigms have gained a lot of traction in the last few years. Figure 3-11 shows some of the companies that use Apache Kafka and RabbitMQ.

Figure 3-11. Companies that use Apache Kafka and RabbitMQ. Source: Screenshot from Stackshare

![Image](output_content/DMLS_artifacts/image_000029_0ac119ecf34e192076547a2d4761831cbe41a93fbab8cec79040555e628df054.png)

27 If you want to learn more about how Apache Kafka works, Mitch Seymour has a great animation to explain it using otters!

## Batch Processing Versus Stream Processing

Once  your  data  arrives  in  data  storage  engines  like  databases,  data  lakes,  or  data warehouses, it becomes historical data. This is opposed to streaming data (data that is  still  streaming  in).  Historical  data  is  often  processed  in  batch  jobs-jobs  that  are kicked off periodically. For example, once a day, you might want to kick off a batch job to compute the average surge charge for all the rides in the last day.

When data is processed in batch jobs, we refer to it as batch processing . Batch processing has been a research subject for many decades, and companies have come up with distributed systems like MapReduce and Spark to process batch data efficiently.

When you have data in real-time transports like Apache Kafka and Amazon Kinesis, we say that you have streaming data. Stream processing refers to doing computation on streaming data. Computation on streaming data can also be kicked off periodically, but the periods are usually much shorter than the periods for batch jobs (e.g., every five minutes instead of every day). Computation on streaming data can also be kicked off whenever the need arises. For example, whenever a user requests a ride, you process your data stream to see what drivers are currently available.

Stream processing, when done right, can give low latency because you can process data as soon as data is generated, without having to first write it into databases. Many people believe that stream processing is less efficient than batch processing because you  can't  leverage  tools  like  MapReduce  or  Spark.  This  is  not  always  the  case,  for two reasons. First, streaming technologies like Apache Flink are proven to be highly scalable  and  fully  distributed,  which  means  they  can  do  computation  in  parallel. Second,  the  strength  of  stream  processing  is  in  stateful  computation.  Consider  the case where you want to process user engagement during a 30-day trial. If you kick off this batch job every day, you'll have to do computation over the last 30 days every day. With stream processing, it's possible to continue computing only the new data each  day  and  joining  the  new  data  computation  with  the  older  data  computation, preventing redundancy.

Because batch processing happens much less frequently than stream processing, in ML, batch processing is usually used to compute features that change less often, such as  drivers'  ratings  (if  a  driver  has  had  hundreds  of  rides,  their  rating  is  less  likely to change significantly from one day to the next). Batch features -features extracted through batch processing-are also known as static features .

Stream  processing  is  used  to  compute  features  that  change  quickly,  such  as  how many drivers are available right now, how many rides have been requested in the last minute, how many rides will be finished in the next two minutes, the median price of  the  last  10  rides  in  this  area,  etc.  Features  about  the  current  state  of  the  system like these are important to make the optimal price predictions. Streaming features -features extracted through stream processing-are also known as dynamic features .

For many problems, you need not only batch features or streaming features, but both. You need infrastructure  that  allows  you  to  process  streaming  data  as  well  as  batch data and join them together to feed into your ML models. We'll discuss more on how batch features and streaming features can be used together to generate predictions in Chapter 7.

To  do  computation  on  data  streams,  you  need  a  stream  computation  engine  (the way  Spark  and  MapReduce  are  batch  computation  engines).  For  simple  streaming computation,  you  might  be  able  to  get  away  with  the  built-in  stream  computation capacity  of  real-time  transports  like  Apache  Kafka,  but  Kafka  stream  processing  is limited in its ability to deal with various data sources.

For  ML  systems  that  leverage  streaming  features,  the  streaming  computation  is rarely  simple.  The  number  of  stream  features  used  in  an  application  such  as  fraud detection  and  credit  scoring  can  be  in  the  hundreds,  if  not  thousands.  The  stream feature extraction logic can require complex queries with join and aggregation along different  dimensions.  To  extract  these  features  requires  efficient  stream  processing engines. For this purpose, you might want to look into tools like Apache Flink, KSQL, and  Spark  Streaming.  Of  these  three  engines,  Apache  Flink  and  KSQL  are  more recognized in the industry and provide a nice SQL abstraction for data scientists.

Stream processing is more difficult because the data amount is unbounded and the data  comes  in  at  variable  rates  and  speeds.  It's  easier  to  make  a  stream  processor do batch processing than to make a batch processor do stream processing. Apache Flink's core maintainers have been arguing for years that batch processing is a special case of stream processing. 28

## Summary

This chapter is built on the foundations established in Chapter 2 around the importance  of  data  in  developing  ML  systems.  In  this  chapter,  we  learned  it's  important to  choose  the  right  format  to  store  our  data  to  make  it  easier  to  use  the  data  in the future. We discussed different data formats and the pros and cons of row-major versus column-major formats as well as text versus binary formats.

We continued  to  cover  three  major  data  models:  relational,  document,  and  graph. Even  though  the  relational  model  is  the  most  well  known  given  the  popularity  of SQL,  all  three  models  are  widely  used  today,  and  each  is  good  for  a  certain  set  of tasks.

When talking about the relational model compared to the document model, many people think of the former as structured and the latter as unstructured. The division

28 Kostas Tzoumas, 'Batch Is a Special Case of Streaming, ' Ververica , September 15, 2015, https://oreil.ly/IcIl2 .

between structured and unstructured data is quite fluid-the main question is who has to shoulder the responsibility of assuming the structure of data. Structured data means that the code that writes the data has to assume the structure. Unstructured data means that the code that reads the data has to assume the structure.

We continued the chapter with data storage engines and processing. We studied databases  optimized  for  two  distinct  types  of  data  processing:  transactional  processing and analytical processing. We studied data storage engines and processing together because traditionally storage is coupled with processing: transactional databases for transactional processing and analytical databases for analytical processing. However, in  recent  years,  many  vendors  have  worked  on  decoupling  storage  and  processing. Today, we have transactional databases that can handle analytical queries and analytical databases that can handle transactional queries.

When discussing  data  formats,  data  models,  data  storage  engines,  and  processing, data is assumed to be within a process. However, while working in production, you'll likely  work with multiple processes, and you'll likely need to transfer data between them.  We  discussed  three  modes  of  data  passing.  The  simplest  mode  is  passing through  databases.  The  most  popular  mode  of  data  passing  for  processes  is  data passing through services. In this mode, a process is exposed as a service that another process can send requests for data. This mode of data passing is tightly coupled with microservice  architectures,  where  each  component  of  an  application  is  set  up  as  a service.

A mode of data passing that has become increasingly popular over the last decade is data  passing  through  a  real-time  transport  like  Apache  Kafka  and  RabbitMQ.  This mode of data passing is somewhere between passing through databases and passing through services: it allows for asynchronous data passing with reasonably low latency.

As data in real-time transports have different properties from data in databases, they require different processing techniques, as discussed in the section 'Batch Processing  Versus  Stream  Processing'  on  page  78.  Data  in  databases  is  often  processed  in batch jobs and produces static features, whereas data in real-time transports is often processed using stream computation engines and produces dynamic features. Some people argue that batch processing is a special case of stream processing, and stream computation engines can be used to unify both processing pipelines.

Once we have our data systems figured out, we can collect data and create training data, which will be the focus of the next chapter.

## CHAPTER 4 Training Data

In Chapter 3, we covered how to handle data from the systems perspective. In this chapter, we'll go over how to handle data from the data science perspective. Despite the importance of training data in developing and improving ML models, ML curricula are heavily skewed toward modeling, which is considered by many practitioners the 'fun' part of the process. Building a state-of-the-art model is interesting. Spending days wrangling with a massive amount of malformatted data that doesn't even fit into your machine's memory is frustrating.

Data  is  messy,  complex,  unpredictable,  and  potentially  treacherous.  If  not  handled properly, it can easily sink your entire ML operation. But this is precisely the reason why data scientists and ML engineers should learn how to handle data well, saving us time and headache down the road.

In  this  chapter,  we  will  go  over  techniques  to  obtain  or  create  good  training  data. Training data, in this chapter, encompasses all the data used in the developing phase of ML models, including the different splits used for training, validation, and testing (the train, validation, test splits). This chapter starts with different sampling techniques  to  select  data  for  training.  We'll  then  address  common  challenges  in  creating training data, including the label multiplicity problem, the lack of labels problem, the class imbalance problem, and techniques in data augmentation to address the lack of data problem.

We use the term 'training data' instead of 'training dataset' because 'dataset' denotes a set that is finite and stationary. Data in production is neither finite nor stationary, a phenomenon that we will cover in the section 'Data Distribution Shifts' on page 237. Like other steps in building ML systems, creating training data is an iterative process. As your model evolves through a project lifecycle, your training data will likely also evolve.

Before we move forward, I just want to echo a word of caution that has been said many  times  yet  is  still  not  enough.  Data  is  full  of  potential  biases.  These  biases have many possible causes. There are biases caused during collecting, sampling, or labeling.  Historical  data  might  be  embedded  with  human  biases,  and  ML  models, trained on this data, can perpetuate them. Use data but don't trust it too much!

## Sampling

Sampling is an integral part of the ML workflow that is, unfortunately, often overlooked in typical ML coursework. Sampling happens in many steps of an ML project lifecycle,  such  as  sampling  from all  possible  real-world data to create training data; sampling from a given dataset to create splits for training, validation, and testing; or sampling from all possible events that happen within your ML system for monitoring purposes. In this section, we'll focus on sampling methods for creating training data, but  these  sampling  methods  can  also  be  used  for  other  steps  in  an  ML  project lifecycle.

In many cases, sampling is necessary. One case is when you don't have access to all possible data in the real world, the data that you use to train your model is a subset of real-world data, created by one sampling method or another. Another case is when it' s  infeasible to process all the data that you have access to-because it requires too much  time  or  resources-so  you  have  to  sample  that  data  to  create  a  subset  that is  feasible  to  process.  In  many  other  cases,  sampling  is  helpful  as  it  allows  you  to accomplish a task faster and cheaper. For example, when considering a new model, you might want to do a quick experiment with a small subset of your data to see if the new model is promising first before training this new model on all your data. 1

Understanding  different  sampling  methods  and  how  they  are  being  used  in  our workflow  can,  first,  help  us  avoid  potential  sampling  biases,  and  second,  help  us choose the methods that improve the efficiency of the data we sample.

There are two families of sampling: nonprobability sampling and random sampling. We'll start with nonprobability sampling methods, followed by several common random sampling methods.

1 Some readers might argue that this approach might not work with large models, as certain large models don't work for small datasets but work well with a lot more data. In this case, it's still important to experiment with datasets of different sizes to figure out the effect of the dataset size on your model.

## Nonprobability Sampling

Nonprobability sampling is when the selection of data isn't based on any probability criteria. Here are some of the criteria for nonprobability sampling:

Convenience sampling

Samples of data are selected based on their availability. This sampling method is popular because, well, it's convenient.

Snowball sampling

Future  samples  are  selected  based  on  existing  samples.  For  example,  to  scrape legitimate Twitter accounts without having access to Twitter databases, you start with a small number of accounts, then you scrape all the accounts they follow, and so on.

## Judgment sampling

Experts decide what samples to include.

Quota sampling

You select samples based on quotas for certain slices of data without any randomization. For example, when doing a survey, you might want 100 responses from each  of  the  age  groups:  under  30  years  old,  between  30  and  60  years  old,  and above 60 years old, regardless of the actual age distribution.

The  samples  selected  by  nonprobability  criteria  are  not  representative  of  the  realworld data and therefore are riddled with selection biases. 2 Because of these biases, you might think that it's a bad idea to select data to train ML models using this family of sampling methods. You're right. Unfortunately, in many cases, the selection of data for ML models is still driven by convenience.

One example of these cases is language modeling. Language models are often trained not with data that is representative of all possible texts but with data that can be easily collected-Wikipedia, Common Crawl, Reddit.

Another  example  is  data  for  sentiment  analysis  of  general  text.  Much  of  this  data is  collected  from  sources  with  natural  labels  (ratings)  such  as  IMDB  reviews  and Amazon  reviews.  These  datasets  are  then  used  for  other  sentiment  analysis  tasks. IMDB reviews and Amazon reviews are biased toward users who are willing to leave reviews online, and not necessarily representative of people who don't have access to the internet or people who aren't willing to put reviews online.

2 James J. Heckman, 'Sample Selection Bias as a Specification Error, ' Econometrica 47, no. 1 (January 1979): 153-61, https://oreil.ly/I5AhM .

A  third  example  is  data  for  training  self-driving  cars.  Initially,  data  collected  for self-driving  cars  came  largely  from  two  areas:  Phoenix,  Arizona  (because  of  its  lax regulations),  and  the  Bay  Area  in  California  (because  many  companies  that  build self-driving cars are located here). Both areas have generally sunny weather. In 2016, Waymo  expanded  its  operations  to  Kirkland,  Washington,  specially  for  Kirkland's rainy weather, 3 but there's still a lot more self-driving car data for sunny weather than for rainy or snowy weather.

Nonprobability sampling can be a quick and easy way to gather your initial data to get your project off the ground. However, for reliable models, you might want to use probability-based sampling, which we will cover next.

## Simple Random Sampling

In  the  simplest  form  of  random  sampling,  you  give  all  samples  in  the  population equal probabilities of being selected. 4 For  example, you randomly select 10% of the population,  giving  all  members  of  this  population  an  equal  10%  chance  of  being selected.

The  advantage  of  this  method  is  that  it's  easy  to  implement.  The  drawback  is  that rare categories of data might not appear in your selection. Consider the case where a class appears only in 0.01% of your data population. If you randomly select 1% of your data, samples of this rare class will unlikely be selected. Models trained on this selection might think that this rare class doesn't exist.

## Stratified Sampling

To avoid the drawback of simple random sampling, you can first divide your population into the groups that you care about and sample from each group separately. For example, to sample 1% of data that has two classes, A and B, you can sample 1% of class A and 1% of class B. This way, no matter how rare class A or B is, you'll ensure that samples from it will be included in the selection. Each group is called a stratum, and this method is called stratified sampling.

3 Rachel Lerman, 'Google Is Testing Its Self-Driving Car in Kirkland, ' Seattle Times , February 3, 2016, https://oreil.ly/3IA1V .

4 Population here refers to a 'statistical population', a (potentially infinite) set of all possible samples that can be sampled.

One drawback of this sampling method is that it isn't always possible, such as when it' s  impossible to divide all samples into groups. This is especially challenging when one sample might belong to multiple groups, as in the case of multilabel tasks. 5 For instance, a sample can be both class A and class B.

## Weighted Sampling

In weighted sampling, each sample is given a weight, which determines the probability of it being selected. For example, if you have three samples, A, B, and C, and want them to be selected with the probabilities of 50%, 30%, and 20% respectively, you can give them the weights 0.5, 0.3, and 0.2.

This method allows you to leverage domain expertise. For example, if you know that a certain subpopulation of data, such as more recent data, is more valuable to your model and want it to have a higher chance of being selected, you can give it a higher weight.

This also helps with the case when the data you have comes from a different distribution compared to the true data. For example, if in your data, red samples account for 25% and blue samples account for 75%, but you know that in the real world, red and blue have equal probability to happen, you can give red samples weights three times higher than blue samples.

In Python, you can do weighted sampling with random.choices as follows:

```
# Choose two items from the list such that 1, 2, 3, 4 each has # 20% chance of being selected, while 100 and 1000 each have only 10% chance. import random random.choices(population=[1, 2, 3, 4, 100, 1000], weights=[0.2, 0.2, 0.2, 0.2, 0.1, 0.1], k=2) # This is equivalent to the following random.choices(population=[1, 1, 2, 2, 3, 3, 4, 4, 100, 1000], k=2)
```

A  common  concept  in  ML  that  is  closely  related  to  weighted  sampling  is  sample weights.  Weighted  sampling  is  used  to  select  samples  to  train  your  model  with, whereas  sample  weights  are  used  to  assign  'weights'  or  'importance'  to  training samples. Samples with higher weights affect the loss function more. Changing sample weights  can  change  your  model's  decision  boundaries  significantly,  as  shown  in Figure 4-1.

5 Multilabel tasks are tasks where one example can have multiple labels.

Figure 4-1. Sample weights can affect the decision boundary. On the left is when all samples are given equal weights. On the right is when samples are given different weights. Source: scikit-learn 6

![Image](output_content/DMLS_artifacts/image_000030_ce0dc48e931be40b3ee2c4918da76caa79c1386143cf37d3e66346745c781be7.png)

## Reservoir Sampling

Reservoir sampling is a fascinating algorithm that is especially useful when you have to deal with streaming data, which is usually what you have in production.

Imagine you have an incoming stream of tweets and you want to sample a certain number, k ,  of  tweets to do analysis or train a model on. You don't know how many tweets there are, but you know you can't fit them all in memory, which means you don't know in advance the probability at which a tweet should be selected. You want to ensure that:

- Every tweet has an equal probability of being selected.
- You  can  stop  the  algorithm  at  any  time  and  the  tweets  are  sampled  with  the correct probability.

One solution for this problem is reservoir sampling. The algorithm involves a reservoir, which can be an array, and consists of three steps:

1. Put the first k elements into the reservoir.
2. For each incoming n th element, generate a random number i such that 1 ≤ i ≤ n . 2.
3. If 1 ≤ i ≤ k : replace the i th element in the reservoir with the n th element. Else, do 3. nothing.

6 'SVM: Weighted Samples,' scikit-learn, https://oreil.ly/BDqbk .

This means that each incoming n th element has k n probability of being in the reservoir.  Y ou  can  also  prove  that  each  element  in  the  reservoir  has k n probability  of being there. This means that all samples have an equal chance of being selected. If we stop  the  algorithm  at  any  time,  all  samples  in  the  reservoir  have  been  sampled with the correct probability. Figure 4-2 shows an illustrative example of how reservoir sampling works.

Figure 4-2. A visualization of how reservoir sampling works

![Image](output_content/DMLS_artifacts/image_000031_d10d04cfd22b74eb6b8d0224001584c572abc0be9bfc3d9ca8fb120cac1a9e7e.png)

## Importance Sampling

Importance  sampling  is  one  of  the  most  important  sampling  methods,  not  just  in ML. It allows us to sample from a distribution when we only have access to another distribution.

Imagine you have to sample x from a distribution P ( x ), but P ( x ) is really expensive, slow, or infeasible to sample from. However, you have a distribution Q ( x ) that is a lot easier to sample from. So you sample x from Q ( x ) instead and weigh this sample by P x Q x . Q ( x ) is called the proposal distribution or the importance distribution . Q ( x ) can be any distribution as long as Q ( x )  &gt;  0  whenever P ( x )  ≠  0.  The  following equation shows  that  in  expectation, x sampled  from P ( x )  is  equal  to x sampled  from Q ( x ) weighted by P x Q x :

<!-- formula-not-decoded -->

One example where importance sampling is used in ML is policy-based reinforcement learning. Consider the case when you want to update your policy. You want to estimate  the  value  functions  of  the  new  policy,  but  calculating  the  total  rewards  of taking an action can be costly because it requires considering all possible outcomes until  the  end  of  the  time  horizon  after  that  action.  However,  if  the  new  policy  is relatively close to the old policy, you can calculate the total rewards based on the old policy instead and reweight them according to the new policy. The rewards from the old policy make up the proposal distribution.

## Labeling

Despite the promise of unsupervised ML, most ML models in production today are supervised, which means that they need labeled data to learn from. The performance of an ML model still depends heavily on the quality and quantity of the labeled data it' s trained on.

In a talk to my students, Andrej Karpathy, director of AI at Tesla, shared an anecdote about how when he decided to have an in-house labeling team, his recruiter asked how long he'd need this team for. He responded: 'How long do we need an engineering team for?' Data labeling has gone from being an auxiliary task to being a core function of many ML teams in production.

In this section, we will discuss the challenge of obtaining labels for your data. We'll first  discuss  the  labeling  method  that  usually  comes  first  in  data  scientists'  mind when talking about labeling: hand-labeling. We will then discuss tasks with natural labels, which are tasks where labels can be inferred from the system without requiring human annotations, followed by what to do when natural and hand labels are lacking.

## Hand Labels

Anyone who has ever had to work with data in production has probably felt this at a visceral level: acquiring hand labels for your data is difficult for many, many reasons. First,  hand-labeling  data  can  be  expensive,  especially  if  subject  matter  expertise  is required.  To  classify  whether  a  comment  is  spam,  you  might  be  able  to  find  20 annotators on a crowdsourcing platform and train them in 15 minutes to label your data. However, if you want to label chest X-rays, you' d need to find board-certified radiologists, whose time is limited and expensive.

Second, hand labeling poses a threat to data privacy. Hand labeling means that someone has to look at your data, which isn't always possible if your data has strict privacy requirements. For example, you can't just ship your patients' medical records or your company's confidential financial information to a third-party service for labeling. In many cases, your data might not even be allowed to leave your organization, and you might have to hire or contract annotators to label your data on premises.

Third, hand labeling is slow. For example, accurate transcription of speech utterance at  the  phonetic  level  can  take  400  times  longer  than  the  utterance  duration. 7 So  if you want to annotate 1 hour of speech, it'll take 400 hours or almost 3 months for a person to do so. In a study to use ML to help classify lung cancers from X-rays, my colleagues had to wait almost a year to obtain sufficient labels.

7 Xiaojin Zhu, 'Semi-Supervised Learning with Graphs' (doctoral diss., Carnegie Mellon University, 2005), https://oreil.ly/VYy4C .

Slow  labeling  leads  to  slow  iteration  speed  and  makes  your  model  less  adaptive  to changing environments and requirements. If the task changes or data changes, you'll have to wait for your data to be relabeled before updating your model. Imagine the scenario when you have a sentiment analysis model to analyze the sentiment of every tweet that mentions your brand. It has only two classes: NEGATIVE and POSITIVE. However, after deployment, your PR team realizes that the most damage comes from angry tweets and they want to attend to angry messages faster. So you have to update your  sentiment  analysis  model  to  have  three  classes:  NEGATIVE,  POSITIVE,  and ANGRY. To do so,  you  will  need  to  look  at  your  data  again  to  see  which  existing training  examples  should  be  relabeled  ANGRY.  If  you  don't  have  enough  ANGRY examples, you will have to collect more data. The longer the process takes, the more your existing model performance will degrade.

## Label multiplicity

Often,  to  obtain  enough  labeled  data,  companies  have  to  use  data  from  multiple sources and rely on multiple annotators who have different levels of expertise. These different data sources and annotators also have different levels of accuracy. This leads to  the  problem  of  label  ambiguity  or  label  multiplicity:  what  to  do  when  there  are multiple conflicting labels for a data instance.

Consider this simple task of entity recognition. You give three annotators the following sample and ask them to annotate all entities they can find:

Darth Sidious, known simply as the Emperor, was a Dark Lord of the Sith who reigned over the galaxy as Galactic Emperor of the First Galactic Empire.

You receive back three different solutions, as shown in Table 4-1. Three annotators have identified different entities. Which one should your model train on? A model trained  on  data  labeled  by  annotator  1  will  perform  very  differently  from  a  model trained on data labeled by annotator 2.

Table 4-1. Entities identified by different annotators might be very different

|   Annotator |   # entities | Annotation                                                                                                                                                                    |
|-------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|           1 |            3 | [ Darth Sidious ], known simply as the Emperor, was a [ Dark Lord of the Sith ] who reigned over the galaxy as [ Galactic Emperor of the First Galactic Empire ].             |
|           2 |            6 | [ Darth Sidious ], known simply as the [ Emperor ], was a [ Dark Lord ] of the [ Sith ] who reigned over the galaxy as [ Galactic Emperor ] of the [ First Galactic Empire ]. |
|           3 |            4 | [ Darth Sidious ], known simply as the [ Emperor ], was a [ Dark Lord of the Sith ] who reigned over the galaxy as [ Galactic Emperor of the First Galactic Empire ].         |

Disagreements  among  annotators  are  extremely  common.  The  higher  the  level  of domain expertise required, the higher the potential for annotating disagreement. 8 If one human expert thinks the label should be A while another believes it should be B, how do we resolve this conflict to obtain one single ground truth? If human experts can't agree on a label, what does human-level performance even mean?

To minimize the disagreement among annotators, it's important to first have a clear problem definition. For example, in the preceding entity recognition task, some disagreements could have been eliminated if we clarify that in case of multiple possible entities,  pick  the  entity  that  comprises  the  longest  substring.  This  means Galactic Emperor of the  First  Galactic  Empire instead  of Galactic  Emperor and First  Galactic Empire . Second, you need to incorporate that definition into the annotators' training to make sure that all annotators understand the rules.

## Data lineage

Indiscriminately using data from multiple sources, generated with different annotators,  without  examining  their  quality  can  cause  your  model  to  fail  mysteriously. Consider  a  case  when  you've  trained  a  moderately  good  model  with  100K  data samples.  Your  ML  engineers  are  confident  that  more  data  will  improve  the  model performance, so you spend a lot of money to hire annotators to label another million data samples.

However, the model performance actually decreases after being trained on the new data.  The  reason  is  that  the  new  million  samples  were  crowdsourced  to  annotators who labeled data with much less accuracy than the original data. It can be especially difficult to remedy this if you've already mixed your data and can't differentiate new data from old data.

It' s good practice to keep track of the origin of each of your data samples as well as its labels, a technique known as data lineage . Data lineage helps you both flag potential biases in your data and debug your models. For example, if your model fails mostly on the recently acquired data samples, you might want to look into how the new data was acquired. On more than one occasion, we've discovered that the problem wasn't with our model, but because of the unusually high number of wrong labels in the data that we' d acquired recently.

8 If something is so obvious to label, you wouldn't need domain expertise.

## Natural Labels

Hand-labeling isn't  the  only  source  for  labels.  Y ou  might  be  lucky  enough  to  work on tasks with natural ground truth labels. Tasks with natural labels are tasks where the model's predictions can be automatically evaluated or partially evaluated by the system. An example is the model that estimates time of arrival for a certain route on Google Maps. If you take that route, by the end of your trip, Google Maps knows how long the trip actually took, and thus can evaluate the accuracy of the predicted time of arrival. Another example is stock price prediction. If your model predicts a stock's price in the next two minutes, then after two minutes, you can compare the predicted price with the actual price.

The canonical example of tasks with natural labels is recommender systems. The goal of a recommender system is to recommend to users items relevant to them. Whether a user clicks on the recommended item or not can be seen as the feedback for that recommendation.  A  recommendation  that  gets  clicked  on  can  be  presumed  to  be good (i.e., the label is POSITIVE) and a recommendation that doesn't get clicked on after  a  period  of  time,  say  10  minutes,  can  be  presumed to be bad (i.e., the label is NEGATIVE).

Many tasks can be framed as recommendation tasks. For example, you can frame the task  of  predicting  ads'  click-through  rates  as  recommending  the  most  relevant  ads to users based on their activity histories and profiles. Natural labels that are inferred from user behaviors like clicks and ratings are also known as behavioral labels.

Even if  your  task  doesn't  inherently  have  natural  labels,  it  might  be  possible  to  set up your system in a way that allows you to collect some feedback on your model. For example, if you're building a machine translation system like Google Translate, you can have the option for the community to submit alternative translations for bad translations-these alternative translations can be used to train the next iteration of your  models  (though  you  might  want  to  review  these  suggested  translations  first). Newsfeed ranking is not a task with inherent labels, but by adding the Like button and other reactions to each newsfeed item, Facebook is able to collect feedback on their ranking algorithm.

Tasks  with  natural  labels  are  fairly  common  in  the  industry.  In  a  survey  of  86 companies in my network, I found that 63% of them work with tasks with natural labels, as shown in Figure 4-3. This doesn't mean that 63% of tasks that can benefit from ML solutions have natural labels. What is more likely is that companies find it easier and cheaper to first start on tasks that have natural labels.

Figure 4-3. Sixty-three percent of companies in my network work on tasks with natural labels. The percentages don't sum to 1 because a company can work with tasks with different label sources. 9

![Image](output_content/DMLS_artifacts/image_000032_0aab0ad15ff0d911e134c696c6ba110dce69f6dd72c72a25a8340a0761f200e7.png)

In the previous example, a recommendation that doesn't get clicked on after a period of  time  can  be  presumed to be bad. This is called an implicit  label ,  as  this  negative label  is  presumed  from  the  lack  of  a  positive  label.  It's  different  from explicit  labels where users explicitly demonstrate their feedback on a recommendation by giving it a low rating or downvoting it.

## Feedback loop length

For  tasks  with  natural  ground  truth  labels,  the  time  it  takes  from  when  a  prediction  is  served  until  when  the  feedback  on  it  is  provided  is  the  feedback  loop length. Tasks with short feedback loops are tasks where labels are generally available within minutes. Many recommender systems have short feedback loops. If the recommended items are related products on Amazon or people to follow on Twitter, the time between when the item is recommended until it's clicked on, if it's clicked on at all, is short.

9 We'll cover programmatic labels in the section 'Weak supervision' on page 95.

However,  not  all  recommender  systems  have  minute-long  feedback  loops.  If  you work  with  longer  content  types  like  blog  posts  or  articles  or  Y ouTube  videos,  the feedback loop can be hours. If you build a system to recommend clothes for users like the one Stitch Fix has, you wouldn't get feedback until users have received the items and tried them on, which could be weeks later.

## Different Types of User Feedback

If  you  want  to  extract  labels  from  user  feedback,  it's  important  to  note  that  there are different types of user feedback. They can occur at different stages during a user journey  on  your  app  and  differ  by  volume,  strength  of  signal,  and  feedback  loop length.

For example, consider an ecommerce application similar to what Amazon has. Types of feedback a user on this application can provide might include clicking on a product recommendation, adding a product to cart, buying a product, rating, leaving a review, and returning a previously bought product.

Clicking  on  a  product  happens  much  faster  and  more  frequently  (and  therefore incurs a higher volume) than purchasing a product. However, buying a product is a much stronger signal on whether a user likes that product compared to just clicking on it.

When building a product recommender system, many companies focus on optimizing for clicks, which give them a higher volume of feedback to evaluate their models. However, some companies focus on purchases, which gives them a stronger signal that  is  also  more  correlated  to  their  business  metrics  (e.g.,  revenue  from  product sales). Both approaches are valid. There's no definite answer to what type of feedback you should optimize for your use case, and it merits serious discussions between all stakeholders involved.

Choosing the right window length requires thorough consideration, as it involves the speed  and  accuracy  trade-off.  A  short  window  length  means  that  you  can  capture labels faster, which allows you to use these labels to detect issues with your model and address those issues as soon as possible. However, a short window length also means that you might prematurely label a recommendation as bad before it's clicked on.

No matter how long you set your window length to be, there might still be premature negative  labels.  In  early  2021,  a  study  by  the  Ads  team  at  Twitter  found  that  even though the majority of clicks on ads happen within the first five minutes, some clicks

happen hours after when the ad is shown. 10 This means that this type of label tends to  give  an  underestimate  of  the  actual  click-through  rate.  If  you  only  record  1,000 POSITIVE labels, the actual number of clicks might be a bit over 1,000.

For tasks with long feedback loops, natural labels might not arrive for weeks or even months.  Fraud  detection  is  an  example  of  a  task  with  long  feedback  loops.  For  a certain period of time after a transaction, users can dispute whether that transaction is fraudulent or not. For example, when a customer read their credit card statement and saw a transaction they didn't recognize,  they  might  dispute  it  with  their  bank, giving the bank the feedback to label that transaction as fraudulent. A typical dispute window is one to three months. After the dispute window has passed, if there's no dispute from the user, you might presume the transaction to be legitimate.

Labels with long feedback loops are helpful for reporting a model's performance on quarterly or yearly business reports. However, they are not very helpful if you want to detect issues with your models as soon as possible. If there's a problem with your fraud detection model and it takes you months to catch, by the time the problem is fixed, all the fraudulent transactions your faulty model let through might have caused a small business to go bankrupt.

## Handling the Lack of Labels

Because of the challenges in acquiring sufficient high-quality labels, many techniques have  been  developed  to  address  the  problems  that  result.  In  this  section,  we  will cover four of them: weak supervision, semi-supervision, transfer learning, and active learning. A summary of these methods is shown in Table 4-2.

Table 4-2. Summaries of four techniques for handling the lack of hand-labeled data

| Method            | How                                                           | Ground truths required?                                                                                                                                                        |
|-------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Weak supervision  | Leverages (often noisy) heuristics to generate labels         | No, but a small number of labels are recommended to guide the development of heuristics                                                                                        |
| Semi- supervision | Leverages structural assumptions to generate labels           | Yes, a small number of initial labels as seeds to generate more labels                                                                                                         |
| Transfer learning | Leverages models pretrained on another task for your new task | No for zero-shot learning Yes for fine-tuning, though the number of ground truths required is often much smaller than what would be needed if you train the model from scratch |
| Active learning   | Labels data samples that are most useful to your model        | Yes                                                                                                                                                                            |

## Weak supervision

If  hand labeling is so problematic, what if we don't use hand labels altogether? One approach that has gained popularity is weak supervision. One of the most popular open source tools for weak supervision is Snorkel, developed at the Stanford AI Lab. 11 The insight behind weak supervision is that people rely on heuristics, which can be developed with subject matter expertise, to label data. For example, a doctor might use the following heuristics to decide whether a patient's case should be prioritized as emergent:

If  the  nurse's  note  mentions  a  serious  condition  like  pneumonia,  the  patient's  case should be given priority consideration.

Libraries  like  Snorkel  are  built  around  the  concept  of  a labeling  function (LF):  a function  that  encodes  heuristics.  The  preceding  heuristics  can  be  expressed  by  the following function:

<!-- formula-not-decoded -->

LFs can encode many different types of heuristics. Here are some of them:

## Keyword heuristic

- Such as the preceding example

## Regular expressions

Such as if the note matches or fails to match a certain regular expression

- Database lookup

Such as if the note contains the disease listed in the dangerous disease list
