from __future__ import annotations

import re
from typing import Any

LAYERS: list[dict[str, Any]] = [
    {
        "id": "foundation",
        "num": "I",
        "name": "基础医学与科学发现",
        "subtitle": "研究疾病机制，寻找有实验依据的治疗靶点。",
        "description": "从蛋白质、遗传变异、单细胞到候选药物，观察 AI 如何缩短机制发现到临床转化的距离。",
    },
    {
        "id": "detection",
        "num": "II",
        "name": "疾病识别与临床预测",
        "subtitle": "从血液、影像和生理信号中识别疾病风险。",
        "description": "追踪液体活检、医学影像、数字病理和生理监测，重点关注外部验证与真实临床场景中的表现。",
    },
    {
        "id": "care",
        "num": "III",
        "name": "精准治疗与临床研究",
        "subtitle": "比较治疗获益，研究临床决策与试验设计。",
        "description": "从个体化治疗、数字孪生与医学大模型，到临床试验预筛和真实世界证据。",
    },
]


def _track(
    num: str,
    id: str,
    layer: str,
    name: str,
    short: str,
    subtitle: str,
    description: str,
    icon: str,
    accent: str,
    accent2: str,
    patterns: list[tuple[str, int]],
    pubmed_concepts: str,
) -> dict[str, Any]:
    return {
        "num": num,
        "id": id,
        "layer": layer,
        "name": name,
        "short": short,
        "subtitle": subtitle,
        "description": description,
        "icon": icon,
        "accent": accent,
        "accent2": accent2,
        "patterns": patterns,
        "pubmed_concepts": pubmed_concepts,
    }


TRACKS: list[dict[str, Any]] = [
    _track(
        "01", "protein-design", "foundation",
        "蛋白质结构预测与分子设计",
        "蛋白与分子设计",
        "从预测复合物结构到设计具有特定功能的分子",
        "关注蛋白质/抗体/酶的结构预测、从头设计、复合物相互作用与分子生成。",
        "protein", "#0A7C80", "#20B8A8",
        [
            (r"\balphafold\w*\b", 10), (r"\brfdiffusion\w*\b", 10), (r"\besmfold\w*\b", 9),
            (r"\bprotein language models?\b", 9), (r"\b(?:de novo|generative) (?:protein|enzyme|antibody|peptide|binder)s?\b", 9),
            (r"\b(?:protein|antibody|enzyme|peptide|binder)s? (?:structure|design|folding|engineering|language model|prediction|generation)\b", 7),
            (r"\b(?:protein[- ]protein|ligand[- ]protein|protein[- ]ligand|molecular) (?:interaction|docking|binding)\b", 6),
            (r"\b(?:structure|folding|complex structure) prediction\b", 5),
            (r"\b(?:antibody|enzyme|protein|peptide|binder|molecule)s? design\b", 7),
            (r"\b(?:protein|enzyme|antibody) engineering\b", 5), (r"\bmolecular docking\b", 5),
            (r"\bstructure[- ]based\b", 3), (r"\bprotein\b", 2), (r"\bantibod(?:y|ies)\b", 3),
            (r"\benzymes?\b", 3), (r"\bpeptides?\b", 2),
        ],
        '("protein design"[tiab] OR "protein structure prediction"[tiab] OR "de novo protein"[tiab] OR "protein folding"[tiab] OR "protein language model"[tiab] OR AlphaFold[tiab] OR RFdiffusion[tiab] OR "antibody design"[tiab] OR "enzyme design"[tiab] OR "molecular docking"[tiab] OR "protein-protein interaction"[tiab] OR "protein interaction prediction"[tiab])',
    ),
    _track(
        "02", "genomic-variants", "foundation",
        "基因变异解读与遗传病",
        "变异与遗传",
        "从氨基酸替换和基因调控两条途径解读遗传变异",
        "关注变异效应预测、致病性解读、非编码区调控效应、多基因风险与遗传病诊断。",
        "dna", "#4B61C9", "#788BFA",
        [
            (r"\balphamissense\b", 10), (r"\bvariant(?:s)? effect(?:s)?(?: prediction)?\b", 9),
            (r"\b(?:missense|pathogenic|causal|non[- ]coding|regulatory|splice[- ]region|germline|somatic) variants?\b", 6),
            (r"\b(?:genetic|genomic) variants?\b", 5), (r"\bcopy number variants?\b", 5),
            (r"\bwhole[- ](?:genome|exome) sequencing\b", 6), (r"\b(?:genome|exome) sequencing\b", 5),
            (r"\bpolygenic (?:risk )?scores?\b", 6), (r"\bgenome[- ]wide (?:association|polygenic)\b", 4),
            (r"\b(?:rare|genetic|molecular|hereditary) disease(?:s)?\b", 3), (r"\bgenetic diagnosis\b", 5),
            (r"\bvariants? of unknown significance\b", 7), (r"\b(?:regulatory|noncoding) effects?\b", 4),
            (r"\bgene (?:expression|regulation|editing)\b", 2), (r"\bgenomic\b", 2), (r"\bgenetic\b", 2),
        ],
        '("variant effect"[tiab] OR "variant interpretation"[tiab] OR "missense variant"[tiab] OR "genetic variant"[tiab] OR "genomic variant"[tiab] OR "pathogenic variant"[tiab] OR "non-coding variant"[tiab] OR "regulatory variant"[tiab] OR "whole genome sequencing"[tiab] OR "whole exome sequencing"[tiab] OR "polygenic risk"[tiab] OR "genome-wide association"[tiab] OR AlphaMissense[tiab] OR "genetic diagnosis"[tiab])',
    ),
    _track(
        "03", "single-cell", "foundation",
        "单细胞组学与虚拟细胞",
        "单细胞与虚拟细胞",
        "预测细胞对干预的反应，检验模型在新样本中的表现",
        "关注单细胞/空间组学、细胞状态与扰动响应预测、虚拟细胞和跨数据集泛化。",
        "cell", "#7A4CB8", "#B27CF0",
        [
            (r"\bvirtual cells?\b", 10), (r"\bperturb[- ]?seq\b", 9), (r"\bsingle[- ]cell(?: rna(?:[- ]seq)?)?\b", 6),
            (r"\bscrna[- ]?seq\b", 7), (r"\bspatial (?:transcriptomics|proteomics|genomics|omics)\b", 6),
            (r"\bcell(?:ular)? (?:perturbation|response|state|atlas|embedding|foundation)\w*\b", 5),
            (r"\bcell atlass?es?\b", 5), (r"\bcell type (?:annotation|classification|deconvolution)\b", 6),
            (r"\btranscriptomics?\b", 3), (r"\b(?:gene|transcriptional|cellular) perturbation\w*\b", 4),
            (r"\bdrug perturbation\w*\b", 3), (r"\bsingle[- ]cell\b", 4), (r"\bspatial\b", 1),
            (r"\bcell(?:s)?\b", 1), (r"\btranscriptomic\b", 2),
        ],
        '("single-cell"[tiab] OR "single cell"[tiab] OR "scRNA-seq"[tiab] OR "single-cell RNA"[tiab] OR "spatial transcriptomics"[tiab] OR "spatial proteomics"[tiab] OR "virtual cell"[tiab] OR "Perturb-seq"[tiab] OR "cell atlas"[tiab] OR "cellular perturbation"[tiab] OR "transcriptomics"[tiab] OR "cell type annotation"[tiab] OR "cell state"[tiab])',
    ),
    _track(
        "04", "drug-discovery", "foundation",
        "药物发现与临床转化",
        "药物发现与转化",
        "以特发性肺纤维化为例，追踪候选药物从发现到临床试验的过程",
        "关注靶点发现、药物重定位、先导化合物优化、虚拟筛选与 AI 辅助候选药物的临床转化。",
        "pill", "#C16A32", "#F0A15B",
        [
            (r"\bdrug (?:discovery|repurposing|repositioning|development|design|candidate|likeness|response)\b", 6),
            (r"\b(?:therapeutic )?target (?:identification|discovery|validation)\b", 6),
            (r"\b(?:lead|hit) (?:optimization|identification|compound)\b", 6), (r"\bqsar\b", 8),
            (r"\bmolecular property prediction\b", 7), (r"\bvirtual screening\b", 8),
            (r"\bhigh[- ]throughput screening\b", 5), (r"\bclinical translation\b", 5),
            (r"\bde novo drug\b", 7), (r"\bdrug candidate\w*\b", 5), (r"\bcandidate (?:drug|compound|molecule)s?\b", 6),
            (r"\bphase (?:i|ii|iii|1|2|3)\b", 2), (r"\bpreclinical\b", 3),
            (r"\b(?:small[- ]molecule|therapeutic) (?:screening|candidate|compound|discovery)\b", 5),
            (r"\bdrugs?\b", 1), (r"\btherapeutic targets?\b", 4), (r"\bpharmacolog\w*\b", 2), (r"\bmolecul(?:e|es)\b", 1),
        ],
        '("drug discovery"[tiab] OR "drug repurposing"[tiab] OR "drug repositioning"[tiab] OR "drug development"[tiab] OR "drug design"[tiab] OR "therapeutic target"[tiab] OR "target identification"[tiab] OR "lead optimization"[tiab] OR QSAR[tiab] OR "molecular property prediction"[tiab] OR "virtual screening"[tiab] OR "drug candidate"[tiab] OR "candidate compound"[tiab] OR "clinical translation"[tiab])',
    ),
    _track(
        "05", "liquid-biopsy", "detection",
        "液体活检与多癌种早筛",
        "液体活检与早筛",
        "从 AI 识别血液中的癌症信号，到评估筛查对晚期确诊的影响",
        "关注 ctDNA/cfDNA、甲基化与片段组学、多癌种早期检测及筛查结局。",
        "drop", "#C24D76", "#F48AA6",
        [
            (r"\bliquid biops(?:y|ies)\b", 10), (r"\bctdna\b", 10), (r"\bcfdna\b", 10),
            (r"\bcell[- ]free dna\b", 8), (r"\bcirculating tumou?r (?:dna|cells?)\b", 9),
            (r"\bmulti[- ]?cancer (?:early detection|screening|detection)\b", 10), (r"\bmced\b", 10),
            (r"\bfragmentomics?\b", 9), (r"\bmethylation (?:signature|pattern|classification|profiles?|markers?|status)\b", 5),
            (r"\b(?:blood[- ]based|serum|plasma) (?:screening|early detection|biomarkers?|test|assay)\b", 6),
            (r"\bextracellular vesicles?\b", 5), (r"\bcirculating free\b", 5), (r"\bearly (?:cancer )?detection\b", 4),
            (r"\bcell[- ]free\b", 4), (r"\bplasma methylome\b", 7), (r"\bscreening\b", 2),
        ],
        '("liquid biopsy"[tiab] OR ctDNA[tiab] OR cfDNA[tiab] OR "circulating tumor DNA"[tiab] OR "cell-free DNA"[tiab] OR "circulating tumor cells"[tiab] OR "multi-cancer early detection"[tiab] OR "multi-cancer"[tiab] OR fragmentomics[tiab] OR "extracellular vesicles"[tiab] OR "methylation signature"[tiab])',
    ),
    _track(
        "06", "medical-imaging", "detection",
        "医学影像、内镜与辅助筛查",
        "医学影像与内镜",
        "比较实时提示、阅片分流与补充检查对病灶检出的影响",
        "关注 CT/MRI/X 线/超声、内镜与辅助筛查的真实临床效果、工作流影响和外部验证。",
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
        "07", "digital-pathology", "detection",
        "数字病理与分子标志物",
        "数字病理与标志物",
        "利用常规病理切片推断分子特征，并结合病理报告辅助诊断",
        "关注全切片图像、计算病理基础模型、从形态学预测分子标志物及病理报告辅助诊断。",
        "pathology", "#9A3FA7", "#DB80DE",
        [
            (r"\b(?:digital|computational) patholog(?:y|ical)\b", 10), (r"\bwhole[- ]slide (?:images?|imaging)\b", 10),
            (r"\bwsis?\b", 8), (r"\bhistopatholog(?:y|ical)\b", 7), (r"\bpathology (?:foundation )?models?\b", 9),
            (r"\bhematoxylin\b", 7), (r"\b(?:h&e|h and e)[- ]stained\b", 7), (r"\bimmunohistochem(?:istry|ical)\b", 6),
            (r"\b(?:her2|er|pr|ki[- ]?67|msi|mmr|tmb|egfr|braf) (?:status|expression|prediction|scoring)\b", 6),
            (r"\bmolecular (?:subtyping|classification|biomarkers?|alterations?|profiling)\b", 5),
            (r"\bpathology reports?\b", 6), (r"\btissue (?:microarrays?|slides?)\b", 6), (r"\bmorpholog\w*\b", 3),
            (r"\b(?:cancer )?subtyping\b", 3), (r"\bbiomarkers?\b", 1),
        ],
        '("digital pathology"[tiab] OR "computational pathology"[tiab] OR "whole slide image"[tiab] OR "whole-slide image"[tiab] OR histopathology[tiab] OR "pathology foundation model"[tiab] OR "H&E"[tiab] OR "hematoxylin"[tiab] OR immunohistochemistry[tiab] OR "molecular subtype"[tiab] OR "molecular biomarker"[tiab] OR "pathology report"[tiab])',
    ),
    _track(
        "08", "physiology-monitoring", "detection",
        "术中生理预测与心电预警",
        "生理预测与心电",
        "从预测生理变化到评估临床预警对患者结局的影响",
        "关注心电/PPG、可穿戴设备、围术期血流动力学预测与重症监护预警。",
        "pulse", "#C7463D", "#FF8C78",
        [
            (r"\belectrocardiogra\w*\b", 10), (r"\b(?:ecg|ekg)s?\b", 10), (r"\bphotoplethysmogra\w*\b", 9),
            (r"\bppg\b", 8), (r"\bwearables?\b", 6), (r"\bintraoperative\b", 8), (r"\bperioperative\b", 6),
            (r"\b(?:ha?emodynamic|intraoperative hypotension|hypotension|hypertension)\b", 5),
            (r"\bvital signs?\b", 6), (r"\bheart rate variability\b", 7), (r"\barrhythmias?\b", 8),
            (r"\b(?:continuous|cardiac|icu|bedside|physiological) monitoring\b", 6), (r"\b(?:intensive care|critical care)\b", 4),
            (r"\boxygen saturation\b", 4), (r"\batrial fibrillation\b", 6), (r"\bcardiac arrest\b", 4),
            (r"\bsepsis\b", 3), (r"\bmonitoring\b", 2), (r"\bcardiovascular\b", 2),
        ],
        '(electrocardiogram[tiab] OR electrocardiography[tiab] OR ECG[tiab] OR EKG[tiab] OR photoplethysmography[tiab] OR PPG[tiab] OR wearable[tiab] OR intraoperative[tiab] OR perioperative[tiab] OR hemodynamic[tiab] OR haemodynamic[tiab] OR "intraoperative hypotension"[tiab] OR "vital signs"[tiab] OR arrhythmia[tiab] OR "continuous monitoring"[tiab] OR "heart rate variability"[tiab] OR "atrial fibrillation"[tiab])',
    ),
    _track(
        "09", "precision-treatment", "care",
        "精准治疗与个体化获益预测",
        "精准治疗与获益",
        "区分治疗获益的个体差异与模型对医患决策的影响",
        "关注疗效与预后预测、个体化治疗选择、放化疗/免疫治疗获益及临床决策支持。",
        "target", "#0C7B58", "#42C69B",
        [
            (r"\b(?:treatment|therapy|drug|immunotherapy|radiotherapy|chemotherapy) response(?: prediction| modeling| modelling| assessment)?\b", 8),
            (r"\b(?:immunotherapy|radiotherapy|chemotherapy|adjuvant|neoadjuvant|targeted therapy) (?:benefit|response|regimen|decision|outcome)s?\b", 7),
            (r"\bindividuali[sz]ed (?:treatment|therapy|medicine|benefit|radiotherapy|dose)\b", 8),
            (r"\bpersonalized (?:treatment|therapy|medicine|radiotherapy)\b", 7), (r"\bprecision (?:oncology|medicine|therapy)\b", 7),
            (r"\bprognos(?:is|tic) (?:prediction|model|modelling|signature|score|stratification)\b", 7),
            (r"\b(?:treatment|therapy) (?:selection|response|benefit|optimization)\b", 7), (r"\bbenefit prediction\b", 8),
            (r"\bclinical decision support\b", 6), (r"\brisk stratification\b", 5), (r"\bprognosis\b", 4),
            (r"\bradiotherapy\b", 5), (r"\bandrogen deprivation\b", 5), (r"\b(?:overall|progression[- ]free|disease[- ]free) survival\b", 3),
            (r"\badjuvant\b", 3), (r"\bimmunotherapy\b", 3), (r"\bprecision oncology\b", 6),
        ],
        '("treatment response"[tiab] OR "therapy response"[tiab] OR "prognostic model"[tiab] OR "prognosis prediction"[tiab] OR "individualized treatment"[tiab] OR "personalized treatment"[tiab] OR "individualized therapy"[tiab] OR radiotherapy[tiab] OR "immunotherapy response"[tiab] OR "adjuvant chemotherapy"[tiab] OR "targeted therapy"[tiab] OR "clinical decision support"[tiab] OR "benefit prediction"[tiab] OR "precision oncology"[tiab])',
    ),
    _track(
        "10", "digital-twin", "care",
        "器官数字孪生与病程预测",
        "数字孪生与病程",
        "利用个体影像模拟心脏电活动，结合多种临床数据预测前列腺疾病进展",
        "关注器官/患者特异性数字孪生、疾病轨迹与进展预测，以及多模态纵向风险模型。",
        "twin", "#1A6C9C", "#55B7E8",
        [
            (r"\bdigital twins?\b", 11), (r"\b(?:disease|cancer|tumou?r|alzheimer'?s?|copd|heart failure|kidney|chronic) progression\b", 7),
            (r"\bprogression prediction\b", 8), (r"\b(?:longitudinal )?(?:disease|risk|outcome) (?:trajectory|trajectories|prediction|forecasting|model)\b", 6),
            (r"\bpatient[- ]specific (?:models?|simulations?|predictions?)\b", 8), (r"\borgan[- ](?:scale|level|specific)? ?(?:models?|simulations?|twins?)\b", 6),
            (r"\b(?:cardiac|heart|ventricular|atrial|liver|kidney|cerebral|brain) (?:simulation|model(?:ling)?|twin)\b", 6),
            (r"\b(?:biophysical|mechanistic|computational) (?:model|simulation|twin)\b", 5), (r"\bforecasting\b", 4),
            (r"\bprogression\b", 3), (r"\btrajector(?:y|ies)\b", 4), (r"\blongitudinal\b", 2), (r"\bdigital model\b", 5),
            (r"\bwhole[- ]heart\b", 4), (r"\b(?:disease|risk) prediction\b", 2),
        ],
        '("digital twin"[tiab] OR "digital twins"[tiab] OR "disease progression"[tiab] OR "progression prediction"[tiab] OR "risk prediction"[tiab] OR "organ model"[tiab] OR "patient-specific model"[tiab] OR "cardiac simulation"[tiab] OR "cardiac model"[tiab] OR "longitudinal model"[tiab] OR "forecasting model"[tiab] OR "disease trajectory"[tiab])',
    ),
    _track(
        "11", "medical-llm", "care",
        "医学大模型与临床诊断",
        "医学大模型与诊断",
        "分别考察罕见病鉴别诊断的准确性和基层诊疗中的患者结局",
        "关注大语言模型、基础模型与多模态模型在临床推理、鉴别诊断、分诊与基层医疗中的应用。",
        "spark", "#4757C8", "#929BFF",
        [
            (r"\blarge language models?\b", 10), (r"\bllms?\b", 8), (r"\bfoundation models?\b", 7),
            (r"\bmedical (?:llms?|large language models?|language models?|chatbots?|foundation models?)\b", 8),
            (r"\bgenerative (?:artificial intelligence|ai)\b", 7), (r"\bchatgpt\b", 9), (r"\bgpt[- ]?[45]\w*\b", 7),
            (r"\b(?:claude|gemini|deepseek|qwen|llama)\b", 4), (r"\bvision[- ]language models?\b", 7),
            (r"\bmultimodal (?:large )?(?:language )?models?\b", 6), (r"\bmedical chatbots?\b", 7),
            (r"\brare disease diagnosis\b", 7), (r"\b(?:diagnostic|diagnosis) (?:accuracy|reasoning|model|algorithm|system|tool|performance)\b", 3),
            (r"\bclinical (?:reasoning|decision[- ]making|diagnosis)\b", 4), (r"\btriage\b", 4),
            (r"\bdiagnosis\b", 2), (r"\bdiagnostic\b", 2), (r"\bquestion[- ]answering\b", 3),
        ],
        '("large language model"[tiab] OR "large language models"[tiab] OR "foundation model"[tiab] OR "foundation models"[tiab] OR "multimodal model"[tiab] OR "generative artificial intelligence"[tiab] OR ChatGPT[tiab] OR "GPT-4"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "medical chatbot"[tiab] OR "clinical reasoning"[tiab] OR "rare disease diagnosis"[tiab] OR "diagnostic accuracy"[tiab] OR "diagnostic model"[tiab])',
    ),
    _track(
        "12", "clinical-trials", "care",
        "临床试验预筛与真实世界研究",
        "试验预筛与真实世界",
        "从试验前的入组资格审核，到试验后研究结论的推广",
        "关注入组筛选与患者匹配、试验设计、真实世界数据/证据、电子病历和结论可推广性。",
        "trial", "#7F5A25", "#D4A04C",
        [
            (r"\bclinical trials?\b", 5), (r"\btrial (?:eligibility|matching|screening|enrollment|recruitment|design|emulation|simulation)\b", 10),
            (r"\beligibility (?:criteria|screening|assessment|checking)\b", 8), (r"\bpatient (?:matching|screening|recruitment|selection)\b", 6),
            (r"\breal[- ]world (?:data|evidence|study|studies|outcomes?)\b", 10), (r"\belectronic health records?\b", 8),
            (r"\b(?:ehr|emr)s?\b", 6), (r"\btarget trial emulation\b", 10), (r"\btrial emulation\b", 9),
            (r"\b(?:trial )?(?:generalizability|generalisability|external validity)\b", 7), (r"\bregistry[- ]based\b", 5),
            (r"\bpragmatic (?:clinical )?trials?\b", 6), (r"\bdecentrali[sz]ed (?:clinical )?trials?\b", 6),
            (r"\bstudy protocol\b", 6), (r"\brecruitment\b", 4), (r"\benrollment\b", 4), (r"\breal[- ]world\b", 4),
            (r"\bclinical trial design\b", 7), (r"\brandomi[sz]ed controlled trials?\b", 3),
        ],
        '("clinical trial"[tiab] OR "clinical trials"[tiab] OR "trial eligibility"[tiab] OR "patient screening"[tiab] OR "trial matching"[tiab] OR "eligibility criteria"[tiab] OR "trial design"[tiab] OR "real-world evidence"[tiab] OR "real-world data"[tiab] OR "electronic health record"[tiab] OR "electronic health records"[tiab] OR "target trial emulation"[tiab] OR "trial emulation"[tiab] OR "clinical trial enrollment"[tiab] OR generalizability[tiab])',
    ),
]

TRACK_BY_ID = {t["id"]: t for t in TRACKS}
LAYER_BY_ID = {l["id"]: l for l in LAYERS}

for _t in TRACKS:
    _t["_compiled"] = [(re.compile(rx, re.IGNORECASE), weight) for rx, weight in _t["patterns"]]


def classify(text: str, title: str = "", *, item_type: str = "paper") -> tuple[str, float, float]:
    """Return (primary track id, confidence 0..1, raw best score).

    The classifier is deliberately small and inspectable: domain phrases in
    a title count for more than incidental mentions in the abstract, and every
    track competes with the others instead of using first-match keyword order.
    """
    body = " ".join((text or "").lower().split())
    head = " ".join((title or "").lower().split())
    scored: list[tuple[float, str]] = []
    for t in TRACKS:
        s = 0.0
        for rx, weight in t["_compiled"]:
            found = rx.findall(body)
            if found:
                s += weight * (1.0 + 0.35 * (min(len(found), 3) - 1))
            if head and rx.search(head):
                s += weight * 0.8
        scored.append((s, t["id"]))
    scored.sort(reverse=True)
    best, best_id = scored[0]
    second = scored[1][0]
    if best <= 0:
        fallback = "clinical-trials" if item_type == "trial" else "medical-llm"
        return fallback, 0.22, 0.0
    base = best / (best + 8.0)
    margin = 0.78 + 0.22 * min(1.0, max(0.0, (best - second) / 8.0 + 0.25))
    return best_id, round(min(0.96, max(0.25, base * margin)), 3), round(best, 2)
