from flask import Flask, request, redirect
import os

app = Flask(__name__)
DOWNLOAD_PATH = "/sdcard/Download/"

@app.route('/')
def home():
    return '''
    <html>
    <head><meta name="viewport" content="width=device-width, initial-scale=1.0"></head>
    <body style="background:#121212; color:white; font-family:sans-serif; text-align:center; padding:20px;">
        <h1 style="color:#1DB954;">🎵 Mi Player Universal</h1>
        <input id="url" type="text" placeholder="Link de Spotify, YT o Nombre" 
               style="width:90%; padding:15px; border-radius:25px; border:none; margin-bottom:20px;">
        <br>
        <button onclick="accion('stream')" style="padding:12px; background:#1DB954; color:white; border-radius:10px; border:none; font-weight:bold; width:45%;">PLAY ONLINE</button>
        <br><br>
        <button onclick="accion('download_audio')" style="padding:10px; background:#333; color:white; border-radius:8px; border:none; width:40%;">MP3</button>
        <button onclick="accion('download_video')" style="padding:10px; background:#ff0000; color:white; border-radius:8px; border:none; width:40%;">VIDEO</button>
        <br><br>
        <div id="status" style="color:#1DB954;"></div>
        <audio id="audioPlayer" controls style="width:90%; margin-top:20px;"></audio>
        
        <script>
            function accion(tipo) {
                const url = document.getElementById('url').value;
                if(!url) return alert("Pega un link primero");
                const status = document.getElementById('status');
                
                if(tipo === 'stream') {
                    status.innerText = "Buscando audio...";
                    document.getElementById('audioPlayer').src = "/stream?url=" + encodeURIComponent(url);
                    document.getElementById('audioPlayer').play();
                } else {
                    status.innerText = "Descargando... revisa Termux.";
                    window.location.href = "/" + tipo + "?url=" + encodeURIComponent(url);
                }
            }
        </script>
    </body>
    </html>
    '''

@app.route('/stream')
def stream():
    url = request.args.get('url')
    # Si contiene 'spotify', forzamos la búsqueda por nombre en YouTube
    if "spotify" in url.lower():
        cmd = f'yt-dlp -g --default-search "ytsearch" -f "bestaudio/best" "{url}"'
    else:
        cmd = f'yt-dlp -g --default-search "ytsearch" -f "bestaudio/best" "{url}"'
    
    stream_url = os.popen(cmd).read().strip()
    return redirect(stream_url)

@app.route('/download_audio')
def download_audio():
    url = request.args.get('url')
    os.system(f'yt-dlp --default-search "ytsearch" -x --audio-format mp3 -o "{DOWNLOAD_PATH}%(title)s.%(ext)s" "{url}"')
    return "MP3 Guardado en Descargas"

@app.route('/download_video')
def download_video():
    url = request.args.get('url')
    os.system(f'yt-dlp --default-search "ytsearch" -f "mp4" -o "{DOWNLOAD_PATH}%(title)s.%(ext)s" "{url}"')
    return "Video Guardado en Descargas"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

