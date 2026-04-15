import json
class NoteManager:
    def __init__(self):
        self.notes={}

    def add_note(self,title,content):
            if title in self.notes:
                print(f"笔记{title}已存在，已覆盖旧内容")
            self.notes[title]=content

    def get_note(self,title):
            return self.notes.get(title,"未找到该笔记")

    def list_notes(self):
            return list(self.notes.keys())

    def delete_note(self,title):
        if title in self.notes:
            del self.notes[title]
            print("删除成功")
        else:
            print("不存在该笔记")

    def save_to_file(self,filename):
        with open(filename,"w",encoding='utf-8') as f:
            json.dump(self.notes,f,ensure_ascii=False,indent=4)

    def load_from_file(self, filename):
        with open(filename,"r",encoding='utf-8') as f:
            self.notes = json.load(f)

if __name__ == "__main__":
    manager=NoteManager()
    manager.add_note("AI学习笔记","今天学了API调用和数据清洗")
    manager.add_note("生活笔记","明天要去超市买东西")
    print(manager.get_note("AI学习笔记"))
    print("所有笔记:", manager.list_notes())
    manager.add_note("AI学习笔记", "今天还学了面向对象编程")
    print(manager.get_note("AI学习笔记"))
    print(manager.get_note("不存在的笔记"))
    manager.delete_note("AI学习笔记")
    manager.save_to_file("my_notes.json")
    print("保存成功，文件已生成")

