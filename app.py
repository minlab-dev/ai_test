import ollama

prompt = open("./prompt.txt", "r").read(1000)

msgData = [
  {
    "role": "system",
    "content": prompt
  },
]


while True:
  user = input("AI한테 메시지 보내기: ")

  msgData.append(
    {
      "role": "user",
      "content": user
    }
  )
  response = ollama.chat(model="gemma3:4b-it-q4_K_M", messages=msgData)
  print(response['message']['content'])

  msgData.append(
    {
      "role": "assistant",
      "content": response
    }
  )


