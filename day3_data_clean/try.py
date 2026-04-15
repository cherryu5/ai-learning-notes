import numpy as np
import pandas as pd

def clean_chat_data(csv_path):
    df=pd.read_csv(csv_path)
    print(len(df))

    df=df.dropna(subset=["question","answer"])
    print(len(df))

    df=df.drop_duplicates(subset=["question"])
    print(len(df))

    df=df[(df["question"].str.len()>5)&(df["question"].str.len()<500)]
    print(len(df))

    lengths=df["question"].str.len()
    avg_len=lengths.mean()
    man_len=lengths.max()
    min_len=lengths.min()
    print(avg_len,man_len,min_len)

    df.to_csv("cleaned_chat_data.csv", index=False)
    return df

if __name__=="__main__":
    cleaned_data=clean_chat_data("raw_chat_data.csv")
    print(cleaned_data.head())