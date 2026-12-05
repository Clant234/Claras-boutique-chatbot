from flask import Flask, request, jsonify, render_template_string
import os

app = Flask(__name__)

try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    HAS_OPENAI = True
except:
    HAS_OPENAI = False

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clara's Boutique</title>
<style>
body{font-family:Arial;background:#fff0f5;margin:0;padding:20px}
.box{max-width:500px;margin:auto;background:white;padding:20px;border-radius:15px;box-shadow:0 0 10px #ddd}
h2{text-align:center;color:#d63384}
#chat{height:300px;overflow-y:auto;border:1px solid #ddd;padding:10px;border-radius:10px;margin-bottom:10px}
.msg{margin:8px 0;padding:10px;border-radius:10px}
.user{background:#d63384;color:white;text-align:right}
.bot{background:#f1f1f1}
input{width:75%;padding:10px;border-radius:10px;border:1px solid #ddd}
button{width:20%;padding:10px;border-radius:10px;background:#d63384;color:white;border:none}
</style>
</head>
<body>
<div class="box">
<h2>💖 Clara's Boutique</h2>
<p style="text-align:center">Hi! Ask me about prices, sizes & delivery 👗</p>
<div id="chat"><div class="msg bot">Hello! Welcome to Clara's Boutique! How can I help you today?</div></div>
<input id="inp" placeholder="Type your message...">
<button onclick="send()">Send</button>
</div>
<script>
async function send(){
  let inp=document.getElementById('inp');
  let text=inp.value; if(!text) return;
  let chat=document.getElementById('chat');
  chat.innerHTML+='<div class="msg user">'+text+'</div>';
  inp.value='';
  let res=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:text})});
  let data=await res.json();
  chat.innerHTML+='<div class="msg bot">'+data.reply+'</div>';
  chat.scrollTop=chat.scrollHeight;
}
</script>
</body>
</html>
"""

def local_reply(msg):
    m = msg.lower()
    if "top" in m or "price" in m or "cost" in m or "how much" in m:
        return "Our tops are $15 and shorts are $18. And FREE delivery on orders over $50! Which one would you like? 💖"
    if "short" in m:
        return "Our shorts are $18, in Red, Black, White, Pink, Blue, Green. Which color do you like?"
    if "deliver" in m or "lagos" in m or "shipping" in m or "delivery" in m:
        return "Yes! Delivery: Lagos 1-2 days, Nationwide 2-4 days. And FREE delivery on orders over $50!"
    if "size" in m or "sizes" in m:
        return "We have sizes XS, S, M, L, XL. Which style are you interested in?"
    if "color" in m or "colour" in m:
        return "We have Red, Black, White, Pink, Blue, Green. Which is your favourite?"
    if "pay" in m or "payment" in m:
        return "We accept Bank Transfer, Card, and Pay on Delivery in Lagos."
    if "open" in m or "hour" in m or "close" in m:
        return "We are open Mon-Sat, 9am - 8pm. You can order anytime here!"
    if "hi" in m or "hello" in m or "hey" in m:
        return "Hello! Welcome to Clara's Boutique 💖 Ask me about prices, sizes or delivery!"
    return "Thanks for asking! At Clara's Boutique, tops are $15, shorts $18. FREE delivery over $50. Delivery Lagos 1-2 days. What would you like to order?"

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message", "")
    if HAS_OPENAI:
        try:
            r = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are Clara, friendly assistant for Clara's Boutique. Tops $15, Shorts $18, Free delivery over $50, Delivery Lagos 1-2 days, Nationwide 2-4 days, Sizes XS,S,M,L,XL, Colors Red,Black,White,Pink,Blue,Green, Payment Bank transfer, Card, Pay on Delivery in Lagos. Be friendly and short."},
                    {"role": "user", "content": msg}
                ]
            )
            return jsonify({"reply": r.choices[0].message.content})
        except:
            pass
    return jsonify({"reply": local_reply(msg)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
