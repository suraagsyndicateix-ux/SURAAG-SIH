# SURAAG AI: Production Infrastructure, Server Costs & Economic Feasibility Report
**Document ID:** SURAAG-INR-2026-VI  
**Platform:** Suraag AI Forensic Suite  
**Currency:** Indian Rupees (₹ INR)  
**Classification:** CONFIDENTIAL / LAW ENFORCEMENT COMMERCIAL PROPOSAL  

---

## Executive Summary & Feasibility Verdict
* **Feasibility Verdict:** HIGHLY PROFITABLE (Gross Margins: 51% – 91%)
* **Processing Cost per Forensic Case:** **₹406 / case** (Includes 3D ballistic raycasting, CCTV vision AI, speech transcription & LLM reasoning)
* **Standardized SaaS Seat Pricing:** **₹18,000 – ₹25,000 / investigator seat / month**
* **Estimated Payback Period:** **Under 2.5 months**

---

## 1. Global Financial & Operational Sizing Matrix (In Rupees ₹)

| Tier Level | Target Department / Scope | Monthly Cost (₹) | Annual Cost (₹) | Case Capacity | Infrastructure Cost / Seat |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | Starter / District Police | ₹73,060 / mo | ₹8.76 Lakhs / yr | 50 – 100 cases / mo | ~₹2,435 / seat / mo |
| **Tier 2** | State Police / CID Baseline | ₹4,06,436 / mo | ₹48.77 Lakhs / yr | 500 – 1,500 cases / mo (1,000 baseline) | ₹1,625 / seat / mo |
| **Tier 3** | National Security / CBI / NIA | ₹17,76,250 / mo | ₹2.13 Crore / yr | 5,000 – 20,000 cases / mo | ~₹888 / seat / mo |

---

## 2. Workload Hardware Sizing & Component Specification

| System Workload Component | Recommended Hardware & Specs | RAM & VRAM | Storage / Bandwidth | Scaling Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **Web App & API Gateway Cluster** | 4 – 16 vCPUs (Intel Xeon / AMD EPYC) | 16 GB – 64 GB ECC | 100 GB NVMe OS | Auto-scaling K8s / ECS Pods |
| **Forensic PostgreSQL Database** | 4 – 8 vCPUs (AWS RDS db.r6g.xlarge) | 32 GB – 64 GB RAM | 1 TB – 4 TB NVMe SSD | Primary-Replica Multi-AZ HA |
| **Vector Database (pgvector / Qdrant)** | 4 vCPUs Dedicated Node | 16 GB In-Memory Index | 250 GB Fast SSD IOPS | HNSW Sharded Indexing |
| **High-Throughput Redis Cache** | 2 vCPUs Dedicated Node | 8 GB – 16 GB RAM | Append-Only (AOF) Persistent | Cluster Mode Replication |
| **Vision AI & Video Forensics (YOLO/Face)** | NVIDIA L4 / A10G (24GB VRAM) | 32 GB Host RAM | 500 GB Scratch NVMe | Event-driven Spot GPU Queue |
| **3D Ballistics & Physics Raycasting** | 8 vCPUs High Compute Node | 16 GB RAM | Ephemerally Cached | Asynchronous BullMQ Queue |
| **Evidence Vault (CCTV, Scans, Audio)** | AWS S3 / Cloudflare R2 / MinIO | Managed Cloud S3 | 15 TB – 100 TB Storage | Hot → Warm → Cold Glacier Tiering |

---

## 3. Overall Cost Distribution (Tier 2 Baseline: ₹4.06 Lakhs / Month)

* **Server & Cloud Infrastructure:** **₹1,97,750 / month** (48.7%)
  * *Compute, RDS Database, Vector DB, Redis, GPU Workers, S3 Vault, AI Reasoning APIs, WAF & APM*
* **DevOps, Security & Compliance SLA:** **₹2,08,686 / month** (51.3%)
  * *24/7 Production SLA, Kernel Patching, SecOps, CERT-In & SOC2 Compliance Audits*
* **Total Baseline Monthly Cost (TCO):** **₹4,06,436 / month** (100.0%)
  * *Annual Equivalent: ₹48,77,232 / year • Average Unit Cost: ₹406 / case processed*

---

## 4. Itemized Monthly Production & Maintenance Cost Breakdown (Tier 2 Baseline)

| Infrastructure / Service Layer | Hardware Specification & Sizing | Monthly Cost (₹ INR) | Annual Cost (₹ INR) |
| :--- | :--- | :---: | :---: |
| Application Server Cluster (Node/React) | 2x Dedicated Nodes (8 vCPU, 16 GB RAM each) for API & UI | ₹24,500 | ₹2,94,000 |
| Managed Relational DB (PostgreSQL) | AWS RDS db.r6g.xlarge (4 vCPU, 32 GB RAM, 1TB NVMe, Multi-AZ) | ₹33,250 | ₹3,99,000 |
| Vector Database (pgvector / Qdrant) | Dedicated 4 vCPU, 16 GB RAM, 200 GB SSD (Dossier indexing) | ₹12,250 | ₹1,47,000 |
| High-Speed In-Memory Cache (Redis) | AWS ElastiCache Redis Cluster (2 nodes, 8 GB RAM in-memory) | ₹8,312 | ₹99,744 |
| Evidence Vault Storage (CCTV & Files) | 15 TB Tiered (5TB Hot + 10TB Warm/Cold S3 Glacier / R2) | ₹10,062 | ₹1,20,744 |
| Dedicated GPU AI Worker (NVIDIA) | NVIDIA A10G (24GB VRAM, 4 vCPU, 16GB RAM) 3D & Vision | ₹36,750 | ₹4,41,000 |
| AI Reasoning LLM APIs (Gemini/OpenAI) | Google Gemini 1.5 Flash + Pro hybrid (120M tokens/month) | ₹28,000 | ₹3,36,000 |
| Audio Forensics / Whisper STT | 250 Hours witness audio transcription & diarization | ₹7,875 | ₹94,500 |
| WAF, DDoS Shield & Egress Bandwidth | Cloudflare Enterprise WAF + 3 TB Outbound Data Egress | ₹15,750 | ₹1,89,000 |
| Monitoring, APM & Sentry Logging | Datadog Infra + Sentry Error Tracking + Grafana Cloud | ₹15,312 | ₹1,83,744 |
| Disaster Recovery & Encrypted Backups | Automated daily encrypted KMS snapshots & multi-region replication | ₹5,689 | ₹68,268 |
| **Subtotal: Server & Cloud Hosting** | **Compute, Databases, Storage, GPUs, AI APIs, WAF & APM** | **₹1,97,750** | **₹23,73,000** |
| 24/7 DevOps, Security & Patching SLA | Automated CI/CD, rolling updates, kernel security patches & incident SLA | ₹1,22,500 | ₹14,70,000 |
| Forensic Compliance & Audit Overhead | Amortized monthly cost for CERT-In / SOC2 pen-tests & audit compliance | ₹86,186 | ₹10,34,232 |
| **Subtotal: Maintenance & Compliance SLA** | **DevOps Engineering, SecOps, 24/7 SLA & CERT-In / SOC2 Audits** | **₹2,08,686** | **₹25,04,232** |
| **TOTAL OPERATIONAL COST (TCO)** | **Exact Sum of All 13 Line Items (1,000 Cases/mo Baseline)** | **₹4,06,436 / mo** | **₹48,77,232 / yr** |

---

## 5. Comparative Deployment Tiers in Indian Rupees (₹)

| Metric / Department Scale | Tier 1: District Police | Tier 2: State CID / Police | Tier 3: National Security (CBI/NIA) |
| :--- | :--- | :--- | :--- |
| **Monthly Active Cases** | 50 – 100 cases | 500 – 1,500 cases (1,000 baseline) | 5,000 – 20,000 cases |
| **Active Investigators** | 10 – 30 officers | 100 – 300 officers | 1,000 – 3,000+ officers |
| **Total CPU & Memory** | 8 vCPU / 32 GB RAM | 32 vCPU / 128 GB RAM | 128+ vCPU / 512 GB RAM |
| **Evidence Storage (Annual)** | 2 TB – 5 TB | 20 TB – 50 TB | 200 TB – 1 PB (Sovereign) |
| **GPU Infrastructure** | Serverless / On-Demand | 1x Dedicated A10G / L4 | Cluster (4x NVIDIA H100) |
| **Monthly Server & Cloud Cost** | ₹38,060 / mo | ₹1,97,750 / mo | ₹10,93,750 / mo |
| **Monthly Maintenance & SLA** | ₹35,000 / mo | ₹2,08,686 / mo | ₹6,82,500 / mo |
| **Total Monthly Cost (INR)** | **₹73,060 / mo** | **₹4,06,436 / mo (~₹4.06 Lakh)** | **₹17,76,250 / mo (~₹17.76 Lakh)** |
| **Total Annual Cost (INR)** | **₹8.76 Lakhs / yr** | **₹48.77 Lakhs / yr** | **₹2.13 Crore / yr** |

---

## 6. Unit Economics & Commercial Pricing Model (In ₹ Rupees)

* **Infrastructure Processing Cost / Case:** **₹406** (Per case: 3D raycasting, video, audio, AI reasoning)
* **Standardized Seat Pricing:** **₹18,000 – ₹25,000** (Per Investigator / Month)
* **Projected Gross Profit Margin:** **51% – 91%** (High-Margin Enterprise SaaS Model)

---

## 7. Revenue vs Cost Projection Model (Annualized in Rupees ₹)

| Client Agency Tier | Officer Seats / Scale | Annual OpEx (₹) | Annual Revenue (₹) | Net Annual Profit (₹) | Gross Margin % |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **District Police (5 Districts)** | 100 Seats (@ ₹18,000/seat/mo) | ₹43.83 Lakhs | ₹2.16 Crore | +₹1.72 Crore | **79.7%** |
| **State Police Force (1 State)** | 500 Seats (@ ₹20,000/seat/mo) | ₹1.08 Crore | ₹12.00 Crore | +₹10.92 Crore | **91.0%** |
| **National Rollout (Multi-Agency)** | 2,500 Seats (@ ₹16,000/seat/mo) | ₹23.36 Crore | ₹48.00 Crore | +₹24.64 Crore | **51.3%** |

---

## 8. Key Cost Optimization Strategies in Rupees (Save up to 52%)

1. **Compute & GPU Cost Reduction:**
   * **1-Year Reserved Cloud Instances:** Cuts AWS RDS & EC2 costs by **38%** (saves ~₹2.2 Lakhs/year).
   * **Spot GPU Instances:** Run asynchronous CCTV video face indexing on Spot instances at a **65% discount** (saves ~₹2.8 Lakhs/year).
   * **Local Quantized LLMs (vLLM / Llama 3):** Host routine summarization locally on the existing GPU to eliminate **₹1.8 Lakhs/year** in commercial API fees.

2. **Storage & Bandwidth Engineering:**
   * **Cloudflare R2 Object Storage:** Zero egress fees for high-res 4K CCTV and 3D evidence downloads, saving over **₹45,000/month**.
   * **Automated S3 Glacier Lifecycle:** Cases older than 90 days migrate to Glacier Deep Archive (**₹0.086/GB/mo**), reducing storage bills by **85%**.
   * **H.265 / WebP Compression:** Reduces CCTV evidence ingestion size by 45%.

---

## 9. Conclusion
At an infrastructure cost of just **₹406 per case**, Suraag AI delivers exceptional return on investment for law enforcement agencies, saving hundreds of manual forensic hours while generating **51% to 91% net gross profit margins** for the enterprise operator.
