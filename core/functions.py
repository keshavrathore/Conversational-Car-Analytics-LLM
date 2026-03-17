from prompts import *
from GPT import GPT
import pandas as pd
from pandasql import sqldf
import re
import numpy as np
import json

car_final = pd.read_csv("Users/keshav/cardekho_poc/data/finalData/car_final.csv",low_memory=False)
carcolorsfinal = pd.read_csv("Users/keshav/cardekho_poc/data/finalData/carcolorsfinal.csv")
DealersData = pd.read_csv("Users/keshav/cardekho_poc/data/finalData/DealersData.csv")
CarPriceFinal = pd.read_csv("Users/keshav/cardekho_poc/data/finalData/CarPriceFinal.csv")
car_final.drop(car_final[car_final['ex_showroom_price'] == 'Not Available'].index, axis=0,inplace=True)
car_final['ex_showroom_price'] = car_final['ex_showroom_price'].astype(float)
gpt = GPT()

def rephrase_query(question):
    query = gpt.generate_content(prompt= rephrase_prompt.format(query=question),
                                
    )
    return query

def generate_sql_query(question):
    query = gpt.generate_content(prompt= feature_extraction_prompt.format(query=question),
                                 max_tokens=150
    )
    return query

def return_answer_from_table(query,table,variant_number=-1):
    result = gpt.generate_content(prompt= answer_from_table_prompt_features.format(query=query,table=table.to_string(),variant_number=variant_number),
                                 max_tokens=150,temperature=0.5
    )
    return result

def return_answer_from_table_comparison(car_names,table,query):
    result = gpt.generate_content(prompt= comparison_answer_prompt.format(cars=car_names,table=table,query=query),
                                 max_tokens=150,temperature=0.7
    )
    return result

def get_active_cars(dataframe,query):
        year_pattern = r'\b\d{4}\b'
        match = re.search(year_pattern, query)
        result_data = dataframe
        if not match:
            result_data = dataframe[dataframe['status']=="Active"]
            if result_data.empty:
                result_data = dataframe
        return result_data

def match_variant(variant, query):
            variant_lower = variant.lower()
            query_lower = query.lower()
    
            return query_lower in variant_lower

def main_qa(question):
    user_query = question
    rephrase_query_result = rephrase_query(user_query)
    print(rephrase_query_result)

    rephrase_query_result = eval(rephrase_query_result)
    intent = rephrase_query_result['Intent']
    rephrased_query = rephrase_query_result['RephrasedQuery']
    print("-------------------------------")

    if intent=="Overview":
        

            

            
        sql_query = generate_sql_query(rephrased_query +" also strictly add original_car_variant_id,ex_showroom_price,car_name and status" )
            


        print(sql_query)
        print("-----------------------")
        data = sqldf(query=sql_query)
        result_data = get_active_cars(data,rephrased_query)
        result_data = result_data.sort_values(by='ex_showroom_price',ascending=False)
        result_data = result_data[result_data['original_car_variant_id'].apply(lambda x: match_variant(x, rephrase_query_result['CarNames'][0]))]
        variant_number = result_data['original_car_variant_id'].nunique()
        top_model = result_data.iloc[0]
        low_model = result_data.iloc[len(result_data)-1]
        print(top_model)
        print(low_model)
        table = pd.DataFrame([top_model, low_model])
        print(table)
        print("-----------------------")
        return return_answer_from_table(query=rephrased_query + "strictly in natural language not points and Intent:Overview",table=table,variant_number=variant_number)
    
    elif intent=="CarFeature":
        sql_query = generate_sql_query(rephrased_query +" also strictly add original_car_variant_id,ex_showroom_price,car_name and status" )
        print(sql_query)
        data = sqldf(query=sql_query)
        result_data = get_active_cars(data,rephrased_query)
        result_data = result_data.sort_values(by='ex_showroom_price',ascending=False)
        

        filtered_df = result_data[result_data['original_car_variant_id'].apply(lambda x: match_variant(x, rephrase_query_result['CarNames'][0]))]
        print(filtered_df.iloc[0])
        return return_answer_from_table(query=rephrased_query,table=filtered_df.iloc[0])
    
    elif intent=="Color":
        sql_query = generate_sql_query(rephrased_query +" also strictly add original_car_variant_id,ex_showroom_price,car_name and status" )
        print(sql_query)
        data = sqldf(query=sql_query)
        result_data = get_active_cars(data,user_query)
        result_data = result_data.sort_values(by='ex_showroom_price',ascending=False)
        result_data = result_data[result_data['original_car_variant_id'].apply(lambda x: match_variant(x, rephrase_query_result['CarNames'][0]))]
        table = result_data[result_data['ex_showroom_price'] == result_data['ex_showroom_price'].max()]
        print(table)
        print("-----------------------------")
        return return_answer_from_table(query=rephrased_query,table=table)
    
    elif intent=="Price":
        sql_query = generate_sql_query(rephrased_query +" also strictly add original_car_variant_id,ex_showroom_price,car_name and status" )
        data = sqldf(query=sql_query)
        print(data.columns)
        result_data = get_active_cars(data,user_query)
        result_data = result_data.sort_values(by='ex_showroom_price',ascending=False)
        filtered_df = result_data[result_data['original_car_variant_id'].apply(lambda x: match_variant(x, rephrase_query_result['CarNames'][0]))]
        print(filtered_df)
        print("-----------------------------")
        return return_answer_from_table(query=rephrased_query,table=filtered_df.iloc[0])

    elif intent=="Dealer":
        sql_query = generate_sql_query(rephrased_query +" also strictly add OEMName,status from car_final and dealer_name,Phone,email_id,Location,oem_name from DealersData table, dont use CarPriceFinal table" )
        print(sql_query)
        data = sqldf(query=sql_query)
        result_data = get_active_cars(data,sql_query)
        result_data = result_data.drop_duplicates(subset=['dealer_name'])
        print(result_data)
        print("-----------------------------")
        return return_answer_from_table(query=rephrased_query,table=result_data.iloc[:10])

    elif intent=="Comparison":
        first_car_query = generate_sql_query(rephrase_query_result['RephrasedQuery'][0] + "also strictly add original_car_variant_id,ex_showroom_price , also strictly add  status,also strictly dont separate car names into separate words")
        first_car_name = rephrase_query_result['CarNames'][0]
        result_data = ""
        for index,rephrased_query in enumerate(rephrase_query_result['RephrasedQuery']):
            car_name = rephrase_query_result['CarNames'][index].strip()
            if "fuel type as *Electric*" in car_name:
                 car_name = car_name.replace("fuel type as *Electric*","").strip()
            elif "fuel type as *Non Electric*" in car_name:
                car_name = car_name.replace("fuel type as *Non Electric*","").strip()

            if "fuel type as *Electric*" in rephrased_query:
                print(rephrased_query)
                sql_query = first_car_query.replace(first_car_name,car_name).replace("fuel_name NOT LIKE","fuel_name LIKE")
            else:
                sql_query = first_car_query.replace(first_car_name,car_name)
               
            data = sqldf(sql_query)
            data = get_active_cars(data,car_name)
            data = data.sort_values(by='ex_showroom_price',ascending=False)
            
            filtered_df = data[data['original_car_variant_id'].apply(lambda x: match_variant(x, car_name))]
            filtered_df = filtered_df.iloc[0].to_string()

            result_data+= filtered_df + "\n"
            
            
        print(result_data)
     
   
        answer = return_answer_from_table_comparison(car_names=rephrase_query_result['CarNames'],table=result_data,query=user_query)
        return answer

        
print(main_qa(''''
                compare b/w alto and nano'''))

