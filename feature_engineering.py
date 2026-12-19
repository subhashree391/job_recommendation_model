import pandas as pd
def engineer_features(df):

    df[['Min_Experience Required', 'Max_Experience Required']] = df['Experience'].str.split('to', expand=True)
    df.drop(columns=['Experience'], inplace=True)
    df['Max_Experience Required'] = df['Max_Experience Required'].str.replace(' Years', '', regex=False)

    df['Min_Experience Required'] = df['Min_Experience Required'].astype(int)
    df['Max_Experience Required'] = df['Max_Experience Required'].astype(int)


    df['Salary Range'] = df['Salary Range'].str.replace('$', '', regex=False)
    df['Salary Range'] = df['Salary Range'].str.replace('K', '', regex=False)
    
    df[['Min_Salary', 'Max_Salary']] = df['Salary Range'].str.split('-', expand=True)
    df['Min_Salary'] = df['Min_Salary'].astype(int)
    df['Max_Salary'] = df['Max_Salary'].astype(int)
    
    df['Average Salary'] = (df['Min_Salary'] + df['Max_Salary']) / 2
    df.drop(columns=['Min_Salary', 'Max_Salary'], inplace=True)
    
    text = df[['Job Description', 'skills', 'Responsibilities', 'Benefits']].fillna('').agg(' '.join, axis=1)
    df['combined_text'] = text
    

    return df