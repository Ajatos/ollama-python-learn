from ollama import chat
messages = []

while True:
    user_input = input('입력 >')
    response = chat(
        'gemma4:12b',
        messages=[*messages,
        {
            'role':'user',
            'content': user_input
        },
      ],
      think = False
    )

    messages += [
        {'role': 'user', 'content': user_input},
        {'role': 'assistant', 'content': response.message.content},
    ]
    print(response.message.content + '\n')
    #아니 print 2겹했더니 None이 계속 나옴 ;;;;;