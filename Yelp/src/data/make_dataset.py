# -*- coding: utf-8 -*-
import click
import logging
from pathlib import Path
# from dotenv import load_dotenv
from gql import Client, gql
from gql.transport.aiohttp import AIOHTTPTransport
import pandas as pd
import json

@click.command()
@click.argument('location')
@click.argument('price')
@click.argument('output_filepath', type=click.Path())
def main(location, price, output_filepath):
    """ Runs data processing scripts to turn raw data from (../raw) into
        cleaned data ready to be analyzed (saved in ../processed).
    """
    # Select your transport with a defined url endpoint
    transport = AIOHTTPTransport(url="https://api.yelp.com/v3/graphql", headers={"Authorization" : "Bearer 9cnfzwXZtF6goW-OV5mqvp2MnUdiNsRbiwUdLAJ70HZLo0RQg3IvQlv833vCtCKmVYeGrWVBM1UJ8uk8YjH0o-KSDTg91t8au4qJ_yf2oGHZYZjSlrEsZQhs1Or_Y3Yx"})
   
    # Create a GraphQL client using the defined transport
    client = Client(transport=transport, fetch_schema_from_transport=True)
    data = []
    #Provide a GraphQL query
    for i in range(5):
        offset = i*20
        query = gql(
            """
            query Myquery {
                search(location: " """+ location +""" ", price: " """+ price +""" ", sort_by: "review_count", limit: 20, offset: """+str(offset)+""") {
                    total
                    business {
                        id
                        name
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
            """
        )
        # Execute the query on the transport
        result = client.execute(query)
        data += result['search']['business']
    
    df1 = pd.DataFrame(data)
    df1.to_csv(output_filepath+'/'+location+'_'+price+'_raw.csv')
    for r in data:
        #clean price data
        r['price'] = len(r['price'])

        #normalize hours and calculate average open hours per day in minutes
        if r['hours'] is None or r['hours'] == []:
            r['avg_open_minutes'] = 0
        else:
            hours = r['hours'][0]['open']
            sum = 0
            for hour in hours:
                end = (24 if int(hour['end'][:-2]) == 0 else int(hour['end'][:-2]))*60+int(hour['end'][-2:])
                start = int(hour['start'][:-2])*60+int(hour['start'][-2:])
                if end < start:
                    end += 720
                sum += end - start
            r['avg_open_minutes'] = round(sum / len(hours),2)
        del r['hours']
        
        #clean location data
        if r['location'] is None or r['location']['formatted_address'] is None:
            r['is_location'] = 0
        else:
            addr = r['location']['formatted_address']
            r['location'] =  addr.replace("\n", ", ")
            r['is_location'] = 1

        #clean and normalize the attributes data
        #Check if there's gender neutral restrooms 
        if r['attributes']['gender_neutral_restrooms'] is None:
            r['is_gender_neutral_restrooms'] = 0
        elif r['attributes']['gender_neutral_restrooms']['value_code'] == 'true':
            r['is_gender_neutral_restrooms'] = 1
        else:
            r['is_gender_neutral_restrooms'] = 0

        #Check if open to all 
        if r['attributes']['open_to_all'] is None:
            r['is_open_to_all'] = 0
        elif r['attributes']['open_to_all']['value_code'] == 'true':
            r['is_open_to_all'] = 1
        else:
            r['is_open_to_all'] = 0

        #Check if twheelchair accessible
        if r['attributes']['wheelchair_accessible'] is None:
            r['is_wheelchair_accessible'] = 0
        elif r['attributes']['wheelchair_accessible']['value_code'] == 'true':
            r['is_wheelchair_accessible'] = 1
        else:
            r['is_wheelchair_accessible'] = 0
        del r['attributes']

        #Check if display phone filled
        r['is_display_phone'] = 0 if r['display_phone'] is None else 1
        #Check if restaurant reservations link provided
        r['is_restaurant_reservations'] = 0 if r['transactions']['restaurant_reservations'] is None else 1
        del r['transactions']
    
    #format the clean and normalized json data into a tidy panda dataframe
    df = pd.DataFrame(data)
    df = df.fillna(0)
    df = df.set_index('id')
    df.to_csv(output_filepath+'/'+location+'_'+price+'.csv')
    
     

if __name__ == '__main__':
    # log_fmt = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    # logging.basicConfig(level=logging.INFO, format=log_fmt)

    # # not used in this stub but often useful for finding various files
    # project_dir = Path(__file__).resolve().parents[2]

    # find .env automagically by walking up directories until it's found, then
    # load up the .env entries as environment variables
    # load_dotenv()

    main()