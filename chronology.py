import re

def completion_range(raw, hebrew):
    """Closed estimates only; before/after dates remain undated for filtering."""
    s=str(raw).strip()
    if not s or re.match(r'^[ab]\.\s*',s): return None
    nums=[int(n) for n in re.findall(r'\d+',s)]
    if not nums: return None
    years=[-n if hebrew else n for n in nums]
    return min(years),max(years)

def overlaps(bounds, period, include_undated):
    return include_undated if bounds is None else bounds[0]<=period[1] and bounds[1]>=period[0]
