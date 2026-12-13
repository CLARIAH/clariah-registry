# CLARIAH registry

Structured, public master data about **CLARIAH-NL as an organisation**: who the partners are, who does what, which
projects CLARIAH takes part in and what it contributes, which work areas it organises its work in, which core
facilities make up its portfolio, and which labs and centres form its local network.

This is information that only CLARIAH itself maintains. Everything that has another owner stays with that owner and is
only *referred to* here:

| Information | Owner and source of truth | In this registry |
|---|---|---|
| Partners, roles, people | **CLARIAH-NL** | `data/organisations/`, `data/people/` |
| Projects and CLARIAH's role in them | **CLARIAH-NL** (public, indicative summary; plans stay internal) | `data/projects/` |
| Work areas | **CLARIAH-NL** | `data/themes/` |
| Core facility portfolio | **CLARIAH-NL** (which facilities, and why) | `data/facilities/` |
| Local network: DH labs and centres (Roadmap B2) | **CLARIAH-NL**, with the labs | `data/labs/` |
| What a facility offers in detail | the facility, in its [CLARIAH Facility Profile](https://github.com/CLARIAH/clariah-website/tree/main/docs/facility-profile) | a `profile:` link |
| Software | the code repository (codemeta), harvested by [tools.clariah.nl](https://tools.clariah.nl) | `software:` links |
| Collections and datasets | the institutions, via the NDE Dataset Register | links in facility profiles |
| Publications | the facilities (their own publication lists), searches in OpenAlex, OpenAIRE, Semantic Scholar and CORE, Zotero; checked by CLARIAH | not here: one file per publication in the website (`src/content/publications/`); a facility's list URL is its `publications:` field |
| Organisation identities | [ROR](https://ror.org) | `ror:` |
| Person identities | [ORCID](https://orcid.org) | `orcid:` |

## Consumers

The registry has no user interface of its own. It is read by:

- the **CLARIAH website** ([clariah-website](https://github.com/CLARIAH/clariah-website)), which renders it and
  publishes it as schema.org JSON-LD (`/api/*.json`, `/llms.txt`);
- the read-only CLARIAH **MCP server** (in the website repository, `mcp/`), which reads the website's API;
- later: an assistant, and anyone else who wants to reuse the data.

A new website, or a move from GitHub Pages to clariah.nl, leaves this data untouched.

Changes here go online when the website is rebuilt: every night, or straight away with the **Publish website**
button in the Pages CMS sidebar (`.github/workflows/publish-website.yml`, which validates the registry and then starts
the website's deploy). That workflow needs the repository secret `WEBSITE_DEPLOY_TOKEN` (set on 7 December 2026):

1. Create a fine-grained personal access token at <https://github.com/settings/personal-access-tokens/new>
   (account menu → Settings → Developer settings → Fine-grained tokens): *Resource owner* **CLARIAH**; repository
   access *Only select repositories* → `clariah-website`; permission *Actions: Read and write*; nothing else.
2. If the token is *pending*, an owner of the CLARIAH organisation approves it: CLARIAH → Settings → Personal access
   tokens → Pending requests.
3. Store it in this repository under Settings → Secrets and variables → Actions as `WEBSITE_DEPLOY_TOKEN`
   (or `gh secret set WEBSITE_DEPLOY_TOKEN -R CLARIAH/clariah-registry`).

The token expires (its expiry date is set when it is created) and belongs to the account that created it. When it
expires, the button fails with an error naming `WEBSITE_DEPLOY_TOKEN`; repeat the steps. The website repository is
`CLARIAH/clariah-website` (override with the repository variable `WEBSITE_REPO`).

## Structure

```
data/<collection>/<id>.md     Markdown with YAML front matter (body = description; organisations: front matter only)
images/                       photos and logos uploaded via Pages CMS (served by the website at /registry/images/)
.pages.yml                    Pages CMS configuration (editing forms, Publish website button)
data/<collection>/_template.* template with all fields and comments
schemas/<collection>.schema.json   JSON Schema of the front matter
scripts/validate.py           schema + cross-reference check (runs on every push and pull request)
```

The file name is the record's id. Records refer to each other by id (`organisation: kb`, `projects: [sshoc-nl]`);
a reference to a non-existing id fails validation. Field definitions and the schema.org mapping are documented in the
website repository (`docs/data-model.md`).

Lifecycle: projects, work areas, facilities and labs have `status` (`draft` → `active` → `deprecated` → `retired`);
only `active` and `deprecated` records are published. `last_reviewed` records when the content was last checked;
`sources` records internal provenance for editors and is never published.

The schemas are currently generated from the website's content schema (`npm run registry:schemas` in
clariah-website), so there is one definition of every field. Do not edit `schemas/` by hand.

## Maintenance (proposal)

| Collection | Maintained by | Reviewed by |
|---|---|---|
| organisations, people | Coordination Team | — |
| projects | Coordination Team, with the CLARIAH lead of the project | Management Board |
| themes, facilities (portfolio) | Coordination Team | Management Board |
| labs | Coordination Team, with each lab | — |

Changes made in Git go through a pull request; edits in Pages CMS are commits that are validated right after saving. Once a year, a release of the registry is archived on Zenodo
(CLARIAH community) with a DOI.

Only public information belongs here. Task plans, applications and draft strategy documents are internal: a project
record contains a short, indicative summary and names its sources in `sources`.

## Editing without Git (Pages CMS)

Non-technical editors use [Pages CMS](https://pagescms.org): open https://app.pagescms.org, sign in (GitHub, or by
e-mail invitation from a maintainer; no GitHub account needed), choose this repository, and edit records in forms
with drop-down lists for organisations, people and projects. Each save is a commit; validation runs automatically and
the website picks up the change at its next build. In the CMS a reference is stored as a file path
(`data/organisations/kb.md`); this is equivalent to the id `kb`.

No personal e-mail addresses: the website only shows info@clariah.nl.

## Validate locally

```bash
pip install jsonschema pyyaml
python3 scripts/validate.py
```

## Use of AI

This registry was set up with the help of generative AI: Anthropic's Claude (through Claude Code) for writing and
reviewing the schemas and scripts, and for structuring the available information about CLARIAH according to the data
model; Google's Gemini for code review. Both were used under the enterprise licences of the Netherlands Institute
for Sound & Vision; under these licences, the information entered is not used to train the models. The ideas, requirements and content come from CLARIAH-NL. Commits made with AI assistance carry a
`Co-Authored-By: Claude` line. Every entry is checked by `scripts/validate.py` and by the website build, and the
content is reviewed by the CLARIAH-NL team, which is responsible for it, in line with the transparency principle of
the [Netherlands Code of Conduct for Research Integrity](https://www.universiteitenvannederland.nl/en/research-integrity).

## Licence

Schemas and scripts: [MIT](LICENSE). Data: [CC BY 4.0](LICENSE-CONTENT), except logos and photos, which belong to their
owners.

## Status

Pilot, in the CLARIAH GitHub organisation since 9 December 2026 (before that on a personal account). Identifiers
(`https://clariah.nl/...`, planned `https://w3id.org/clariah/...`) do not depend on where the repository is hosted.
