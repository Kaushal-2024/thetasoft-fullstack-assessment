from pathlib import Path
from typing import List, Dict, Any
import json

JsonCandidate = Dict[str, Any]

DATA_FILE = Path(__file__).parent.parent / "mock-data" / "candidates.json"

# Reasonable dummy data used when the data file is missing or invalid. Kept
DUMMY_CANDIDATES: List[JsonCandidate] = [
   {
      "id": 1,
      "name": "Jana Patton",
      "position": "Jr. Product Manager",
      "company": "Software Alliance Corp.",
      "job_title": "Digital Marketing Specialist (O26)",
      "job_id": "job-123",
      "status": "Application Review",
      "status_type": "stage",
      "last_activity": "2024-01-15T10:30:00Z",
      "action_link": "Collect Feedback",
      "has_availability": False,
      "has_interviews": False,
      "application_type": "active",
      "source": "LinkedIn"
    },
    {
      "id": 2,
      "name": "Zona Cohen",
      "position": "Senior Software Engineer",
      "company": "Gonzaga Enterprises",
      "job_title": "Digital Marketing Specialist (O26)",
      "job_id": "job-123",
      "status": "Former Manager",
      "status_type": "role",
      "last_activity": "2024-01-14T15:45:00Z",
      "action_link": "Collect Feedback",
      "has_availability": False,
      "has_interviews": False,
      "application_type": "active",
      "source": "Referral"
    },
    {
      "id": 3,
      "name": "Allan Peterson",
      "position": "Director of an investment portfolio inc.",
      "company": "Leestown Investment Portfolio Inc.",
      "job_title": "Digital Marketing Specialist (O26)",
      "job_id": "job-123",
      "status": "Application Review",
      "status_type": "stage",
      "last_activity": "2024-01-13T09:15:00Z",
      "action_link": "Collect Feedback",
      "has_availability": False,
      "has_interviews": False,
      "application_type": "active",
      "source": "Career Page"
    },
    {
      "id": 4,
      "name": "Randy Beebe",
      "position": "Marketing Manager",
      "company": "Riverwood Holding Inc.",
      "job_title": "Digital Marketing Specialist (O26)",
      "job_id": "job-123",
      "status": "Application Review",
      "status_type": "stage",
      "last_activity": "2024-01-12T14:20:00Z",
      "action_link": "Collect Feedback",
      "has_availability": True,
      "availability_status": "Not Requested",
      "has_interviews": True,
      "interviews": [
        {
          "name": "Cultural Add Interview",
          "scheduled": False
        },
        {
          "name": "Peer Panel Interview",
          "scheduled": False
        },
        {
          "name": "Case Study",
          "scheduled": False
        },
        {
          "name": "Executive Interview",
          "scheduled": False
        }
      ],
      "application_type": "active",
      "source": "Indeed"
    },
    {
      "id": 5,
      "name": "Luann Stevens",
      "position": "Development Manager at Pristine Service Enterprise",
      "company": "Pristine Service Enterprise",
      "job_title": "Digital Marketing Specialist (O26)",
      "job_id": "job-123",
      "status": "Application Review",
      "status_type": "stage",
      "last_activity": "2024-01-11T11:00:00Z",
      "action_link": "Collect Feedback",
      "has_availability": True,
      "availability_status": "Not Requested",
      "has_interviews": True,
      "interviews": [
        {
          "name": "Behavioral Phone Interview",
          "scheduled": False
        }
      ],
      "application_type": "active",
      "source": "LinkedIn"
    },
    {
      "id": 6,
      "name": "Michael Chen",
      "position": "Senior Product Designer",
      "company": "TechVision Labs",
      "job_title": "Senior Product Designer",
      "job_id": "job-456",
      "status": "Phone Screen",
      "status_type": "stage",
      "last_activity": "2024-01-10T16:30:00Z",
      "action_link": "Schedule Interview",
      "has_availability": False,
      "has_interviews": False,
      "application_type": "active",
      "source": "Dribbble"
    },
    {
      "id": 7,
      "name": "Sarah Johnson",
      "position": "Frontend Developer",
      "company": "Digital Innovations Inc.",
      "job_title": "Frontend Engineer (React)",
      "job_id": "job-789",
      "status": "Take Home Test",
      "status_type": "stage",
      "last_activity": "2024-01-09T13:45:00Z",
      "action_link": "Review Submission",
      "has_availability": False,
      "has_interviews": False,
      "application_type": "active",
      "source": "GitHub"
    },
]


def load_candidates() -> List[JsonCandidate]:
    """Load candidates from JSON file or fall back to built-in dummy data.
    """
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Expecting top-level object with "candidates" key
        return data.get("candidates", [])
    except FileNotFoundError:
        return DUMMY_CANDIDATES.copy()
    except Exception:
        # Any other error (permission, decode error) -> return dummy data
        return DUMMY_CANDIDATES.copy()
