import yt_dlp

url = input("Enter the URL of the video you want to download: ")

yt_dlp.YoutubeDL({
    "format": "best",
    "noplaylist": True,
}).download([url])