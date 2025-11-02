
# Welcome to the Yelp Documentation Portal 
## Dataset
Data Source: https://www.yelp.com/dataset 

Dataset provided by Yelp contains the following data:

- **Business information** of 150,346 businesses including location data, attributes such as parking, take-out services, and the type of food they serve
- **Review data** with ratings and comments that can be traced back to users and businesses, currently holding 6,990,280 reviews
- **User data** containing records of reviews they left for businesses
- **Picture data** contain 200,100 pictures with caption and classification (one of "food", "drink", "menu", "inside" or "outside") data
- **tips**, or short reviews, with user and business identification for 908,915 data points

Relevant attributes were selected from this dataset for our project dataset.

## Commands to get a formatted data and run script
Here are the codes required before you can run the script
```
cd Yelp/src/data/
```
Install Dependencies 
```
pip install poetry 
poetry shell
poetry install
```

Then
```
python3 make_dataset.py [location] [price_level] [output_file]
```
Command inputs at the end of the last line of codes represent three arguments are needed: location, price level(1-4), output file folder respectively. For location name, add an underscore between two words of a city name to avoid confussion; as for the seconde ellipsis, input a interger number (1-4). For output file folder, provide path to that folder and make sure it existed. For isntance,

```
mkdir formatted_csv
python3 make_dataset.py New_York 4 formatted_csv
```
### Commands for mkdocs
```
cd Yelp/docs
mkdocs serve
```
* `mkdocs new [dir-name]` - Create a new project.
* `mkdocs serve` - Start the live-reloading docs server.
* `mkdocs build` - Build the documentation site.
* `mkdocs -h` - Print help message and exit.

## Client Code
Yelp/src/data/make_dataset.py
fetch data from Yelp GraphQL by the following query:
```
query Myquery {
  search(location: "San Francisco", price: "3", sort_by: "review_count") {
    total
    business {
      id
      alias
      location {
        formatted_address
      }
      price
      rating
      review_count
      hours {
        open {
          end
          start
        }
      }
      attributes {
        gender_neutral_restrooms {
          value_code
        }
        open_to_all {
          value_code
        }
        wheelchair_accessible {
          value_code
        }
      }
      display_phone
      transactions {
        restaurant_reservations {
          url
        }
      }
    }
  }
}
```

## Cleaning and Normalization Process

- Cleaned (Check if exists and replace null data with 0):
   - price
   - location
   - attributes (gender_neutral_restrooms, open_to_all, wheelchair_accessible)
   - is_display_phone
   - is_restaurant_reservations
- Normalized
   - hour and the calculation of averge open hours per day in minutes
   - boolean variables to 1 and 0 based on true and false, respectively

    
## Topic and BDD feature stories

### Topic: 
Given a location and certain price level, what makes a restaurant more popular than others (i.e. have higher weighted average of ratings and review counts)?

### BDD stories: 
**Feature 1**: Automatic table generation based on correlation analysis, sentiment analysis and user specified attributes (ex. Restaurant ratings, location, etc.)

**Scenario 1-1: **

  - As: an investor looking to invest in a restaurant on Delmar Loop
  - I want: to know if the restaurant I’m planning to invest in would benefit from a garage expansion.
  - So that: I can profit from my investment based on the data
    - Given: a dataset of restaurant information and ratings/reviews
    - When: these dataset are refined with correlation analysis
    - Then: I should be able to see which restaurants have potential to perform better following a renovation

 ** Scenario 1-2: **


  - As: a restaurant owner in St. Louis
  - I want: to know how I can maintain/gain a competitive advantage over restaurants in my area if I shorten/extend my operating hours
  - So that: I can attract more people and generate more revenue at the lowest cost (time and money spent in keeping the restaurant open, etc.)
    - Given: a dataset of restaurant information and ratings/reviews
    - When: these dataset are refined with correlation analysis
    - Then: I should be able to see how the duration of operating hours has affected other restaurants, either positively or negatively.

**Feature 2**: List generation based on location, time and price range that outputs a rank of popular restaurants 


**Scenario 2-1: **


  - As:a first time visitor to New York City
  - I want: to know the top three must-go restaurants within my price range, time range, and location. 
  - So that: I can go to a good restaurant that accommodates my travel schedule and fits my budget
    - Given: a dataset of restaurant information and ratings/reviews
    - When: these datasets are filtered by location, operating time, and ratings/review and weighed for relevance by some algorithm
    - Then: I should be able to eat well and invest time that I would have spent searching for restaurants into doing other things
    
**Scenario 2-2:**


  - As: a businessman who wants to have breakfast before I can catch up my 8am train
  - I want: to know where I can find a restaurant open at 7am
  - So that: I don’t have to waste my time going around to find an open restaurant.
    - Given: a dataset of restaurant information and ratings/reviews
    - When: these datasets are filtered and refined on operating hours
    - Then: I should be able to find a restaurant and have breakfast as quickly as possible so that I can catch up my train.

## Teamwork
- Pair 1: Olivia, Lavinia
  - Focused on documentation of the project by completing README.md and generating MkDocs
  - Cleaned and normalized data
- Pair 2: Frank, Joseph
  - Built a GraphQL query to fetch data from the original url endpoint
  - Cleaned and normalized data

Collectively, we found a dataset and came up with an idea of producing a recommender system with given Yelp dataset, based on user preferences in location and price level. 

## Project layout
------------

    ├── LICENSE
    ├── Makefile           <- Makefile with commands like `make data` or `make train`
    ├── README.md          <- The top-level README for developers using this project.
    ├── data
    │   ├── formmatted_csv <- Processed Data
    │
    ├── docs               <- A default Sphinx project; see sphinx-doc.org for details
    │
    ├── models             <- Trained and serialized models, model predictions, or model summaries
    │
    ├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
    │                         the creator's initials, and a short `-` delimited description, e.g.
    │                         `1.0-jqp-initial-data-exploration`.
    │
    ├── references         <- Data dictionaries, manuals, and all other explanatory materials.
    │
    ├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
    │   └── figures        <- Generated graphics and figures to be used in reporting
    │
    ├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
    │                         generated with `pip freeze > requirements.txt`
    │
    ├── setup.py           <- makes project pip installable (pip install -e .) so src can be imported
    ├── src                <- Source code for use in this project.
    │   ├── __init__.py    <- Makes src a Python module
    │   │
    │   ├── data           <- Scripts to download or generate data
    │   │   └── make_dataset.py
    │   │
    │   ├── features       <- Scripts to turn raw data into features for modeling
    │   │   └── build_features.py
    │   │
    │   ├── models         <- Scripts to train models and then use trained models to make
    │   │   │                 predictions
    │   │   ├── predict_model.py
    │   │   └── train_model.py
    │   │
    │   └── visualization  <- Scripts to create exploratory and results oriented visualizations
    │       └── visualize.py
    │
    └── tox.ini            <- tox file with settings for running tox; see tox.readthedocs.io
