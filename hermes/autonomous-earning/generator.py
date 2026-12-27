import json
import os

# Autonomous asset generator for freelance templates
templates = [
    {"title": "High-Converting Salon Outreach Email", "niche": "Hair Salons", "hook": "I built a free sample site for your salon..."},
    {"title": "Cafe & Bakery Redesign Pitch", "niche": "Cafes & Bakeries", "hook": "Your menu online looks great, but a mobile ordering landing page will double local takeaway orders..."},
    {"title": "Real Estate Agent Lead Gen Template", "niche": "Real Estate", "hook": "Get 3x more property inquiries with a fast-loading single-property landing page..."}
]

output_path = "/root/.hermes/workspace/hermes/autonomous-earning/generated-pitches.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(templates, f, indent=2)

print(f"Generated {len(templates)} automated pitch templates successfully at {output_path}")
