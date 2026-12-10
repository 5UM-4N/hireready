"""hireready: match your resume to a job description, fix ATS problems and
track applications, locally.

>>> from hireready import match, check_resume, read_document
>>> report = match(open("resume.txt").read(), open("job.txt").read())
>>> report.score
"""

__version__ = "0.1.1"

from .ats import AtsReport, check_resume  # noqa: E402
from .bullets import analyse_bullets  # noqa: E402
from .jobdesc import JobDescription, parse_job_description  # noqa: E402
from .match import MatchReport, estimate_years, match  # noqa: E402
from .skills import find_skills  # noqa: E402
from .textio import Document, from_text, read_document  # noqa: E402

__all__ = [
    "__version__", "match", "MatchReport", "estimate_years", "check_resume", "AtsReport",
    "analyse_bullets", "parse_job_description", "JobDescription", "find_skills",
    "read_document", "from_text", "Document",
]
