import pandas as pd
def clean_chat_data(csv_path):
    df=pd.read_csv(csv_path)
    print(f"原始数据共有{len(df)}条对话")

    df=df.dropna(subset=["question","answer"])
    print(f"去除空值剩余{len(df)}条对话")

    df=df.drop_duplicates(subset=["question"])
    print(f"去除重复值剩余{len(df)}条对话")

    df=df[(df["question"].str.len()>5)&(df["question"].str.len()<500)]
    print(f"过滤无效长度剩余{len(df)}条对话")

    lengths=df["question"].str.len()
    avg_len=lengths.mean()
    max_len=lengths.max()
    min_len=lengths.min()

    print("\n===== 清洗后数据统计 =====")
    print(f"问题平均长度: {avg_len:.2f} 字符")
    print(f"最长问题长度: {max_len} 字符")
    print(f"最短问题长度: {min_len} 字符")
    print("========================\n")

    df.to_csv("cleaned_chat_data.csv",index=False)
    return df

if __name__=="__main__":
    cleaned_df = clean_chat_data("raw_chat_data.csv")
    print("\n清洗后的前5条数据:")
    print(cleaned_df.head())