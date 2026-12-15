from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical
from .base import BaseAdapter, clean_multiline, clean_text

STUDIES_URL = "https://clinicaltrials.gov/api/v2/studies"
ACTIVE_STATUSES = {"RECRUITING", "ACTIVE_NOT_RECRUITING", "ENROLLING_BY_INVITATION", "NOT_YET_RECRUITING"}


class ClinicalTrialsAdapter(BaseAdapter):
    source_id = "clinicaltrials"
    source_name = "ClinicalTrials.gov 在研试验"
    source_kind = "trial_registry"
    homepage = "https://clinicaltrials.gov/"
    item_type = "trial"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        params = {
            "query.term": '"artificial intelligence" OR "machine learning" OR "deep learning" OR "large language model" OR "foundation model" OR radiomics OR "digital twin"',
            "filter.overallStatus": "|".join(sorted(ACTIVE_STATUSES)),
            "pageSize": 50, "sort": "LastUpdatePostDate:desc",
        }
        data = self.get_json(session, STUDIES_URL, params=params, timeout=(10, 45))
        found: list[dict[str, Any]] = []
        for study in data.get("studies") or []:
            item = self.parse_study(study)
            if item:
                found.append(item)
        return found[:28]

    def parse_study(self, study: dict[str, Any]) -> dict[str, Any] | None:
        p = study.get("protocolSection") or {}
        ident = p.get("identificationModule") or {}
        nct = clean_text(ident.get("nctId"))
        title = clean_text(ident.get("briefTitle") or ident.get("officialTitle"))
        if not nct or not title:
            return None
        # Trial registrations only qualify when the trial itself is explicitly
        # AI-focused. An incidental AI mention in a long summary is not enough.
        if not has_ai(title):
            return None
        status_mod = p.get("statusModule") or {}
        status = clean_text(status_mod.get("overallStatus")).upper()
        if status not in ACTIVE_STATUSES:
            return None
        desc = p.get("descriptionModule") or {}
        abstract = clean_multiline(desc.get("briefSummary") or desc.get("detailedDescription") or "")
        outcomes = [clean_text(o.get("measure")) for o in (p.get("outcomesModule") or {}).get("primaryOutcomeMeasure") or [] if clean_text(o.get("measure"))]
        conditions = [clean_text(c) for c in (p.get("conditionsModule") or {}).get("conditions") or [] if clean_text(c)]
        interventions = [clean_text(i.get("name")) for i in (p.get("armsInterventionsModule") or {}).get("interventions") or [] if clean_text(i.get("name"))]
        check = f"{title}\n{abstract}\n{' '.join(outcomes)}\n{' '.join(conditions)}"
        if not (has_ai(check) and is_medical(check)):
            return None
        sponsor_mod = p.get("sponsorCollaboratorsModule") or {}
        sponsor = clean_text((sponsor_mod.get("leadSponsor") or {}).get("name"))
        design = p.get("designModule") or {}
        phases = design.get("phases") or []
        enrollment = design.get("enrollmentInfo") or {}
        updated_raw = ((status_mod.get("lastUpdatePostDateStruct") or {}).get("date") or status_mod.get("lastUpdateSubmitDate") or "")
        first_raw = ((status_mod.get("studyFirstPostDateStruct") or {}).get("date") or status_mod.get("studyFirstSubmitDate") or "")
        updated = parse_date(updated_raw)
        first_posted = parse_date(first_raw)
        if updated is None:
            return None
        phase = ", ".join(phases) if phases else ""
        meta = {
            "nct_id": nct, "status": status, "conditions": conditions[:8], "phase": phase,
            "study_type": design.get("studyType"), "enrollment": enrollment.get("count"), "enrollment_type": enrollment.get("type"),
            "sponsor": sponsor, "interventions": interventions[:8], "primary_outcomes": outcomes[:6],
            "first_posted": iso(first_posted), "last_update_posted": iso(updated),
            "has_results": bool(study.get("hasResults")),
        }
        return {
            "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
            "external_id": nct, "item_type": "trial", "title": title, "abstract": abstract,
            "authors": [sponsor] if sponsor else [], "venue": sponsor or "ClinicalTrials.gov",
            "published_at": iso(updated), "url": f"https://clinicaltrials.gov/study/{nct}",
            "doi": None, "nct_id": nct, "meta": {k: v for k, v in meta.items() if v not in (None, "", [])},
        }


def parse_date(value: str) -> datetime | None:
    try:
        return datetime.strptime(str(value)[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except (ValueError, TypeError):
        return None
