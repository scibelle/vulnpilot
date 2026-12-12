
import httpx

EPSS_API = "https://api.first.org/data/v1/epss"


async def get_epss(cve_id: str) -> dict:
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(
            EPSS_API,
            params={"cve": cve_id}
        )

        response.raise_for_status()
        payload = response.json()

    records = payload.get("data", [])

    if not records:
        return {
            "cve": cve_id,
            "epss": None,
            "percentile": None,
            "found": False
        }

    record = records[0]

    return {
        "cve": cve_id,
        "epss": float(record["epss"]),
        "percentile": float(record["percentile"]),
        "found": True
    }
