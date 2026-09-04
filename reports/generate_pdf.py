import os
import subprocess
from pypdf import PdfReader

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

  @page {
    size: A4;
    margin: 10mm 11mm 12mm 11mm;
    @bottom-right {
      content: counter(page);
    }
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    color: #1e293b;
    background: #ffffff;
    font-size: 10.5px;
    line-height: 1.45;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }

  .page {
    page-break-after: always;
    page-break-inside: avoid;
    height: 275mm;
    max-height: 275mm;
    position: relative;
    padding-bottom: 24px;
    overflow: hidden;
  }
  .page:last-child {
    page-break-after: avoid;
  }

  /* Header & Branding */
  .doc-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2px solid #0f172a;
    padding-bottom: 8px;
    margin-bottom: 12px;
  }

  .brand-title {
    font-size: 18px;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: #0f172a;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .brand-badge {
    background: #dc2626;
    color: white;
    font-size: 8px;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
  }

  .inr-badge {
    background: #047857;
    color: white;
    font-size: 8px;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
  }

  .doc-meta {
    text-align: right;
    font-size: 9px;
    color: #64748b;
  }

  .doc-meta strong {
    color: #0f172a;
  }

  /* Headings */
  h1 {
    font-size: 16px;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 5px;
    letter-spacing: -0.4px;
  }

  h2 {
    font-size: 12px;
    font-weight: 700;
    color: #0f172a;
    margin: 10px 0 6px 0;
    display: flex;
    align-items: center;
    gap: 6px;
    border-left: 3px solid #dc2626;
    padding-left: 7px;
  }

  h3 {
    font-size: 10.5px;
    font-weight: 700;
    color: #334155;
    margin: 8px 0 4px 0;
  }

  p {
    margin-bottom: 6px;
    color: #334155;
  }

  /* Executive Highlight Cards */
  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 10px;
  }

  .grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-bottom: 10px;
  }

  .grid-2 {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
    margin-bottom: 10px;
  }

  .stat-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px 10px;
    position: relative;
  }

  .stat-card.accent-red { border-top: 3px solid #dc2626; }
  .stat-card.accent-emerald { border-top: 3px solid #059669; }
  .stat-card.accent-blue { border-top: 3px solid #2563eb; }
  .stat-card.accent-amber { border-top: 3px solid #d97706; }

  .stat-label {
    font-size: 8.5px;
    text-transform: uppercase;
    color: #64748b;
    font-weight: 700;
    letter-spacing: 0.4px;
  }

  .stat-val {
    font-size: 15px;
    font-weight: 800;
    color: #0f172a;
    margin: 2px 0 1px 0;
  }

  .stat-sub {
    font-size: 8px;
    color: #64748b;
  }

  /* Callout Banners */
  .callout {
    padding: 8px 10px;
    border-radius: 6px;
    font-size: 9.5px;
    margin-bottom: 10px;
    display: flex;
    gap: 8px;
    align-items: flex-start;
  }

  .callout-success {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    color: #065f46;
  }

  .callout-dark {
    background: #0f172a;
    border: 1px solid #1e293b;
    color: #f8fafc;
  }

  /* Tables */
  table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 8px;
    font-size: 8.8px;
  }

  th {
    background: #0f172a;
    color: #ffffff;
    font-weight: 600;
    text-align: left;
    padding: 5px 7px;
    font-size: 8.5px;
    letter-spacing: 0.3px;
  }

  th:first-child { border-top-left-radius: 5px; }
  th:last-child { border-top-right-radius: 5px; text-align: right; }

  td {
    padding: 4.2px 7px;
    border-bottom: 1px solid #e2e8f0;
    color: #334155;
  }

  td:last-child {
    text-align: right;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    color: #0f172a;
  }

  tr:nth-child(even) td { background: #f8fafc; }

  tr.subtotal-row td {
    background: #f1f5f9;
    font-weight: 700;
    color: #1e293b;
    border-top: 1px solid #cbd5e1;
  }

  tr.total-row td {
    background: #e2e8f0;
    font-weight: 800;
    color: #0f172a;
    border-top: 2px solid #94a3b8;
    border-bottom: 2px solid #0f172a;
  }

  .mono {
    font-family: 'JetBrains Mono', monospace;
  }

  .badge {
    display: inline-block;
    padding: 1.5px 5px;
    border-radius: 4px;
    font-size: 7.5px;
    font-weight: 700;
  }
  .badge-green { background: #dcfce7; color: #15803d; }
  .badge-blue { background: #dbeafe; color: #1e40af; }

  .bar-container {
    background: #e2e8f0;
    height: 5px;
    border-radius: 3px;
    overflow: hidden;
    margin-top: 3px;
  }
  .bar-fill { height: 100%; border-radius: 3px; }
  .bg-emerald { background: #059669; }
  .bg-blue { background: #2563eb; }
  .bg-red { background: #dc2626; }

  .footer-note {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    display: flex;
    justify-content: space-between;
    font-size: 8px;
    color: #94a3b8;
    border-top: 1px solid #e2e8f0;
    padding-top: 4px;
  }
</style>
</head>
<body>

<!-- PAGE 1: EXECUTIVE SUMMARY IN RUPEES -->
<div class="page">
  <div class="doc-header">
    <div>
      <div class="brand-title">
        <span>SURAAG AI</span>
        <span class="brand-badge">CONFIDENTIAL</span>
        <span class="inr-badge">INR (₹) REPORT</span>
      </div>
      <div style="font-size: 10px; font-weight: 600; color: #475569; margin-top: 2px;">
        Production Infrastructure, Server Costs & Economic Feasibility (Rupees ₹)
      </div>
    </div>
    <div class="doc-meta">
      <div><strong>Platform:</strong> Suraag AI Forensic Suite</div>
      <div><strong>Currency:</strong> Indian Rupees (₹ INR)</div>
      <div><strong>Document ID:</strong> SURAAG-INR-2026-VI</div>
    </div>
  </div>

  <div class="callout callout-success">
    <div style="font-size: 15px;">💡</div>
    <div>
      <strong>Economic Feasibility Verdict: HIGHLY PROFITABLE (Gross Margins: 51% – 91%)</strong><br/>
      Suraag AI's cloud infrastructure delivers an exceptionally low processing cost of only <strong>₹406 per forensic case</strong> (including 3D ballistic raycasting, CCTV vision AI, speech transcription, and LLM reasoning). At standardized government & law enforcement SaaS seat pricing (<strong>₹18,000 – ₹25,000 / investigator seat / month</strong>), Suraag AI delivers stellar operational ROI with an estimated payback period of <strong>under 2.5 months</strong>.
    </div>
  </div>

  <h2>1. Global Financial & Operational Sizing Matrix (In Rupees ₹)</h2>
  <div class="grid-4">
    <div class="stat-card accent-blue">
      <div class="stat-label">Tier 1: Starter / District PD</div>
      <div class="stat-val">₹73,060<span style="font-size: 9px; font-weight: 500; color: #64748b;"> /mo</span></div>
      <div class="stat-sub">₹8.76 Lakhs/yr • 50–100 Cases/mo</div>
      <div class="bar-container"><div class="bar-fill bg-blue" style="width: 25%;"></div></div>
    </div>
    <div class="stat-card accent-emerald">
      <div class="stat-label">Tier 2: State Police / CID</div>
      <div class="stat-val">₹4.06 Lakh<span style="font-size: 9px; font-weight: 500; color: #64748b;"> /mo</span></div>
      <div class="stat-sub">₹48.77 Lakhs/yr • 1,000 Cases/mo</div>
      <div class="bar-container"><div class="bar-fill bg-emerald" style="width: 65%;"></div></div>
    </div>
    <div class="stat-card accent-amber">
      <div class="stat-label">Tier 3: National Security / CBI</div>
      <div class="stat-val">₹17.76 Lakh<span style="font-size: 9px; font-weight: 500; color: #64748b;"> /mo</span></div>
      <div class="stat-sub">₹2.13 Crore/yr • 10,000 Cases/mo</div>
      <div class="bar-container"><div class="bar-fill bg-red" style="width: 95%;"></div></div>
    </div>
    <div class="stat-card accent-red">
      <div class="stat-label">Average Unit Cost / Case</div>
      <div class="stat-val">₹406<span style="font-size: 9px; font-weight: 500; color: #64748b;"> /case</span></div>
      <div class="stat-sub">Infra Cost: ₹1,625 / Seat / mo</div>
      <div class="bar-container"><div class="bar-fill bg-emerald" style="width: 82%;"></div></div>
    </div>
  </div>

  <h2>2. Workload Hardware Sizing & Component Specification</h2>
  <table>
    <thead>
      <tr>
        <th>System Workload Component</th>
        <th>Recommended Hardware & Specs</th>
        <th>RAM & VRAM</th>
        <th>Storage / Bandwidth</th>
        <th>Scaling Mechanism</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Web App & API Gateway Cluster</strong></td>
        <td>4 – 16 vCPUs (Intel Xeon / AMD EPYC)</td>
        <td>16 GB – 64 GB ECC</td>
        <td>100 GB NVMe OS</td>
        <td>Auto-scaling K8s / ECS Pods</td>
      </tr>
      <tr>
        <td><strong>Forensic PostgreSQL Database</strong></td>
        <td>4 – 8 vCPUs (AWS RDS db.r6g.xlarge)</td>
        <td>32 GB – 64 GB RAM</td>
        <td>1 TB – 4 TB NVMe SSD</td>
        <td>Primary-Replica Multi-AZ HA</td>
      </tr>
      <tr>
        <td><strong>Vector Database (pgvector / Qdrant)</strong></td>
        <td>4 vCPUs Dedicated Node</td>
        <td>16 GB In-Memory Index</td>
        <td>250 GB Fast SSD IOPS</td>
        <td>HNSW Sharded Indexing</td>
      </tr>
      <tr>
        <td><strong>High-Throughput Redis Cache</strong></td>
        <td>2 vCPUs Dedicated Node</td>
        <td>8 GB – 16 GB RAM</td>
        <td>Append-Only (AOF) Persistent</td>
        <td>Cluster Mode Replication</td>
      </tr>
      <tr>
        <td><strong>Vision AI & Video Forensics (YOLO/Face)</strong></td>
        <td>NVIDIA L4 / A10G (24GB VRAM)</td>
        <td>32 GB Host RAM</td>
        <td>500 GB Scratch NVMe</td>
        <td>Event-driven Spot GPU Queue</td>
      </tr>
      <tr>
        <td><strong>3D Ballistics & Physics Raycasting</strong></td>
        <td>8 vCPUs High Compute Node</td>
        <td>16 GB RAM</td>
        <td>Ephemerally Cached</td>
        <td>Asynchronous BullMQ Queue</td>
      </tr>
      <tr>
        <td><strong>Evidence Vault (CCTV, Scans, Audio)</strong></td>
        <td>AWS S3 / Cloudflare R2 / MinIO</td>
        <td>Managed Cloud S3</td>
        <td>15 TB – 100 TB Storage</td>
        <td>Hot &rarr; Warm &rarr; Cold Glacier Tiering</td>
      </tr>
    </tbody>
  </table>

  <h2>3. Cost Distribution (Tier 2 Baseline: ₹4.06 Lakhs / Month)</h2>
  <div class="grid-3">
    <div class="stat-card">
      <div class="stat-label">Server & Cloud Infrastructure</div>
      <div class="stat-val">₹1,97,750<span style="font-size: 9px;"> (48.7%)</span></div>
      <div class="stat-sub">Compute, RDS, Vector, GPU, S3, APIs, WAF</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">DevOps, Security & SLA Maintenance</div>
      <div class="stat-val">₹2,08,686<span style="font-size: 9px;"> (51.3%)</span></div>
      <div class="stat-sub">24/7 SLA, Patching, CERT-In & SOC2 Audits</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">Total Baseline TCO (1,000 Cases)</div>
      <div class="stat-val">₹4,06,436<span style="font-size: 9px;"> (100%)</span></div>
      <div class="stat-sub">₹48.77 Lakhs/yr • ₹406 / Case Processed</div>
    </div>
  </div>

  <div class="footer-note">
    <span>Suraag AI Architecture & Financial Blueprint (Rupees ₹)</span>
    <span>Page 1 of 3</span>
  </div>
</div>

<!-- PAGE 2: GRANULAR ITEMIZATION IN RUPEES -->
<div class="page">
  <div class="doc-header">
    <div>
      <div class="brand-title">
        <span>SURAAG AI</span>
        <span class="brand-badge">ITEMIZED COSTS</span>
        <span class="inr-badge">RUPEES (₹)</span>
      </div>
      <div style="font-size: 10px; font-weight: 600; color: #475569; margin-top: 2px;">
        Detailed Itemized Breakdown for Servers, RAM, Storage & Maintenance
      </div>
    </div>
    <div class="doc-meta">
      <div><strong>Deployment Baseline:</strong> Tier 2 – State Police Dept (1,000 Cases/mo)</div>
      <div><strong>Scale Capacity:</strong> 100–300 Concurrent Investigators (500–1,500 Cases/mo)</div>
    </div>
  </div>

  <h2>4. Itemized Monthly Production & Maintenance Cost Breakdown (Tier 2 Baseline: ₹4.06 Lakhs/mo)</h2>
  <table>
    <thead>
      <tr>
        <th>Infrastructure / Service Layer</th>
        <th>Hardware Specification & Sizing</th>
        <th style="text-align: right;">Monthly Cost (₹ INR)</th>
        <th style="text-align: right;">Annual Cost (₹ INR)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Application Server Cluster (Node/React)</strong></td>
        <td>2x Dedicated Nodes (8 vCPU, 16 GB RAM each) for API & UI</td>
        <td>₹24,500</td>
        <td>₹2,94,000</td>
      </tr>
      <tr>
        <td><strong>Managed Relational DB (PostgreSQL)</strong></td>
        <td>AWS RDS db.r6g.xlarge (4 vCPU, 32 GB RAM, 1TB NVMe, Multi-AZ)</td>
        <td>₹33,250</td>
        <td>₹3,99,000</td>
      </tr>
      <tr>
        <td><strong>Vector Database (pgvector / Qdrant)</strong></td>
        <td>Dedicated 4 vCPU, 16 GB RAM, 200 GB SSD (Dossier indexing)</td>
        <td>₹12,250</td>
        <td>₹1,47,000</td>
      </tr>
      <tr>
        <td><strong>High-Speed In-Memory Cache (Redis)</strong></td>
        <td>AWS ElastiCache Redis Cluster (2 nodes, 8 GB RAM in-memory)</td>
        <td>₹8,312</td>
        <td>₹99,744</td>
      </tr>
      <tr>
        <td><strong>Evidence Vault Storage (CCTV & Files)</strong></td>
        <td>15 TB Tiered (5TB Hot + 10TB Warm/Cold S3 Glacier / R2)</td>
        <td>₹10,062</td>
        <td>₹1,20,744</td>
      </tr>
      <tr>
        <td><strong>Dedicated GPU AI Worker (NVIDIA)</strong></td>
        <td>NVIDIA A10G (24GB VRAM, 4 vCPU, 16GB RAM) 3D & Vision</td>
        <td>₹36,750</td>
        <td>₹4,41,000</td>
      </tr>
      <tr>
        <td><strong>AI Reasoning LLM APIs (Gemini/OpenAI)</strong></td>
        <td>Google Gemini 1.5 Flash + Pro hybrid (120M tokens/month)</td>
        <td>₹28,000</td>
        <td>₹3,36,000</td>
      </tr>
      <tr>
        <td><strong>Audio Forensics / Whisper STT</strong></td>
        <td>250 Hours witness audio transcription & diarization</td>
        <td>₹7,875</td>
        <td>₹94,500</td>
      </tr>
      <tr>
        <td><strong>WAF, DDoS Shield & Egress Bandwidth</strong></td>
        <td>Cloudflare Enterprise WAF + 3 TB Outbound Data Egress</td>
        <td>₹15,750</td>
        <td>₹1,89,000</td>
      </tr>
      <tr>
        <td><strong>Monitoring, APM & Sentry Logging</strong></td>
        <td>Datadog Infra + Sentry Error Tracking + Grafana Cloud</td>
        <td>₹15,312</td>
        <td>₹1,83,744</td>
      </tr>
      <tr>
        <td><strong>Disaster Recovery & Encrypted Backups</strong></td>
        <td>Automated daily encrypted KMS snapshots & multi-region replication</td>
        <td>₹5,689</td>
        <td>₹68,268</td>
      </tr>
      <tr class="subtotal-row">
        <td><strong>Subtotal: Server & Cloud Hosting</strong></td>
        <td><strong>Compute, Databases, Storage, GPUs, AI APIs, WAF & APM</strong></td>
        <td><strong>₹1,97,750</strong></td>
        <td><strong>₹23,73,000</strong></td>
      </tr>
      <tr>
        <td><strong>24/7 DevOps, Security & Patching SLA</strong></td>
        <td>Automated CI/CD, rolling updates, kernel security patches & incident SLA</td>
        <td>₹1,22,500</td>
        <td>₹14,70,000</td>
      </tr>
      <tr>
        <td><strong>Forensic Compliance & Audit Overhead</strong></td>
        <td>Amortized monthly cost for CERT-In / SOC2 pen-tests & audit compliance</td>
        <td>₹86,186</td>
        <td>₹10,34,232</td>
      </tr>
      <tr class="subtotal-row">
        <td><strong>Subtotal: Maintenance & Compliance SLA</strong></td>
        <td><strong>DevOps Engineering, SecOps, 24/7 SLA & CERT-In / SOC2 Audits</strong></td>
        <td><strong>₹2,08,686</strong></td>
        <td><strong>₹25,04,232</strong></td>
      </tr>
      <tr class="total-row">
        <td><strong>TOTAL OPERATIONAL COST (TCO)</strong></td>
        <td><strong>Exact Sum of All 13 Line Items (1,000 Cases/mo Baseline)</strong></td>
        <td><strong>₹4,06,436 / mo</strong></td>
        <td><strong>₹48,77,232 / yr</strong></td>
      </tr>
    </tbody>
  </table>

  <h2>5. Comparative Deployment Tiers in Indian Rupees (₹)</h2>
  <table>
    <thead>
      <tr>
        <th>Metric / Department Scale</th>
        <th>Tier 1: District Police</th>
        <th>Tier 2: State CID / Police</th>
        <th>Tier 3: National Security (CBI/NIA)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Monthly Active Cases</strong></td>
        <td>50 – 100 cases</td>
        <td>500 – 1,500 cases (1,000 baseline)</td>
        <td>5,000 – 20,000 cases</td>
      </tr>
      <tr>
        <td><strong>Active Investigators</strong></td>
        <td>10 – 30 officers</td>
        <td>100 – 300 officers</td>
        <td>1,000 – 3,000+ officers</td>
      </tr>
      <tr>
        <td><strong>Total CPU & Memory</strong></td>
        <td>8 vCPU / 32 GB RAM</td>
        <td>32 vCPU / 128 GB RAM</td>
        <td>128+ vCPU / 512 GB RAM</td>
      </tr>
      <tr>
        <td><strong>Evidence Storage (Annual)</strong></td>
        <td>2 TB – 5 TB</td>
        <td>20 TB – 50 TB</td>
        <td>200 TB – 1 PB (Sovereign)</td>
      </tr>
      <tr>
        <td><strong>GPU Infrastructure</strong></td>
        <td>Serverless / On-Demand</td>
        <td>1x Dedicated A10G / L4</td>
        <td>Cluster (4x NVIDIA H100)</td>
      </tr>
      <tr>
        <td><strong>Monthly Server & Cloud Cost</strong></td>
        <td>₹38,060 / mo</td>
        <td>₹1,97,750 / mo</td>
        <td>₹10,93,750 / mo</td>
      </tr>
      <tr>
        <td><strong>Monthly Maintenance & SLA</strong></td>
        <td>₹35,000 / mo</td>
        <td>₹2,08,686 / mo</td>
        <td>₹6,82,500 / mo</td>
      </tr>
      <tr class="total-row">
        <td><strong>Total Monthly Cost (INR)</strong></td>
        <td><strong>₹73,060 / mo</strong></td>
        <td><strong>₹4,06,436 / mo (~₹4.06 Lakh)</strong></td>
        <td><strong>₹17,76,250 / mo (~₹17.76 Lakh)</strong></td>
      </tr>
      <tr class="total-row">
        <td><strong>Total Annual Cost (INR)</strong></td>
        <td><strong>₹8.76 Lakhs / yr</strong></td>
        <td><strong>₹48.77 Lakhs / yr</strong></td>
        <td><strong>₹2.13 Crore / yr</strong></td>
      </tr>
    </tbody>
  </table>

  <div class="footer-note">
    <span>Suraag AI Architecture & Financial Blueprint (Rupees ₹)</span>
    <span>Page 2 of 3</span>
  </div>
</div>

<!-- PAGE 3: REVENUE & ROI IN RUPEES -->
<div class="page">
  <div class="doc-header">
    <div>
      <div class="brand-title">
        <span>SURAAG AI</span>
        <span class="brand-badge">REVENUE & ROI</span>
        <span class="inr-badge">RUPEES (₹)</span>
      </div>
      <div style="font-size: 10px; font-weight: 600; color: #475569; margin-top: 2px;">
        Commercial Pricing Model, Revenue Projections & FinOps Optimization (₹)
      </div>
    </div>
    <div class="doc-meta">
      <div><strong>Target Customers:</strong> State Police, CID, CBI, Forensic Labs</div>
      <div><strong>Break-Even Period:</strong> 2.0 – 2.5 Months</div>
    </div>
  </div>

  <h2>6. Unit Economics & Pricing Model (In ₹ Rupees)</h2>
  <div class="grid-3">
    <div class="stat-card accent-emerald">
      <div class="stat-label">Infrastructure Cost / Case</div>
      <div class="stat-val">₹406</div>
      <div class="stat-sub">Per Case (3D, Video, Audio & AI)</div>
    </div>
    <div class="stat-card accent-blue">
      <div class="stat-label">Standardized Seat Pricing</div>
      <div class="stat-val">₹18,000 – ₹25,000</div>
      <div class="stat-sub">Per Investigator / Month</div>
    </div>
    <div class="stat-card accent-emerald">
      <div class="stat-label">Projected Gross Profit Margin</div>
      <div class="stat-val">51% – 91%</div>
      <div class="stat-sub">High-Margin Enterprise SaaS Model</div>
    </div>
  </div>

  <h2>7. Revenue vs Cost Projection Model (Annualized in Rupees ₹)</h2>
  <table>
    <thead>
      <tr>
        <th>Client Agency Tier</th>
        <th>Officer Seats / Scale</th>
        <th style="text-align: right;">Annual OpEx (₹)</th>
        <th style="text-align: right;">Annual Revenue (₹)</th>
        <th style="text-align: right;">Net Annual Profit (₹)</th>
        <th style="text-align: right;">Gross Margin %</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>District Police (5 Districts)</strong></td>
        <td>100 Seats (@ ₹18,000/seat/mo)</td>
        <td>₹43.83 Lakhs</td>
        <td>₹2.16 Crore</td>
        <td>+₹1.72 Crore</td>
        <td><span class="badge badge-green">79.7%</span></td>
      </tr>
      <tr>
        <td><strong>State Police Force (1 State)</strong></td>
        <td>500 Seats (@ ₹20,000/seat/mo)</td>
        <td>₹1.08 Crore</td>
        <td>₹12.00 Crore</td>
        <td>+₹10.92 Crore</td>
        <td><span class="badge badge-green">91.0%</span></td>
      </tr>
      <tr>
        <td><strong>National Rollout (Multi-Agency)</strong></td>
        <td>2,500 Seats (@ ₹16,000/seat/mo)</td>
        <td>₹23.36 Crore</td>
        <td>₹48.00 Crore</td>
        <td>+₹24.64 Crore</td>
        <td><span class="badge badge-blue">51.3%</span></td>
      </tr>
    </tbody>
  </table>

  <h2>8. Key Cost Optimization Strategies in Rupees (Save up to 52%)</h2>
  <div class="grid-2">
    <div class="callout callout-dark" style="margin-bottom: 0;">
      <div>
        <strong style="color: #38bdf8;">1. Compute & GPU Cost Reduction</strong>
        <p style="margin-top: 3px; font-size: 8.8px; color: #cbd5e1;">
          &bull; <strong>1-Year Reserved Cloud Instances:</strong> Cuts AWS RDS & EC2 costs by <strong>38%</strong> (saves ~₹2.2 Lakhs/year).<br/>
          &bull; <strong>Spot GPU Instances:</strong> Run asynchronous CCTV video face indexing on Spot instances at a <strong>65% discount</strong> (saves ~₹2.8 Lakhs/year).<br/>
          &bull; <strong>Local Quantized LLMs (vLLM / Llama 3):</strong> Host routine summarization locally on the existing GPU to eliminate <strong>₹1.8 Lakhs/year</strong> in commercial API fees.
        </p>
      </div>
    </div>
    <div class="callout callout-dark" style="margin-bottom: 0;">
      <div>
        <strong style="color: #4ade80;">2. Storage & Bandwidth Engineering</strong>
        <p style="margin-top: 3px; font-size: 8.8px; color: #cbd5e1;">
          &bull; <strong>Cloudflare R2 Object Storage:</strong> Zero egress fees for high-res 4K CCTV and 3D evidence downloads, saving over <strong>₹45,000/month</strong>.<br/>
          &bull; <strong>Automated S3 Glacier Lifecycle:</strong> Cases older than 90 days migrate to Glacier Deep Archive (<strong>₹0.086/GB/mo</strong>), reducing storage bills by <strong>85%</strong>.<br/>
          &bull; <strong>H.265 / WebP Compression:</strong> Reduces CCTV evidence ingestion size by 45%.
        </p>
      </div>
    </div>
  </div>

  <h2>9. Conclusion</h2>
  <p style="font-size: 9.2px; color: #334155; margin-bottom: 6px;">
    At an infrastructure cost of just <strong>₹406 per case</strong>, Suraag AI delivers exceptional return on investment for law enforcement agencies, saving hundreds of manual forensic hours while generating <strong>51% to 91% net gross profit margins</strong> for the enterprise operator.
  </p>

  <div class="footer-note">
    <span>Suraag AI Architecture & Financial Blueprint (Rupees ₹)</span>
    <span>Page 3 of 3</span>
  </div>
</div>

</body>
</html>
"""

# Markdown content representation
markdown_content = """# SURAAG AI: Production Infrastructure, Server Costs & Economic Feasibility Report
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
"""

html_path = "/Users/adityarajeshpatil08gmail.com/Suraagji/Suraag/reports/cost_feasibility_report_inr.html"
pdf_path = "/Users/adityarajeshpatil08gmail.com/Suraagji/Suraag/Suraag_AI_Production_Cost_and_Economic_Feasibility_Report.pdf"
desktop_pdf_path = os.path.expanduser("~/Desktop/Suraag_AI_Production_Cost_and_Economic_Feasibility_Report.pdf")
md_path = "/Users/adityarajeshpatil08gmail.com/Suraagji/Suraag/reports/Suraag_AI_Production_Cost_and_Economic_Feasibility_Report.md"

# Write HTML
with open(html_path, "w") as f:
    f.write(html_content)
print(f"Wrote HTML to {html_path}")

# Write Markdown
with open(md_path, "w") as f:
    f.write(markdown_content)
print(f"Wrote Markdown to {md_path}")

# Generate PDF with headless Chrome
cmd = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    html_path
]

res = subprocess.run(cmd, capture_output=True, text=True)
print("Chrome execution finished with returncode:", res.returncode)

if os.path.exists(pdf_path):
    size = os.path.getsize(pdf_path)
    print(f"Successfully generated PDF in INR: {pdf_path} ({size} bytes)")
    
    # Also copy to Desktop
    try:
        subprocess.run(["cp", pdf_path, desktop_pdf_path], check=True)
        print(f"Updated Desktop copy: {desktop_pdf_path}")
    except Exception as e:
        print("Desktop copy failed:", e)

    reader = PdfReader(pdf_path)
    print(f"Total Page Count: {len(reader.pages)}")
    for i, page in enumerate(reader.pages):
        print(f"--- Page {i+1} Text Length: {len(page.extract_text())} ---")
else:
    print("PDF generation failed:", res.stderr)
