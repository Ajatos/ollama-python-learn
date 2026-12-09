from ollama import chat
from ollama import ChatResponse
response: ChatResponse = chat(
    model='gemma4:12b',
    messages=[
        {
            'role': 'user',
            'content': '너와 STT TTS를 rtx4060에서 돌릴 수 있는 방법이 뭘까?', #나도 3090 살래ㅐㅐㅐ
        },
    ],
)

print(response.message.content)