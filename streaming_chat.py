from ollama import chat
stream = chat(
  model='gemma4:12b',
  messages=[
    {
      'role':'user',
      'content': '' #여따가 보낼거 쓰면됨
    },
  ],
  stream=True,
  think=False,
)