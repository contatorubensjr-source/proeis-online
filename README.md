# PROEIS Online Starter

Base inicial para publicar um painel web e rodar a automação no servidor.

## O que este projeto já faz

- sobe um painel web com FastAPI
- cria jobs pelo navegador
- mostra lista de jobs
- mostra logs atualizados
- já está pronto para deploy em Docker no Render

## O que ainda falta

- portar o login real
- portar a automação real do seu projeto
- salvar usuários em banco de dados
- autenticação de verdade
- captcha manual na tela

## Estrutura

- `app/main.py`: backend FastAPI
- `app/services/worker.py`: runner da automação
- `app/storage/jobs.py`: armazenamento simples em memória
- `templates/index.html`: página principal
- `static/js/app.js`: interação da tela
- `static/css/style.css`: estilo
- `Dockerfile`: deploy em container
- `render.yaml`: base para deploy no Render

## Teste local

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python run.py
```

Depois abrir `http://127.0.0.1:8000`.

## Deploy no Render

1. Suba esta pasta para um repositório no GitHub.
2. Entre no Render.
3. Crie um novo **Web Service**.
4. Conecte o repositório.
5. Escolha deploy por **Dockerfile**.
6. Faça o primeiro deploy.
7. Teste a URL provisória `.onrender.com`.
8. Depois adicione o domínio `proeis.rubensjunior.net.br`.

## Onde entra sua automação real

Substitua o conteúdo de `app/services/worker.py` pela lógica portada dos seus 3 arquivos.
