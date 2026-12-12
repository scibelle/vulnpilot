
import asyncio
from app.services.enrichment.epss import get_epss


async def main():
    cve = "CVE-2021-44228"

    print(f"Consultando EPSS: {cve}")

    result = await get_epss(cve)

    print("\nResultado:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
