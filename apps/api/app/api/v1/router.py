from fastapi import APIRouter

from apps.api.app.api.v1.routes import analytics, assets, auth, health, templates, trend_packs, trends

api_router = APIRouter()
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(trends.router, tags=["trends"])
api_router.include_router(assets.router, tags=["assets"])
api_router.include_router(trend_packs.router, tags=["trend-packs"])
api_router.include_router(templates.router, tags=["templates"])
api_router.include_router(analytics.router, tags=["analytics"])
api_router.include_router(health.router, tags=["system"])
