# Awesome Legaltech [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![GitHub Stars](https://img.shields.io/github/stars/chen-friedman/awesome-legaltech?style=social)](https://github.com/chen-friedman/awesome-legaltech) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

<div align="center">

### **Open-Source Legal Technology & AI Resources**

*Open tools, datasets, and communities for legal professionals and developers*

[![Legal Tech](https://img.shields.io/badge/Legal%20Tech-Open%20Source-blue?style=for-the-badge&logo=scale&logoColor=white)](https://github.com/topics/legal-tech)
[![AI Powered](https://img.shields.io/badge/AI%20Powered-Legal%20Solutions-purple?style=for-the-badge&logo=brain&logoColor=white)](https://github.com/topics/legal-ai)
[![Global Scope](https://img.shields.io/badge/Global-Jurisdiction%20Tagged-green?style=for-the-badge&logo=world&logoColor=white)](https://github.com/topics/global)

**[🇬🇧 English](README.md) | [🇮🇱 עברית](README_HE.md)**

</div>

---

## What's in This List

- **Legal first:** tools, data and models made for legal work, plus one short section of general building blocks
- **Open licenses:** each tool's license is shown, so you can check it before you use it
- **Global scope:** entries are tagged by jurisdiction
- **Honest status:** older tools worth keeping show the year of their last commit

Inclusion is not an endorsement. Many projects are young, so test them before using them on real matters.

---

## Table of Contents

| **Section** | **Entries** |
|---|---|
| [Contract & Document Analysis](#contract--document-analysis) | 7 |
| [Legal Research & Case Law Data/APIs](#legal-research--case-law-dataapis) | 9 |
| [Legal MCP Servers & Agents](#legal-mcp-servers--agents) | 4 |
| [AI Agent Skills for Legal Work](#ai-agent-skills-for-legal-work) | 16 |
| [Document Assembly & Rules-as-Code](#document-assembly--rules-as-code) | 11 |
| [Document Signing](#document-signing) | 4 |
| [E-Discovery & Litigation](#e-discovery--litigation) | 4 |
| [Legal NLP Libraries & Models](#legal-nlp-libraries--models) | 6 |
| [Datasets & Benchmarks](#datasets--benchmarks) | 13 |
| [General-Purpose Building Blocks](#general-purpose-building-blocks) | 25 |
| [Learning, Communities & Curations](#learning-communities--curations) | 7 |

---

## Quick Start Guide

- **Legal professionals:** start with [Contract & Document Analysis](#contract--document-analysis), then [Legal Research & Case Law Data/APIs](#legal-research--case-law-dataapis)
- **Developers:** start with [Legal MCP Servers & Agents](#legal-mcp-servers--agents), [Datasets & Benchmarks](#datasets--benchmarks) and [General-Purpose Building Blocks](#general-purpose-building-blocks)
- **Organizations:** look at [OpenContracts](https://github.com/Open-Source-Legal/OpenContracts) for document analysis and [docassemble](https://github.com/jhpyle/docassemble) for guided forms

---

## Contract & Document Analysis

*Review, extraction and redlining of legal documents*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[Adeu](https://github.com/dealfluence/adeu)** | Lets AI agents edit DOCX files as native Word tracked changes (MCP server and SDKs) | Global | MIT |
| **[AI WorkDeck](https://github.com/AI-WorkDeck/aiworkdeck)** | Matter-based desktop workspace where AI edits arrive as Word tracked changes for approval | Global | AGPL-3.0 |
| **[ContextGem](https://github.com/shcherbak-ai/contextgem)** | Framework for extracting structured data from contracts and other documents, with source references | Global | Apache-2.0 |
| **[Docxodus](https://github.com/JSv4/Docxodus)** | Engine to render, edit, compare and redline DOCX files from .NET, the browser, Python or MCP | Global | MIT |
| **[LawGlance](https://github.com/lawglance/lawglance)** | RAG-based AI legal assistant | Global | Apache-2.0 |
| **[Mike](https://github.com/open-legal-products/mike)** | Self-hostable legal AI workspace: document review, drafting, US case law research and a Word add-in | Global | MIT |
| **[OpenContracts](https://github.com/Open-Source-Legal/OpenContracts)** | Document platform for annotating, analyzing and querying collections of legal documents | Global | MIT |

---

## Legal Research & Case Law Data/APIs

*Legislation, case law and the tools to work with them*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[Caselaw Access Project](https://lil.law.harvard.edu/our-work/caselaw-access-project/)** 🇺🇸 | 6.7M+ US court decisions | United States | Public data |
| **[CourtListener](https://github.com/freelawproject/courtlistener)** 🇺🇸 | Searchable archive of court opinions, dockets and oral arguments, with an API | United States | AGPL-3.0 |
| **[EUR-Lex SPARQL](https://eur-lex.europa.eu/content/help/data-reuse/sparql-endpoint.html)** 🇪🇺 | Official SPARQL access to EU legislation and case law | European Union | Public data |
| **[Eyecite](https://github.com/freelawproject/eyecite)** 🇺🇸 | Fast legal citation extractor | United States | BSD-2-Clause |
| **[Global Law](https://github.com/lexifina/global-law)** 🌍 | Legislation and case law from many jurisdictions as dated Git history | Global | CC0-1.0 (tools); law texts vary |
| **[Juriscraper](https://github.com/freelawproject/juriscraper)** 🇺🇸 | Scrapers for opinions, oral arguments and PACER content | United States | BSD-2-Clause |
| **[Knesset Data Pipelines](https://github.com/hasadna/knesset-data-pipelines)** 🇮🇱 | Open data on Knesset proceedings; successor to the archived Open Knesset | Israel | MIT |
| **[Open Legal Data](https://github.com/openlegaldata/oldp)** 🇩🇪 | German legal data platform and API | Germany | MIT |
| **[UK National Archives](https://nationalarchives.github.io/ds-find-caselaw-docs/public)** 🇬🇧 | Public API for UK court judgments | United Kingdom | Public data |

---

## Legal MCP Servers & Agents

*Connect AI assistants to legal sources and workflows*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[contract-ops-mcp](https://github.com/DrBaher/contract-ops-mcp)** | Exposes nine local contract tools to AI agents: extract, draft, lint, compare, review and more | Global | MIT |
| **[intake-triage-mcp](https://github.com/granolacowboy/intake-triage-mcp)** | Deterministic legal intake triage: practice-area lookup, conflict-screening gate, evaluation harness | Global | Apache-2.0 |
| **[Korean Law MCP](https://github.com/chrisryugj/korean-law-mcp)** 🇰🇷 | Korean statutes, precedents and regulations, with citation checking against the official source | South Korea | MIT |
| **[OpenCaseLaw](https://github.com/jonashertner/opencaselaw)** 🇨🇭 | Swiss case law and legislation with a citation graph, via MCP, REST and bulk download | Switzerland | MIT; data CC0 |
| **[Pasal.id](https://github.com/ilhamfp/pasal)** 🇮🇩 | 200,000+ Indonesian national & regional regulations and Constitutional Court decisions ([pasal.id](https://pasal.id)) with hosted remote MCP server | Indonesia | AGPL-3.0 |

---

## AI Agent Skills for Legal Work

*Instruction sets that AI agents load to perform legal tasks*

> Learn more about Agent Skills at [lawcal.ai/resources/skills](https://lawcal.ai/resources/skills).

### Skill Suites

| **Skill** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[Claude for Legal](https://github.com/anthropics/claude-for-legal)** | Plugins, agents and connectors by practice area: commercial, privacy, employment, litigation, IP and more | Global | Apache-2.0 |

### Legal-Specific Skills

*From [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) — Apache-2.0 licensed*

| **Skill** | **What it does** |
|---|---|
| **[brief](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/brief)** | Daily legal briefing across email, calendar, and contracts |
| **[compliance-check](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/compliance-check)** | Surfaces applicable regulations and required approvals |
| **[compliance-tracking](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/compliance-tracking)** | GDPR/CCPA/DPA review, data subject requests, regulatory monitoring |
| **[legal-response](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/legal-response)** | Templated responses to litigation holds, subpoenas, data requests |
| **[legal-risk-assessment](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/legal-risk-assessment)** | Severity × likelihood risk matrix with escalation criteria |
| **[meeting-briefing](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/meeting-briefing)** | Structured pre-meeting briefing for negotiations/compliance reviews |
| **[review-contract](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/review-contract)** | Contract review against negotiation playbook; generates redlines |
| **[signature-request](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/signature-request)** | Pre-signature checklist + e-signature routing |
| **[triage-nda](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/triage-nda)** | Rapid NDA triage → GREEN / YELLOW / RED routing |
| **[vendor-check](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal/skills/vendor-check)** | Consolidated view of vendor agreements + deadline tracking |

### Jurisdiction-Specific Skills

| **Skill** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[direito-familiar-imobiliario](https://github.com/maiconfuhr/direito-familiar-imobiliario)** 🇧🇷 | Guides laypeople through Brazilian property regularization, divorce and inheritance (in Portuguese; law as of May 2026) | Brazil | MIT |

### Document Processing Skills

*From [anthropics/skills](https://github.com/anthropics/skills)*

| **Skill** | **What it does** |
|---|---|
| **[docx](https://github.com/anthropics/skills/tree/main/skills/docx)** | Create, read, edit Word documents with formatting and templates |
| **[pdf](https://github.com/anthropics/skills/tree/main/skills/pdf)** | Extract text/tables, create, merge/split, and fill PDF forms |
| **[pptx](https://github.com/anthropics/skills/tree/main/skills/pptx)** | Create and edit PowerPoint presentations programmatically |
| **[xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx)** | Create, edit, and analyze spreadsheets with formulas and charts |

---

## Document Assembly & Rules-as-Code

*Generate legal documents and express legal logic as code*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine)** 🇺🇸 | Court-form automation toolkit for docassemble | United States | MIT |
| **[Blawx](https://github.com/Lexpedite/blawx)** | Visual Rules-as-Code environment *(last commit 2024)* | Global | MIT |
| **[Catala](https://github.com/CatalaLang/catala)** | Programming language for faithful statute implementation | Global | Apache-2.0 |
| **[Clarvia](https://github.com/clarvia-org/clarvia-graph)** 🌍 | Bereavement checklists and guidance with source-backed legal deadlines, built on a knowledge graph | Global | EUPL-1.2 |
| **[docassemble](https://github.com/jhpyle/docassemble)** | Expert-system platform for guided interviews and document assembly | Global | MIT |
| **[elder-fraud-toolkit](https://github.com/stepuplaw/elder-fraud-toolkit)** 🇺🇸 | In-browser credit-freeze letters for all three US bureaus, including the POA/guardianship route | United States | MIT |
| **[Indigo](https://github.com/laws-africa/indigo)** | Platform for managing, consolidating and publishing legislation in Akoma Ntoso XML | Global | LGPL-3.0 |
| **[LEOS](https://code.europa.eu/leos/core)** 🇪🇺 | Legislative drafting platform using Akoma Ntoso XML | European Union | EUPL-1.2 |
| **[micar-whitepaper-linter](https://github.com/sebastianfoerste/micar-whitepaper-linter)** 🇪🇺 | MiCAR Annex I-III disclosure duties as deterministic, pinpoint-cited checks | European Union | MIT |
| **[OpenFisca](https://github.com/openfisca/openfisca-core)** | Engine for modelling tax and benefit legislation | Global | AGPL-3.0 |
| **[python-docx-template](https://github.com/elapouya/python-docx-template)** | Jinja2-based templates for generating Word documents | Global | LGPL-2.1 |

---

## Document Signing

*Open-source e-signature platforms*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[Documenso](https://github.com/documenso/documenso)** | Self-hostable DocuSign alternative | Global | AGPL-3.0 |
| **[DocuSeal](https://github.com/docusealco/docuseal)** | Document filling and signing platform | Global | AGPL-3.0 |
| **[OpenSign](https://github.com/OpenSignLabs/OpenSign)** | DocuSign alternative with self-hosting | Global | AGPL-3.0 (parts separate) |
| **[sign-cli](https://github.com/DrBaher/sign-cli)** | Offline PDF signing from the command line or MCP, with verification and an audit trail | Global | MIT |

---

## E-Discovery & Litigation

*Processing, review and annotation of evidence*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[Apache Tika](https://github.com/apache/tika)** | Extracts text and metadata from 1000+ file types | Global | Apache-2.0 |
| **[doccano](https://github.com/doccano/doccano)** | Text annotation for NLP training data | Global | MIT |
| **[FreeEed](https://github.com/shmsoft/FreeEed)** | eDiscovery processing: OCR, indexing and metadata | Global | Apache-2.0 |
| **[Label Studio](https://github.com/HumanSignal/label-studio)** | Data labeling, usable for legal document annotation | Global | Apache-2.0 |

---

## Legal NLP Libraries & Models

*Language models and libraries built for legal text*

| **Project** | **What it does** | **Jurisdiction** | **License** |
|---|---|---|---|
| **[Blackstone](https://github.com/ICLRandD/Blackstone)** | spaCy pipeline for long-form legal text *(last commit 2021)* | Global | Apache-2.0 |
| **[InLegalBERT](https://github.com/Law-AI/pretraining-bert)** 🇮🇳 | BERT models and recipes for Indian law | India | MIT |
| **[LEGAL-BERT](https://huggingface.co/nlpaueb/legal-bert-base-uncased)** | BERT models for contracts, ECHR and EU law | EU / Global | CC-BY-SA-4.0 |
| **[Legal-HeBERT](https://github.com/avichaychriqui/Legal-HeBERT)** 🇮🇱 | BERT model for Hebrew legal and legislative text | Israel | GPL-3.0 |
| **[LeXLMs](https://github.com/coastalcph/lexlms)** | Corpora and probing tasks for legal language models | Multilingual | Not stated |
| **[LexNLP](https://github.com/LexPredict/lexpredict-lexnlp)** | Information extraction from legal text in Python *(last commit 2023)* | Global | AGPL-3.0 |

---

## Datasets & Benchmarks

*Training data and evaluation for legal AI*

| **Dataset** | **Content** | **Coverage** | **Best for** |
|---|---|---|---|
| **[CaseHOLD](https://github.com/reglab/casehold)** 🇺🇸 | Case holdings, with task baselines | United States | Legal reasoning |
| **[crowd-transcribe-v5](https://huggingface.co/datasets/ivrit-ai/crowd-transcribe-v5)** 🇮🇱 | 388 hours of transcribed Hebrew speech | Israel | Hebrew speech models |
| **[CUAD](https://github.com/The-Atticus-Project/cuad)** | Contract clause annotations, with code | Global | Contract understanding |
| **[Harvey LAB](https://github.com/harveyai/harvey-labs)** | Legal work tasks with documents and grading rubrics, plus a harness to run and score agents | Global | Evaluating legal AI agents |
| **[ivrit.ai datasets](https://github.com/ivrit-ai/ivrit.ai)** 🇮🇱 | Hebrew speech dataset creation platform | Israel | Hebrew model training |
| **[KanoonGPT Indian Case Laws](https://huggingface.co/datasets/KanoonGPT/indian-case-laws)** 🇮🇳 | Metadata for 17.1M Supreme Court and High Court cases, with links to source judgments; not full texts (CC BY 4.0) | India | Case law search and analytics |
| **[LegalBench](https://github.com/HazyResearch/legalbench)** | Legal reasoning tasks | Global | LLM legal reasoning |
| **[LegalBench-RAG](https://github.com/zeroentropy-ai/legalbenchrag)** | Contract retrieval benchmark | Global | RAG evaluation |
| **[LexGLUE](https://github.com/coastalcph/lex-glue)** 🇪🇺🇺🇸 | Multi-task benchmark | EU / US | Legal language understanding |
| **[LEXTREME](https://arxiv.org/html/2301.13126v3)** 🌍 | Multilingual legal tasks | 24 languages | Cross-lingual evaluation |
| **[MultiLegalPile](https://huggingface.co/datasets/joelniklaus/Multi_Legal_Pile)** 🌍 | Multilingual legal corpus | 24 languages | Multilingual models |
| **[Pile of Law](https://github.com/Breakend/PileOfLaw)** 🇺🇸 | Legal and administrative texts | United States | Language model training |
| **[State Notice Laws](https://github.com/mailmanapi/state-notice-laws)** 🇺🇸 | Deposit return, rent increase notice, final paycheck and rental repair laws, one row per state with the statute's words and a link (CC BY 4.0) | United States | Landlord-tenant and final pay questions |

---

## General-Purpose Building Blocks

*Not legal-specific, but commonly useful in legal projects. Kept short on purpose.*

| **Project** | **What it does** | **Use** | **License** |
|---|---|---|---|
| **[CrewAI](https://github.com/crewAIInc/crewAI)** | Framework for role-based AI agents | AI & RAG | MIT |
| **[Docling](https://github.com/docling-project/docling)** | Parses PDF, DOCX, PPTX and HTML | Documents & OCR | MIT |
| **[ExifTool](https://github.com/exiftool/exiftool)** | Reads and writes file metadata | Documents & OCR | GPL-3.0 |
| **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** | Faster Whisper implementation | Transcription | MIT |
| **[Haystack](https://github.com/deepset-ai/haystack)** | Pipelines for document search and question answering | AI & RAG | Apache-2.0 |
| **[Hugging Face Transformers](https://github.com/huggingface/transformers)** | Toolkit for running and fine-tuning transformer models | NLP | Apache-2.0 |
| **[ivrit.ai Whisper Turbo](https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ct2)** 🇮🇱 | Whisper model tuned for Hebrew | Transcription | Apache-2.0 |
| **[LangChain](https://github.com/langchain-ai/langchain)** | Framework for LLM applications and agents | AI & RAG | MIT |
| **[LlamaIndex](https://github.com/run-llama/llama_index)** | Data framework for LLM applications over documents | AI & RAG | MIT |
| **[Logseq](https://github.com/logseq/logseq)** | Privacy-first knowledge management | Notes | AGPL-3.0 |
| **[markitdown](https://github.com/microsoft/markitdown)** | Converts PDF, DOCX, PPTX and more to Markdown | Documents & OCR | MIT |
| **[Microsoft Agent Framework](https://github.com/microsoft/agent-framework)** | Multi-agent framework; successor to the archived AutoGen | AI & RAG | MIT |
| **[Notesnook](https://github.com/streetwriters/notesnook)** | End-to-end encrypted notes | Notes | GPL-3.0 |
| **[OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF)** | Adds a searchable text layer to scanned PDFs | Documents & OCR | MPL-2.0 |
| **[Ollama](https://github.com/ollama/ollama)** | Run language models locally, useful for confidential documents | AI & RAG | MIT |
| **[paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)** | Self-hosted document management | Documents & OCR | GPL-3.0 |
| **[pdfplumber](https://github.com/jsvine/pdfplumber)** | Extracts text, tables and metadata from PDFs | Documents & OCR | MIT |
| **[pgvector](https://github.com/pgvector/pgvector)** | Vector search extension for PostgreSQL | AI & RAG | PostgreSQL |
| **[Qdrant](https://github.com/qdrant/qdrant)** | Vector database for semantic search | AI & RAG | Apache-2.0 |
| **[Sentence Transformers](https://github.com/huggingface/sentence-transformers)** | Text embeddings for semantic search | NLP | Apache-2.0 |
| **[spaCy](https://github.com/explosion/spaCy)** | Industrial-strength NLP in Python | NLP | MIT |
| **[Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF)** | Self-hosted PDF toolbox | Documents & OCR | MIT (some parts proprietary) |
| **[Tesseract](https://github.com/tesseract-ocr/tesseract)** | OCR engine supporting 100+ languages | Documents & OCR | Apache-2.0 |
| **[Whisper](https://github.com/openai/whisper)** | Multilingual speech recognition | Transcription | MIT |
| **[WhisperX](https://github.com/m-bain/whisperX)** | Whisper with word timestamps and speaker identification | Transcription | BSD-2-Clause |

---

## Learning, Communities & Curations

*Where to learn more and meet others in the field*

| **Resource** | **Focus** | **Type** |
|---|---|---|
| **[Awesome Legal Data](https://github.com/openlegaldata/awesome-legal-data)** | Datasets and resources for legal text processing | List |
| **[Awesome Legal NLP](https://github.com/maastrichtlawtech/awesome-legal-nlp)** | Legal NLP research | List |
| **[Awesome Legaltech Israel](https://github.com/chen-friedman/awesome-legaltech-israel)** 🇮🇱 | Israeli law: legislation, court data, MCP servers, agent skills and Hebrew legal NLP | List |
| **[EOLE Conference](https://eolevent.eu)** 🇪🇺 | European open source and free software law event | Conference |
| **[Free Law Project](https://github.com/freelawproject)** 🇺🇸 | Open legal data and software | Organization |
| **[Legal ML Datasets](https://github.com/neelguha/legal-ml-datasets)** | Legal machine learning datasets and tasks | List |
| **[Stanford CodeX](https://law.stanford.edu/codex-the-stanford-center-for-legal-informatics/)** 🇺🇸 | Legal informatics center; hosts the FutureLaw conference | Research center |

---

## Contributing

Suggestions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) for the inclusion rules and the entry format, then open a pull request.

---

## License

<div align="center">

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](http://creativecommons.org/publicdomain/zero/1.0/)

**CC0 1.0 Universal** – No rights reserved. 

*Feel free to copy, remix, and build upon this list.*

`By contributing, you agree to license your contribution under CC0.`

</div>

---

<div align="center">

### **Credits**

**Curated by [Chen Friedman](https://www.linkedin.com/in/chenfriedman/)**  
**Powered by [Lawcal AI](https://lawcal.ai)**

---

**Star this repo if you found it helpful!**

[![GitHub Stars](https://img.shields.io/github/stars/chen-friedman/awesome-legaltech?style=for-the-badge&logo=github)](https://github.com/chen-friedman/awesome-legaltech/stargazers)

**Made with ❤️ for the legal tech community**

</div>
