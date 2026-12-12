from pydantic import BaseModel, Field, ConfigDict

class FindingIn(BaseModel):
    asset_name: str = Field(min_length=1, max_length=255)
    asset_ip: str | None = None
    cve_id: str | None = None
    title: str
    severity: str = "unknown"
    cvss_score: float | None = Field(default=None, ge=0, le=10)
    epss_score: float | None = Field(default=None, ge=0, le=1)
    in_kev: bool = False
    internet_exposed: bool = False
    business_criticality: int = Field(default=50, ge=0, le=100)
    description: str | None = None
    source: str = "manual"

class FindingOut(FindingIn):
    id: int
    risk_score: float
    status: str
    model_config = ConfigDict(from_attributes=True)
