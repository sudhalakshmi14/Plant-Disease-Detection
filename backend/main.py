from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

# ✅ Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==============================
# 📂 LOAD DATA
# ==============================

# Faculty (keep your dummy or extend later)
faculty_data = [
    {
        "type": "faculty",
        "name": "Dr. Alice",
        "research_area": "AI",
        "projects": "Funded AI Project",
        "lab": "AI Lab"
    },
    {
        "type": "faculty",
        "name": "Dr. Bob",
        "research_area": "Cybersecurity",
        "projects": "Blockchain Security Project",
        "lab": "Security Lab"
    },
    {
        "type": "faculty",
        "name": "Dr. Charlie",
        "research_area": "Data Science",
        "projects": "Big Data Analytics Project",
        "lab": "Data Lab"
    }
]

# ✅ Load Journals
with open("data/journals.json") as f:
    journals = json.load(f)

# add type for identification
for j in journals:
    j["type"] = "journal"

# ✅ Load Research Projects
with open("data/research_projects.json") as f:
    projects = json.load(f)

for p in projects:
    p["type"] = "project"

# ==============================
# 🔍 UNIFIED SEARCH API
# ==============================

@app.post("/search")
async def search(data: dict):
    query = data.get("query", "").lower()
    filters = data.get("filters", {})

    results = []

    # 🔹 Search Faculty
    for f in faculty_data:
        if (
            query in f["name"].lower()
            or query in f["research_area"].lower()
            or query in f["projects"].lower()
        ):
            results.append(f)

    # 🔹 Search Journals
    for j in journals:
        if (
            query in j["name"].lower()
            or query in j["title"].lower()
            or query in j["journal"].lower()
        ):
            results.append(j)

    # 🔹 Search Projects
    for p in projects:
        if (
            query in p["title"].lower()
            or query in p["investigator"].lower()
            or query in p["agency"].lower()
        ):
            results.append(p)

    return results