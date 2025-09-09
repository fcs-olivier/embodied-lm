
from openai import OpenAI
import time


class GPTFactory: 
    def __init__(self, model, openai_key=""):
        self.model = model
        self.conversation_history = []
        self.openai_key = openai_key
        self.TRY_TIME=6
    def set_key(self, openai_key):
        self.openai_key = openai_key
    def add_syst_prompt(self, syst_prompt):
        message = {"role":"system","content": syst_prompt}
        self.conversation_history.append(message)
    def add_user_prompt(self, user_prompt):
        message = {"role":"user","content":user_prompt}
        self.conversation_history.append(message)
    def remove_incorrect_prog(self):
        self.conversation_history.pop()
    def clear_conv(self):
        self.conversation_history = []

    def predict(self, **gpt_args):    
        for _ in range(self.TRY_TIME):
            if _ != 0:
                time.sleep(15)
            completion_content= chat_completion_request(self.openai_key, self.conversation_history, self.model, **gpt_args)
            # print("##### Conversation history")
            # for i, msg in enumerate(self.conversation_history):
            #     role = msg['role']
            #     content = msg['content'][:30].replace('\n', ' ')  # First 30 chars with newlines removed
            #     print(f"{i+1}. {role}: {content}...")
            
            try:
                self.conversation_history.append({"role": "assistant", "content": completion_content})
                return completion_content
            except BaseException as e:
                print(f"Parsing Exception: {repr(e)}. Try again.")
                if completion_content is not None:
                    print(f"OpenAI return: {completion_content}")


def chat_completion_request(key, messages, model, **args):
    client = OpenAI(api_key=key)
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=1024,
            frequency_penalty=0,
            presence_penalty=0,
            **args
        )
        #output_tokens = response.usage.completion_tokens
        #print(f"Number of tokens in the output: {output_tokens}")
        return response.choices[0].message.content
                   
    except Exception as e:
        print("Unable to generate ChatCompletion response")
        print(f"OpenAI calling Exception: {e}")
        return e
