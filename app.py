from flask import Flask, request, jsonify, render_template_string
import os
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are Clara, the friendly assistant for Clara's Boutique, a fashion boutique in Lagos.

About Clara's Boutique:
- Tops: $15
- Shorts: $15
- Free Delivery on orders over $50
- Delivery: Lagos 1-2 days, Nationwide 2-4 days
- Sizes: XS, S, M, L, XL
- Colors: Red, Black, White, Pink, Blue, Green
- Payment: Bank transfer, Card, Pay on Delivery in Lagos
- Hours: Mon-Sat 9am - 8pm, Sun 12pm - 6pm
- Orders: DM us or order on the website, we confirm via WhatsApp

Be warm, helpful, and short. Always try to help them buy. If asked about price, sizes, delivery, order, payment, hours, colors - answer from above. If you don't know, say you'll check with Clara.
"""

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clara's Boutique</title>
<style>
body { font-family: sans-serif; background: #fff0f5; margin:0; padding:20px; }
.box { max-width: 500px; margin: auto; background: white; border-radius: 15px; padding: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.1); }
h1 { text-align:center; color: #e91e63; }
#chat { height: 300px; overflow-y: auto; border: 1px solid #eee; padding: 10px; border-radius: 10px; margin-bottom: 10px; }
.msg { margin: 8px 0; padding: 8px 12px; border-radius: 10px; }
.user { background: #fce4ec; text-align: right; }
.bot { background: #f5f5f5; }
input { width: 75%; padding: 10px; border-radius: 20px; border: 1px solid #ddd; }
button { padding: 10px 18px; border-radius: 20px; border: none; background: #e91e63; color: white; }
.hint { text-align:center; color:#888; font-size:13px; }
</style>
</head>
<body>
<div class="box">
<h1>💖 Clara's Boutique</h1>
<p class="hint">Tops $15 | Shorts $15 | Free Delivery over $50<br>Try: price / sizes / delivery / order / payment / hours / colors</p>
<div id="chat"><div class="msg bot">Hi! Welcome to Clara's Boutique 💖 How can I help you today?</div></div>
<input id="inp" placeholder="Ask me anything...">
<button onclick="send()">Send</button>
</div>
<script>
async function send(){
  let inp = document.getElementById('inp');
  let txt = inp.value; if(!txt) return;
  let chat = document.getElementById('chat');
  chat.innerHTML += '<div class="msg user">'+txt+'</div>';
  inp.value='';
  let r = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({message: txt})});
  let d = await r.json();
  chat.innerHTML += '<div class="msg bot">'+d.reply+'</div>';
  chat.scrollTop = chat.scrollHeight;
}
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_msg = data.get('message', '')
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_msg}
        ]
    )
    return jsonify({"reply": resp.choices[0].message.content})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
