from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def home_page():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>📁 Live Shared Files</title>
        <style>
            body { font-family: Arial; margin: 2rem; }
            li { margin: 10px 0; }
            .filename-link { color: black; text-decoration: none; font-weight: bold; }
            .filename-link:hover { text-decoration: underline; }
            .actions a {
                margin-left: 10px;
                text-decoration: none;
                color: white;
                background: #28a745;
                padding: 4px 10px;
                border-radius: 5px;
                font-size: 0.9em;
            }
            .actions a:hover { background: #1e7e34; }
        </style>
    </head>
    <body>
        <h2>📁 Shared Files (Live View)</h2>
        <ul id="file-list">Loading...</ul>

        <script>
            async function loadFiles() {
                const res = await fetch('/api/files');
                const files = await res.json();
                const list = document.getElementById('file-list');
                list.innerHTML = '';
                files.forEach(file => {
                    const li = document.createElement('li');
                    li.innerHTML = `
                        <a class="filename-link" href="/view/${file}" target="_blank">${file}</a>
                        <span class="actions">
                            <a href="/download/${file}">Download</a>
                        </span>`;
                    list.appendChild(li);
                });
            }

            loadFiles();
            setInterval(loadFiles, 3000);
        </script>
    </body>
    </html>
    """
