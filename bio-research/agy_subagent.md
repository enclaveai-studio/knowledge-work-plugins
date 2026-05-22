# Antigravity Subagent Adapter: Bio-research

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-bio-research`
- **Description:** Connect to preclinical research tools and databases (literature search, genomics analysis, target prioritization) to accelerate early-stage life sciences R&D
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-bio-research",
  "description": "Connect to preclinical research tools and databases (literature search, genomics analysis, target prioritization) to accelerate early-stage life sciences R&D",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **instrument-data-to-allotrope:** Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV. Use this skill when scientists need to standardize instrument data for LIMS systems, data lakes, or downstream analysis. Supports auto-detection of instrument types. Outputs include full ASM JSON, flattened CSV for easy import, and exportable Python code for data engineers. Common triggers include converting instrument files, standardizing lab data, preparing data for upload to LIMS/ELN systems, or generating parser code for production pipelines.
- **nextflow-development:** Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when analyzing RNA-seq, WGS/WES, or ATAC-seq data—either local FASTQs or public datasets from GEO/SRA. Triggers on nf-core, Nextflow, FASTQ analysis, variant calling, gene expression, differential expression, GEO reanalysis, GSE/GSM/SRR accessions, or samplesheet creation.
- **scientific-problem-selection:** This skill should be used when scientists need help with research problem selection, project ideation, troubleshooting stuck projects, or strategic scientific decisions. Use this skill when users ask to pitch a new research idea, work through a project problem, evaluate project risks, plan research strategy, navigate decision trees, or get help choosing what scientific problem to work on. Typical requests include "I have an idea for a project", "I'm stuck on my research", "help me evaluate this project", "what should I work on", or "I need strategic advice about my research".
- **scvi-tools:** Deep learning for single-cell analysis using scvi-tools. This skill should be used when users need (1) data integration and batch correction with scVI/scANVI, (2) ATAC-seq analysis with PeakVI, (3) CITE-seq multi-modal analysis with totalVI, (4) multiome RNA+ATAC analysis with MultiVI, (5) spatial transcriptomics deconvolution with DestVI, (6) label transfer and reference mapping with scANVI/scArches, (7) RNA velocity with veloVI, or (8) any deep learning-based single-cell method. Triggers include mentions of scVI, scANVI, totalVI, PeakVI, MultiVI, DestVI, veloVI, sysVI, scArches, variational autoencoder, VAE, batch correction, data integration, multi-modal, CITE-seq, multiome, reference mapping, latent space.
- **single-cell-rna-qc:** Performs quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best practices with MAD-based filtering and comprehensive visualizations. Use when users request QC analysis, filtering low-quality cells, assessing data quality, or following scverse/scanpy best practices for single-cell analysis.
- **start:** Set up your bio-research environment and explore available tools. Use when first getting oriented with the plugin, checking which literature, drug-discovery, or visualization MCP servers are connected, or surveying available analysis skills before starting a new project.

## Required MCP Connections
- `pubmed` (URL: https://pubmed.mcp.claude.com/mcp)
- `biorender` (URL: https://mcp.services.biorender.com/mcp)
- `biorxiv` (URL: https://hcls.mcp.claude.com/biorxiv/mcp)
- `consensus` (URL: https://mcp.consensus.app/mcp)
- `c-trials` (URL: https://hcls.mcp.claude.com/clinical_trials/mcp)
- `chembl` (URL: https://hcls.mcp.claude.com/chembl/mcp)
- `synapse` (URL: https://mcp.synapse.org/mcp)
- `wiley` (URL: https://connector.scholargateway.ai/mcp)
- `owkin` (URL: https://mcp.k.owkin.com/mcp)
- `ot` (URL: https://mcp.platform.opentargets.org/mcp)
- `benchling` (URL: )
