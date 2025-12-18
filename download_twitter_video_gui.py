import yt_dlp
import json
import os
import tkinter as tk
from tkinter import messagebox

def carregar_config():
    try:
        with open('config.json', 'r', encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        messagebox.showerror("Erro", "Arquivo de configuração 'config.json' não encontrado.")
        return None

def baixar_video_yt_dlp(url, nome_arquivo='video_baixado'):
    config = carregar_config()
    
    if not config:
        return
    
    pasta_destino = config.get('download_path')
    
    if not pasta_destino:
        messagebox.showerror("Erro", "Caminho de download não especificado no arquivo de configuração.")
        return
    
    # Cria a pasta se não existir
    os.makedirs(pasta_destino, exist_ok=True)
    
    # Opções do yt-dlp
    opcoes = {
        'outtmpl': os.path.join(pasta_destino, f'{nome_arquivo}.%(ext)s'),
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': False,
        'no_warnings': True,
        'restrictfilenames': True,
    }

    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            print(f"Tentando baixar o vídeo de: {url}")
            info_dict = ydl.extract_info(url, download=True)
            
            # Nome final do arquivo
            filename_template = ydl.prepare_filename(info_dict)
            final_filename = os.path.splitext(filename_template)[0] + ".mp4"
            nome_completo = os.path.join(pasta_destino, os.path.basename(final_filename))
            
            messagebox.showinfo("Sucesso", f"✅ Download concluído!\nSalvo em:\n{nome_completo}")

    except Exception as e:
        messagebox.showerror("Erro", f"❌ Erro no download:\n{e}\n\nVerifique o link ou sua conexão.")

def iniciar_download():
    link = entry_link.get().strip()
    nome = entry_nome.get().strip()
    
    if not nome:
        nome = "video_baixado"
    
    if not link:
        messagebox.showwarning("Aviso", "Por favor, cole um link válido!")
        return
    
    baixar_video_yt_dlp(link, nome)

# ===== Interface Gráfica =====
root = tk.Tk()
root.title("Baixador de Vídeos do Twitter/X")
root.geometry("500x200")
root.resizable(False, False)

tk.Label(root, text="Cole o link do tweet/vídeo:", font=("Arial", 10)).pack(pady=10)
entry_link = tk.Entry(root, width=60)
entry_link.pack(pady=5)

tk.Label(root, text="Nome do arquivo (opcional):", font=("Arial", 10)).pack(pady=10)
entry_nome = tk.Entry(root, width=60)
entry_nome.pack(pady=5)

tk.Button(root, text="Baixar Vídeo", font=("Arial", 12, "bold"), bg="#1DA1F2", fg="white", command=iniciar_download).pack(pady=15)

root.mainloop()