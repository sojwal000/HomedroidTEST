
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from datetime import datetime
import os
import socket

app = FastAPI(
    title="Homedroid FastAPI Server",
    description="My first Android-hosted website",
    version="1.0.0"
)

@app.get("/", response_class=HTMLResponse)
async def home():

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Homedroid Server</title>

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                background: #101827;
                color: white;
                font-family: Arial, sans-serif;
                min-height: 100vh;
                display: grid;
                place-items: center;
            }

            .container {
                width: 90%;
                max-width: 650px;
                padding: 35px;
                background: #1e293b;
                border-radius: 18px;
                text-align: center;
                box-shadow: 0 10px 40px #0005;
            }

            h1 {
                color: #38bdf8;
            }

            .status {
                color: #4ade80;
                font-weight: bold;
                margin: 20px;
            }

            .card {
                background: #334155;
                padding: 15px;
                margin: 12px 0;
                border-radius: 10px;
            }

            a {
                color: #38bdf8;
                text-decoration: none;
            }

            button {
                background: #0284c7;
                color: white;
                padding: 12px 22px;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                margin-top: 15px;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <h1>Welcome to Homedroid!</h1>

            <p>
                My old Android phone is now a web server.
            </p>

            <div class="status">
                ● SERVER ONLINE
            </div>

            <div class="card">
                <h3>Hosting Platform</h3>
                <p>Android + Homedroid + FastAPI</p>
            </div>

            <div class="card">
                <h3>Server Time</h3>
                <p id="time">Loading...</p>
            </div>

            <div class="card">
                <h3>API Endpoint</h3>
                <a href="/api/info">View Server Information</a>
            </div>

            <div class="card">
                <h3>API Documentation</h3>
                <a href="/docs">Open Swagger UI</a>
            </div>

            <button onclick="checkServer()">
                Check Server
            </button>

            <p id="result"></p>

        </div>

        <script>
            async function checkServer() {
                const response = await fetch("/health");
                const data = await response.json();

                document.getElementById("result").innerText =
                    data.message;
            }

            async function updateTime() {
                const response = await fetch("/api/info");
                const data = await response.json();

                document.getElementById("time").innerText =
                    data.server_time;
            }

            updateTime();
        </script>
    </body>
    </html>
    """

    return html


@app.get("/health")
async def health():

    return {
        "status": "online",
        "message": "Homedroid server is working!"
    }


@app.get("/api/info")
async def server_info():

    return {
        "server_name": "My Old Android Phone",
        "platform": "Homedroid",
        "framework": "FastAPI",
        "hostname": socket.gethostname(),
        "server_time": datetime.now().astimezone().isoformat(),
        "status": "running"
    }


@app.get("/api/hello/{name}")
async def hello(name: str):

    return {
        "message": f"Hello {name}!",
        "hosted_on": "Homedroid"
    }


@app.get("/api")
async def api_home():

    return {
        "message": "Welcome to my FastAPI server",
        "endpoints": [
            "/",
            "/health",
            "/api/info",
            "/api/hello/{name}",
            "/docs"
        ]
    }
