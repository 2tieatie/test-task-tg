import logging
from json import JSONDecodeError
from typing import Any

import httpx
from aiocache import cached

from settings import settings

logger = logging.getLogger(__name__)


def extract_post_titles(posts: list[dict[str, Any]]) -> list[str]:
    return [post.get("title", "Untitled") for post in posts if isinstance(post, dict)]


def filter_posts_by_user(posts: list[dict[str, Any]], user_id: int, limit: int) -> list[dict[str, Any]]:
    result = []
    for post in posts:
        if not isinstance(post, dict):
            continue
        if post.get("userId") == user_id:
            result.append(post)
            if len(result) >= limit:
                break
    return result


@cached(ttl=settings.CACHE_TTL)
async def fetch_posts() -> list[dict[str, Any]]:
    url = f"{settings.API_BASE_URL}/posts"

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            response.raise_for_status()

            data = response.json()

            if not isinstance(data, list):
                logger.error(f"Unexpected response format: {type(data)}")
                raise ValueError("API returned non-list response")

            filtered = filter_posts_by_user(
                data,
                settings.POSTS_USER_ID,
                settings.MAX_POSTS_PER_USER
            )

            logger.info(f"Fetched {len(filtered)} posts for user {settings.POSTS_USER_ID}")
            return filtered

    except httpx.HTTPStatusError as e:
        logger.error(f"HTTP error {e.response.status_code}: {e.response.text}")
        raise
    except httpx.TimeoutException:
        logger.error(f"Timeout while fetching posts from {url}")
        raise
    except httpx.RequestError as e:
        logger.error(f"Request error: {e}")
        raise
    except JSONDecodeError as e:
        logger.error(f"JSON decode error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error fetching posts: {e}", exc_info=True)
        raise