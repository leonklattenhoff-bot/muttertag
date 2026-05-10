import webbrowser
from pathlib import Path

html = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Alles Gute zum Muttertag ❤️</title>
<style>
    body {
        margin: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(135deg, #ffd6e7, #fff7c2);
        color: #4a2c3a;
        text-align: center;
        overflow-x: hidden;
    }
    .container {
        max-width: 900px;
        margin: 0 auto;
        padding: 60px 20px;
    }
    h1 {
        font-size: 3.5em;
        margin-bottom: 20px;
    }
    p {
        font-size: 1.5em;
        line-height: 1.7;
    }
    .cats {
        font-size: 4em;
        margin: 30px 0;
        animation: bounce 1.8s infinite;
    }
    .heart {
        position: fixed;
        top: -20px;
        font-size: 24px;
        animation: fall linear forwards;
        pointer-events: none;
    }
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-15px); }
    }
    @keyframes fall {
        to {
            transform: translateY(110vh) rotate(360deg);
            opacity: 0;
        }
    }
</style>
</head>
<body>
    <div class="container">
        <div class="cats">🐱 💖 🐱 💐 🐱</div>
        <h1>Alles Gute zum Muttertag!</h1>
        <p>
            Du bist die beste Mutter, die man nur haben kann. ❤️<br><br>
            Danke für deine Liebe, deine Geduld und alles, was du jeden Tag für uns tust.
            Du machst unser Leben so viel schöner und leichter.<br><br>
            Wir haben dich soo lieb! 🥰
        </p>
        <div class="cats">😺 🌸 😻 🌷 😸</div>
    </div>

<script>
function createHeart() {
    const heart = document.createElement('div');
    heart.className = 'heart';
    heart.textContent = Math.random() > 0.5 ? '❤️' : '💖';
    heart.style.left = Math.random() * 100 + 'vw';
    heart.style.animationDuration = (3 + Math.random() * 4) + 's';
    document.body.appendChild(heart);

    setTimeout(() => heart.remove(), 7000);
}

setInterval(createHeart, 250);
</script>
</body>
</html>
"""

path = Path("muttertag.html")
path.write_text(html, encoding="utf-8")
webbrowser.open(path.resolve().as_uri())

print("Die Datei 'muttertag.html' wurde erstellt und im Browser geöffnet.")