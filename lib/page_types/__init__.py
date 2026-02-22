"""Content pool dispatcher — loads category-specific pools."""
from lib.page_types.content_pools import ContentPool, STUB_POOL
from lib.page_types.startup_content import STARTUP_POOL
from lib.page_types.portfolio_content import PORTFOLIO_POOL
from lib.page_types.product_content import PRODUCT_POOL
from lib.page_types.finance_content import FINANCE_POOL
from lib.page_types.local_content import LOCAL_POOL
from lib.page_types.event_content import EVENT_POOL
from lib.page_types.campaign_content import CAMPAIGN_POOL


_POOLS: dict[str, ContentPool] = {
    "startup": STARTUP_POOL,
    "portfolio": PORTFOLIO_POOL,
    "product": PRODUCT_POOL,
    "finance": FINANCE_POOL,
    "local": LOCAL_POOL,
    "event": EVENT_POOL,
    "campaign": CAMPAIGN_POOL,
}


def get_content_pools(category: str) -> ContentPool:
    """Get content pool for a category. Returns default if not found."""
    return _POOLS.get(category, STUB_POOL)
