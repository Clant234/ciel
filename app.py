from flask import Flask, request, jsonify, render_template_string
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("LLM_API_KEY"), base_url=os.getenv("LLM_BASE_URL"))
MODEL = os.getenv("LLM_MODEL")

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head><title>Ciel - AI Assistant</title>
<style>
body{font-family:sans-serif;max-width:600px;margin:40px auto;padding:20px;background:#f5f5f5}
h1{text-align:center} #chat{background:white;padding:15px;border-radius:10px;min-height:300px}
.msg{margin:10px 0;padding:10px;border-radius:8px} .user{background:#dbeafe;text-align:right} .bot{background:#e5e7eb}
input{width:75%;padding:10px} button{padding:10px 15px;background:black;color:white;border:none;border-radius:5px}
</style>
</head>
<body>
<h1>✨ Ciel</h1>
<p style="text-align:center">Ask me anything</p>
<div id="chat"></div><br>
<input id="q" placeholder="Type your question...">
<button onclick="send()">Send</button>
<script>
async function send(){
  let q=document.getElementById('q').value;
  if(!q) return;
  document.getElementById('chat').innerHTML += '<div class="msg user">'+q+'</div>';
  document.getElementById('q').value='';
  let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:q})});
  let d=await r.json();
  document.getElementById('chat').innerHTML += '<div class="msg bot">'+d.reply+'</div>';
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"system","content":"You are Ciel, a helpful friendly AI assistant."},
                  {"role":"user","content":user_msg}]
    )
    return jsonify({"reply": resp.choices[0].message.content})

    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
