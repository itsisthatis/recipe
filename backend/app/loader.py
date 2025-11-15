import httpx, math, logging
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from .config import settings

logger = logging.getLogger(__name__)

class UpstreamError(Exception): ...

@retry(
    reraise=True,
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=0.5, min=0.5, max=6),
    retry=retry_if_exception_type((httpx.ReadTimeout, httpx.ConnectTimeout, httpx.HTTPError))
)
async def fetch_page(client: httpx.AsyncClient, skip: int, limit: int) -> dict:
    r = await client.get(settings.EXTERNAL_RECIPES_URL, params={"limit": limit, "skip": skip}, timeout=settings.EXTERNAL_REQUEST_TIMEOUT)
    r.raise_for_status()
    return r.json()

async def fetch_all_recipes() -> list[dict]:
    # One discovery call to get total, then paged pulls (optimized)
    async with httpx.AsyncClient(headers={"Accept": "application/json"}) as client:
        first = await fetch_page(client, skip=0, limit=settings.EXTERNAL_PAGE_SIZE)
        total = first.get("total", len(first.get("recipes", [])))
        recipes = list(first.get("recipes", []))
        remaining = max(0, total - len(recipes))
        pages = math.ceil(remaining / settings.EXTERNAL_PAGE_SIZE)
        skip = len(recipes)
        for _ in range(pages):
            page = await fetch_page(client, skip=skip, limit=settings.EXTERNAL_PAGE_SIZE)
            recipes.extend(page.get("recipes", []))
            skip += len(page.get("recipes", []))
        logger.info("Fetched %s recipes (total=%s)", len(recipes), total)
        return recipes