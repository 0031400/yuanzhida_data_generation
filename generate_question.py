import openai
from clear_data import get_subjects
import json
from pydantic import BaseModel


class Comment(BaseModel):
    title: str
    content: str


class Question(BaseModel):
    title: str
    content: str


class Response(BaseModel):
    question: Question
    comments: list[Comment]


with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
openai_base_url = config["openai_base_url"]
openai_api_key = config["openai_api_key"]
base_url = config["base_url"]
subjects = get_subjects(base_url)
client = openai.OpenAI(base_url=openai_base_url, api_key=openai_api_key)
record = []
for j in range(len(subjects)):
    subject = subjects[j]
    record.append({"id": subject.id, "name": subject.name, "questions": []})
    for i in range(5):
        response = client.responses.parse(
            model="gpt-5.2",
            input=[
                {
                    "role": "system",
                    "content": "You are a smart, helpful, and rigorous AI assistant.",
                },
                {
                    "role": "user",
                    "content": f"This is a Q&A mini-program for computer science university students.Please generate one questions on the subject of {subject.name}, and generate five valid solutions. Use Chinese and plain text throughout, do not use Markdown format or mathematical formulas; if you encounter mathematical formulas, it's best to express them in Chinese",
                },
            ],
            text_format=Response,
        )
        data: Response = response.output_parsed
        print(data)
        record[j]["questions"].append(
            {
                "title": data.question.title,
                "content": data.question.content,
                "comments": [],
            }
        )
        for comment in data.comments:
            record[j]["questions"][i]["comments"].append(
                {"title": comment.title, "content": comment.content}
            )
print(record)
txt = json.dumps(record)
print(txt)
with open("record.json", "w", encoding="utf-8") as f:
    f.write(txt)
