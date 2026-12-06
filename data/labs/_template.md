---
# Copy to <id>.md (files starting with _ are ignored). See docs/data-model.md in the website repository.
# A lab, DH centre, data competence centre or research software team where researchers find support close by.
name: "Full name"
short: "Short name"                 # optional
kind: lab                           # lab | centre | dcc | rse-team
hosts: [uu]                         # organisation ids
city: "Utrecht"
lat: 52.09                          # for the map (decimal degrees)
lon: 5.12
summary: "One or two sentences in plain language: what the lab is and who it helps."
offers: [advice, software, training] # advice | software | training | data | digitisation | compute | community
can_do:
  - "What a researcher can do here, in researcher language"
facilities: []                      # optional: CLARIAH core facility ids the lab works with or supports
url: "https://..."
contact_url: "https://..."          # optional: a contact page, never a personal e-mail address
last_reviewed: 2026-12-06
status: active
order: 99
---
