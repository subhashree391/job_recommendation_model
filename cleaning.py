import pandas as pd
def clean_data(df):
    
    df = df.drop_duplicates()
    df = df.fillna(0)
    df.drop(columns=['latitude','longitude','Company Size','Contact','Contact Person','Company Profile'], inplace=True)
    df["Job Posting Date"] = pd.to_datetime(df["Job Posting Date"])
   
    return df