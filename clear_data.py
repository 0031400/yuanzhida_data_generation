import json
import requests
import sys
import time


class Subject:
    id: int
    name: str

    def __init__(self, id, name):
        self.id = id
        self.name = name


class Question:
    id: int
    title: str
    content: str

    def __init__(self, id, title, content):
        self.id = id
        self.title = title
        self.content = content


def get_subjects(base_url: str) -> list[Subject]:
    res = requests.get(f"{base_url}/api/answerly/v1/category")
    data = res.json()["data"]
    subjects = [Subject(id=item["id"], name=item["name"]) for item in data]
    return subjects


with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
admin_username = config["admin"]["username"]
admin_token = config["admin"]["token"]
base_url = config["base_url"]
subjects = get_subjects(base_url)
for subject in subjects:
    while True:
        time.sleep(0.3)
        res = requests.get(
            f"{base_url}/api/answerly/v1/question/page",
            params={
                "categoryId": subject.id,
                "current": 1,
                "size": 10,
                "solvedFlag": 2,
            },
        )
        res_data = res.json()["data"]
        total = res_data["total"]
        if total == 0:
            break
        questions = [
            Question(id=item["id"], title=item["title"], content=item["content"])
            for item in res_data["records"]
        ]
        for question in questions:
            time.sleep(0.3)
            res = requests.delete(
                f"{base_url}/api/answerly/v1/question",
                params={"id": question.id},
                headers={"token": admin_token, "username": admin_username},
            )
            if res.json()["code"] != "0":
                print("删除失败")
                print(res.text)
                sys.exit()
            else:
                print(f"删除问题 {question.id} 成功")
