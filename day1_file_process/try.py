import json
import os

def read_all_text(folder_path):
    result={}
    for root,dirs,files in os.walk(folder_path):
        for file in files:
            if file.endswith(".txt"):
                file_path=os.path.join(root,file)
                try:
                       with open(file_path,"r",encoding="utf-8")as f:
                          data=f.read()
                          result[file]=data
                          print("ok")
                except Exception as e:
                       print(f"error,{e}")
    return result
if __name__=="__main__":
    docs=read_all_text(r"D:\Ai-learning\new learn\day1_file_process\my_docs")
    print(docs)

    try:
        with open(r"D:\Ai-learning\new learn\day1_file_process\my_docs\a.txt","w",encoding="utf-8")as f:
            json.dump(docs,f,ensure_ascii=False,indent=4)
            print("ok")
    except Exception as e:
        print(f"error,{e}")

