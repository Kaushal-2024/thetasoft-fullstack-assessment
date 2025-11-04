from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple
import json

JsonCandidate = Dict[str, Any]


def parse_date(value: Optional[str]) -> datetime:
    """Parse an ISO-like datetime string into a datetime object.
    Handles 'Z' (UTC) and common formats.
    """
    if not value:
        return datetime.fromtimestamp(0)
    v = value.strip()
    if v.endswith('Z'):
        v = v[:-1] + '+00:00'
    try:
        return datetime.fromisoformat(v)
    except Exception:
        # Try common fallback formats
        for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                return datetime.strptime(v, fmt)
            except Exception:
                continue
    return datetime.fromtimestamp(0)


def filter_candidates(
    items: List[JsonCandidate],
    search: Optional[str] = None,
    application_type: Optional[List[str]] = None,
    source: Optional[List[str]] = None,
    job_id: Optional[str] = None,
) -> List[JsonCandidate]:
    """Filter candidates by search (name/position/company), application_type,
    source and job_id.
    """
    filtered = items

    if search:
        s = search.lower()
        filtered = [
            c for c in filtered
            if s in (c.get("name") or "").lower()
            or s in (c.get("position") or "").lower()
            or s in (c.get("company") or "").lower()
            or s in (c.get("job_title") or "").lower()
            or s in (c.get("application_type")or "").lower()
            or s in (c.get("sources")or "").lower()
        ]

    if application_type:        
        allowed = {a.lower() for a in application_type}
        allowed_list = json.loads( next(iter(allowed)))
        filtered = [c for c in filtered if (c.get("application_type") or "").lower() in allowed_list]
    
    if source:
        allowed = {a.lower() for a in source}
        allowed_list = json.loads( next(iter(allowed)))
        filtered = [c for c in filtered if (c.get("source") or "").lower() in allowed_list]
    
    if job_id:
        filtered = [c for c in filtered if str(c.get("job_id")) == str(job_id)]
        

    return filtered


def sort_candidates(
    items: List[JsonCandidate], sort_by: Optional[str] = "last_activity", sort_order: Optional[str] = "desc"
) -> List[JsonCandidate]:
    """Sort candidates by `last_activity` (datetime) or `name` (alpha).

    Unknown sort fields return the list unchanged.
    """
    field = (sort_by or "last_activity").lower()
    reverse = (sort_order or "desc").lower() == "desc"
    print("filed :", field)
    if field in ("last_activity", "activity"):
        try:
            return  sorted(items, key=lambda x: parse_date(x.get("last_activity")), reverse=reverse)
        except Exception:
            return items
    if field == "name":
        try:
            return sorted(items, key=lambda x: (x.get("name") or "").lower(), reverse=reverse)
        except Exception:
            return items


    return items


def paginate_candidates(
    items: List[JsonCandidate], page: int = 1, per_page: int = 5
) -> Tuple[List[JsonCandidate], int, int]:
    """Return (slice, total_count, total_pages). If requested page is out of
    range, returns an empty list and the computed metadata.
    """
    total = len(items)
    total_pages = (total + per_page - 1) // per_page if per_page else 1
    page = max(1, page)
    if total_pages > 0 and page > total_pages:
        return ([], total, total_pages)
    start = (page - 1) * per_page
    end = start + per_page
    return (items[start:end], total, total_pages)
