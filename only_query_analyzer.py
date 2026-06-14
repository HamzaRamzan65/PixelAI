from openai import OpenAI
from prompts import PROMPTS
from dotenv import load_dotenv
import os
import json
load_dotenv()


class OnlyQueryAnalyzer:

    def __init__(self):
        api_key = os.getenv("OPENAI_KEY")
        self.client = OpenAI(api_key=api_key)

    def QueryAnalyzer(self, input):

        try:

            completion = self.client.chat.completions.create(
                model=os.getenv("GPT_MODEL"),
                messages=[
                    {"role": "system", "content": PROMPTS.only_query_analyzer},
                    {"role": "user", "content": f"Query: {input}"}
                ]
            )

            print(completion.choices[0].message.content)
            return json.loads(completion.choices[0].message.content)
        
        except Exception as e:
            return str(e)



input = "create an woman image having brush"

analyzer = OnlyQueryAnalyzer()
output = analyzer.QueryAnalyzer(input)