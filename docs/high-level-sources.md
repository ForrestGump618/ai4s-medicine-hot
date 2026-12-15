# 高水平信息来源与会议/期刊清单

这是 AI4S Medicine 自己维护的高信噪比来源清单，而不是简单复制某个榜单。准入原则：

- 只纳入与生物医学 AI、临床研究、计算方法或科研工具直接相关的来源；
- 期刊/会议头衔只用于质量分层，不替代对研究设计与原始证据的判断；
- 商业新闻、观点、教育/培训、融资和市场宣传不进入研究索引；
- GitHub 项目采用人工精选定名，News 只接受标题明确且医学相关的官方/可信来源。

## 参考目录

本清单在人工筛选时交叉核对以下公开目录：

1. 清华大学计算机学科群推荐学术会议和期刊列表（TH-CPL）
2. 清华大学研究生院《重要国际会议目录（2023年）》
3. 南京医科大学《高水平期刊目录（自然科学，2024版 B类）》

## 期刊分层（维护于 `ai4s/scoring.py`）

**综合顶刊**

Cell、Nature、Science、NEJM、JAMA、BMJ、Lancet 及其主要专科子刊，Nature Medicine、Nature Biotechnology、Nature Methods、Nature Biomedical Engineering、Nature Machine Intelligence、Nature Genetics、Nature Neuroscience、Nature Cell Biology、Nature Immunology、Nature Cancer、Nature Communications、Science Translational Medicine、Science Advances、Science Robotics、Cell Genomics、Cell Metabolism、Cell Stem Cell、Cell Research、Cancer Cell、Cancer Discovery、Immunity、Neuron 等。

**高影响力专科与生信/AI 期刊**

Lancet Digital Health、Lancet Neurology/Infectious Diseases/Respiratory Medicine/Diabetes & Endocrinology/Global Health、JAMA Internal Medicine/Oncology、Journal of Clinical Oncology、JACC、Circulation、European Heart Journal、Gut、Gastroenterology、Hepatology、Radiology、npj Digital Medicine、Modern Pathology、Bioinformatics、Briefings in Bioinformatics、Journal of Chemical Information and Modeling、Journal of Neural Engineering、Radiotherapy and Oncology、Bone、ULTRASOUND IN MEDICINE & BIOLOGY、JMIR AI、JMIR Cancer、Ophthalmology、BMJ Open Ophthalmology、Mathematical Biosciences、Computers in Biology and Medicine、Computers in Methods and Programs in Biomedicine、IEEE Journal of Biomedical and Health Informatics 等。

期刊匹配规则：完整刊名可以包含匹配；单字期刊名（Nature/Science/Cell/Bone 等）必须精确匹配，避免 “Military Medical Science Letters” 之类被误判成顶刊。

## 高水平会议分层（维护于 `ai4s/venue_registry.py`）

| 方向 | 代表会议 |
|---|---|
| 机器学习 / AI | NeurIPS、ICML、ICLR、AAAI、IJCAI、UAI、AISTATS、COLT |
| 计算机视觉 / 医学影像 | CVPR、ICCV、ECCV、MICCAI、IPMI、ISBI |
| NLP / 数据挖掘 / 多媒体 / 检索 | ACL、EMNLP、KDD、ACM MM、The Web Conference、CIKM、ICDM、WSDM |
| 计算生物 / 生物信息 | RECOMB、ISMB、ECCB、PSB |

OpenAlex 会议论文只在来源类型为 conference 且会议名通过上述清单时进入准入流程；普通 workshop、未知会议与 predatory proceedings 不进入。

## 精选 GitHub 仓库（维护于 `ai4s/sources/github_repos.py`）

当前 21 个经人工核对的仓库，覆盖：

- 单细胞与虚拟细胞：scverse/scanpy、scverse/anndata、scverse/scvi-tools、Awesome-Virtual-Cell、single-cell foundation models 论文库
- 蛋白质、结构生物学与基因组：AlphaFold、OpenFold、ESM、SaprotHub、DeepVariant、Nucleotide Transformer、AlphaGenome
- 生物医学基础模型与药物发现：BioNeMo、DeepChem、BiomedGPT、BioGPT、biomed-multi-alignment、ConceptCLIP
- 医学影像开源基础设施：MONAI、nnU-Net、ANTsPyNet

仓库以 `repository` 类型展示，记录 stars、语言、topics、许可证与最近 push 日期，但不作为论文证据，不进入研究精选或每日简报。

## 官方与机构资讯源

- 优秀研究博客：Microsoft Research、Hugging Face、OpenAI、Google DeepMind、Google Research、Berkeley AI Research (BAIR)
- 国内 AI 媒体：量子位 QbitAI
- 医疗健康资讯：STAT News、Medical Xpress
- 科学/科技资讯：Science News、Ars Technica AI、The Verge AI、TechCrunch AI、The Decoder
- 世界卫生组织新闻
- 美国 FDA 新闻稿

排除融资、收购、订阅、企业采用案例、产品营销、教育/培训、泛化观点等低价值内容。

## 来源层级

本站为所有来源维护 `level` 字段，在“方法与信源”页展示，分为：

- 顶级期刊 / 高影响力专科期刊 / 高水平会议 / 高水平期刊数据库
- 同行评议文献库 / 预印本 / 试验注册
- 精选开源项目（GitHub）
- 优秀研究博客 / 官方机构 / 国内 AI 媒体 / 专业医疗资讯 / 医疗科技媒体 / 科学资讯 / 综合科技媒体

高、中、低不同层级来源均可进入采集，但文章准入门槛与来源定位分开：只有原始研究能被标为精选；博客、新闻与开源项目按各自类型展示，不会伪装成论文证据。

## 学术数据库与预印本源

PubMed（含高水平期刊定向检索）、OpenAlex（定向检索 + 高水平会议）、Europe PMC、arXiv、medRxiv、bioRxiv、ClinicalTrials.gov，以及 Nature Medicine、Nature Biotechnology、npj Digital Medicine、Nature Biomedical Engineering、Nature Machine Intelligence。

## AIHOT 公开示范 RSS

AIHOT 开源仓库给出的 18 个公开 RSS 已全部直接纳入上游采集（不经过 AIHOT 聚合接口），逐项对照、采集方式与可用性见 [aihot-adoption.md](aihot-adoption.md)。
