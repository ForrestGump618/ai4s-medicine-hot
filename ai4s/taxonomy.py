"""Research taxonomy for AI4S Medicine.

Three editorial sections with four primary directions each (3 × 4 = 12).
Directions describe a research problem or evidence stage rather than a model
family. Model methods (LLM, diffusion model, graph model, federated learning,
…) are extracted separately as cross-cutting method tags.
"""
from __future__ import annotations

import re
from typing import Any

LAYERS: list[dict[str, Any]] = [
    {
        "id": "discovery",
        "num": "I",
        "name": "发现与实验",
        "subtitle": "从分子结构、遗传与细胞组学，到候选药物和可执行的实验流程。",
        "description": "关注对生物系统的建模与生成能力，以及这些能力如何进入药物发现和实验室工作流。",
    },
    {
        "id": "clinical",
        "num": "II",
        "name": "临床诊疗与监测",
        "subtitle": "从影像、分子诊断和生理信号，到疾病轨迹判断与个体化治疗选择。",
        "description": "以临床决策需要回答的问题为主轴，整合诊断技术、纵向监测和治疗决策。",
    },
    {
        "id": "evidence",
        "num": "III",
        "name": "证据与健康系统",
        "subtitle": "从临床推理、试验证据，到安全治理与卫生系统规模化落地。",
        "description": "关注模型能否被验证、被信任、被公平地送达患者，以及它如何改变临床研究与实践。",
    },
]


def _track(
    num: str, id: str, layer: str, name: str, short: str, subtitle: str, description: str,
    icon: str, accent: str, accent2: str, patterns: list[tuple[str, int]], pubmed_concepts: str,
) -> dict[str, Any]:
    return {
        "num": num, "id": id, "layer": layer, "name": name, "short": short, "subtitle": subtitle,
        "description": description, "icon": icon, "accent": accent, "accent2": accent2,
        "patterns": patterns, "pubmed_concepts": pubmed_concepts,
    }


_AGENT_CONTEXT = r"(?:scientific|biomedical|drug|protein|genom\w*|chemical|chemistry|laborator\w*|discovery|materials|molecular|bioinformatics|omics|RNA)"

TRACKS: list[dict[str, Any]] = [
    _track(
        "01", "molecular-design", "discovery",
        "分子与药物设计", "分子与药物设计",
        "预测并生成蛋白质、RNA、抗体及小分子等生物相关分子",
        "关注结构预测、蛋白/抗体/酶设计、生物分子相互作用与生成式分子建模；候选药物筛选、药理与重定位归入 03。",
        "protein", "#B8602D", "#E99760",
        [
            (r"\balphafold\w*\b", 10), (r"\brfdiffusion\w*\b", 10), (r"\besmfold\w*\b", 9),
            (r"\bprotein language models?\b", 9), (r"\b(?:de novo|generative) (?:protein|enzyme|antibody|peptide|binder|rna|molecule)s?\b", 9),
            (r"\b(?:protein|antibody|enzyme|peptide|binder|dna|rna)s? (?:structure|design|folding|engineering|language model|prediction|generation|folding)\b", 7),
            (r"\b(?:protein[- ]protein|ligand[- ]protein|protein[- ]ligand|rna[- ]protein|molecular) (?:interaction|docking|binding|recognition)\b", 6),
            (r"\b(?:structure|folding|complex structure)\s?prediction\b", 5),
            (r"\b(?:antibody|enzyme|protein|peptide|binder|molecule)s? design\b", 8), (r"\b(?:protein|enzyme|antibody) engineering\b", 5),
            (r"\bmolecular docking\b", 5), (r"\bstructure[- ]based\b", 3), (r"\bprotein\b", 2), (r"\bantibod(?:y|ies)\b", 3),
            (r"\benzymes?\b", 3), (r"\bpeptides?\b", 2), (r"\b(?:rna|ribonucleic acid)\b", 2),
            (r"\b(?:molecular|molecule|ligand) generation\b", 7), (r"\bgenerative chemistry\b", 6),
            (r"\b(?:protein|crystal|molecular) structure\b", 5),
        ],
        '("protein design"[tiab] OR "protein structure prediction"[tiab] OR "de novo protein"[tiab] OR "protein folding"[tiab] OR "protein language model"[tiab] OR AlphaFold[tiab] OR RFdiffusion[tiab] OR "antibody design"[tiab] OR "enzyme design"[tiab] OR "molecular docking"[tiab] OR "molecular generation"[tiab] OR "RNA design"[tiab] OR "RNA structure prediction"[tiab] OR "biomolecular interaction"[tiab])',
    ),
    _track(
        "02", "multiomics-modeling", "discovery",
        "基因组、单细胞与多组学", "基因组与多组学",
        "从遗传变异到单细胞与空间组学，建立跨尺度的疾病机制模型",
        "关注变异效应与遗传病诊断、非编码调控、多基因风险，以及单细胞/空间组学、细胞状态与扰动响应预测。",
        "dna", "#4A5FC1", "#7F90EE",
        [
            (r"\balphamissense\b", 10), (r"\bvariant(?:s)? effect(?:s)?(?: prediction)?\b", 9),
            (r"\bvariant (?:interpretation|classification|prioritization|curation)\b", 8),
            (r"\b(?:missense|pathogenic|causal|non[- ]coding|regulatory|splice[- ]region|germline|somatic) variants?\b", 6),
            (r"\b(?:genetic|genomic) variants?\b", 5), (r"\bwhole[- ](?:genome|exome) sequencing\b", 6),
            (r"\bpolygenic (?:risk )?scores?\b", 6), (r"\bgenome[- ]wide association\b", 4),
            (r"\b(?:rare|genetic|molecular|hereditary|monogenic) (?:disease|disorder)s?\b", 3),
            (r"\b(?:genetic|genomic|molecular) diagnosis\b", 5), (r"\bvariants? of unknown significance\b", 7),
            (r"\b(?:regulatory|noncoding) effects?\b", 4), (r"\b(?:splice|splicing) (?:prediction|disruption|variant)\b", 5),
            (r"\bvirtual cells?\b", 11), (r"\bperturb[- ]?seq\b", 10),
            (r"\bsingle[- ]cell(?: rna(?:[- ]seq)?)?\b", 7), (r"\bscrna[- ]?seq\b", 8),
            (r"\bspatial (?:transcriptomics|proteomics|genomics|omics|multi[- ]omics)\b", 6), (r"\bspatial omics\b", 6),
            (r"\bcell(?:ular)? (?:perturbation|response|state|atlas|embedding|foundation|transcriptomic)\w*\b", 5),
            (r"\bcell atlass?es?\b", 5), (r"\bcell type (?:annotation|classification|deconvolution)\b", 6),
            (r"\b(?:gene|transcriptional|cellular|drug) perturbation\w*\b", 4), (r"\bcell states?\b", 3),
            (r"\btranscriptomics?\b", 2), (r"\btranscriptomic\b", 2), (r"\bgenomic\b", 1), (r"\bgenetic\b", 1),
            (r"\bmulti[- ]omics?\b", 3), (r"\bgenome\b", 1),
        ],
        '("variant effect"[tiab] OR "variant interpretation"[tiab] OR "variant classification"[tiab] OR "genetic variant"[tiab] OR "genomic variant"[tiab] OR "pathogenic variant"[tiab] OR "non-coding variant"[tiab] OR "regulatory variant"[tiab] OR "splice variant"[tiab] OR "whole genome sequencing"[tiab] OR "whole exome sequencing"[tiab] OR "polygenic risk"[tiab] OR "genome-wide association"[tiab] OR AlphaMissense[tiab] OR "genetic diagnosis"[tiab] OR "single-cell"[tiab] OR "single cell"[tiab] OR "scRNA-seq"[tiab] OR "spatial transcriptomics"[tiab] OR "spatial omics"[tiab] OR "virtual cell"[tiab] OR "Perturb-seq"[tiab] OR "cell atlas"[tiab] OR "cellular perturbation"[tiab] OR "multi-omics"[tiab])',
    ),
    _track(
        "03", "drug-pharmacology", "discovery",
        "药物发现与药理", "药物与药理",
        "从靶点发现、分子筛选到重定位与成药性、毒性等药理性质预测",
        "关注虚拟筛选、先导化合物优化、药物重定位、药代/药效（ADMET/PK/PD）、药物毒性与联合用药建模，以及候选分子的实验与临床转化。",
        "pill", "#A15C8A", "#DC90BE",
        [
            (r"\bdrug (?:discovery|repurposing|repositioning|development|design|candidate|likeness|response|toxicity|safety)\b", 6),
            (r"\b(?:therapeutic )?target (?:identification|discovery|validation|binding)\b", 6),
            (r"\b(?:lead|hit) (?:optimization|identification|compound)\b", 6), (r"\bqsar\b", 8),
            (r"\bmolecular property prediction\b", 7), (r"\bvirtual screening\b", 8), (r"\bhigh[- ]throughput screening\b", 4),
            (r"\bclinical translation\b", 5), (r"\bde novo drug\b", 7), (r"\bdrug candidates?\b", 5),
            (r"\bcandidate (?:drug|compound|molecule)s?\b", 6), (r"\badmet\b", 7), (r"\bpharmacokinetic\w*\b", 4),
            (r"\bpharmacodynamic\w*\b", 4), (r"\bpharmacolog\w*\b", 3), (r"\b(?:drug|compound) combin\w*\b", 4),
            (r"\bdrug[- ]?drug interactions?\b", 5), (r"\bdrug synergy\b", 3), (r"\bpreclinical\b", 3),
            (r"\b(?:small[- ]molecule|therapeutic) (?:screening|candidate|compound|discovery)\b", 5),
            (r"\btherapeutic targets?\b", 4), (r"\bpreclinical\b", 3), (r"\bdrugs?\b", 1),
        ],
        '("drug discovery"[tiab] OR "drug repurposing"[tiab] OR "drug repositioning"[tiab] OR "drug design"[tiab] OR "therapeutic target"[tiab] OR "lead optimization"[tiab] OR QSAR[tiab] OR ADMET[tiab] OR "virtual screening"[tiab] OR "drug candidate"[tiab] OR "drug toxicity"[tiab] OR "drug-drug interaction"[tiab] OR "drug combination"[tiab] OR "pharmacokinetics"[tiab] OR "pharmacodynamics"[tiab] OR "clinical translation"[tiab])',
    ),
    _track(
        "04", "autonomous-lab", "discovery",
        "智能实验与科研智能体", "智能实验与智能体",
        "让智能体提出假设、规划实验、调用工具并驱动闭环实验",
        "关注 AI 科学家/共科学家、科研智能体与多智能体协作、实验规划、具身/机器人液体处理、自驱动实验室和高通量闭环实验。",
        "flask", "#11786E", "#42C9B7",
        [
            (rf"\b(?:ai|llm|large language model|scientific) agents?\b.{{0,100}}\b{_AGENT_CONTEXT}\b", 9),
            (rf"\b(?:multi[- ]agent|agentic)\b.{{0,100}}\b{_AGENT_CONTEXT}\b", 9),
            (rf"\b{_AGENT_CONTEXT}\b.{{0,100}}\b(?:ai|llm|language model|biomedical|scientific) agents?\b", 9),
            (r"\bautonomous (?:ai |llm[- ]guided |llm[- ]based )?agents?\b", 9),
            (r"\b(?:ai for science|ai4science|ai4sci)\b", 8), (r"\b(?:ai|llm) (?:coding|scientific|research|laboratory) agents?\b", 6),
            (r"\bai (?:co-?scientist|scientist)\b", 11), (r"\bco-?scientist\b", 5),
            (r"\bself[- ]driving (?:lab|laborator\w*)\b", 12), (r"\bautonomous (?:lab|laborator\w*|experimentation|experiment|chemistry|science)\b", 10),
            (r"\blaboratory automation\b", 11), (r"\blab automation\b", 11), (r"\b(?:lab|laboratory|scientific) robots?\b", 9),
            (r"\brobotic liquid handling\b", 11), (r"\bliquid handling\b", 7),
            (r"\bclosed[- ]loop (?:experimentation|discovery|optimization|design)\b", 10), (r"\bautonomous experimentation\b", 10),
            (r"\bhigh[- ]throughput experimentation\b", 9), (r"\bbayesian optimization\b", 4),
            (r"\bexperiment (?:planning|design automation|orchestration)\b", 8), (r"\bhypothesis generation\b", 3),
            (r"\bautomated (?:experiments?|experimentation)\b", 6), (r"\bautomated (?:discovery|science)\b", 2),
            (r"\bautonomous (?:discovery|experiments?)\b", 4), (r"\bworkflow automation\b", 3), (r"\bactive learning\b", 2),
            (r"\b(?:ai|llm|large language model|scientific) agents?\b", 2), (r"\bmulti[- ]agent\b", 2), (r"\bagentic\b", 2),
        ],
        '("AI agent"[tiab] OR "AI agents"[tiab] OR "LLM agent"[tiab] OR "LLM agents"[tiab] OR "autonomous agent"[tiab] OR "multi-agent"[tiab] OR "AI scientist"[tiab] OR "AI co-scientist"[tiab] OR "self-driving lab"[tiab] OR "self-driving laboratory"[tiab] OR "autonomous laboratory"[tiab] OR "laboratory automation"[tiab] OR "lab automation"[tiab] OR "lab robotics"[tiab] OR "robotic liquid handling"[tiab] OR "closed-loop experimentation"[tiab] OR "autonomous experimentation"[tiab] OR "high-throughput experimentation"[tiab] OR "Bayesian optimization"[tiab] OR "experiment planning"[tiab] OR "hypothesis generation"[tiab] OR "autonomous discovery"[tiab] OR "automated discovery"[tiab] OR "AI4Science"[tiab])',
    ),
    _track(
        "05", "visual-diagnosis", "clinical",
        "医学影像与计算病理", "医学影像与病理",
        "从放射影像、内镜与全切片图像中识别病灶、分型并预测分子特征",
        "整合医学影像、内镜/筛查影像与数字病理：包括 CT/MRI/X 线/超声、内镜、全切片图像、计算病理基础模型与形态学标志物预测。",
        "scan", "#2F65C8", "#6EA9F2",
        [
            (r"\bmedical imaging\b", 9), (r"\bradiolog(?:y|ical|ist)\b", 6), (r"\bradiomi(?:cs|x)\b", 8),
            (r"\b(?:computed tomography|magnetic resonance imaging|positron emission tomography|mammogra(?:m|phy)|ultrasonography|ultrasound|chest radiograph\w*|x[- ]?rays?)\b", 5),
            (r"\b(?:ct|mri|pet|spect|pet[-/]ct|mri[-/]ct)\b", 2), (r"\bcolonoscopy\b", 8), (r"\bendoscop(?:y|ic)\b", 7),
            (r"\blow[- ]dose (?:computed tomography|ct)\b", 8), (r"\bscreening (?:mammography|ultrasound|tomography|programs?)\b", 5),
            (r"\bcomputer[- ]aided (?:detection|diagnosis)\b", 5), (r"\bcancer screening\b", 3), (r"\bimaging\b", 3),
            (r"\b(?:digital|computational) patholog(?:y|ical)\b", 10), (r"\bwhole[- ]slide (?:images?|imaging)\b", 10),
            (r"\bwsis?\b", 8), (r"\bhistopatholog(?:y|ical)\b", 7), (r"\bpathology (?:foundation )?models?\b", 9),
            (r"\bhematoxylin\b", 7), (r"\b(?:h&e|h and e)[- ]stained\b", 7), (r"\bimmunohistochem(?:istry|ical)\b", 6),
            (r"\bpathology reports?\b", 6), (r"\btissue (?:microarrays?|slides?)\b", 5), (r"\bmorpholog\w*\b", 3),
            (r"\blesions?\b", 2), (r"\boct\b", 2), (r"\bdermatolog\w*\b", 4), (r"\bophthalm\w*\b", 3),
        ],
        '("medical imaging"[tiab] OR radiology[tiab] OR radiography[tiab] OR CT[tiab] OR MRI[tiab] OR mammography[tiab] OR ultrasound[tiab] OR endoscopy[tiab] OR colonoscopy[tiab] OR "chest radiograph"[tiab] OR "magnetic resonance"[tiab] OR "computed tomography"[tiab] OR "low-dose CT"[tiab] OR "cancer screening"[tiab] OR "digital pathology"[tiab] OR "computational pathology"[tiab] OR "whole slide image"[tiab] OR "whole-slide image"[tiab] OR histopathology[tiab] OR "pathology foundation model"[tiab] OR "H&E"[tiab] OR immunohistochemistry[tiab] OR "pathology report"[tiab])',
    ),
    _track(
        "06", "molecular-diagnostics", "clinical",
        "精准诊断与生物标志物", "精准诊断与标志物",
        "从血液、体液与分子特征中识别肿瘤、感染或器官损伤的早期信号",
        "关注液体活检、ctDNA/cfDNA、甲基化与片段组学、多癌种早筛、循环标志物与外泌体等分子诊断与早期发现问题。",
        "drop", "#A63B70", "#E583AA",
        [
            (r"\bliquid biops(?:y|ies)\b", 10), (r"\bctdna\b", 10), (r"\bcfdna\b", 10),
            (r"\bcell[- ]free dna\b", 8), (r"\bcirculating tumou?r (?:dna|cells?)\b", 9),
            (r"\bmulti[- ]?cancer (?:early detection|screening|detection)\b", 10), (r"\bmced\b", 10),
            (r"\bfragmentomics?\b", 9), (r"\bmethylation (?:signature|pattern|classification|profiles?|markers?|status)\b", 5),
            (r"\b(?:blood[- ]based|serum|plasma) (?:screening|early detection|biomarkers?|test|assay)\b", 6),
            (r"\bextracellular vesicles?\b", 5), (r"\bplasma methylome\b", 7), (r"\bearly (?:cancer )?detection\b", 4),
            (r"\bmolecular diagnostics?\b", 5), (r"\b(?:circulating|soluble) biomarkers?\b", 4),
            (r"\bcell[- ]free\b", 4), (r"\bliquid biopsy\b", 8),
        ],
        '("liquid biopsy"[tiab] OR ctDNA[tiab] OR cfDNA[tiab] OR "circulating tumor DNA"[tiab] OR "cell-free DNA"[tiab] OR "circulating tumor cells"[tiab] OR "multi-cancer early detection"[tiab] OR "multi-cancer"[tiab] OR fragmentomics[tiab] OR "extracellular vesicles"[tiab] OR "molecular diagnostics"[tiab] OR "early detection"[tiab] OR "blood-based screening"[tiab] OR "plasma biomarker"[tiab])',
    ),
    _track(
        "07", "physiological-devices", "clinical",
        "生理监测与数字健康", "生理监测与数字健康",
        "从连续生理信号、可穿戴设备与床旁器械中识别变化并预警",
        "关注心电、光电容积、脑电、可穿戴与连续监测、围术期与重症预警，以及 AI 医疗器械的临床验证与警报工作流。",
        "pulse", "#BC443C", "#F1826F",
        [
            (r"\belectrocardiogra\w*\b", 10), (r"\b(?:ecg|ekg)s?\b", 10), (r"\bphotoplethysmogra\w*\b", 9),
            (r"\bppg\b", 8), (r"\bwearables?\b", 6), (r"\bintraoperative\b", 8), (r"\bperioperative\b", 6),
            (r"\b(?:ha?emodynamic|intraoperative hypotension|hypotension|hypertension)\b", 5),
            (r"\belectroencephalogra\w*\b", 9), (r"\b(?:eeg|emg)s?\b", 7), (r"\b(?:epilep\w*|seizures?)\b", 4),
            (r"\bneurological monitoring\b", 5), (r"\bvital signs?\b", 6), (r"\bheart rate variability\b", 7),
            (r"\barrhythmias?\b", 8), (r"\b(?:continuous|cardiac|icu|bedside|physiological|remote) monitoring\b", 6),
            (r"\b(?:intensive care|critical care)\b", 4), (r"\boxygen saturation\b", 4), (r"\bcontinuous glucose\b", 6),
            (r"\bmedical devices?\b", 5), (r"\bai[- ]enabled (?:medical )?devices?\b", 6), (r"\bimplantable\b", 3),
            (r"\bclinical alerts?\b", 4), (r"\b(?:alert|alarm) fatigue\b", 4), (r"\bsepsis\b", 3),
            (r"\b(?:physiological|wearable|sensor) signals?\b", 4), (r"\btelemetry\b", 3),
        ],
        '(electrocardiogram[tiab] OR electrocardiography[tiab] OR ECG[tiab] OR EKG[tiab] OR photoplethysmography[tiab] OR PPG[tiab] OR wearable[tiab] OR intraoperative[tiab] OR perioperative[tiab] OR hemodynamic[tiab] OR haemodynamic[tiab] OR "intraoperative hypotension"[tiab] OR "vital signs"[tiab] OR arrhythmia[tiab] OR "continuous monitoring"[tiab] OR "remote monitoring"[tiab] OR "heart rate variability"[tiab] OR "atrial fibrillation"[tiab] OR "continuous glucose monitoring"[tiab] OR "medical device"[tiab] OR electroencephalography[tiab] OR EEG[tiab] OR "seizure detection"[tiab] OR "seizure prediction"[tiab])',
    ),
    _track(
        "08", "disease-therapeutics", "clinical",
        "疾病管理与治疗决策", "疾病管理与治疗",
        "预测疾病进展与治疗获益，把机制模型、预后与治疗选择放在同一决策链上",
        "整合数字孪生、器官/患者特异性建模、疾病进展与风险预测，以及治疗反应、个体化获益、剂量优化和精准治疗选择。",
        "target", "#1B8060", "#54C69B",
        [
            (r"\bdigital twins?\b", 11), (r"\b(?:disease|cancer|tumou?r|alzheimer'?s?|copd|heart failure|kidney|chronic) progression\b", 7),
            (r"\bprogression prediction\b", 8), (r"\b(?:longitudinal )?(?:disease|risk|outcome) (?:trajectory|trajectories|prediction|forecasting|model)\b", 6),
            (r"\bpatient[- ]specific (?:models?|simulations?|predictions?)\b", 8), (r"\borgan[- ](?:scale|level|specific)? ?(?:models?|simulations?|twins?)\b", 6),
            (r"\b(?:cardiac|heart|ventricular|atrial|liver|kidney|cerebral|brain) (?:simulation|model(?:ling)?|twin)\b", 6),
            (r"\b(?:biophysical|mechanistic|computational) (?:model|simulation|twin)\b", 5),
            (r"\bprognos(?:is|tic) (?:prediction|model|modelling|index|score|stratification)\b", 6), (r"\bprognosis\b", 4),
            (r"\b(?:disease|risk|outcome) prediction\b", 3), (r"\brisk (?:model|models|stratification|score|assessment)\b", 3),
            (r"\b(?:epidemic|pandemic|outbreak|transmission) (?:model|modeling|modelling|dynamics|forecast|simulation)\b", 4),
            (r"\bprogression\b", 3), (r"\btrajector(?:y|ies)\b", 4), (r"\bwhole[- ]heart\b", 4),
            (r"\b(?:treatment|therapy|drug|immunotherapy|radiotherapy|chemotherapy) response(?: prediction| modeling| modelling| assessment)?\b", 8),
            (r"\b(?:immunotherapy|radiotherapy|chemotherapy|adjuvant|neoadjuvant|targeted therapy) (?:benefit|response|regimen|decision|outcome)s?\b", 7),
            (r"\bindividuali[sz]ed (?:treatment|therapy|medicine|benefit|radiotherapy|dose)\b", 8),
            (r"\bpersonalized (?:treatment|therapy|medicine|radiotherapy)\b", 7), (r"\bprecision (?:oncology|medicine|therapy)\b", 7),
            (r"\b(?:treatment|therapy) (?:selection|response|benefit|optimization|decision)\b", 7), (r"\bbenefit prediction\b", 8),
            (r"\btherapeutic (?:response|outcome|benefit)\b", 6), (r"\b(?:dose|dosing) (?:optimization|selection|prediction|individualization)\b", 5),
            (r"\bradiotherapy\b", 5), (r"\bandrogen deprivation\b", 5), (r"\bimmunotherapy\b", 3),
            (r"\b(?:overall|progression[- ]free|disease[- ]free) survival\b", 2),
        ],
        '("digital twin"[tiab] OR "digital twins"[tiab] OR "disease progression"[tiab] OR "progression prediction"[tiab] OR "risk prediction"[tiab] OR "prognostic model"[tiab] OR prognosis[tiab] OR "organ model"[tiab] OR "patient-specific model"[tiab] OR "cardiac simulation"[tiab] OR "longitudinal model"[tiab] OR "disease trajectory"[tiab] OR "transmission dynamics"[tiab] OR "treatment response"[tiab] OR "therapy response"[tiab] OR "individualized treatment"[tiab] OR "personalized treatment"[tiab] OR radiotherapy[tiab] OR "immunotherapy response"[tiab] OR "adjuvant chemotherapy"[tiab] OR "targeted therapy"[tiab] OR "therapy selection"[tiab] OR "treatment selection"[tiab] OR "benefit prediction"[tiab] OR "precision oncology"[tiab] OR "dose optimization"[tiab])',
    ),
    _track(
        "09", "clinical-reasoning", "evidence",
        "临床推理与决策支持", "临床推理与支持",
        "评估语言与多模态模型能否在诊疗流程中改善推理、分诊、记录与决策",
        "关注大语言模型、基础模型与多模态模型、临床推理与鉴别诊断、分诊、病历生成、临床问答及医生决策支持；在具体专科影像/药物中的应用归入相应方向，方法标签保留 LLM。",
        "spark", "#4D56C5", "#9398F3",
        [
            (r"\blarge language models?\b", 5), (r"\bllms?\b", 3), (r"\bfoundation models?\b", 4),
            (r"\bmedical (?:llms?|large language models?|language models?|chatbots?|foundation models?)\b", 6),
            (r"\bgenerative (?:artificial intelligence|ai)\b", 5), (r"\bchatgpt\b", 6), (r"\bgpt[- ]?[45]\w*\b", 4),
            (r"\b(?:claude|gemini|deepseek|qwen|llama)\b", 3), (r"\bvision[- ]language models?\b", 4),
            (r"\bmultimodal (?:large )?(?:language )?models?\b", 4), (r"\bmedical chatbots?\b", 6),
            (r"\bclinical reasoning\b", 9), (r"\bdifferential diagnosis\b", 8), (r"\bclinical decision support\b", 7),
            (r"\bclinical decision[- ]making\b", 5), (r"\btriage\b", 5), (r"\bclinical documentation\b", 6),
            (r"\bambient documentation\b", 8), (r"\bmedical note generation\b", 6), (r"\bpatient communication\b", 3),
            (r"\brare disease diagnosis\b", 6), (r"\b(?:diagnostic|diagnosis) (?:accuracy|reasoning|model|algorithm|system|tool|performance)\b", 4),
            (r"\bquestion[- ]answering\b", 3), (r"\bdiagnosis\b", 2), (r"\bdiagnostic\b", 2),
        ],
        '("large language model"[tiab] OR "large language models"[tiab] OR "foundation model"[tiab] OR "foundation models"[tiab] OR "multimodal model"[tiab] OR "generative artificial intelligence"[tiab] OR ChatGPT[tiab] OR "GPT-4"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "medical chatbot"[tiab] OR "clinical reasoning"[tiab] OR "differential diagnosis"[tiab] OR "clinical decision support"[tiab] OR triage[tiab] OR "ambient documentation"[tiab] OR "rare disease diagnosis"[tiab] OR "diagnostic accuracy"[tiab])',
    ),
    _track(
        "10", "trials-realworld", "evidence",
        "临床研究与真实世界证据", "临床研究与真实世界",
        "从入组筛选与试验设计，到真实世界数据与结论可推广性",
        "关注 AI 辅助试验匹配、资格审核、招募与设计，电子病历与真实世界研究、目标试验模拟、外部对照和结论外推性。",
        "trial", "#7A5A28", "#C99A55",
        [
            (r"\bclinical trials?\b", 5), (r"\btrial (?:eligibility|matching|screening|enrollment|recruitment|design|emulation|simulation)\b", 10),
            (r"\beligibility (?:criteria|screening|assessment|checking)\b", 8), (r"\bpatient (?:matching|screening|recruitment|selection|identification)\b", 6),
            (r"\breal[- ]world (?:data|evidence|study|studies|outcomes?)\b", 10), (r"\belectronic health records?\b", 8),
            (r"\b(?:ehr|emr)s?\b", 6), (r"\btarget trial emulation\b", 10), (r"\btrial emulation\b", 9),
            (r"\b(?:trial )?(?:generalizability|generalisability|external validity)\b", 7), (r"\bregistry[- ]based\b", 5),
            (r"\bpragmatic (?:clinical )?trials?\b", 6), (r"\bdecentrali[sz]ed (?:clinical )?trials?\b", 6),
            (r"\b(?:synthetic control|external control arm)s?\b", 6), (r"\bstudy protocol\b", 6),
            (r"\brecruitment\b", 4), (r"\benrollment\b", 4), (r"\breal[- ]world\b", 4),
            (r"\bclinical trial design\b", 7), (r"\brandomi[sz]ed controlled trials?\b", 3),
        ],
        '("clinical trial"[tiab] OR "clinical trials"[tiab] OR "trial eligibility"[tiab] OR "patient screening"[tiab] OR "trial matching"[tiab] OR "eligibility criteria"[tiab] OR "trial design"[tiab] OR "real-world evidence"[tiab] OR "real-world data"[tiab] OR "electronic health record"[tiab] OR "electronic health records"[tiab] OR "target trial emulation"[tiab] OR "trial emulation"[tiab] OR "clinical trial enrollment"[tiab] OR generalizability[tiab] OR "external control"[tiab] OR "synthetic control"[tiab])',
    ),
    _track(
        "11", "safety-governance", "evidence",
        "AI 安全、伦理与治理", "AI 安全与治理",
        "在真实医疗场景中评估风险、偏见、隐私、责任与监管",
        "关注监管与问责、患者安全与上市后监测、算法偏见与公平、隐私与知情同意、可解释性与透明度、临床报告规范及模型审计。",
        "shield", "#5D5B7D", "#9C99C5",
        [
            (r"\b(?:ai|artificial intelligence|algorithmic|clinical ai|model) governance\b", 11),
            (r"\b(?:ai|artificial intelligence|clinical ai|algorithmic|model) (?:regulation|regulatory|oversight|accountability|policy|law|laws|legislation|safety)\b", 9),
            (r"\bregulatory (?:science|approval|oversight|submission|affairs|guidance|decision)\b", 4),
            (r"\b(?:fda|ema|who|nice) (?:approval|authorization|guidance|regulation|policy|recommendation)\b", 4),
            (r"\b(?:regulatory|market) approval\b", 4), (r"\bpost[- ]?market(?:ing)? (?:surveillance|monitoring|safety|evaluation)\b", 10),
            (r"\bpharmacovigilance\b", 8), (r"\b(?:adverse events?|adverse drug reactions?)\b", 2),
            (r"\bpatient safety\b", 8), (r"\b(?:ai[- ]related|algorithmic) (?:safety|harms?|adverse)\b", 8),
            (r"\b(?:model|algorithm|ai) (?:auditing|audit|monitoring|surveillance)\b", 6),
            (r"\balgorithmic (?:bias|fairness|injustice|harm)\b", 10), (r"\b(?:ai|model|machine learning|algorithm) (?:bias|fairness)\b", 8),
            (r"\bhealth (?:equity|inequalit\w*|disparities|inequities)\b", 6), (r"\b(?:racial|gender|sex|age|socioeconomic|demographic) (?:bias|disparit\w*|inequalit\w*)\b", 4),
            (r"\b(?:ai|algorithmic|clinical ai) (?:ethics|transparency|explainability|interpretability|accountability|trust)\b", 8),
            (r"\b(?:explainable ai|trustworthy ai|responsible ai|ai safety|ai ethics)\b", 8),
            (r"\bdata (?:privacy|protection|governance|sharing|consent)\b", 7), (r"\bpatient (?:consent|privacy|trust)\b", 6),
            (r"\binformed consent\b", 4), (r"\bdata security\b", 5), (r"\bconsort[- ]ai\b", 10),
            (r"\bdecide[- ]ai\b", 10), (r"\bspirit[- ]ai\b", 10), (r"\btripod[- ]ai\b", 10), (r"\bproba?st\b", 8),
            (r"\breporting guidelines?\b", 3), (r"\bautomation bias\b", 8), (r"\boverreliance\b", 6), (r"\bdeskilling\b", 6),
            (r"\bgovernance\b", 4), (r"\bregulation\b", 2), (r"\bbias\b", 1.5), (r"\bfairness\b", 1.5),
            (r"\bequity\b", 1.5), (r"\btrust\b", 1.5), (r"\btransparency\b", 2), (r"\baccountability\b", 2),
        ],
        '("AI governance"[tiab] OR "artificial intelligence governance"[tiab] OR "AI regulation"[tiab] OR "artificial intelligence regulation"[tiab] OR "AI safety"[tiab] OR "AI ethics"[tiab] OR "algorithmic bias"[tiab] OR "algorithmic fairness"[tiab] OR "health equity"[tiab] OR "health disparities"[tiab] OR "patient safety"[tiab] OR "post-market surveillance"[tiab] OR "pharmacovigilance"[tiab] OR "responsible AI"[tiab] OR "trustworthy AI"[tiab] OR "reporting guideline"[tiab] OR "CONSORT-AI"[tiab] OR "DECIDE-AI"[tiab] OR "TRIPOD-AI"[tiab] OR "PROBAST"[tiab] OR "data privacy"[tiab] OR "automation bias"[tiab] OR "explainability"[tiab] OR "informed consent"[tiab])',
    ),
    _track(
        "12", "health-systems", "evidence",
        "卫生系统与健康政策", "卫生系统与政策",
        "研究 AI 如何进入真实工作流、被采用并影响可及性、成本与人群健康",
        "关注实施科学、临床工作流与医护负担、卫生经济学与预算影响、基层与远程医疗、资源有限地区、数字鸿沟、规模化采用与公众健康。",
        "globe", "#49677F", "#83ABC6",
        [
            (r"\bimplementation (?:science|barriers?|challenges?|strategies|frameworks?|research)\b", 8),
            (r"\bclinical implementation\b", 6), (r"\bhealth technology assessment\b", 9),
            (r"\bhealth economics\b", 8), (r"\beconomic evaluation\b", 6), (r"\bcost[- ]effectiveness\b", 6), (r"\bbudget impact\b", 7),
            (r"\b(?:clinician|physician|nurse|clinicians|physicians) (?:burnout|workload|well[- ]being|staffing)\b", 6),
            (r"\bworkforce\b", 3), (r"\bstaffing\b", 3), (r"\b(?:technology|ai) adoption\b", 5), (r"\bimplementation\b", 3),
            (r"\bscal(?:e|ing|ability)\b", 2), (r"\b(?:reimbursement|payment|funding) (?:model|policy|barrier|for ai)?\b", 4),
            (r"\bresource[- ]limited\b", 6), (r"\blow[- ]and[- ]middle[- ]income\b", 7), (r"\blmics?\b", 4),
            (r"\bdigital divide\b", 7), (r"\bglobal health\b", 5), (r"\bhealth (?:systems?|care delivery|services?)\b", 5),
            (r"\bcare delivery\b", 5), (r"\bprimary care\b", 4), (r"\btele(?:health|medicine)\b", 4), (r"\bremote care\b", 4),
            (r"\bpublic health\b", 5), (r"\bpopulation health\b", 5), (r"\bhealth policy\b", 4),
            (r"\baccess to (?:care|healthcare|health services)\b", 4), (r"\bhealth(?:care)? (?:access|delivery|utilisation|utilization)\b", 4),
        ],
        '("implementation science"[tiab] OR "clinical implementation"[tiab] OR "health technology assessment"[tiab] OR "health economics"[tiab] OR "cost-effectiveness"[tiab] OR "budget impact"[tiab] OR "clinician burnout"[tiab] OR "physician burnout"[tiab] OR workforce[tiab] OR "AI adoption"[tiab] OR "technology adoption"[tiab] OR "resource-limited"[tiab] OR "low- and middle-income"[tiab] OR "digital divide"[tiab] OR "global health"[tiab] OR "health systems"[tiab] OR "care delivery"[tiab] OR "primary care"[tiab] OR telehealth[tiab] OR telemedicine[tiab] OR "public health"[tiab] OR "population health"[tiab] OR "health policy"[tiab] OR "access to care"[tiab])',
    ),
]

TRACK_BY_ID = {t["id"]: t for t in TRACKS}
LAYER_BY_ID = {l["id"]: l for l in LAYERS}
for _t in TRACKS:
    _t["_compiled"] = [(re.compile(rx, re.IGNORECASE), weight) for rx, weight in _t["patterns"]]


def classify(text: str, title: str = "", *, item_type: str = "paper") -> tuple[str, float, float]:
    """Return (primary track id, confidence 0..1, raw best score)."""
    body = " ".join((text or "").lower().split())
    head = " ".join((title or "").lower().split())
    scored: list[tuple[float, str]] = []
    for t in TRACKS:
        score = 0.0
        for rx, weight in t["_compiled"]:
            found = rx.findall(body)
            if found:
                score += weight * (1.0 + 0.35 * (min(len(found), 3) - 1))
            if head and rx.search(head):
                score += weight * 0.8
        scored.append((score, t["id"]))
    scored.sort(reverse=True)
    minimums = {"safety-governance": 9.0, "health-systems": 9.0, "autonomous-lab": 8.0}
    eligible = [(score, tid) for score, tid in scored if score >= minimums.get(tid, 3.5)]
    if not eligible:
        fallback = "trials-realworld" if item_type == "trial" else "clinical-reasoning"
        return fallback, 0.28, 0.0
    best, best_id = eligible[0]
    second = eligible[1][0] if len(eligible) > 1 else 0.0
    base = best / (best + 8.0)
    margin = 0.78 + 0.22 * min(1.0, max(0.0, (best - second) / 8.0 + 0.25))
    return best_id, round(min(0.96, max(0.25, base * margin)), 3), round(best, 2)
