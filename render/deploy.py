"""Publish the floor plan to Home Assistant: copy the images to /config/www/floorplan (served as /local/floorplan)
and create or update the "Casa" dashboard (/casa-3d) with render/out/final/dashboard.json.

    uv run --with websockets python render/deploy.py

Needs HA_URL and HA_TOKEN in the environment and `ssh ha` working (see my_readmes projects/home-assistant).
"""
import asyncio
import json
import os
import pathlib
import subprocess

import websockets

FINAL = pathlib.Path(__file__).resolve().parent / "out" / "final"
URL_PATH = "casa-3d"


async def call(ws, msg_id, **cmd):
    await ws.send(json.dumps({"id": msg_id, **cmd}))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get("id") == msg_id and msg.get("type") == "result":
            if not msg["success"]:
                raise RuntimeError(f"{cmd['type']}: {msg['error']}")
            return msg["result"]


async def main():
    subprocess.run(["ssh", "ha", "mkdir -p /config/www/floorplan"], check=True)
    subprocess.run(["scp", "-q", *map(str, sorted([*FINAL.glob("*.jpg"), *FINAL.glob("*.png")])), "ha:/config/www/floorplan/"], check=True)
    ws_url = os.environ["HA_URL"].replace("http", "ws", 1) + "/api/websocket"
    async with websockets.connect(ws_url, max_size=None) as ws:
        await ws.recv()
        await ws.send(json.dumps({"type": "auth", "access_token": os.environ["HA_TOKEN"]}))
        assert json.loads(await ws.recv())["type"] == "auth_ok"
        dashboards = await call(ws, 1, type="lovelace/dashboards/list")
        if not any(d["url_path"] == URL_PATH for d in dashboards):
            await call(ws, 2, type="lovelace/dashboards/create", url_path=URL_PATH, title="Casa",
                       icon="mdi:floor-plan", show_in_sidebar=True, require_admin=False, mode="storage")
        config = json.loads((FINAL / "dashboard.json").read_text())
        await call(ws, 3, type="lovelace/config/save", url_path=URL_PATH, config=config)
    print(f"published: {os.environ['HA_URL']}/{URL_PATH}")


asyncio.run(main())
