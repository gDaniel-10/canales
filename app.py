# -*- coding: utf-8 -*-
from flask import Flask, Response, send_from_directory, jsonify
import requests
import time
import json

app = Flask(__name__)

STREAMS = [
{"nombre": "VTV Plus", "url": "https://la14hd.com/vivo/canales.php?stream=vtvplus", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT2DZOHIublQllnhQ5ioGN5Nx5Kw4LXvnXrH6XOcgMCefxSt858GdNrW5bYvSMxqTEySRQ&usqp=CAU", "status": "unknown"},


    {"nombre": "Gol TV", "url": "https://streamtpmedia.com/global1.php?stream=goltv", "logo": "https://yt3.googleusercontent.com/Roq-DaIatzXhauou4kr0mfHplO0eyPwiy1pFZwJdJOUptWLnN2p7YV7_vVYDNsZPjAAsNcFybA=s900-c-k-c0x00ffffff-no-rj", "status": "unknown"},
	
	{"nombre": "Gol TV Peru", "url": "https://streamtpmedia.com/global1.php?stream=golperu", "logo": "https://yt3.googleusercontent.com/Roq-DaIatzXhauou4kr0mfHplO0eyPwiy1pFZwJdJOUptWLnN2p7YV7_vVYDNsZPjAAsNcFybA=s900-c-k-c0x00ffffff-no-rj", "status": "unknown"},
	
	{"nombre": "Dsports", "url": "https://streamtpmedia.com/global1.php?stream=dsports", "logo": "https://yt3.googleusercontent.com/STQw5eL5UEmA9XnnFslBoZBnxjjjUdVAN4WIk56ReP2mvk8fFhIoK60WQXglaM1ZQ240gmeXZw=s900-c-k-c0x00ffffff-no-rj", "status": "unknown"},
	
	{"nombre": "TyC Sports", "url": "https://streamtpmedia.com/global1.php?stream=tycsports", "logo": "https://play-lh.googleusercontent.com/lMZ8IE19zdpnlDuZSPtapCYDBDwOGXlovEMsZHXClDzl0m_MHuMM1Hsdo-oohnFW3Q", "status": "unknown"},
	{"nombre": "TNT Sports", "url": "https://streamtpmedia.com/global1.php?stream=tntsports", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQYXSDwn6wCLfVXPwXevWpRm4aYgYBHlz-WlQ&s", "status": "unknown"},
	
	{"nombre": "Fox Sport 1", "url": "https://streamtpmedia.com/global1.php?stream=fox1ar", "logo": "https://yt3.googleusercontent.com/T_fgSRpdtEYeRFkk-B4vlR6JV25iIG_EsdYzZ99Rw8pq1REcqE2txdg43pVDI_HgDZSjEPYHYA=s900-c-k-c0x00ffffff-no-rj", "status": "unknown"},
	{"nombre": "Fox Sport 2", "url": "https://streamtpmedia.com/global1.php?stream=fox2ar", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/be/Fox_Sports_2_Argentina_2023.svg/1200px-Fox_Spots_2_Argentina_2023.svg.png", "status": "unknown"},
	{"nombre": "Fox Sport 3", "url": "https://streamtpmedia.com/global1.php?stream=fox3ar", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQYF_zoZNYSnZIsknIh4ovQU9eYgppSt556oQ&s", "status": "unknown"},
	{"nombre": "Fox Sport Premium", "url": "https://streamtpmedia.com/global1.php?stream=foxsportspremium", "logo": "https://upload.wikimedia.org/wikipedia/commons/f/f2/Fox_Sports_Premium_%28Argentina%29_-_2018_logo.png", "status": "unknown"},
	
	{"nombre": "Sport TV Brasil", "url": "https://streamtpmedia.com/global1.php?stream=sporttvbr1", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSqV7fr8OusCGI34VGBGa8_hZf-JWKnfGUd5A&s", "status": "unknown"},
	
    {"nombre": "Espn", "url": "https://streamtpmedia.com/global1.php?stream=espn", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 2", "url": "https://streamtpmedia.com/global1.php?stream=espn2", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 3", "url": "https://streamtpmedia.com/global1.php?stream=espn3", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 4", "url": "https://streamtpmedia.com/global1.php?stream=espn4", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 5", "url": "https://streamtpmedia.com/global1.php?stream=espn5", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 6", "url": "https://streamtpmedia.com/global1.php?stream=espn6", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 7", "url": "https://streamtpmedia.com/global1.php?stream=espn7", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 8", "url": "https://streamtpmedia.com/global1.php?stream=espn8", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 9", "url": "https://streamtpmedia.com/global1.php?stream=espn9", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	{"nombre": "Espn 10", "url": "https://streamtpmedia.com/global1.php?stream=espn10", "logo": "https://i.pinimg.com/736x/19/e6/00/19e60024fb585567a1bf040bf113ca05.jpg", "status": "unknown"},
	
	
    {"nombre": "Disney 1", "url": "https://streamtpmedia.com/global1.php?stream=disney1", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 2", "url": "https://streamtpmedia.com/global1.php?stream=disney2", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 3", "url": "https://streamtpmedia.com/global1.php?stream=disney3", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 4", "url": "https://streamtpmedia.com/global1.php?stream=disney4", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 5", "url": "https://streamtpmedia.com/global1.php?stream=disney5", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 6", "url": "https://streamtpmedia.com/global1.php?stream=disney6", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 7", "url": "https://streamtpmedia.com/global1.php?stream=disney7", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 8", "url": "https://streamtpmedia.com/global1.php?stream=disney8", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 9", "url": "https://streamtpmedia.com/global1.php?stream=disney9", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 10", "url": "https://streamtpmedia.com/global1.php?stream=disney10", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 11", "url": "https://streamtpmedia.com/global1.php?stream=disney11", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 12", "url": "https://streamtpmedia.com/global1.php?stream=disney12", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	{"nombre": "Disney 13", "url": "https://streamtpmedia.com/global1.php?stream=disney13", "logo": "https://pbs.twimg.com/profile_images/1809249501590536192/5mDegwMB_400x400.jpg", "status": "unknown"},
	
	{"nombre": "Usa Network", "url": "https://streamtpmedia.com/global1.php?stream=usa_network", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTI_wpv17e5oNa-YG3J5lVxWLDNy3pZ1vLwXQ&s", "status": "unknown"},
	
	{"nombre": "Paramount 1", "url": "https://streamtpmedia.com/global1.php?stream=paramount1", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	{"nombre": "Paramount 2", "url": "https://streamtpmedia.com/global1.php?stream=paramount2", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	{"nombre": "Paramount 3", "url": "https://streamtpmedia.com/global1.php?stream=paramount3", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	{"nombre": "Paramount 4", "url": "https://streamtpmedia.com/global1.php?stream=paramount4", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	{"nombre": "Paramount 5", "url": "https://streamtpmedia.com/global1.php?stream=paramount5", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	{"nombre": "Paramount 6", "url": "https://streamtpmedia.com/global1.php?stream=paramount6", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	{"nombre": "Paramount 7", "url": "https://streamtpmedia.com/global1.php?stream=paramount7", "logo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAndqZOOBQqqQ6S3MLdEadUfnVC95bvhiU8Q&s", "status": "unknown"},
	
	
	{"nombre": "Eventos 7", "url":"https://streamtpmedia.com/global1.php?stream=eventos7","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	{"nombre": "Eventos 1", "url":"https://streamtpmedia.com/global1.php?stream=eventos1","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	{"nombre": "Eventos 2", "url":"https://streamtpmedia.com/global1.php?stream=eventos2","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	{"nombre": "Eventos 3", "url":"https://streamtpmedia.com/global1.php?stream=eventos3","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	{"nombre": "Eventos 4", "url":"https://streamtpmedia.com/global1.php?stream=eventos4","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	{"nombre": "Eventos 5", "url":"https://streamtpmedia.com/global1.php?stream=eventos5","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	{"nombre": "Eventos 6", "url":"https://streamtpmedia.com/global1.php?stream=eventos6","logo":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdqwc7aedj0zsYOZGZVhrLQFruSp3et8soMTwheUOcatooJbrZ1wqRsfbH14RXnToxrK0&usqp=CAU", "status": "unknown"},
	
	
	
	{"nombre": "MLS 1", "url": "https://streamtpmedia.com/global1.php?stream=mls1es", "logo": "https://upload.wikimedia.org/wikipedia/commons/7/76/MLS_crest_logo_RGB_gradient.svg", "status": "unknown"},
	
	
	
]

def check_stream_status(url):
    """Devuelve 'active' si la URL responde con 200, 'inactive' si no."""
    try:
        resp = requests.get(url, timeout=5)
        return "active" if resp.status_code == 200 else "inactive"
    except:
        return "inactive"

@app.route("/api/canales")
def canales_stream():
    """Devuelve JSON con el estado de todos los canales."""
    result = []
    for s in STREAMS:
        status = check_stream_status(s["url"])
        result.append({
            "nombre": s["nombre"],
            "url": s["url"],
            "logo": s["logo"],
            "status": status
        })
    return jsonify(result)

@app.route("/")
def index():
    return send_from_directory('.', "deportes.html")  # asegúrate de tener deportes.html en la misma carpeta

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)  # Render usa 10000 por defecto