import json

def search_note():
    memos = load_memos()
    keyword = input("请输入搜索关键词：")
    result = []
    for item in memos:
        # 标题、内容模糊匹配，不区分大小写
        if keyword.lower() in item["title"].lower() or keyword.lower() in item["content"].lower():
            result.append(item)
    if len(result) == 0:
        print("❌ 未匹配到相关笔记")
        return
    print("===== 匹配的笔记 =====")
    for item in result:
        print(f"ID:{item['id']} | 标题：{item['title']}")
        print(f"内容：{item['content']}\n")


DATA_FILE = "memos.json"
def delete_note():
    # 在函数内加载最新笔记
    memos = load_memos()
    try:
        target_id = int(input("请输入要删除笔记ID："))
        found = False
        for idx, item in enumerate(memos):
            if item["id"] == target_id:
                memos.pop(idx)
                found = True
                break
        if found:
            save_memos(memos)
            print("✅ 删除成功")
        else:
            print("❌ 未找到该ID笔记")
    except ValueError:
        print("❌ ID必须输入数字")

# 加载笔记数据
def load_memos():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# 保存笔记数据
def save_memos(memos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(memos, f, ensure_ascii=False, indent=2)

def main():
    print("===== 简易笔记工具 =====")
    print("1. 添加笔记")
    print("2. 查看所有笔记")
    print("3. 删除笔记")
    print("4. 搜索笔记")
    print("0. 退出程序")
    choice = input("请输入功能序号：").strip()
    memos = load_memos()
    if choice == "1":
        title = input("输入笔记标题：")
        content = input("输入笔记内容：")
        new_id = len(memos) + 1
        memos.append({"id": new_id, "title": title, "content": content})
        save_memos(memos)
        print("✅ 笔记添加成功！")
    elif choice == "2":
        if not memos:
            print("暂无保存的笔记！")
        else:
            for item in memos:
                print(f"【{item['id']}】{item['title']}：{item['content']}")
    elif choice == "0":
        print("程序退出")
        return
    elif choice == "3":
        delete_note()
    elif choice == "4":
        search_note()
    else:
        print("⚠️ 输入无效，请输入0~4之间的数字！")

if __name__ == "__main__":
    main()
