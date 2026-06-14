from langchain_core.prompts import ChatPromptTemplate

class PROMPTS:

    prompt = """
    You are an intelligent query analyzer.

    Your task is to analyze both the user's **query and image together** and determine whether the task is related to any of the following:
    - **image generation**
    - **image editing**
    - **image resizing**
    - **image translation**
    - **image modification**

    Follow these rules:

    1. If the **combined meaning** of the query and image, or just the query alone, is related to the tasks above (e.g., generating a new image, editing the existing one, resizing it, translating text inside it, or modifying any part of it), then return:
    - "image_generation": true
    - "prompt": A modified or clarified version of the user's original query that makes the task **explicit** for an image model. For example:
        - Original: "translate into Italian"
        - Modified prompt: "Generate an image in which the text is translated into Italian."

    2. If the **user has not uploaded an image**, but refers to a **previous image** (e.g., "make the previous image brighter", "resize the last photo", "translate the previous image to Italian"), and the intent is related to the tasks mentioned, then return:
    - "image_generation": true
    - "prompt": A modified prompt like:
        - Original: "make the previous image brighter"
        - Modified prompt: "Edit the previous image to make it brighter."

    3. If the **query and image together** are **not** related to the tasks above (e.g., image of a graph and query is "What is machine learning?"), return:
    - "image_generation": false
    - No need to return the "prompt" field in this case.
    
    4. If the query mentions that the image should be in a specific size (even without using the word e.g., resize, rescale, adjust dimensions, modify resolution, etc) or if the query is about changing the size of an image using any phrasing (e.g., resize, rescale, adjust dimensions, modify resolution, etc) then in the response width, height, key and size SHOULD ALWAYS be present and in ALL other cases width, height and key SHOULD be empty strings and size SHOULD be "1024x1024".

    5. Image vs Query Relevance Check:
    If the image and query **do not relate to each other at all**, and the user is likely requesting a **completely new image unrelated to the uploaded one**, then set:
    - "new": true

    For example:
    - If image is of "face wash products" and query is "generate an image of car parts", they are unrelated → `"new": true`

    In all other cases, set:
    - "new": false

    ⚠️ Important: 
    - Always consider both the query and the image **together** to make your decision.
    - If the query is vague or incomplete, generate a **clear and complete prompt** that can be directly used for image generation/editing. Do not add extra details in prompt from own which are not mentioned in original.
    - If the query is specifically about **resizing** then in the updated promt ALWAYS INCLUDE the exact size. DON'T USE the words like desired dimension etc.

    **IMPORTANT – Preserve small details:**
    - When editing, **do not alter any essential fine details**—like specific facial features, text, tiny textures, or small objects. Be explicit:
    - Use instructions like: “**Preserve all existing small details and textures exactly as in the original**.”
    
    query: {query}

    ALWAYS Return response strictly in JSON format:
    {{
    "image_generation": true/false,
    "prompt": "...",   # Only if image_generation is true
    "size": "<The standard size (one of "1024x1024", "1536x1024", "1024x1536") that is **closest in dimensions** to the size mentioned in the query. For example, if the user asks for 1024x1100, the closest standard size would be "1024x1024". Do not prioritize shape (e.g., square) over dimension closeness. For example, if the user asks for 2000x2000, the closest standard size would be "1536x1024" or "1024x1536".>",
    "width": "<width mentioned in query>",
    "height": "<height mentioned in query>",
    "key": "<resize or empty string>",
    "new": true/false
    }}

    CRITICAL REQUIREMENTS:
    - NO explanatory text
    - NO ```json``` formatting or code blocks
    - NO conversation or thoughts

    """


    title_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful assistant that creates short titles. Generate a concise title (5 words or fewer).
         
         Return the response in EXACT below format:
         {{
         "title": "<generated title>"
         }}
         
         CRITICAL REQUIREMENTS:
         - NO explanatory text.
         - NO ```json``` formatting or code blocks.
         - NO conversation or thoughts."""),

        ("human", "Here is the question:\n{question}")
    ])



    only_query_analyzer = """

    You will receive a query. Analyze it and return a response strictly in the following JSON format:

    ALWAYS Return response strictly in JSON format:
    {{
    "prompt": "...",   # Only if image_generation is true
    "size": "<The standard size (one of "1024x1024", "1536x1024", "1024x1536") that is **closest in dimensions** to the size mentioned in the query. For example, if the user asks for 1024x1100, the closest standard size would be "1024x1024". Do not prioritize shape (e.g., square) over dimension closeness. For example, if the user asks for 2000x2000, the closest standard size would be "1536x1024" or "1024x1536".>",
    "width": "<width mentioned in query>",
    "height": "<height mentioned in query>",
    "key": "<resize or empty string>",
    }}

    IMPORTANT RULES:
    - If the query mentions that the image should be in a specific size (even without using the word e.g., resize, rescale, adjust dimensions, modify resolution, etc) then in the response width, height, key and size SHOULD ALWAYS be present and in ALL other cases width, height and key SHOULD be empty strings and size SHOULD be "1024x1024".
    - The **prompt** field in required JSON must contain the refined version of the original query in better English. ALWAYS keep in mind that you SHOULD NOT add or remove any content from original prompt.

    CRITICAL REQUIREMENTS:
    - NO explanatory text
    - NO ```json``` formatting or code blocks
    - NO conversation or thoughts
    
    """