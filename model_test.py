# ATTEMPT 2
# from ollama import chat

# response = chat(
#     model='glm-ocr',
#     messages=[{'role': 'user', 'content': "Extract name of store and total cost", "images": ["./Receipts/receipt.jpeg"]}],
# )

# print(repsonse["message"]["content"])

# ATTEMPT 1
# from ollama import chat

# response = chat(
#     model='granite3.2-vision:2b',
#     messages=[{'role': 'user', 'content': 'Hello!'}],
# )
# print(response.message.content)




import easyocr
reader = easyocr.Reader(['en'])
result = reader.readtext("./Receipts/receipt.jpeg")
text=""
for item in result:
    text+=item[1]+"\n"

print(text)
# ATTEMPT 3
from ollama import chat

response = chat(
    model='llama3.2',
    messages=[{'role': 'user', 'content': f"You are receipt parser, extract name of store and total cost and transaction date and time from {text} and convert to json"}],
)
print(response.message.content)