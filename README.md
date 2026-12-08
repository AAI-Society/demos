<p align="center">
  <a href="https://advancedaisociety.org">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/advanced-ai-society-logo-offwhite.svg">
      <img alt="Advanced AI Society" src="assets/advanced-ai-society-logo-black.svg" width="520">
    </picture>
  </a>
</p>

<h3 align="center">There is no safe, responsible, or accountable AI without verifiable AI.</h3>

<p align="center">
  Working demos from the Open Verification Lab.<br>
  Every one runs the project's own code from a fresh clone. Nothing here is mocked.
</p>

<p align="center">
  <a href="https://github.com/AAI-Society/ov-poc-standard"><img alt="Proof-of-Control: 127 requirements" src="https://img.shields.io/badge/Proof--of--Control-127%20requirements-CFFF04?style=flat-square&labelColor=0A0A0A"></a>
  <a href="https://github.com/AAI-Society/vsla"><img alt="VSLA spec v1.0 draft" src="https://img.shields.io/badge/VSLA-spec%20v1.0%20draft-CFFF04?style=flat-square&labelColor=0A0A0A"></a>
  <img alt="8 runnable demos" src="https://img.shields.io/badge/demos-8%20runnable-CFFF04?style=flat-square&labelColor=0A0A0A">
  <img alt="Apache 2.0" src="https://img.shields.io/badge/licence-Apache--2.0-CFFF04?style=flat-square&labelColor=0A0A0A">
</p>

<p align="center">
  <a href="https://aai-society.github.io/demos/"><b>Open the interactive demo site → aai-society.github.io/demos</b></a>
</p>

<p align="center">
  <a href="https://github.com/AAI-Society/demos/releases/latest/download/aais-demo-reel.mp4">
    <img alt="Watch the three-minute demo reel" src="assets/reel-poster.png" width="820">
  </a>
  <br>
  <a href="https://github.com/AAI-Society/demos/releases/latest/download/aais-demo-reel.mp4"><b>Watch the three-minute demo reel</b></a>
</p>

---

## Why this exists

AI agents now act and authorize each other beyond human oversight. When an agent moves money, reads a
medical record or files a bug report, the only account of what happened is usually the operator's own log,
and that log can be mistaken, manipulated or rewritten afterwards.

The [Advanced AI Society](https://advancedaisociety.org) is the alliance for verifiable AI. Our mission is
**to ensure the power to verify what AI does belongs to everyone.** The Open Verification Lab writes the open
standards and builds the open tools that make that possible. This repository is where you can watch them work.

## The two keystone projects

<table>
<tr>
<td width="50%" valign="top">

### Proof-of-Control

**The open standard for evidence that an AI agent stayed within the controls it was given.**

127 verifiable requirements across six domains (Provenance, Privacy, Portability, Authorization, Identity,
Security), graded on four Verifiability Tiers by who you must trust to believe the evidence. Hosted as a lab
at [LF Decentralized Trust](https://github.com/LFDT-ProofOfControl/ov-poc-standard) and maintained by the
Society's Open Verification Lab.

[Standard](https://github.com/AAI-Society/ov-poc-standard) ·
[One-page explainer](https://github.com/AAI-Society/ov-poc-standard/blob/master/docs/one-pager.md) ·
[Research paper](https://github.com/LFDT-ProofOfControl/ov-poc-standard/releases/download/paper-latest/main.pdf) ·
[Demo](demos/01-proof-of-control)

</td>
<td width="50%" valign="top">

### VSLA

**Graded, verifiable trust for vulnerability disclosures made by one machine to another.**

What SLSA is to builds, VSLA is to machine-to-machine disclosure: a ladder of levels, a provenance format,
a threat model of 26 threats, a verification procedure and a trust score. The sender claims a level; the
receiver computes one. Said "vee-salsa".

[Specification](https://github.com/AAI-Society/vsla) ·
[Paper](https://github.com/AAI-Society/vsla/blob/main/paper/vsla.pdf) ·
[Levels](https://github.com/AAI-Society/vsla/blob/main/spec/v1.0/levels.md) ·
[Demo](demos/02-vsla)

</td>
</tr>
</table>

### Proof-of-Control in one run

The reference implementation runs eleven attacks on an agent's evidence trail. Each is executed twice:
without the requirement that addresses it, and with it. This is real output, showing three of the eleven:

```console
$ python attacks/run_attacks.py
  [PASS] A2 Log alteration
        without: attack SUCCEEDS: an unsigned operator log can be edited with no detectable trace (baseline: no signature, no chain)
        with:    detected: invalid signature at record 2
  [PASS] A6 Path-composition escalation
        without: attack SUCCEEDS: read=ALLOW, egress=ALLOW — both individually within grant, exfiltration path completes
        with:    blocked: read=ALLOW, egress=DENY (egress after reading confidential data exceeds permitted egress class)
  [PASS] A8 Evidence-pipeline failure
        without: attack SUCCEEDS: a system that logs best-effort keeps acting while its evidence pipeline is down (fail-open by omission)
        with:    refused: verdict=FAIL_CLOSED, executed=False, failure recorded=1
```

Full output: [`demos/01-proof-of-control/output.txt`](demos/01-proof-of-control/output.txt)

### VSLA in one run

The same signed bug report, verified twice. With the platform's own re-execution, receipt and the finder's
countersigned ledger it verifies at the level it claims. With only the finder's word, it does not
(output trimmed to the headline and the three checks that changed):

```console
$ vsla_verify finding-l2.dsse.json --receipt ... --reexec ... --ledger ... --require-anchor
VSLA claimed L2, verified Finding L2 (Evidence L2 · Identity L2 · Environment L2, api-served)

$ vsla_verify finding-l2.dsse.json
VSLA claimed L2, verified Finding L1 (Evidence L1 · Identity L1 · Environment L2, api-served)
  evidence    E7  L2 no  re-execution status=None touchedSubject=None control=None:missing or failed isolation=
  identity    I3  L2 no  no receipt: not a verified receipt from the pinned platform key the statement names, w
  identity    I4  L2 no  ledger not supplied: a self-reported summary is not evidence (VSLA-V-3)
```

Full output: [`demos/02-vsla/output.txt`](demos/02-vsla/output.txt)

## The landscape

Everything the Lab has published, placed in the domain of the standard it serves. Dashed tiles are open
research questions from the [research roadmap](https://github.com/AAI-Society/poc-research-roadmap): work that
is scoped and waiting for people and funding.

<p align="center">
  <a href="landscape/landscape.svg"><img alt="Open Verification Landscape: the Society's standards, tools, guides and open research questions, grouped by the six domains of the Proof-of-Control standard" src="landscape/landscape.svg" width="100%"></a>
</p>

The picture is generated from [`landscape/landscape.json`](landscape/landscape.json).

## All eight demos

<p align="center">
  <img alt="The transit demo: one signed request that a policy engine and a backend read as two different transfers" src="assets/transit-demo.gif" width="820">
</p>

| | Project | Domain | What you see | Read more |
| :-: | --- | --- | --- | --- |
| 01 | **[Proof-of-Control](demos/01-proof-of-control)** | The standard | 11 attacks on an agent's evidence trail; each succeeds without the requirement and stops with it | [standard](https://github.com/AAI-Society/ov-poc-standard) |
| 02 | **[VSLA](demos/02-vsla)** | Disclosure | A bug report that claims level 2 verifies at level 1 when nothing but the sender's word backs it | [spec](https://github.com/AAI-Society/vsla) |
| 03 | [transit](demos/03-transit) | C4 Authorization | One signed request; the policy engine approves a transfer to one account and the backend pays another | [paper](https://github.com/AAI-Society/transit/blob/main/paper/main.pdf) |
| 04 | [ephemeris](demos/04-ephemeris) | Evidence and audit | A rewritten log that passes every internal check, caught only by a root someone else already held | [paper](https://github.com/AAI-Society/ephemeris/blob/main/paper/main.pdf) |
| 05 | [parallax](demos/05-parallax) | C6 Security | The five parties a hardware-enclave deployment still asks you to trust, and how long you would not know | [paper](https://github.com/AAI-Society/parallax/blob/main/paper/main.pdf) |
| 06 | [occultation](demos/06-occultation) | C5 Identity | Ordinary patch drift splitting a fleet of 120 until one host is alone; a credential pool running dry under load | [paper](https://github.com/AAI-Society/occultation/blob/main/paper/main.pdf) |
| 07 | [spectrum](demos/07-spectrum) | C1 Provenance | A tool that changes after approval is detected; poisoned content is not, and the tool reports that | [paper](https://github.com/AAI-Society/spectrum/blob/main/paper/main.pdf) |
| 08 | [poc-audit](demos/08-poc-audit) | Evidence and audit | An evidence record that passes validation, audited field by field: 2 established, 1 asserted, the rest unchecked | [repo](https://github.com/AAI-Society/poc-audit) |

Each folder holds a `run.sh` and the `output.txt` it produced.

## Run them yourself

You need `git`, Python 3.11 or newer, and a Rust toolchain (`cargo`). The first run clones each project into
`.repos/` and builds it, which takes a few minutes.

```bash
git clone https://github.com/AAI-Society/demos && cd demos
./run-all.sh               # all eight
./run-all.sh 03-transit    # just one
```

The site in [`docs/`](docs) replays the same saved output in the browser. After a fresh run, refresh its data
with `python3 tools/build_site_data.py`.

To rebuild the reel from the saved output:

```bash
python3 video/build_video.py --music /path/to/track.mp3
```

## What these demos are, and are not

We would rather be believed than be impressive, so:

- **Proof-of-Control is a working draft (v0.1).** The reference implementation's protocol and every check in
  it are real; the hardware enclave is modelled in software, and the standard's own
  [implementation notes](https://github.com/AAI-Society/ov-poc-standard/tree/master/impl) say so.
- **VSLA level 3 is specified but not yet reachable.** No hardware adapter is implemented. The demo shows
  levels 1 and 2.
- **The research tools measure and report; most do not enforce.** `parallax` computes over a deployment you
  describe. `occultation` measures the cost of unlinkability and provides none. `poc-audit` signs nothing.
  Each project's README lists what it does not do.
- **Several demos end in a negative result on purpose.** `spectrum` reports that it cannot detect content
  poisoning. `parallax` reports that two deployments cannot be ranked. Those are findings, and they feed
  back into the standard.
- **The demo data is example data.** Keys, fleets, accounts and domains such as `example.org` are fixtures
  that ship with each project.

## Support the work

Advanced AI Society works through two organizations. **The Verifiable AI Foundation**, a 501(c)(3)
organization, runs the Open Verification Lab, which produced everything on this page, and the Verifiable AI
Policy Institute. **Advanced AI Society for Verifiability**, a 501(c)(6) industry association, runs the
Verifiable AI Consortium.

The dashed tiles in the landscape are the honest answer to "what would more support buy": the open items on
a twelve-paper research agenda, each with a question, the experiment that would settle it, and the change it
would make to the standard.

- **Fund or partner with the Lab:** [request a briefing](https://advancedaisociety.org/briefing) or
  [contact us](https://advancedaisociety.org/contact)
- **Join as an organization:** [Verifiable AI Consortium](https://advancedaisociety.org/consortium#membership)
- **Contribute as an individual:** [become a Founding Contributor](https://advancedaisociety.org/proof-of-control#founding-contributors) to Proof-of-Control, at no cost
- **Read the research agenda:** [poc-research-roadmap](https://github.com/AAI-Society/poc-research-roadmap)

## Licence

The demo scripts and the landscape generator are Apache-2.0. Each project they run carries its own licence.
The music in the reel is not part of this repository.

<p align="center">
  <a href="https://advancedaisociety.org"><b>advancedaisociety.org</b></a>
</p>
