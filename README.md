# Twitter / X Video Downloader (GUI)

Aplicação simples em **Python** com interface gráfica (**Tkinter**) para baixar vídeos de tweets do Twitter/X utilizando a biblioteca **yt-dlp**.

O objetivo do projeto é apenas baixar os vídeos localmente, permitindo que o usuário importe os arquivos posteriormente para outras aplicações (como WhatsApp para criação de stickers, por exemplo).

---

## 📌 Funcionalidades

- Download de vídeos/GIFS diretamente de links do Twitter/X
- Interface gráfica simples e intuitiva
- Definição do diretório de download via arquivo de configuração (`config.json`)
- Suporte a nome personalizado do arquivo
- Criação automática da pasta de destino (se não existir)

---

## 🖥️ Interface

A aplicação utiliza **Tkinter**, a biblioteca gráfica padrão do Python, não sendo necessário instalar frameworks gráficos adicionais.

---

## 📁 Estrutura do Projeto

```tree
twitter-video-downloader/
├── download_twitter_video_gui.py
├── config.json         
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Configuração

Antes de executar o programa, é necessário criar um arquivo de configuração local na raiz do projeto, o `config.json`.

Crie um arquivo `config.json` com o seguinte formato:

```json
{
  "download_path": "C:\\Caminho\\Para\\Sua\\Pasta\\Salvar-Videos" 
  // Nota: Use barras duplas "\\" ou apenas uma barra "/" em caminhos do Windows no JSON.
}
```
## 📦 Dependências

O projeto requer **Python 3.10+** e a seguinte biblioteca:

* yt-dlp

**Instale as Dependências:**
    ```
    pip install -r requirements.txt
    ```

*Obs.:* `tkinter`, `os`, `json` fazem parte da biblioteca padrão do Python;

## ▶️ Execução

Após configurar o `config.json` e instalar as dependências, execute o programa com o seguinte comando:

```bash
python download_twitter_video_gui.py
```

## ⚠️ Observações Importantes

* O projeto utiliza `yt-dlp`, que depende de mudanças constantes nas plataformas de vídeo. Caso algum link não funcione, atualize a biblioteca:

```bash
pip install -U yt-dlp
```
*Obs.:* O uso do projeto é apenas para fins pessoais e educacionais. O usuário é responsável por respeitar os termos de uso do Twitter/X e os direitos autorais do conteúdo baixado.
