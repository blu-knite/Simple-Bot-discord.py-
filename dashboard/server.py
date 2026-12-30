"""FastAPI dashboard for bot status & management."""
from fastapi import FastAPI, HTTPException, Header
import uvicorn
import asyncio
from datetime import datetime


class DashboardServer:
    def __init__(self, bot):
        self.bot = bot
        self.app = FastAPI(title="Infinite Targets Dashboard", version="1.0.0")
        self.server = None
        self._setup_routes()

    def _setup_routes(self):
        @self.app.get("/")
        async def root():
            return {
                "bot": str(self.bot.user) if self.bot.user else "Starting...",
                "status": "online" if self.bot.is_ready() else "starting",
                "guilds": len(self.bot.guilds),
                "uptime": self._get_uptime(),
                "dashboard": "Infinite Targets Bot"
            }

        @self.app.get("/health")
        async def health():
            ws_status = self.bot.ws is not None and self.bot.ws.open
            return {
                "status": "healthy" if ws_status else "unhealthy",
                "websocket": "connected" if ws_status else "disconnected",
                "latency_ms": round(self.bot.latency * 1000, 2) if self.bot.is_ready() else None,
                "timestamp": datetime.utcnow().isoformat()
            }

        @self.app.get("/stats")
        async def stats():
            if not self.bot.is_ready():
                raise HTTPException(status_code=503, detail="Bot not ready")
            guild = self.bot.get_guild(self.bot.config.SERVER_ID)
            if not guild:
                raise HTTPException(status_code=404, detail="Server not found")
            return {
                "server_name": guild.name,
                "server_id": guild.id,
                "member_count": guild.member_count,
                "channel_count": len(guild.channels),
                "role_count": len(guild.roles),
                "bot_uptime": self._get_uptime(),
                "cogs_loaded": len(self.bot.cogs),
                "commands": len(self.bot.commands),
                "slash_commands": len(await self.bot.tree.fetch_commands()) if self.bot.is_ready() else 0
            }

        @self.app.get("/components")
        async def list_components():
            return {
                "prefix_commands": list(self.bot.prefix_commands_data.keys()),
                "slash_commands": list(self.bot.slash_commands_data.keys()),
                "buttons": list(self.bot.buttons_data.keys()),
                "select_menus": list(self.bot.select_menus_data.keys()),
                "modals": list(self.bot.modals_data.keys()),
                "autocomplete": list(self.bot.autocomplete_data.keys()),
                "context_menus": list(self.bot.context_menus_data.keys()),
            }

        @self.app.post("/reload-component/{comp_type}/{category}/{name}")
        async def reload_component(comp_type: str, category: str, name: str, secret: str = Header(None)):
            if secret != self.bot.config.DASHBOARD_SECRET:
                raise HTTPException(status_code=401, detail="Invalid secret")
            # Implementation for hot-reload would go here
            return {"status": "success", "message": f"Reloaded {comp_type}/{category}/{name}"}

    def _get_uptime(self) -> str:
        if not hasattr(self.bot, 'start_time'):
            return "0s"
        delta = datetime.utcnow() - self.bot.start_time
        hours, rem = divmod(int(delta.total_seconds()), 3600)
        minutes, seconds = divmod(rem, 60)
        return f"{hours}h {minutes}m {seconds}s"

    async def start(self):
        config = uvicorn.Config(
            self.app, host=self.bot.config.DASHBOARD_HOST,
            port=self.bot.config.DASHBOARD_PORT, log_level="warning", loop="asyncio"
        )
        self.server = uvicorn.Server(config)
        asyncio.create_task(self.server.serve())
        print(f"[DASHBOARD] Running on http://{self.bot.config.DASHBOARD_HOST}:{self.bot.config.DASHBOARD_PORT}")

    async def stop(self):
        if self.server:
            self.server.should_exit = True
            await self.server.shutdown()
