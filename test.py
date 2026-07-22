import json
import os

DATA_FILE = "memos.json"

def clear_file():
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)

def test_basic():
    from main import load_memos, save_memos
    clear_file()
    memos = load_memos()
    memos.append({"id":1,"title":"测试标题","content":"测试内容"})
    save_memos(memos)
    new_data = load_memos()
    assert new_data[0]["title"] == "测试标题"
    print("✅ 新增笔记测试通过")

def test_delete():
    from main import load_memos, save_memos
    memos = load_memos()
    memos.pop(0)
    save_memos(memos)
    data = load_memos()
    assert len(data) == 0
    print("✅ 删除笔记测试通过")

def test_search():
    from main import load_memos, save_memos
    memos = load_memos()
    memos.append({"id":1,"title":"Python笔记","content":"学习Git"})
    save_memos(memos)
    target = [x for x in load_memos() if "Python" in x["title"]]
    assert len(target) == 1
    print("✅ 关键词搜索测试通过")

if __name__ == "__main__":
    test_basic()
    test_delete()
    test_search()
    print("\n所有测试执行完成")
