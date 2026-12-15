"""Editorial taxonomy for AI4S Medicine.

This is a deliberate re-organisation of the 12-direction study guide the user
provided, not a one-to-one copy. The guide mixed very different kinds of
categories (a technology such as "medical LLMs", a narrow assay such as "liquid
biopsy", and a clinical operations task such as "trial pre-screening"). That
made one technology dominate the feed while important questions had no home.

The live radar uses four problem domains with three directions each:

  I   发现与转化          01 molecules/drugs · 02 genomes · 03 cells
  II  诊断与监测          04 imaging · 05 pathology/molecular diagnostics · 06 physiology/devices
  III 精准医疗与临床研究  07 disease models/twins · 08 treatment benefit · 09 trials/RWE
  IV  临床智能与健康系统  10 clinical decision support/LLMs · 11 biomedical agents · 12 governance/equity

The technology (LLM, foundation model, graph model, …) is also extracted as a
method tag, so it can cross all domains instead of owning a single silo.
"""
from __future__ import annotations

import re
from typing import Any

LAYERS: list[dict[str, Any]] = [
    {
        "id": "discovery",
        "num": "I",
        "name": "发现与转化",
        "subtitle": "从分子、基因到细胞，理解疾病并以 AI 缩短发现到候选干预的距离。",
        "description": "把结构预测、生成式分子设计、药物发现与重定位放在同一转化链上；基因组与细胞组学回答机制和靶点从何而来。",
    },
    {
        "id": "diagnosis",
        "num": "II",
        "name": "诊断与监测",
        "subtitle": "从影像、组织与生理信号中，更早、更准地识别疾病与风险。",
        "description": "以临床问题而非设备类型切分：影像与内镜、病理与分子诊断、生理监测与可穿戴器械，边界尽量清晰。",
    },
    {
        "id": "treatment",
        "num": "III",
        "name": "精准医疗与临床研究",
        "subtitle": "预测病程与治疗获益，并用高质量临床证据检验模型。",
        "description": "区分“疾病会怎么走”“患者会不会从治疗中获益”“证据能否从试验推广到真实人群”三个不同问题。",
    },
    {
        "id": "systems",
        "num": "IV",
        "name": "临床智能与健康系统",
        "subtitle": "让模型进入真实诊疗流程，同时回答自动化、安全、治理与公平的问题。",
        "description": "新增两个常被技术清单忽略的方向：能规划实验与使用工具的科研智能体，以及决定 AI 能否被信任、公平可及的治理与安全研究。",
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


TRACKS: list[dict[str, Any]] = [
    _track(
        "01", "molecular-drug", "discovery",
        "分子设计、药物发现与转化", "分子与药物发现",
        "从蛋白质与分子结构，到候选药物的发现、重定位与临床转化",
        "关注蛋白质/抗体/酶与小分子的结构预测和生成式设计、虚拟筛选、ADMET、药物重定位，以及 AI 候选药物从实验室到临床的转化。",
        "pill", "#BC642E", "#EE9A56",
        [
            (r"\balphafold\w*\b", 10), (r"\brfdiffusion\w*\b", 10), (r"\besmfold\w*\b", 9),
            (r"\bprotein language models?\b", 9), (r"\b(?:de novo|generative) (?:protein|enzyme|antibody|peptide|binder|molecule|drug)s?\b", 9),
            (r"\b(?:protein|antibody|enzyme|peptide|binder)s? (?:structure|design|folding|engineering|language model|prediction|generation)\b", 7),
            (r"\b(?:protein[- ]protein|ligand[- ]protein|protein[- ]ligand|molecular) (?:interaction|docking|binding)\b", 6),
            (r"\b(?:structure|folding|complex structure) prediction\b", 5),
            (r"\b(?:antibody|enzyme|protein|peptide|binder|molecule)s? design\b", 7),
            (r"\b(?:protein|enzyme|antibody) engineering\b", 5), (r"\bmolecular docking\b", 5),
            (r"\bstructure[- ]based\b", 3), (r"\bprotein\b", 2), (r"\bantibod(?:y|ies)\b", 3),
            (r"\benzymes?\b", 3), (r"\bpeptides?\b", 2),
            (r"\bdrug (?:discovery|repurposing|repositioning|development|design|candidate|likeness|response)\b", 6),
            (r"\b(?:therapeutic )?target (?:identification|discovery|validation|binding)\b", 6),
            (r"\b(?:lead|hit) (?:optimization|identification|compound)\b", 6), (r"\bqsar\b", 8),
            (r"\bmolecular property prediction\b", 7), (r"\bvirtual screening\b", 8),
            (r"\bhigh[- ]throughput screening\b", 4), (r"\bclinical translation\b", 5),
            (r"\bde novo drug\b", 7), (r"\bdrug candidates?\b", 5), (r"\bcandidate (?:drug|compound|molecule)s?\b", 6),
            (r"\badmet\b", 7), (r"\bpharmacokinetic\w*\b", 4), (r"\bpharmacodynamic\w*\b", 4),
            (r"\bpreclinical\b", 3), (r"\b(?:small[- ]molecule|therapeutic) (?:screening|candidate|compound|discovery)\b", 5),
            (r"\btherapeutic targets?\b", 4), (r"\bdrugs?\b", 1), (r"\bpharmacolog\w*\b", 2),
            (r"\bmolecul(?:e|es)\b", 1),
        ],
        '("protein design"[tiab] OR "protein structure prediction"[tiab] OR "de novo protein"[tiab] OR "protein folding"[tiab] OR "protein language model"[tiab] OR AlphaFold[tiab] OR RFdiffusion[tiab] OR "antibody design"[tiab] OR "enzyme design"[tiab] OR "molecular docking"[tiab] OR "drug discovery"[tiab] OR "drug repurposing"[tiab] OR "drug repositioning"[tiab] OR "drug design"[tiab] OR "therapeutic target"[tiab] OR "lead optimization"[tiab] OR QSAR[tiab] OR ADMET[tiab] OR "virtual screening"[tiab] OR "drug candidate"[tiab] OR "generative chemistry"[tiab])',
    ),
    _track(
        "02", "genomic-variants", "discovery",
        "基因组与变异解读", "基因组与变异",
        "从非编码区调控到错义变异，解读遗传变异如何指向疾病与诊断",
        "关注变异效应预测、致病性分类、非编码/剪接变异、多基因风险、全基因组/外显子测序与遗传病诊断。",
        "dna", "#4B61C9", "#788BFA",
        [
            (r"\balphamissense\b", 10), (r"\bvariant(?:s)? effect(?:s)?(?: prediction)?\b", 9),
            (r"\bvariant (?:interpretation|classification|prioritization|curation)\b", 8),
            (r"\b(?:missense|pathogenic|causal|non[- ]coding|regulatory|splice[- ]region|germline|somatic) variants?\b", 6),
            (r"\b(?:genetic|genomic) variants?\b", 5), (r"\bcopy number variants?\b", 5),
            (r"\bwhole[- ](?:genome|exome) sequencing\b", 6), (r"\b(?:genome|exome) sequencing\b", 5),
            (r"\bpolygenic (?:risk )?scores?\b", 6), (r"\bgenome[- ]wide (?:association|polygenic)\b", 4),
            (r"\b(?:rare|genetic|molecular|hereditary|monogenic) (?:disease|disorder)s?\b", 3),
            (r"\b(?:genetic|genomic|molecular) diagnosis\b", 5),
            (r"\bvariants? of unknown significance\b", 7), (r"\b(?:regulatory|noncoding) effects?\b", 4),
            (r"\b(?:splice|splicing) (?:prediction|disruption|variant)\b", 5),
            (r"\bgene (?:expression|regulation|editing|therapy)\b", 2), (r"\bgenomic\b", 1), (r"\bgenetic\b", 1),
        ],
        '("variant effect"[tiab] OR "variant interpretation"[tiab] OR "variant classification"[tiab] OR "missense variant"[tiab] OR "genetic variant"[tiab] OR "genomic variant"[tiab] OR "pathogenic variant"[tiab] OR "non-coding variant"[tiab] OR "regulatory variant"[tiab] OR "splice variant"[tiab] OR "whole genome sequencing"[tiab] OR "whole exome sequencing"[tiab] OR "polygenic risk"[tiab] OR "genome-wide association"[tiab] OR AlphaMissense[tiab] OR "genetic diagnosis"[tiab])',
    ),
    _track(
        "03", "single-cell", "discovery",
        "细胞组学与虚拟细胞", "细胞与虚拟细胞",
        "预测细胞状态与干预反应，在单细胞和空间尺度上检验模型泛化",
        "关注单细胞/空间组学、扰动响应预测、虚拟细胞、细胞图谱，以及跨细胞类型与跨数据集的泛化验证。",
        "cell", "#7447B5", "#AD7BEB",
        [
            (r"\bvirtual cells?\b", 11), (r"\bperturb[- ]?seq\b", 10), (r"\bsingle[- ]cell(?: rna(?:[- ]seq)?)?\b", 7),
            (r"\bscrna[- ]?seq\b", 8), (r"\bspatial (?:transcriptomics|proteomics|genomics|omics|multi[- ]omics)\b", 6),
            (r"\bspatial omics\b", 6), (r"\bcell(?:ular)? (?:perturbation|response|state|atlas|embedding|foundation|transcriptomic)\w*\b", 5),
            (r"\bcell atlass?es?\b", 5), (r"\bcell type (?:annotation|classification|deconvolution)\b", 6),
            (r"\b(?:gene|transcriptional|cellular|drug) perturbation\w*\b", 4), (r"\bcell states?\b", 3),
            (r"\btranscriptomics?\b", 2), (r"\btranscriptomic\b", 2),
        ],
        '("single-cell"[tiab] OR "single cell"[tiab] OR "scRNA-seq"[tiab] OR "single-cell RNA"[tiab] OR "spatial transcriptomics"[tiab] OR "spatial proteomics"[tiab] OR "spatial omics"[tiab] OR "virtual cell"[tiab] OR "Perturb-seq"[tiab] OR "cell atlas"[tiab] OR "cellular perturbation"[tiab] OR "cell state"[tiab] OR "cell type annotation"[tiab])',
    ),
    _track(
        "04", "medical-imaging", "diagnosis",
        "医学影像、内镜与筛查", "影像与内镜筛查",
        "比较实时提示、阅片分流与补充检查对病灶检出和临床结局的影响",
        "关注 CT、MRI、X 线、超声、乳腺摄影、内镜与低剂量筛查的真实临床效果、工作流影响和外部验证。",
        "scan", "#2767D8", "#5DB8FF",
        [
            (r"\bmedical imaging\b", 9), (r"\bradiolog(?:y|ical|ist)\b", 6), (r"\bradiomi(?:cs|x)\b", 8),
            (r"\b(?:computed tomography|magnetic resonance imaging|positron emission tomography|mammogra(?:m|phy)|ultrasonography|ultrasound|chest radiograph\w*|x[- ]?rays?)\b", 5),
            (r"\b(?:ct|mri|pet|spect|pet[-/]ct|mri[-/]ct)\b", 2), (r"\bcolonoscopy\b", 8), (r"\bendoscop(?:y|ic)\b", 7),
            (r"\blow[- ]dose (?:computed tomography|ct)\b", 8), (r"\bscreening (?:mammography|ultrasound|tomography|programs?)\b", 5),
            (r"\b(?:lung|breast|prostate|colorectal|colonic|gastric|pancreatic) (?:cancer )?screening\b", 5),
            (r"\bcomputer[- ]aided (?:detection|diagnosis)\b", 5), (r"\bcancer screening\b", 4), (r"\bscreening\b", 2),
            (r"\blesions?\b", 2), (r"\bimaging\b", 3),
        ],
        '("medical imaging"[tiab] OR radiology[tiab] OR radiography[tiab] OR CT[tiab] OR MRI[tiab] OR mammography[tiab] OR ultrasound[tiab] OR endoscopy[tiab] OR colonoscopy[tiab] OR "chest radiograph"[tiab] OR "magnetic resonance"[tiab] OR "computed tomography"[tiab] OR "low-dose CT"[tiab] OR "cancer screening"[tiab])',
    ),
    _track(
        "05", "digital-pathology", "diagnosis",
        "数字病理、液体活检与分子诊断", "病理与分子诊断",
        "从全切片图像、循环核酸到甲基化特征，读出组织与血液里的诊断线索",
        "合并了原框架中彼此接近的两个方向：全切片图像/计算病理、形态学推断分子标志物，以及 ctDNA/cfDNA、甲基化、片段组学与多癌种早筛。",
        "pathology", "#A33E86", "#E68AC9",
        [
            (r"\b(?:digital|computational) patholog(?:y|ical)\b", 10), (r"\bwhole[- ]slide (?:images?|imaging)\b", 10),
            (r"\bwsis?\b", 8), (r"\bhistopatholog(?:y|ical)\b", 7), (r"\bpathology (?:foundation )?models?\b", 9),
            (r"\bhematoxylin\b", 7), (r"\b(?:h&e|h and e)[- ]stained\b", 7), (r"\bimmunohistochem(?:istry|ical)\b", 6),
            (r"\b(?:her2|er|pr|ki[- ]?67|msi|mmr|tmb|egfr|braf) (?:status|expression|prediction|scoring)\b", 6),
            (r"\bmolecular (?:subtyping|classification|biomarkers?|alterations?|profiling)\b", 5),
            (r"\bpathology reports?\b", 6), (r"\btissue (?:microarrays?|slides?)\b", 6), (r"\bmorpholog\w*\b", 3), (r"\bsubtyping\b", 3),
            (r"\bliquid biops(?:y|ies)\b", 10), (r"\bctdna\b", 10), (r"\bcfdna\b", 10),
            (r"\bcell[- ]free dna\b", 8), (r"\bcirculating tumou?r (?:dna|cells?)\b", 9),
            (r"\bmulti[- ]?cancer (?:early detection|screening|detection)\b", 10), (r"\bmced\b", 10),
            (r"\bfragmentomics?\b", 9), (r"\bmethylation (?:signature|pattern|classification|profiles?|markers?|status)\b", 5),
            (r"\b(?:blood[- ]based|serum|plasma) (?:screening|early detection|biomarkers?|test|assay)\b", 6),
            (r"\bextracellular vesicles?\b", 5), (r"\bplasma methylome\b", 7), (r"\bearly (?:cancer )?detection\b", 4),
            (r"\bmolecular diagnostics?\b", 5),
        ],
        '("digital pathology"[tiab] OR "computational pathology"[tiab] OR "whole slide image"[tiab] OR "whole-slide image"[tiab] OR histopathology[tiab] OR "pathology foundation model"[tiab] OR "H&E"[tiab] OR immunohistochemistry[tiab] OR "molecular subtype"[tiab] OR "pathology report"[tiab] OR "liquid biopsy"[tiab] OR ctDNA[tiab] OR cfDNA[tiab] OR "circulating tumor DNA"[tiab] OR "cell-free DNA"[tiab] OR "multi-cancer early detection"[tiab] OR "multi-cancer"[tiab] OR fragmentomics[tiab] OR "extracellular vesicles"[tiab] OR "molecular diagnostics"[tiab])',
    ),
    _track(
        "06", "physiology-monitoring", "diagnosis",
        "生理监测、可穿戴与器械预警", "生理监测与器械",
        "从心电、可穿戴信号到围术期预警，评估模型能否改变临床结局",
        "关注心电/PPG、连续监测与可穿戴设备、围术期与重症预警，以及 AI 医疗器械的临床验证、警报负担与工作流影响。",
        "pulse", "#BD433B", "#F98873",
        [
            (r"\belectrocardiogra\w*\b", 10), (r"\b(?:ecg|ekg)s?\b", 10), (r"\bphotoplethysmogra\w*\b", 9),
            (r"\belectroencephalogra\w*\b", 9), (r"\b(?:eeg|emg)s?\b", 7), (r"\b(?:epilep\w*|seizures?)\b", 4),
            (r"\bneurological monitoring\b", 5),
            (r"\bppg\b", 8), (r"\bwearables?\b", 6), (r"\bintraoperative\b", 8), (r"\bperioperative\b", 6),
            (r"\b(?:ha?emodynamic|intraoperative hypotension|hypotension|hypertension)\b", 5),
            (r"\bvital signs?\b", 6), (r"\bheart rate variability\b", 7), (r"\barrhythmias?\b", 8),
            (r"\b(?:continuous|cardiac|icu|bedside|physiological|remote) monitoring\b", 6), (r"\b(?:intensive care|critical care)\b", 4),
            (r"\boxygen saturation\b", 4), (r"\batrial fibrillation\b", 6), (r"\bcardiac arrest\b", 4),
            (r"\bcontinuous glucose\b", 6), (r"\bmedical devices?\b", 5), (r"\bai[- ]enabled (?:medical )?devices?\b", 6),
            (r"\bimplantable\b", 3), (r"\bclinical alerts?\b", 4), (r"\balert fatigue\b", 4), (r"\balarm fatigue\b", 4),
            (r"\bsepsis\b", 3), (r"\bmonitoring\b", 2), (r"\bcardiovascular\b", 1),
        ],
        '(electrocardiogram[tiab] OR electrocardiography[tiab] OR ECG[tiab] OR EKG[tiab] OR photoplethysmography[tiab] OR PPG[tiab] OR wearable[tiab] OR intraoperative[tiab] OR perioperative[tiab] OR hemodynamic[tiab] OR haemodynamic[tiab] OR "intraoperative hypotension"[tiab] OR "vital signs"[tiab] OR arrhythmia[tiab] OR "continuous monitoring"[tiab] OR "remote monitoring"[tiab] OR "heart rate variability"[tiab] OR "atrial fibrillation"[tiab] OR "continuous glucose monitoring"[tiab] OR "medical device"[tiab] OR electroencephalography[tiab] OR EEG[tiab] OR "seizure detection"[tiab] OR "seizure prediction"[tiab])',
    ),
    _track(
        "07", "digital-twin", "treatment",
        "疾病建模、数字孪生与预后", "数字孪生与预后",
        "用个体化模型模拟器官与疾病轨迹，预测风险、进展和结局",
        "关注器官/患者特异性数字孪生、生物物理与多尺度建模、疾病进展轨迹、风险与预后预测，以及流行病学传播建模。",
        "twin", "#1A6C9C", "#55B7E8",
        [
            (r"\bdigital twins?\b", 11), (r"\b(?:disease|cancer|tumou?r|alzheimer'?s?|copd|heart failure|kidney|chronic) progression\b", 7),
            (r"\bprogression prediction\b", 8), (r"\b(?:longitudinal )?(?:disease|risk|outcome) (?:trajectory|trajectories|prediction|forecasting|model)\b", 6),
            (r"\bpatient[- ]specific (?:models?|simulations?|predictions?)\b", 8), (r"\borgan[- ](?:scale|level|specific)? ?(?:models?|simulations?|twins?)\b", 6),
            (r"\b(?:cardiac|heart|ventricular|atrial|liver|kidney|cerebral|brain) (?:simulation|model(?:ling)?|twin)\b", 6),
            (r"\b(?:biophysical|mechanistic|computational) (?:model|simulation|twin)\b", 5), (r"\bforecasting\b", 4),
            (r"\bprognos(?:is|tic) (?:prediction|model|modelling|index|score|stratification)\b", 6), (r"\bprognosis\b", 4),
            (r"\b(?:disease|risk|outcome) prediction\b", 3), (r"\brisk (?:model|models|stratification|score|assessment)\b", 3),
            (r"\b(?:epidemic|pandemic|outbreak|transmission) (?:model|modeling|modelling|dynamics|forecast|simulation)\b", 5),
            (r"\bprogression\b", 3), (r"\btrajector(?:y|ies)\b", 4), (r"\blongitudinal\b", 2), (r"\bwhole[- ]heart\b", 4),
        ],
        '("digital twin"[tiab] OR "digital twins"[tiab] OR "disease progression"[tiab] OR "progression prediction"[tiab] OR "risk prediction"[tiab] OR "prognostic model"[tiab] OR prognosis[tiab] OR "organ model"[tiab] OR "patient-specific model"[tiab] OR "cardiac simulation"[tiab] OR "cardiac model"[tiab] OR "longitudinal model"[tiab] OR "forecasting model"[tiab] OR "disease trajectory"[tiab] OR "transmission model"[tiab] OR "transmission dynamics"[tiab])',
    ),
    _track(
        "08", "precision-treatment", "treatment",
        "精准治疗与个体化获益预测", "精准治疗与获益",
        "区分治疗获益的个体差异，以及模型对医患决策与患者结局的影响",
        "关注治疗反应、免疫/放化疗与靶向治疗的个体化获益、剂量优化和患者选择；一般预后与病程预测归入方向 07，避免重复计入。",
        "target", "#0B7654", "#3FC294",
        [
            (r"\b(?:treatment|therapy|drug|immunotherapy|radiotherapy|chemotherapy) response(?: prediction| modeling| modelling| assessment)?\b", 8),
            (r"\b(?:immunotherapy|radiotherapy|chemotherapy|adjuvant|neoadjuvant|targeted therapy) (?:benefit|response|regimen|decision|outcome)s?\b", 7),
            (r"\bindividuali[sz]ed (?:treatment|therapy|medicine|benefit|radiotherapy|dose)\b", 8),
            (r"\bpersonalized (?:treatment|therapy|medicine|radiotherapy)\b", 7), (r"\bprecision (?:oncology|medicine|therapy)\b", 7),
            (r"\b(?:treatment|therapy) (?:selection|response|benefit|optimization|decision)\b", 7), (r"\bbenefit prediction\b", 8),
            (r"\btherapeutic (?:response|outcome|benefit)\b", 6), (r"\b(?:therapy|treatment|therapy-specific) clinical decision support\b", 6),
            (r"\b(?:dose|dosing) (?:optimization|selection|prediction|individualization)\b", 5), (r"\bdrug synergy\b", 4),
            (r"\bradiotherapy\b", 5), (r"\bandrogen deprivation\b", 5), (r"\b(?:adjuvant|neoadjuvant)\b", 4),
            (r"\bimmunotherapy\b", 3), (r"\bclinical decision support\b", 2), (r"\bprecision oncology\b", 6),
            (r"\b(?:overall|progression[- ]free|disease[- ]free) survival\b", 2),
        ],
        '("treatment response"[tiab] OR "therapy response"[tiab] OR "individualized treatment"[tiab] OR "personalized treatment"[tiab] OR "individualized therapy"[tiab] OR radiotherapy[tiab] OR "immunotherapy response"[tiab] OR "adjuvant chemotherapy"[tiab] OR "targeted therapy"[tiab] OR "therapy selection"[tiab] OR "treatment selection"[tiab] OR "benefit prediction"[tiab] OR "precision oncology"[tiab] OR "dose optimization"[tiab] OR "drug synergy"[tiab])',
    ),
    _track(
        "09", "clinical-trials", "treatment",
        "临床试验、真实世界证据", "临床试验与真实世界",
        "从入组筛选与试验设计，到真实世界数据与结论可推广性",
        "关注 AI 辅助试验匹配与资格审核、患者招募、试验设计模拟、电子病历与真实世界研究、目标试验模拟、外部对照及外推性。",
        "trial", "#7C5825", "#D09A47",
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
        "10", "medical-llm", "systems",
        "临床决策支持与医学大模型", "医学大模型与决策",
        "评估大模型与多模态模型能否在真实临床工作流中提升诊断、分诊与决策质量",
        "关注大语言/基础/多模态模型、临床推理与鉴别诊断、分诊、病历生成、临床问答和面向医生的决策支持。模型在影像、病理、药物等具体领域的应用归入对应方向；LLM 同时作为跨方向的方法标签保留。",
        "spark", "#4A58C8", "#929BFF",
        [
            (r"\blarge language models?\b", 10), (r"\bllms?\b", 8), (r"\bfoundation models?\b", 6),
            (r"\bmedical (?:llms?|large language models?|language models?|chatbots?|foundation models?)\b", 8),
            (r"\bgenerative (?:artificial intelligence|ai)\b", 7), (r"\bchatgpt\b", 9), (r"\bgpt[- ]?[45]\w*\b", 7),
            (r"\b(?:claude|gemini|deepseek|qwen|llama)\b", 4), (r"\bvision[- ]language models?\b", 7),
            (r"\bmultimodal (?:large )?(?:language )?models?\b", 6), (r"\bmedical chatbots?\b", 7),
            (r"\bclinical reasoning\b", 8), (r"\bdifferential diagnosis\b", 8), (r"\bclinical decision support\b", 6),
            (r"\bclinical decision[- ]making\b", 5), (r"\btriage\b", 5), (r"\bclinical documentation\b", 6),
            (r"\bambient documentation\b", 8), (r"\bmedical note generation\b", 6), (r"\bpatient communication\b", 3),
            (r"\brare disease diagnosis\b", 6), (r"\b(?:diagnostic|diagnosis) (?:accuracy|reasoning|model|algorithm|system|tool|performance)\b", 4),
            (r"\bquestion[- ]answering\b", 3), (r"\bdiagnosis\b", 2), (r"\bdiagnostic\b", 2),
        ],
        '("large language model"[tiab] OR "large language models"[tiab] OR "foundation model"[tiab] OR "foundation models"[tiab] OR "multimodal model"[tiab] OR "generative artificial intelligence"[tiab] OR ChatGPT[tiab] OR "GPT-4"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "medical chatbot"[tiab] OR "clinical reasoning"[tiab] OR "differential diagnosis"[tiab] OR "clinical decision support"[tiab] OR triage[tiab] OR "ambient documentation"[tiab] OR "rare disease diagnosis"[tiab] OR "diagnostic accuracy"[tiab])',
    ),
    _track(
        "11", "biomedical-agents", "systems",
        "生物医学智能体与实验室自动化", "生物医学智能体与自动化",
        "让智能体规划实验、调用工具、操作系统，从湿实验自动化到自主科学发现",
        "新增方向。关注 AI 科学家/共科学家、多智能体与工具调用、假设生成、实验规划、闭环与高通量实验、机器人液体处理及自驱动实验室；临床应用型智能体归入相应临床方向。",
        "flask", "#0F766E", "#2DD4BF",
        [
            (r"\b(?:ai|llm|large language model|scientific) agents?\b.{0,100}\b(?:scientific|biomedical|drug|protein|genom\w*|chemical|chemistry|laborator\w*|experiment\w*|discovery|benchmark|materials|molecular|bioinformatics|omics)\b", 9),
            (r"\b(?:multi[- ]agent|agentic)\b.{0,100}\b(?:scientific|biomedical|drug|protein|genom\w*|chemical|chemistry|laborator\w*|experiment\w*|discovery|benchmark|materials|molecular|bioinformatics|omics)\b", 9),
            (r"\b(?:scientific|biomedical|drug|protein|genom\w*|chemical|chemistry|laborator\w*|experiment\w*|discovery|materials|molecular|bioinformatics|omics)\b.{0,100}\b(?:ai|llm|language model|biomedical|scientific) agents?\b", 9),
            (r"\bautonomous (?:ai |llm[- ]guided |llm[- ]based )?agents?\b", 9),
            (r"\bai[- ]enabled (?:scientific )?agents?\b", 3),
            (r"\b(?:ai for science|ai4science|ai4sci)\b", 8),
            (r"\b(?:ai|llm) (?:coding|scientific|research|laboratory) agents?\b", 6),
            (r"\b(?:ai|llm|large language model|scientific) agents?\b", 2),
            (r"\bagentic (?:workflows?|systems?|ai|approaches?|framework)\b", 2), (r"\bmulti[- ]agent\b", 2),
            (r"\bai (?:co-?scientist|scientist)\b", 11), (r"\bco-?scientist\b", 5),
            (r"\bself[- ]driving (?:lab|laborator\w*)\b", 12), (r"\bautonomous (?:lab|laborator\w*|experimentation|experiment|chemistry|science)\b", 10),
            (r"\blaboratory automation\b", 11), (r"\blab automation\b", 11), (r"\b(?:lab|laboratory|scientific) robots?\b", 9),
            (r"\brobotic liquid handling\b", 11), (r"\bliquid handling\b", 7),
            (r"\bclosed[- ]loop (?:experimentation|discovery|optimization|design)\b", 10), (r"\bautonomous experimentation\b", 10),
            (r"\bhigh[- ]throughput experimentation\b", 9), (r"\bbayesian optimization\b", 5),
            (r"\bexperiment (?:planning|design automation|orchestration)\b", 8), (r"\bhypothesis generation\b", 3),
            (r"\bautomated (?:experiments?|experimentation)\b", 6), (r"\bautomated (?:discovery|science)\b", 2),
            (r"\bautonomous (?:discovery|experiments?)\b", 4), (r"\bactive learning\b", 2),
            (r"\bworkflow automation\b", 3), (r"\bhigh[- ]throughput screening\b", 1), (r"\bclosed[- ]loop\b", 1),
        ],
        '("AI agent"[tiab] OR "AI agents"[tiab] OR "LLM agent"[tiab] OR "LLM agents"[tiab] OR "autonomous agent"[tiab] OR "multi-agent"[tiab] OR "AI scientist"[tiab] OR "AI co-scientist"[tiab] OR "self-driving lab"[tiab] OR "self-driving laboratory"[tiab] OR "autonomous laboratory"[tiab] OR "laboratory automation"[tiab] OR "lab automation"[tiab] OR "lab robotics"[tiab] OR "robotic liquid handling"[tiab] OR "closed-loop experimentation"[tiab] OR "autonomous experimentation"[tiab] OR "high-throughput experimentation"[tiab] OR "Bayesian optimization"[tiab] OR "experiment planning"[tiab] OR "hypothesis generation"[tiab] OR "autonomous discovery"[tiab] OR "automated discovery"[tiab] OR "scientific discovery"[tiab])',
    ),
    _track(
        "12", "ai-governance", "systems",
        "医疗 AI 治理、安全与公平", "治理、安全与公平",
        "在高风险医疗场景中回答：谁受益、谁承担风险、如何验证与追责",
        "新增方向。关注算法偏见与公平性、患者安全与上市后监测、监管与问责、隐私与知情同意、可解释性、临床报告规范、卫生经济学、可及性与健康公平。",
        "shield", "#4F617C", "#8EAAD1",
        [
            (r"\b(?:ai|artificial intelligence|algorithmic|clinical ai|model) governance\b", 11),
            (r"\b(?:ai|artificial intelligence|clinical ai|algorithmic|model) (?:regulation|regulatory|oversight|accountability|policy|law|laws|legislation)\b", 9),
            (r"\bregulatory (?:science|approval|oversight|submission|affairs|guidance|decision)\b", 4),
            (r"\b(?:fda|ema|who|nice) (?:approval|authorization|guidance|regulation|policy|recommendation)\b", 4),
            (r"\bhealth technology assessment\b", 8), (r"\b(?:regulatory|market) approval\b", 4),
            (r"\bpost[- ]?market(?:ing)? (?:surveillance|monitoring|safety|evaluation)\b", 10),
            (r"\bpharmacovigilance\b", 8), (r"\b(?:adverse events?|adverse drug reactions?)\b", 2),
            (r"\bpatient safety\b", 8), (r"\b(?:ai[- ]related|algorithmic) (?:safety|harms?|adverse)\b", 8),
            (r"\b(?:model|algorithm|ai) (?:auditing|audit|monitoring|surveillance)\b", 6),
            (r"\balgorithmic (?:bias|fairness|injustice|harm)\b", 10), (r"\b(?:ai|model|machine learning|algorithm) (?:bias|fairness)\b", 8),
            (r"\bhealth (?:equity|inequalit\w*|disparities|inequities)\b", 6), (r"\b(?:racial|gender|sex|age|socioeconomic|demographic) (?:bias|disparit\w*|inequalit\w*)\b", 4),
            (r"\bunderserved (?:populations?|communities|groups?)\b", 3), (r"\bdigital divide\b", 8), (r"\blmics?\b", 2), (r"\bglobal health\b", 3),
            (r"\b(?:ai|algorithmic|clinical ai) (?:ethics|transparency|explainability|interpretability|accountability|trust)\b", 8),
            (r"\b(?:explainable ai|trustworthy ai|responsible ai|ai safety)\b", 8),
            (r"\bdata (?:privacy|protection|governance|sharing|consent)\b", 7), (r"\bpatient (?:consent|privacy|trust)\b", 6),
            (r"\binformed consent\b", 4), (r"\bdata security\b", 5),
            (r"\b(?:reporting guidelines?|evaluation frameworks?|reporting standards?)\b", 3),
            (r"\bconsort[- ]ai\b", 10), (r"\bdecide[- ]ai\b", 10), (r"\bspirit[- ]ai\b", 10), (r"\btripod[- ]ai\b", 10), (r"\bproba?st\b", 8),
            (r"\bclinical implementation\b", 5), (r"\bimplementation (?:science|barriers?|challenges?|framework)\b", 5),
            (r"\b(?:ai|technology) adoption\b", 4), (r"\bhealth (?:economics|economic|technology assessment)\b", 4),
            (r"\bcost[- ]effectiveness\b", 2), (r"\bresource[- ]limited\b", 2), (r"\bworkforce\b", 2),
            (r"\b(?:clinician|physician|nurse) (?:burnout|workload|well[- ]being)\b", 5), (r"\bautomation bias\b", 8),
            (r"\boverreliance\b", 6), (r"\bdeskilling\b", 6), (r"\bhealth systems?\b", 2),
            (r"\bgovernance\b", 4), (r"\bregulation\b", 2), (r"\bbias\b", 1.5), (r"\bfairness\b", 1.5),
            (r"\bequity\b", 1.5), (r"\btrust\b", 1.5), (r"\btransparency\b", 2), (r"\baccountability\b", 2),
        ],
        '("AI governance"[tiab] OR "artificial intelligence governance"[tiab] OR "AI regulation"[tiab] OR "artificial intelligence regulation"[tiab] OR "AI safety"[tiab] OR "AI ethics"[tiab] OR "algorithmic bias"[tiab] OR "algorithmic fairness"[tiab] OR "health equity"[tiab] OR "health disparities"[tiab] OR "digital divide"[tiab] OR "patient safety"[tiab] OR "post-market surveillance"[tiab] OR "pharmacovigilance"[tiab] OR "responsible AI"[tiab] OR "trustworthy AI"[tiab] OR "resource-limited"[tiab] OR "reporting guideline"[tiab] OR "CONSORT-AI"[tiab] OR "DECIDE-AI"[tiab] OR "TRIPOD-AI"[tiab] OR "PROBAST"[tiab] OR "health technology assessment"[tiab] OR "cost-effectiveness"[tiab] OR "clinical implementation"[tiab] OR "AI adoption"[tiab] OR "automation bias"[tiab] OR "technology adoption"[tiab] OR "health systems"[tiab])',
    ),
]

TRACK_BY_ID = {t["id"]: t for t in TRACKS}
LAYER_BY_ID = {l["id"]: l for l in LAYERS}
for _t in TRACKS:
    _t["_compiled"] = [(re.compile(rx, re.IGNORECASE), weight) for rx, weight in _t["patterns"]]


def classify(text: str, title: str = "", *, item_type: str = "paper") -> tuple[str, float, float]:
    """Return (primary track id, confidence 0..1, raw best score).

    Domain phrases in a title count for more than incidental abstract mentions,
    and tracks compete with each other rather than using first-match order.
    Weak matches (below 3.5) fall back to the general clinical-intelligence
    track (or trials for a registry record) instead of being forced into an
    irrelevant speciality.
    """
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
    minimums = {"ai-governance": 9.0, "biomedical-agents": 8.0}
    eligible = [(score, tid) for score, tid in scored if score >= minimums.get(tid, 3.5)]
    if not eligible:
        fallback = "clinical-trials" if item_type == "trial" else "medical-llm"
        return fallback, 0.22, 0.0
    best, best_id = eligible[0]
    second = eligible[1][0] if len(eligible) > 1 else 0.0
    base = best / (best + 8.0)
    margin = 0.78 + 0.22 * min(1.0, max(0.0, (best - second) / 8.0 + 0.25))
    return best_id, round(min(0.96, max(0.25, base * margin)), 3), round(best, 2)
