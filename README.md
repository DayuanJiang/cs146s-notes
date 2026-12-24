# CS146S 中文学习笔记

按 Stanford CS146S: The Modern Software Developer（2026 年秋季，Mihail Eric）的课程顺序，把有公开材料的每一次课写成中文网页。内容根据课程网站 https://themodernsoftware.dev/ 的材料整理，配图来自课程材料，版权属于课程的作者和各位嘉宾。

## 有哪些课

课程共 19 次，写了 15 次。第 8、12、13、17 讲是嘉宾讲座，没有公开的材料，首页只列出题目。第 2、3、4、6 讲有文字记录，页面里有讲解时说的话；其他几讲根据配图、配图自带的备注和课程公开的文件写。

## 每一讲怎么写

- 以课程的配图为主：总览页以外的每一页，按课程的顺序放课程的配图，每张图下面用几个短段讲这张图。可以不放的只有标题页、课程通知、分隔页、只写着 DEMO 的页、结束页，以及同一张图分步出现时的中间步骤。
- 图下面的正文只写课程原来的内容：图上的、讲解时说的、备注里的，和课程公开的代码、提示词、技能文件、作业说明里的。另外查资料加的内容全部放进补充框 `<aside class="supp">…</aside>`，生成网站时会自动加上「补充」标签。
- 写短。一讲的汉字数不超过放上去的图数乘 230 再加 1,000。
- 说人话。想象坐在旁边的同事没看过这门课，指着图讲给他听。图他自己看得见，不要把图上的格子念一遍，先说这张图在讲什么、为什么要紧。一句只讲一件事，一段最多三句。写「风险高的代码要人看」，不写「按风险分级评审」。第 16 讲和第 18 讲是样板。
- 正文里不提幻灯片、讲者，也不写页码。

## 目录

- `course.json`：首页的课程列表。
- `lectures/lectureNN/lecture.json`：这一讲的导航、每页的标题和导语、页面最后的来源说明。
- `lectures/lectureNN/content/*.html`：各页的正文，改这里。
- `lectures/lectureNN/img/pNN.jpg`：正文用到的配图，编号是课程 PDF 的页码。正文里写 `{{fig 13 |}}` 就会插入 `img/p13.jpg`。
- `assets/`：全站共用的样式和脚本。
- `build.py`：把上面这些生成到 `_site/`。左边的课程目录、右边的本页内容、顶部和底部的上一页下一页，都由它根据 `course.json` 和各讲的 `lecture.json` 自动生成，不用手写。
- `src/`：课程的原始材料、核对记录 `facts.md`、写作和核对的要求，不进仓库。
- `scripts/fetch_decks.sh`、`prep_decks.sh`、`pptx_notes.py`：下载配图文件，拆成图片和文字，提取备注。
- `scripts/enlarge.py lectureNN 页码`：图上的字太小时，换成幻灯片里嵌的原图。现在用在第 11 讲第 12 页、第 16 讲第 9 页、第 18 讲第 17 页。
- `scripts/check_site.py`：检查站内链接、锚点和图片。
- `scripts/check_text.py lectureNN`：检查正文有没有违反写法规则。
- `scripts/check_voice.py lectureNN -v`：找出太长的句子、太长的段落、一口气列举太多的地方。数字全是 0 也要自己读一遍才算数。
- `scripts/coverage.py lectureNN`：列出没放、重复和顺序不对的配图，太长的地方，以及汉字数。
- `scripts/render_check.py`：在无界面的 Chromium 里打开每一页，报告脚本错误、坏图和超出边框的内容。

## 怎么生成

```
python3 build.py
python3 scripts/check_site.py
python3 scripts/check_text.py lecture01
python3 scripts/coverage.py lecture01
```

推送到 `main` 之后，GitHub Actions 会重新生成并发布到 https://dayuanjiang.github.io/cs146s-notes/ 。
