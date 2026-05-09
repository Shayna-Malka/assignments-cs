import gradio as gr
from ollama import chat

def generate_response(user_prompt):
  response = chat(
      model='granite4.1:3b',
      messages=[{'role': 'user', 'content': user_prompt}],
  )
  return response.message.content

llma = gr.Interface(  
  fn=generate_response,
  inputs=gr.Textbox(label='Prompt', lines=3),
  outputs=gr.Textbox(label="Response", lines =5),
  title="Chat with Chatbot!",
  )

llma.launch()












