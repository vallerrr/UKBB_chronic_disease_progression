
import pandas as pd


def delete_withdrawed_samples(df):
    lists_of_eid = pd.read_csv("/Users/valler/Python/OX_Thesis/Chapter_2_Disease_Clustering/Data/downloaded_data/participants_withdraw.csv")
    lists_of_eid = lists_of_eid['1001927'].tolist()
    df = df.drop(df.loc[df['eid'].isin(lists_of_eid)].index)
    return df