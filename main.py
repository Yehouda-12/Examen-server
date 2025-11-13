from fastapi import FastAPI,HTTPException
import uvicorn
import math

app = FastAPI()

@app.get('/test')
def test():
    return { "msg": "hi from test"}

@app.get('/test/{name}')
def name_test(name:str):
    with open("names.txt",'a') as f:
        f.write(f'\n{name}')
    return { "msg":"saved user"}

def encrypt_caesar(text:str,offset:int):
    result = ""
    for i in range(len(text)):
        char = text[i] 
        if (char.isupper()):
            result += chr((ord(char) + offset-65) % 26 + 65)       
        else:
            result += chr((ord(char) + offset - 97) % 26 + 97)
    return result

def decryp_caesar(text:str,offset:int):
    result = ""
    for i in range(len(text)):
        char = text[i] 
        if (char.isupper()):
            result += chr((ord(char) - offset-65) % 26 + 65)       
        else:
            result += chr((ord(char) - offset - 97) % 26 + 97)
    return result

@app.post('/caesar')
def post_caesar(texte :dict ):
    if texte['mode'] == 'encrypt':
        result = encrypt_caesar(texte['text'],texte['offset'])
        return {"encrypted_text": result}
    else:
        result = decryp_caesar(texte['text'],texte['offset'])
        return {"decrypted_text": result}



def fence_encrypt(text:str):
    a = text.split()
    b = ''.join(a)
    r1 = ''
    r2 = ''
    for i,char in enumerate(b):
      
        if i % 2 == 0:
            r1 += char
        else:
            r2 += char
    result = r1+r2
    return result 


@app.get('/fence/encrypt')
def get_fence(text:str):
    return {"encrypted_text":fence_encrypt(text)}

def decrypt_fence(text:str):
    num = len(text)
    middle = math.ceil(num/2)
    r1 = text[:middle]
    r2 = text[middle:]
    result = ''
    for i in range(len(r1)):
        if i < len(r2):
            result+= r1[i]+r2[i]
        else:
            result += r1[i]
    return result   
@app.post('/fence/decrypt')
def post_decrypt_fence(text:dict):
    for_decrypt = text['text']
    return {"decrypted":decrypt_fence(for_decrypt)}
