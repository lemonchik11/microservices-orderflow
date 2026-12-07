import httpx

from typing import Any
from fastapi import HTTPException, status

from app.config import settings


def _upstream_error(response: httpx.Response) -> HTTPException:
    try:
        detail: Any = response.json()
    except ValueError:
        detail = response.text or response.reason_phrase or f'Error {response.status_code}'

    return HTTPException(status_code=response.status_code, detail=detail)


async def request_service(
    method: str,
    url: str,
    json_body: Any | None = None,
    headers: dict | None = None
):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.request(
                method,
                url,
                json=json_body,
                headers=headers
            )
        except httpx.RequestError as e:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f'{e.request.url}')

    if response.status_code >= 400:
        _upstream_error(response)

    return response.json()