# try1.py
from try_learn import NoteManager   # 导入类

# 创建管理器实例
manager = NoteManager()

# 调用 load_from_file 加载之前保存的 JSON 文件
manager.load_from_file("my_notes.json")

# 验证是否加载成功：查看所有笔记标题
print("加载后的笔记列表:", manager.list_notes())

# 读取某条笔记
print(manager.get_note("生活笔记"))