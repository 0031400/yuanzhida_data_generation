import json
import requests
import time
import sys


class Comment:
    title: str
    content: str


class Question:
    title: str
    content: str


class Response:
    question: Question
    comments: list[Comment]


with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
admin_username = config["admin"]["username"]
admin_token = config["admin"]["token"]
base_url = config["base_url"]
with open("record.json", "r", encoding="utf-8") as f:
    data: list[Response] = json.load(f)
if len(sys.argv) == 1:
    sys.exit()
elif sys.argv[1] == "question":
    for subject_data in data:
        for question_data in subject_data["questions"]:
            time.sleep(0.3)
            req_data = {
                "title": question_data["title"],
                "content": question_data["content"],
                "categoryId": subject_data["id"],
                "images": "",
            }
            res = requests.post(
                f"{base_url}/api/answerly/v1/question",
                json=req_data,
                headers={"token": admin_token, "username": admin_username},
            )
            if res.json()["code"] != "0":
                print("增加问题失败")
                print(res.text)
                sys.exit()
            else:
                print(f"增加问题成功")
elif sys.argv[1] == "comment":
    for subject_data in data:
        time.sleep(0.3)
        res = requests.get(
            f"{base_url}/api/answerly/v1/question/page",
            params={
                "categoryId": subject_data["id"],
                "current": 1,
                "size": 10,
                "solvedFlag": 2,
            },
        )
        records = res.json()["data"]["records"]
        for question_data in subject_data["questions"]:
            for record in records:
                if record["title"] == question_data["title"]:
                    for comment in question_data["comments"]:
                        time.sleep(0.3)
                        res = requests.post(
                            f"{base_url}/api/answerly/v1/comment",
                            json={
                                "questionId": record["id"],
                                "parentCommentId": 0,
                                "topCommentId": 0,
                                "content": comment["content"],
                                "images": "",
                            },
                            headers={"token": admin_token, "username": admin_username},
                        )
                        if res.json()["code"] != "0":
                            print(f"增加回答失败，问题{record['id']}")
                            print(res.text)
                            sys.exit()
                        else:
                            print(f"增加回答成功，问题{record['id']}")
