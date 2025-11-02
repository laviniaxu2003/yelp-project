{% docs overview %}


# Stage 2

## ELT/ETL Pipeline
Five models are built to either filter or rank the restaurants based on the features we have. The tests are maded genericly and will be unique to each model as well as the source. Tests specified to check if the models we built and sources can work properly lie in ```models/schema.yml```.
The entire dbt pipeline is located in the dbt-project div. Commands to run the dbt pipline:
  1. Go to the dbt directory.
```
cd dbt-project/yelp_project
```
  2. Install ```dbt``` and ```dbt-bigquery``` as adaptor (if needed).
```
pip install dbt-bigquery
```
  3. Verify the dbt is working.
```
dbt debug
```
  4. Run the dbt pipeline to create models.
```
dbt run 
```
  5. Use the dbt test to check. The tests are maded genericly and will be unique to each model as well as the source. Details are documented in ```models/schema.yml```. 
```
dbt test
```

Additionally, this documentation is also in dbt docs. To see the docs, start with
```
dbt docs generate
dbt docs serve
```
Then, click on Sources/source in the project overview. You'll see this document. 

Since dbt cannot work on GraphQL. To make it work, we have to run GraphQL first on the original dataframe to get formatted csv files with normalization and cleaning. Then, the csv files are uploaded to BigQuery, to which dbt is then connected. Next we run dbt pipeline to generate models and test on those models & sources.
## Bottlenecks
The implementation bottleneck lies as our dbt cannot work on GraphQL. To make it work, we have to run GraphQL first on the original dataframe to get formatted csv files. Then, the files are uploaded to BigQuery, to which dbt is connected. Five models mentioned above can then be built.

# Teamwork

## Stage 2
- Triad: Frank, Lavinia, Olivia (Joseph was absent for this stage)
- Strengths
  - Clear communication: Our team has good communication skills and ensures that everyone is exposed to the project's progress.
  - Shared goals: Our triad has a shared sense of purpose and a clear idea of what we want to achieve after this stage, which helps us work cohesively towards our goals.
  - Positive working environment: A friendly and supportive working environment has been established, and that encourages cooperation and creativity.
  - Regular check-ins: We conduct regular check-ins to ensure that everyone is on the same page and to address any issues that may arise.
- Weaknesses:
  - Time management: Sometimes we struggle with managing our time effectively, which can lead to delays in completing tasks and meeting deadlines.
  - Workload distribution: Occasionally, we may struggle with distributing workload equitably among team members.
Lack of diversity: Our team could benefit from greater diversity, including diversity in thought and perspective, to help us come up with more creative and innovative solutions.
Over-reliance on certain team members: We sometimes rely too heavily on certain team members, which can lead to burnout and hinder the team's overall effectiveness.


{% enddocs %}