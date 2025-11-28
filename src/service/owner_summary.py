from fastapi import HTTPException
import json
from src.core.config import settings
from src.utils.prompts import Prompt
from src.utils.constants import ResponseMessage
from src.utils.groq_client import client


async def generate_summary(context):
    try:
        ai_model = settings.MODEL1

        if context != "No review given":
            review_data = [{"feedback": r.feedback or "No feedback provided"}
                        for r in context]
        else:
            review_data = context

        system_prompt = Prompt.OWNER_PROMPT.format(DATA=review_data)
            
        user_input_content = "Summarize the user's feedback about the given restaurant and give suggestion."

        response = client.chat.completions.create(
            messages=[{"role": "system", "content": system_prompt},
                      {"role": "user", "content": user_input_content}],
            model=ai_model,
            temperature=0.5
        )

        result = json.loads(response.choices[0].message.content)

        return result
    
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"{e}: Invalid JSON format in the file.")
    except HTTPException as e:
         raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        