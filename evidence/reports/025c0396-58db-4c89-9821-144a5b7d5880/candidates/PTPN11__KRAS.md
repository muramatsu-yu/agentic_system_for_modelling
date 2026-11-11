## Edge: PTPN11 -> KRAS

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: candidate-node review (shortlist A, PTPN11/SHP2). Literal edge [PTPN11, stimulation, KRAS]. Context: human EML4-ALK V1 lung adenocarcinoma. The supplied reference was fetched, and one search_articles call was made. Some articles surfaced by the PTPN11 -> SOS1 and ALK -> PTPN11 searches were reused through the shared batched metadata. Abstracts only.

### Evidence summary
SHP2 positively regulates RAS activation. Its activity is needed for SOS1-mediated RAS-GTP loading in nucleotide-cycling KRAS-mutant and RTK-driven cancers. In ALK-rearranged NSCLC cells, combined SHP2 and ALK inhibition blocks RAS/ERK reactivation or suppresses RAS/MAPK signalling. A separate, more direct mechanism has also been reported: SHP2 dephosphorylates Ras at pY32, which increases Raf binding. That work used an H-Ras G12V glioma model and generic "Ras" reagents. Direction and positive sign are supported. Most evidence is indirect (via SOS1), and evidence specific to KRAS rather than RAS isoforms in general is limited.

### Supporting evidence
- PMID 26617336 (DOI: 10.1038/ncomms9859): Mouse astrocytes from H-Ras G12V knock-in mice, glioma cell lines, patient GBM specimens, xenograft and transgenic models. SHP2 binds Ras and dephosphorylates Src-phosphorylated Ras pY32, increasing Ras–Raf association and ERK signalling. SHP2 inhibition reduced tumour growth. Direct enzymatic mechanism. HRAS/generic Ras, glioma, not KRAS- or ALK-specific. Abstract only.
- PMID 30104724 (DOI: 10.1038/s41556-018-0169-1): Human cancer models with nucleotide-cycling oncogenic KRAS, NF1 loss or class 3 BRAF, treated with the SHP2 inhibitor RMC-4550. SHP2 inhibition lowered RAS-GTP-dependent signalling by disrupting SOS1-mediated RAS-GTP loading. Indirect (via SOS1). Includes KRAS-mutant models. Abstract only.
- PMID 29505033 (DOI: 10.1038/nm.4497): Human ALK-rearranged NSCLC patient-derived cells resistant to ALK-TKIs. SHP099 plus ceritinib prevented compensatory RAS and ERK1/2 reactivation. Indirect. ALK NSCLC context (resistance setting). RAS isoform not specified in the abstract.
- PMID 37339995 (DOI: 10.1038/s41598-023-37006-2): Human EML4-ALK NSCLC lines H3122 and H2228. SHP099 plus alectinib synergistically suppressed RAS/MAPK signalling and viability. Indirect. RAS isoform not specified. Abstract only.

### Conflicting or context-specific evidence
- The best-supported mechanism places SHP2 upstream of SOS1 [30104724]. In a model that already contains SOS1 -> KRAS, a direct PTPN11 -> KRAS edge would partly double-count this route. The only direct-on-RAS mechanism (pY32 dephosphorylation [26617336]) comes from an HRAS-driven glioma model and has not been shown for KRAS in ALK+ NSCLC in the reviewed abstracts.
- EML4-ALK NSCLC cells are KRAS wild-type, which suits the SOS1-dependent, nucleotide-cycling mechanism. Still, the reviewed ALK studies [29505033, 37339995] report "RAS" without isoform resolution, and one is in the TKI-resistant setting.

### Excluded references
- PMID 36820830 (DOI: 10.1084/jem.20221563): Background assertion only. The abstract asserts that SHP2 acts upstream of SOS1/2 to enable RAS activation, but the study is a resistance CRISPR screen and does not test SHP2 -> RAS coupling.
- PMID 40250775 (DOI: 10.1016/j.bbadis.2025.167859): Abstract insufficient. Pathway co-modulation in KRAS Q61H NCI-H460 cells. Does not isolate SHP2 -> KRAS.

### Open questions for researcher judgment
- With SOS1 a seed, should the model represent SHP2's RAS-activating role as PTPN11 -> SOS1 only, as PTPN11 -> KRAS only, or as both? Both risks redundancy. The literature mostly supports the SOS1-mediated route.
- OmniPath maps this edge to KRAS, but the evidence is isoform-agnostic or HRAS-based. Whether HRAS and NRAS should receive equivalent edges is a researcher decision.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["26617336", "30104724", "29505033", "37339995"], "excluded_pmids": ["36820830", "40250775"], "edge": ["PTPN11", "stimulation", "KRAS"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
