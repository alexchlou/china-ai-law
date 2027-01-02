<!-- alexchlou/china-ai-law:public-research:v1 -->
# 中国人工智能立法与公权力研究

**China AI Law | Legislation, public authority and remedies**

Alexander C. H. Lou · 中文研究笔记与开放检索目录 · [English map](figures/china-ai-law-2026-12-22.svg) · [更新记录](CHANGELOG.md)

政府要求企业备案一个模型，和政府用同一个模型拒绝一项申请，分别需要什么法律依据？本项目沿两条线整理材料。一条追踪国家如何监管人工智能，另一条检验国家机关借助人工智能作决定时的职权、证据、程序与救济。

[全国与地方进展](docs/developments.md) · [公权力与自动化决定](docs/public-authority.md) · [检索方法](docs/method.md) · [引用信息](CITATION.cff)

查阅立法进度时，请分别核对全国审议、地方实施和行业标准的日期。引用一条具体规范时，建议记录文件名、条目ID和对应提交号。

## 从研究问题进入

| 想查什么 | 研究笔记 | 可下载的数据 |
| --- | --- | --- |
| 法律、行政法规、地方立法与部门规章如何衔接？ | [法源与权限](docs/legal-hierarchy.md) | [57条规范及相关资料 · CSV](data/instruments.csv) |
| 立法计划、建议议程和实际审议各能证明什么？ | [程序进展与地方动态](docs/developments.md) | [35项事件 · JSON](data/events.json) |
| 电子监控记录能否直接用来罚款？ | [公权力与自动化决定](docs/public-authority.md) | [6个假设场景 · JSON](data/scenarios.json) |
| 哪些主张来自学术建议稿或评论？ | [学术谱系和反证](docs/scholarship.md) | [16条学术材料与线索 · JSON](data/scholarship.json) |
| 当时查到了全文、目录还是转载？ | [检索口径与复查方法](docs/method.md) | [2026年12月21日的59条检索记录 · JSON](data/retrieval-2026-12-21.json) |

各表按不同单位建档，存在交叉。57条资料包括内地、香港、澳门与欧盟的规范、草案、判例和指引。建议稿版本线索包括仅见发布纪实的项目。各表数量不能相加作为法律总数。

<details>
<summary>展开近期研究记录及其证据截点</summary>

**2027年1月1日增量**　[银行业监督管理法修订本](docs/developments.md#银行业监管机关使用人工智能的法定依据)于2026年12月31日公布、2027年4月1日施行。第9条与第49条分别规定监管机关科技运用及银行业务数据系统的现场检查。部门法规定不等同于国家人工智能法草案。

**地方立法｜2027年1月1日**　[广州条例施行](docs/developments.md#广州的示范应用与执法观察期)。政务系统采购与对个人作出决定需要分别核对权限。地方立法不改变全国草案的程序状态。

**2027年1月2日补记**　[智能穿戴设备进网通知](docs/developments.md#穿戴设备进网与旁观者保护)于2026年12月30日公布；[GB 47955-2026](docs/developments.md#组合驾驶辅助强制性国家标准实施)于2027年1月1日实施。前者是部门规范性通知，后者为强制性国家标准，并非综合人工智能法。

**全国立法进度｜截至2026年12月28日晚（北京时间）**

[新华社](https://www.news.cn/20261228/f895464153e04f6c82c9b9446caace8a/c.html)和[中新网](https://www.chinanews.com.cn/gn/2026/12-28/10755837.shtml)12月28日各自发电，报道《中华人民共和国人工智能法（草案）》当天提请十四届全国人大常委会第二十六次会议初次审议。[新华社](https://www.xinhuanet.com/20261228/7333e6a302064cf68b6adf4687048721/c.html)和[央视《新闻联播》](https://tv.cctv.com/2026/12/28/VIDEsr1jIXmJpSzmAJDEAcx8261228.shtml)晚间报道，12月28日上午，司法部部长贺荣受国务院委托，在第一次全体会议上就人工智能法草案作了说明。分组审议进展仍待核实。本版尚未核得完整官方草案及对应起草说明。全国草案的逐条分析暂缓。部分官方入口访问不完整，不能据此断言文件从未公开。参见[全国与地方时间线](docs/developments.md)。

12月26日补录六项历史材料，含[杭州一审建议、辽宁表决记录及四份政策材料](docs/developments.md)。其中一份为征求意见稿。全国立法进度的证据截点保持不变。

12月27日补充[法律草案会后公开的依据及例外、智能体终端调用规则](docs/developments.md)。两项均为既有文件的补证，全国立法进度的证据截点不变。

[无锡的智能审批与南京的算法解释](docs/developments.md#智能审批与算法解释分别约束谁)分别涉及数据部门、使用者和提供者。两部条例于12月27日补录，分别自2027年3月1日和4月1日起施行。

[苏州的政务帮办与公共决策](docs/developments.md#苏州的政务帮办与公共决策)对照送审稿、公开反馈、报批说明和公布本，区分平台服务、替代方案与算法公示。

12月29日补录[三篇既有论文](docs/scholarship.md)，讨论综合立法的必要性、智能体的技术权限和行政机关的决定权。

**2026年12月30日补证**　[智能体的操作权限](docs/developments.md#智能体的操作权限)列出技术框架中的授权、撤销和审批记录要求，说明如何区分系统操作与行政决定。

[智能体终端个人信息保护项目](docs/developments.md#智能体终端标准立项)列入工信部第六批计划。12个月为制定周期，施行日期仍须查正式标准。

**2026年12月31日比较法补充**　[停用智能体后的在途操作](docs/developments.md#停用智能体后的在途操作)讨论香港金融业实务指引如何检验撤权效果。

</details>

## 中国内地人工智能法律架构

[![China’s AI legal architecture, as of 22 December 2026](figures/china-ai-law-2026-12-22.svg)](figures/china-ai-law-2026-12-22.svg)

[放大英文矢量图](figures/china-ai-law-2026-12-22.svg) · [核对图中46条出处](docs/figure-sources.md)

该图保留2026年12月22日的版本。位阶依据参见《宪法》第5条与《立法法》第98条。港澳及欧盟材料另作比较。

## 如何检索

在GitHub直接打开CSV或JSON文件即可查阅。也可下载项目，在根目录使用Python 3.9或以上版本离线检索，无需安装第三方包。

```bash
python3 scripts/catalog.py 自动化 决策
python3 scripts/catalog.py -c law 欧盟
python3 scripts/catalog.py -c case 许可 --json
python3 scripts/catalog.py -c event 河北 --json
python3 scripts/catalog.py -c event CN-ZJ-HZ
python3 scripts/catalog.py --check
```

## 更新与引用

每6小时检查一次公开资料。只在核实实质变化、补齐重要证据或纠正错误后更新相关文件。核验时间、资料截点、发布日期与施行日分别记录。引用时请注明文件名、条目ID、版本或提交号，并回查所列官方原文。项目仅供研究，未穷尽全部法源。

**English.** This research archive follows Chinese AI legislation and asks when a public authority may rely on AI to decide an individual case. It distinguishes enacted rules, legislative events, academic proposals and research hypotheticals. The one-page map covers mainland China. The comparative index also includes Hong Kong, Macao and the EU. Check the dated source notes before citing a document.

© 2026 Alexander C. H. Lou. All rights reserved. 署名适用于原创图表与研究整理。所引文件及第三方作品的权利归属不变。
