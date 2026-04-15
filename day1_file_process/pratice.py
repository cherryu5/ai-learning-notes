import os
import json

def read_all_txt_files(folder_path):
    result = {}
    # 遍历目录树
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".txt"):
                # 拼接完整文件路径
                file_path = os.path.join(root, file)
                try:
                    # 读取文件内容
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                        result[file]=content
                        print(f"✅ 成功读取: {file}")
                except Exception as e:
                    print(f"❌ 读取失败 {file_path}: {str(e)}")
    return result

if __name__ == "__main__":
    # 用原始字符串r""避免Windows路径转义问题
    docs = read_all_txt_files(r"D:\Ai-learning\new learn\day1_file_process\my_docs")
    print(f"\n共读取了 {len(docs)} 个文档")

    try:
        with open(r"D:\Ai-learning\new learn\day1_file_process\all_docs.json","w",encoding="utf-8") as f:
             json.dump(docs,f,ensure_ascii=False,indent=4)
        print("✅ 所有文档已保存到 all_docs.json 文件")
    except Exception as e:
        print("保存失败")