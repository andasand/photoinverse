# Symmetric image transformation: capstone dossier

**Documentation baseline:** December 23, 2026. **Status:** proposed capstone-style framework for review; not a university-approved submission or a runtime validation.

Current: a Pillow-based image reflection script.

## Contents

1. [Proposal and problem statement](#proposal-and-problem-statement)
2. [Research and precedent](#research-and-precedent)
3. [Requirements and acceptance criteria](#requirements-and-acceptance-criteria)
4. [Architecture and system design](#architecture-and-system-design)
5. [Ethics, responsibility and sustainability](#ethics-responsibility-and-sustainability)
6. [Implementation and milestones](#implementation-and-milestones)
7. [Evaluation and evidence](#evaluation-and-evidence)
8. [Reflection and demonstration](#reflection-and-demonstration)

## Proposal and problem statement

Current: a Pillow-based image reflection script.

**Research question:** How can a simple image transformation reliably generate a symmetric composition?

**Objective:** Specify geometry, preserve supported source characteristics and validate output without modifying originals.

**Scope:** Document and evaluate existing artifacts or explicitly planned work. New functionality, deployments and academic submissions require a separate decision.

## Research and precedent

Use the repository artifacts below as primary project evidence. Distinguish design/learning notes from implemented code and test results. For the next research iteration, record author or organization, publication date, source, relevance, limitations and access date for each external source. Do not treat planned criteria or illustrative examples as measured evidence.

- [README.md](../../README.md)
- [photoinverse.py](../../photoinverse.py)

## Requirements and acceptance criteria

- **CAP-01:** Output width doubles, height is unchanged.
- **CAP-02:** Preserve original file.
- **CAP-03:** Validate supported image inputs.

These CAP labels are documentation-review criteria only, not replacements for existing requirement IDs. Keep a trace from each criterion to an artifact, test, or documented gap.

## Architecture and system design

The following is a conceptual evidence map for the project, not a claim of deployment. Components and transitions must be confirmed against the existing artifacts or marked as planned/historical.

```mermaid
flowchart TD
    N0["Original image"] --> N1["Mirror operation"]
    N1["Mirror operation"] --> N2["Compose side-by-side"]
    N2["Compose side-by-side"] --> N3["New output image"]
    N3["New output image"]
```

**Design decision:** prefer explicit boundaries and traceable inputs/outputs over introducing unnecessary new components; review alternatives against the research question, requirements, effort and risk.

## Ethics, responsibility and sustainability

Use authorized images; avoid uploading personal photographs or silently overwriting source material; reuse small local fixtures.

Sustainability includes environmental impact (bounded resource use), social impact (equitable access, privacy and harm reduction), and institutional durability (maintainable code, traceable decisions and honest evidence). Review these dimensions alongside each requirement and keep a decision record when they conflict.

## Implementation and milestones

1. Inspect current script.
2. Construct a small color fixture.
3. Compare dimensions and mirror correspondence.
4. Document errors.

**Illustrative code example** — original teaching snippet, not a claim that the repository uses this exact code. It has not been executed for this documentation change.

```python
from PIL import Image, ImageOps

def symmetric(img):
    result = Image.new(img.mode, (img.width * 2, img.height))
    result.paste(img, (0, 0))
    result.paste(ImageOps.mirror(img), (img.width, 0))
    return result
```

Use small reviewable changes with explicit tests; preserve the current implementation and applicable milestone and deployment restrictions.

## Evaluation and evidence

**Proposed acceptance targets / checks** (not test results): For a 3×2 fixture output is 6×2; reflected pixel pairs match; original unchanged; error on invalid input recorded.

| Evidence to record | Current dossier status |
| --- | --- |
| Existing source baseline | Linked in research section |
| Test run, command, environment and commit | Not executed in this documentation pass |
| Measured results and exceptions | Pending an approved evaluation |
| Independent walkthrough and limitations | Pending review |

Record expected versus observed outcomes, test fixtures, date, and unresolved issues. Do not promote an unverified target to a verified result.

## Reflection and demonstration

Demonstrate a tiny synthetic image and explain the difference between mirroring and rotating.

After evaluation, record: what worked; what did not; which design choice changed and why; how ethical and sustainability constraints affected the result; what evidence supports the conclusion; and the next decision. A capstone is complete only when its claims and limitations can be independently explained.
