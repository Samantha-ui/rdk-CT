import webview
import json
import requests

# 你的 API 密钥
API_KEY = "Dsk1fVdLndAYVFcHo2iC4DDX"
SECRET_KEY = "QvyYG3YjCDbduD8K3L2yRekHOwRS2SQU"

# 获取 access token 的方法
def get_access_token():
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {"grant_type": "client_credentials", "client_id": API_KEY, "client_secret": SECRET_KEY}
    return str(requests.post(url, params=params).json().get("access_token"))

# 调用大模型 API 的方法
def call_ai_model(prompt):
    url = "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/eb-instant?access_token=" + get_access_token()

    payload = json.dumps({
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    })
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.post(url, headers=headers, data=payload)
    return eval(response.text.replace('false', '"false"'))['result']

# 定义与前端交互的类
class API:
    def send_prompt(self, prompt):
        # 调用大模型并返回结果
        result = call_ai_model(prompt)
        return result

# 创建 pywebview 窗口
if __name__ == '__main__':
    api = API()
    # 创建一个窗口，加载 HTML 文件
    window = webview.create_window('AI 对话', '备用.html', js_api=api)
    webview.start()
