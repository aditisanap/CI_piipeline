from langchain.chat_models import init_chat_model
import os
os.environ['GOOGLE_API_KEY']="AIzaSyAz-O-Sqcj_Q67TB4W1A5WCW4tho5ZAmPE"
model = init_chat_model("google_genai:gemini-2.5-flash-lite")
prompt_A = "Suggest a unique name for a white cat"
prompt_B="give me one creative cat name for a white colored kitten"
response_A=model.invoke(prompt_A).content
response_B=model.invoke(prompt_B).content
print(f"Response A: {response_A}")
print("\n\n\n")
print(f"Response B: {response_B}")