# Link de download de um vídeo do Vimeo
# ---------------------------------------------------------------------------
# Objetivo : extrair, do dicionário no formato devolvido pela API do Vimeo, o
#            link de download do vídeo na qualidade original (source). Os dados
#            são a cópia local do exercício, reduzida aos campos necessários,
#            com links fictícios; nenhuma requisição é feita.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o link de download fictício definido no código.
# Exemplo  : Saída:
#            https://example.com/videos/source.mp4

video = {
    "uri": "/videos/465407533",
    "name": "15 Atalhos no Excel para Ficar Mais Produtivo",
    "download": [
        {
            "quality": "source",
            "public_name": "Original",
            "link": "https://example.com/videos/source.mp4",
        },
        {
            "quality": "hd",
            "public_name": "HD 1080p",
            "link": "https://example.com/videos/hd-1080p.mp4",
        },
        {
            "quality": "sd",
            "public_name": "SD 540p",
            "link": "https://example.com/videos/sd-540p.mp4",
        },
        {
            "quality": "sd",
            "public_name": "SD 240p",
            "link": "https://example.com/videos/sd-240p.mp4",
        },
        {
            "quality": "sd",
            "public_name": "SD 360p",
            "link": "https://example.com/videos/sd-360p.mp4",
        },
    ],
}

for arquivo in video["download"]:
    if arquivo["quality"] == "source":
        print(arquivo["link"])
