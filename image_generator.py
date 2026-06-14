from openai import OpenAI
from prompts import PROMPTS
from dotenv import load_dotenv
import os
import json
import time
import base64

load_dotenv()

class ImageQueryProcessor:
    def __init__(self):
        api_key = os.getenv("OPENAI_KEY")
        self.client = OpenAI(api_key=api_key)



    def query_analyzer(self, user_input, image_url):

        try:

            prompt = PROMPTS.prompt.format(query=user_input)

            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url,
                            },
                        },
                    ],
                }],
            )

            print(response.choices[0].message.content)
            return json.loads(response.choices[0].message.content)
        
        except Exception as e:
            return str(e)


    def generate_image_with_scene(self, user_input, image_url, size, max_retries=5, wait_seconds=5):

        last_exception = None
          
        for attempt in range(max_retries):
            try: 
                print("yeayea")
                response = self.client.responses.create(
                    model=os.getenv("GPT_MODEL"),
                    input=[{
                        "role": "user",
                        "content": [
                            {"type": "input_text", "text": user_input},
                            {"type": "input_image", "image_url": image_url}
                        ]
                    }],
                    tools=[{
                        "type": "image_generation",
                        "quality": "high",
                        "size": size
                    }]
                )

                for output in response.output:
                    if output.type == "image_generation_call":
                        img_b64 = output.result
                        open("output.png", "wb").write(base64.b64decode(img_b64))
                        print("Output saved: output.png")
                        return output.result

            except Exception as e:
                last_exception = e
                print(f"Error: {str(e)}")
                time.sleep(wait_seconds)  
       
        print("Error: ", str(last_exception))
        return {
            "status": False,
            "message": "Image generation failed after all attempts.",
            "error": str(last_exception)
        }


    def new_image(self, user_input, size, max_retries=5, wait_seconds=5):

        last_exception = None
          
        for attempt in range(max_retries):
            try: 
                response = self.client.responses.create(
                    model=os.getenv("GPT_MODEL"),
                    input=user_input,
                    tools=[{"type": "image_generation",
                            "quality": "high",
                            "size": size}],
                )

                for output in response.output:
                    if output.type == "image_generation_call":
                        # img_b64 = output.result
                        # open("output.png", "wb").write(base64.b64decode(img_b64))
                        # print("Output saved: output.png")
                        return output.result

            except Exception as e:
                last_exception = e
                print(f"Error: {str(e)}")
                time.sleep(wait_seconds)  
       
        print("Error: ", str(last_exception))
        return {
            "status": False,
            "message": "Image generation failed after all attempts.",
            "error": str(last_exception)
        }

