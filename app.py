import os
from flask import Flask, request, redirect

app = Flask(__name__)

# CONFIGURACIÓN DE LA INTERFAZ MIMIPLAYER V3.9 PREMIUM
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MimiPlayer v3.9 Premium</title>
    <style>
        :root { --n: #bf00ff; --b: #050505; }
        body { background: var(--b); color: white; font-family: 'Segoe UI', sans-serif; margin: 0; overflow: hidden; height: 100vh; }
        
        /* EFECTO GOTA ZEN (ANTI-LAG) */
        .ripple {
            position: fixed; border: 2px solid var(--n); border-radius: 50%;
            background: rgba(191, 0, 255, 0.03); transform: scale(0);
            animation: ripple-effect 6s ease-out forwards; pointer-events: none; z-index: 1;
        }
        @keyframes ripple-effect {
            0% { transform: scale(0); opacity: 0.5; }
            100% { transform: scale(4); opacity: 0; }
        }

        .container { position: relative; padding: 20px; text-align: center; z-index: 10; display: flex; justify-content: center; align-items: center; height: 100vh; box-sizing: border-box; }
        .card { 
            background: rgba(0, 0, 0, 0.92); padding: 35px; border-radius: 40px; 
            max-width: 420px; width: 100%; border: 1px solid rgba(191, 0, 255, 0.3);
            box-shadow: 0 0 40px rgba(191, 0, 255, 0.15); backdrop-filter: blur(25px);
        }
        
        h1 { font-size: 32px; letter-spacing: 6px; text-shadow: 0 0 15px var(--n); margin: 0; font-weight: 900; }
        .ver { font-size: 10px; opacity: 0.6; margin-bottom: 30px; display: block; letter-spacing: 3px; color: var(--n); text-transform: uppercase; }
        
        input { width: 100%; padding: 18px; border-radius: 18px; border: 1px solid #222; background: #000; color: white; margin-bottom: 20px; outline: none; box-sizing: border-box; text-align: center; font-size: 16px; transition: 0.3s; }
        input:focus { border-color: var(--n); box-shadow: 0 0 10px rgba(191, 0, 255, 0.3); }
        
        .btn-play { 
            width: 100%; padding: 18px; border-radius: 18px; border: none; 
            background: var(--n); font-weight: bold; cursor: pointer; color: #000; 
            font-size: 18px; display: flex; align-items: center; justify-content: center; gap: 12px;
            box-shadow: 0 5px 20px rgba(191, 0, 255, 0.4); transition: 0.3s;
        }
        .btn-play:active { transform: scale(0.96); }

        .down-box { display: flex; justify-content: space-between; margin-top: 20px; gap: 12px; }
        .btn-d { 
            width: 48%; padding: 14px; background: #0f0f0f; color: white; 
            border: 1px solid #333; border-radius: 15px; font-size: 11px; font-weight: bold; cursor: pointer; transition: 0.3s;
        }
        .btn-d:hover { border-color: var(--n); background: rgba(191, 0, 255, 0.05); }

        video, audio { width: 100%; border-radius: 22px; margin-top: 25px; display: none; border: 1px solid #333; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>MIMIPLAYER</h1>
            <span class="ver">V 3.9 PREMIUM EDITION</span>
            
            <input id="I" type="text" placeholder="Buscar música o video...">
            
            <button class="btn-play" onclick="run()">BUSCAR ▶</button>
            
            <div class="down-box">
                <button class="btn-d" onclick="fastDown()">DESCARGAR MP3</button>
                <button class="btn-d" onclick="fastDown()">DESCARGAR MP4</button>
            </div>

            <video id="V" controls></video>
            <audio id="A" controls></audio>
        </div>
    </div>

    <script>
        function createDrop() {
            const drop = document.createElement('div');
            drop.className = 'ripple';
            const size = Math.random() * 100 + 70 + 'px';
            drop.style.width = drop.style.height = size;
            drop.style.left = Math.random() * window.innerWidth + 'px';
            drop.style.top = Math.random() * window.innerHeight + 'px';
            document.body.appendChild(drop);
            setTimeout(() => { drop.remove(); }, 6000);
        }
        setInterval(createDrop, 3500);

        function run() {
            let q = document.getElementById('I').value;
            if(!q) return;
            let v = document.getElementById('V');
            let a = document.getElementById('A');
            v.style.display = a.style.display = 'block';
            v.src = a.src = '/stream?url=' + encodeURIComponent(q);
            v.play();
        }

        function fastDown() {
            let q = document.getElementById('I').value;
            if(q) {
                window.open('https://9xbuddy.org/process?url=' + encodeURIComponent(q), '_blank');
            }
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return HTML_TEMPLATE

@app.route('/stream')
def stream():
    u = request.args.get('url')
    # Comando optimizado para obtener solo el link directo
    c = f'yt-dlp -g --default-search "ytsearch" --no-playlist -f "best" "{u}"'
    s = os.popen(c).read().strip()
    return redirect(s)

if __name__ == '__main__':
    # PORT dinámico para Render y local
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

