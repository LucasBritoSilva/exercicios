# Link de download de um vídeo do Vimeo
# ---------------------------------------------------------------------------
# Objetivo : extrair, do dicionário devolvido pela API do Vimeo, o link de
#            download do vídeo na qualidade original (source). Os dados são a
#            cópia local do exercício, reduzida aos campos necessários; nenhuma
#            requisição é feita e o link já expirou.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o link de download.
# Exemplo  : Saída (resumo):
#            https://player.vimeo.com/play/2064518513?s=465407533_160204325 ...

video = {
    "uri": "/videos/465407533",
    "name": "15 Atalhos no Excel para Ficar Mais Produtivo",
    "download": [
        {
            "quality": "source",
            "public_name": "Original",
            "link": "https://player.vimeo.com/play/2064518513?s=465407533_1602043255_5f2f93dd00b66eba66d481f913383b4f&loc=external&context=Vimeo%5CController%5CApi%5CResources%5CUser%5CVideosController.&download=1&filename=15%2BAtalhos%2Bno%2BExcel%2Bpara%2BFicar%2BMais%2BProdutivosource.mp4",
        },
        {
            "quality": "hd",
            "public_name": "HD 1080p",
            "link": "https://player.vimeo.com/play/2064523157?s=465407533_1602043255_ab7b8353c59b5048032396ec5d95a276&loc=external&context=Vimeo%5CController%5CApi%5CResources%5CUser%5CVideosController.&download=1&filename=15%2BAtalhos%2Bno%2BExcel%2Bpara%2BFicar%2BMais%2BProdutivo175.mp4",
        },
        {
            "quality": "sd",
            "public_name": "SD 540p",
            "link": "https://player.vimeo.com/play/2064523153?s=465407533_1602043255_f5ac38009ec5c0a13b30600c631446a3&loc=external&context=Vimeo%5CController%5CApi%5CResources%5CUser%5CVideosController.&download=1&filename=15%2BAtalhos%2Bno%2BExcel%2Bpara%2BFicar%2BMais%2BProdutivo165.mp4",
        },
        {
            "quality": "sd",
            "public_name": "SD 240p",
            "link": "https://player.vimeo.com/play/2064522788?s=465407533_1602043255_16c69872e2c4e92cc949d0b772242959&loc=external&context=Vimeo%5CController%5CApi%5CResources%5CUser%5CVideosController.&download=1&filename=15%2BAtalhos%2Bno%2BExcel%2Bpara%2BFicar%2BMais%2BProdutivo139.mp4",
        },
        {
            "quality": "sd",
            "public_name": "SD 360p",
            "link": "https://player.vimeo.com/play/2064522787?s=465407533_1602043255_310b087e2fc8c5e1154ce7a33d10d60e&loc=external&context=Vimeo%5CController%5CApi%5CResources%5CUser%5CVideosController.&download=1&filename=15%2BAtalhos%2Bno%2BExcel%2Bpara%2BFicar%2BMais%2BProdutivo164.mp4",
        },
    ],
}

for arquivo in video["download"]:
    if arquivo["quality"] == "source":
        print(arquivo["link"])
