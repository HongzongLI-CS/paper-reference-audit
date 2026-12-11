**English** | [中文](README.zh-CN.md)

# paper-reference-audit

Verify each reference in a paper with Ego and bring corrections back into LaTeX with the original citation keys.

A DOI can resolve even when a citation lists the wrong authors, version, or page range. Give your AI agent a paper PDF, a LaTeX project, or a reference list. The skill checks each entry in manuscript order and shows the original citation, any discrepancies, and links to the sources it checked. After the audit, you can ask for replacement BibTeX entries.

## Installation

Online verification requires the Ego Lite browser and the `ego-browser` skill. Send this prompt to an AI agent that supports Agent Skills to install the audit skill and check both dependencies. [Download Ego Lite](https://lite.ego.app/)

```text
Install paper-reference-audit from https://github.com/HongzongLI-CS/paper-reference-audit. Check whether the Ego Lite browser and the ego-browser skill are installed. If either is missing, follow the instructions at https://lite.ego.app/ to install it. Then confirm that you can open a web page with Ego.
```

## Example audit result

Suppose a manuscript cites Underwood’s *Interference and Forgetting* as `Psychological Review, 64(1): 49`. The author, year, volume, and issue match the publication record. The manuscript gives only the first page. [Publication record](https://doi.org/10.1037/h0044616)

| Field | Manuscript | Verified |
| --- | --- | --- |
| Page range | `49` | `49–60` |
| BibTeX | `pages = {49}` | `pages = {49--60}` |

If the project uses the key `underwood1957interference`, the replacement entry keeps it. Your existing `\cite{underwood1957interference}` still works after you update the `.bib` file.

## How the skill handles difficult entries

- **Multiple versions of a paper.** The skill checks author order, year, and publication details against the version the manuscript cites, whether that is a preprint, conference paper, or journal article. It can report the conference year and the proceedings publication year separately.
- **Conflicting volume or page numbers.** The report shows each source alongside the value it gives. The skill then checks the paper’s first page, the official proceedings, or the cited edition. Fields that remain unresolved are marked for confirmation.
- **A PDF with no citation keys.** The skill looks for an accompanying `.bib` or `.bbl` file, or public LaTeX sources from the authors. If it cannot verify a key, it labels the proposed key as a suggestion.
- **Applying corrections in LaTeX.** You can export complete BibTeX entries for just the references that need changes. The included script can check each original key character by character, run a test build with BibTeX, and show the resulting authors, page ranges, and citation labels. [BibTeX workflow (Chinese)](references/replacement-bib.md)

## Usage examples

Attach your paper or project and ask for the check you need.

> Use paper-reference-audit to check every reference in this paper. Link to the verification sources for each entry and list any changes I need to make.

> Based on the audit report, give me only the BibTeX entries I need to replace. Keep the project’s original citation keys and run a test build with the paper’s .bst file.

> Recheck the three references flagged for conflicting volume, issue, or page numbers. Identify which version of the paper each source describes.

For long reference lists, the skill can produce a searchable local HTML report. You can reuse verified records in later revisions. [Skill instructions (Chinese)](SKILL.md)

The BibTeX validation script requires Python 3 and `bibtex`. [Validation script](scripts/validate_replacements.py)
