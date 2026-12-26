#!/usr/bin/env python3
"""稽核 .feature 與 spec.md 的一致性。

用法：
    python3 check_spec.py [專案根目錄]        # 預設當前目錄

檢查十四件事，全部是機械性的（編號是引用位址，取消的項目不重排）：

  1. 覆蓋——雙向。spec.md 有例子而 feature 沒有的（漏做），
     以及 feature 指向 spec.md 裡不存在的例子（發明出來的驗收條件）。
     一則 story 連 .feature 檔都還沒有時不算漏做——那是 formulation 還沒跑，
     印一行「還沒有 .feature」就過；檔在、例子不在才是漏做。被題擋住的 AC（spec-format〈Q 擋什麼〉）
     不寫才對：沒有場景不算漏做，寫成場景反而報錯。
  2. 缺口——漏掉的例子有沒有在 .feature 裡就地留註解交代。
  3. 狀態 tag——每個有對應 story 的 .feature 恰好一個。
  4. 方言陷阱——中文「規則:」不是關鍵字，會被解析成散文。
  5. 步驟樣板重用率——封閉文法有沒有真的套上。沒有及格線，只報數字：
     散文式實測 76 場景／208 樣板；封閉文法 7 場景／10 樣板。
     十四項裡只有這一項不會把退出碼變成 1。
  6. FR 完整性——spec.md 裡有沒有 FR 完全沒掛任何例子；沒有例子，
     formulation 就無從寫出場景，只能發明。還沒答的題 `**影響**` 列了那條 FR 時不算：
     它在等例子（spec 規則 T4），印一行說明就過。
  7. v2 殘留——`## User Stories` 底下還有 `#### FR-2` 這種標題形式的規則。
     對 v3 的解析器而言那是「不存在」不是「錯」，會安靜地掉出覆蓋率。
  8. story 標題形式——`### 使用者故事 <n> - <標題> (Priority: <Pn>)` 差一點的標題，或標題下
     缺 `**slug**：`<slug>`` 那一行，對 stories_in_spec() 而言也是「不存在」；文件有兩則以上
     story 時，那則 story 連同它的 `.feature` 會安靜地從覆蓋比對裡消失，跟第 7 項是同一
     種缺陷。層級寫錯、少了 Priority、舊的 `### US-<n> · <slug>` 都算（2026-12-26 改成 aixbdd 排版）。
  9–11.（2026-11-29 取消）`#### Q` 紅卡群組與它對 `## Open Questions` 表的指標——那套紅卡格式
     已經拿掉；現在的題是 `#### Question` 底下的 `- Q-<n>：` 一項，見第 19 項。
 12. AC 編號對帳——每條 AC 行尾要有「（驗 FR-n）」，而且 `AC-<n>.<m>` 的 `<n>` 必須等於它驗的那條 FR。
 13. 無主的 FR——有 FR 不屬於任何一則 story。沒有 story 認領它，就沒有任何
     `.feature` 被要求帶它的 `@example-` tag，那些 AC 於是安靜地不見了。
     第 8 項抓標題本身寫壞，這一項抓對應關係斷掉：FR 擺在第一個 story 標題
     之前，每一行都合規，照樣沒有人認領。
 14.（2026-11-29 取消）FR／AC 的來源標記——spec.md 不再追溯，見第 19 項。
 15.（2026-12-23 取消）spec.md 的 `### 原文` 在不在——需求方的意圖改住同目錄的 intent.md，spec.md 不再照抄原文。
 16.（2026-11-29 取消）`← PRD §n` 指到的段落在不在——不再有來源標記。
 17. 驗收旅程的引用——同目錄 `acceptance/*.feature` 每個 `@covers-<n>.<m>` 都要是
     spec.md 裡的 AC，每個 `Example:` 上方至少一個——上方緊貼 `# [need clarification]`
     的除外，那條旅程還沒有 AC 可指。沒有 `acceptance/` 就跳過。
     旅程不執行，不算 .feature：找 .feature 時排除 `specs/` 底下。
 18.（2026-12-26 取消）`## Domain Concepts` 在不在——spec 不再產詞彙，詞彙只住專案自己維護的 docs/CONTEXT.md。
 19. 不追溯——不出現 `←` 來源標記；`Q-<n>` 只准當還沒答的題的那一項（`- Q-<n>：…`）。spec.md 是給人讀的完整規格，
     舊習慣寫回來時讀的人又得跳過一串索引。
 20. delta（2026-12-26 起）——spec.md 有 `**基於**：V<n>（<交付目錄>）` 時，它只寫改一個已交付 feature
     的差異：列出的每條 FR／AC 都要帶（新增）（修改）（刪除）；修改、刪除的編號要在現況
     docs/specs/<feature>/spec.md 裡，新增的不能在；現況的 `**版本**`（沒寫算 V1）要等於基於的版本。
     第 1、6、17 項改拿「現況 − 刪除 + 新增」比，第 6 項只要求（新增）的 FR 有 AC。
     只比編號集合，不合併文字。
 21. 指向題的行有題——story 裡寫了「（見 #### Question）」（邊界情況的「還沒定」、ST2 的「還沒有 AC」），
     那則 story 的 `#### Question` 底下至少要有一題 `- Q-<n>`。interview-me 第二輪只讀這些題，
     指向空處的洞沒有人會問。

退出碼 0 = 全過，1 = 有問題。適合放進 CI。找不到 specs/、沒有 spec.md、
`## User Stories` 底下沒有任何 story 也各自退出 1——那些是「先跑上一步」，
不算在上面十四項一致性檢查裡。

找不到 .feature 不在此列。第 6 項以後只讀 spec.md，而 spec 交件到 formulation
開跑之間正是它們最該跑的時候，所以那時只跳過需要 .feature 的第 1-5 項並在開頭
明講跳過了哪幾項；spec.md 乾淨就退出 0。

只讀不寫。找不到什麼就說找不到，不猜——但 specs/ 與 .feature 不對稱：
前者是停，後者是照說不誤，然後把跑得到的九項跑完。
FR／AC 的定版編號與 story 由哪些 FR 組成，都讀自
specs/ongoing/<date>-<feature>/spec.md 同一個 `## User Stories` 段——FR 掛在它的
story 底下，一次遍歷就同時拿到兩者，不再是兩份文件、兩份清單。
"""
import re
import sys
from pathlib import Path

STATES = ("@draft", "@ready", "@wip", "@review", "@done")


def find_features(root: Path) -> Path:
    """.feature 的位置由測試框架決定，所以用找的，不用猜。"""
    for c in (root / "features", root / "test" / "features", root / "tests" / "features"):
        if c.is_dir():
            return c
    # specs/ongoing/<dir>/acceptance/ 是不執行的驗收旅程，寫的時候 features/ 往往還不存在。
    specs = root / "specs"
    hits = {p.parent for p in root.rglob("*.feature") if specs not in p.parents}
    return sorted(hits, key=lambda p: len(p.parts))[0] if hits else None


# 2026-12-26 起驗收情境照 aixbdd 寫成編號清單（`1. **AC-1.1** **Given** …`）；`- ` 開頭的也收，
# 不然寫錯清單符號的那條 AC 會安靜地掉出覆蓋比對。FR 同理：`- **FR-1**:` 與行首 `**FR-1**` 都收。
AC_LINE = re.compile(r"^\s*(?:-|\d+\.)\s*\*\*AC-(\d+\.\d+)\*\*")
FR_LINE = re.compile(r"^(?:-\s+)?\*\*FR-(\d+)\*\*")
STORY_HEADING = re.compile(r"^### 使用者故事 \d+ - .+ \(Priority: [^)]+\)\s*$")
SLUG_LINE = re.compile(r"^\*\*slug\*\*：`([^`\s]+)`\s*$")
BASED_ON = re.compile(r"^\*\*基於\*\*：V(\d+)（([^）]+)）", re.M)
VERSION = re.compile(r"^\*\*版本\*\*：V(\d+)", re.M)
MARK = re.compile(r"\*\*(?:FR|AC)-[\d.]+\*\*\s*（(新增|修改|刪除)）")
VERIFIES = re.compile(r"（驗 FR-(\d+)）")


def frs_in_spec(text: str) -> dict[str, set[str]]:
    """spec.md 的 `## User Stories` 段：FR 編號 -> AC 編號集合。

    2026-11-29 起一則 story 底下先列 `#### AC`、再列 `#### FR`：AC 給需求方讀，排在前面，
    不再巢狀在它的 FR 底下。哪條 AC 屬於哪條 FR，看 AC 行裡的「（驗 FR-n）」；
    沒有標記的 AC 由 unanchored_acs() 報出來，這裡暫且照編號的 `<n>` 歸給 FR-n。

    FR 編號全域唯一，不是每則 story 各自從 1 起算——否則 AC-1.1 會指向
    兩個地方，`.feature` 的 @example-1.1 就失去意義。

    AC 只認契約宣告的 `- **AC-<n>.<m>**` 項目形式。用自由文字掃會把散文裡
    合法的交叉引用（「此規則與 AC-2.1 的計時起點相同」）記成例子，
    然後對著 `.feature` 報一則假的「漏了 AC-2.1」。
    """
    section = re.search(
        r"^## User Stories\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return {}
    out: dict[str, set[str]] = {}
    for line in section.group(1).splitlines():
        fr = FR_LINE.match(line)
        if fr:
            out.setdefault(fr.group(1), set())
            continue
        ac = AC_LINE.match(line)
        if ac:
            marker = VERIFIES.search(line)
            owner = marker.group(1) if marker else ac.group(1).split(".")[0]
            out.setdefault(owner, set()).add(ac.group(1))
    return out


def unanchored_acs(text: str) -> list[str]:
    """`## User Stories` 段裡沒有「（驗 FR-n）」的 AC 編號。

    AC 排在 FR 前面之後，從屬關係不再由位置決定；沒有標記，讀的人就得靠編號自己接回去。
    """
    section = re.search(
        r"^## User Stories\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return []
    return [m.group(1) for line in section.group(1).splitlines()
            if (m := AC_LINE.match(line)) and not VERIFIES.search(line)]


def v2_forms_in_spec(text: str) -> list[str]:
    """`## User Stories` 段裡殘留的 v2 標題形式。

    v3 把 FR／NFR 從標題改成粗體項目，所以 `#### FR-2` 這種寫法對
    `frs_in_spec()` 而言是「不存在」而不是「錯」——它會安靜地連同它的例子
    一起掉出覆蓋率計算，而整份文件印出「全部通過」。

    這個檢查是唯一能把那個缺席變回錯誤的東西。半遷移的文件才是暴露面：
    整份 v2 已經會在「沒有 `## User Stories` 一節」那裡大聲失敗。
    """
    section = re.search(
        r"^## User Stories\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return []
    return [line.strip() for line in section.group(1).splitlines()
            if re.match(r"^#+\s*(FR|NFR|AC|EX)-\d", line)]


def malformed_story_headings(text: str) -> list[str]:
    """`## User Stories` 段裡不合規的 story 標題。

    slug 住在標題下一行（`**slug**：`<slug>``），而 stories_in_spec() 比對的是
    那個確切形式。差一點的標題或少了 slug 行不會報錯，只會讓那則 story 連同它的 `.feature`
    一起從覆蓋比對裡消失——文件有兩則以上 story 時，「一則都沒有」那道防線
    也不會觸發，於是整份印出「全部通過」。

    **層級也算差一點。** 用 `^#+` 匹配任何層級的「使用者故事」與舊的 `US-<n>`，
    再要求它是 `### 使用者故事 <n> - <標題> (Priority: …)`；這一節底下的 `### ` 只能是 story，
    寫成別的字也是一則收不到的 story。

    這個檢查把那個缺席變回錯誤。跟 v2_forms_in_spec() 是同一種東西：解析器
    找它要的，這個找它不要的，只有後者抓得到缺席。
    """
    section = re.search(
        r"^## User Stories\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return []
    lines = section.group(1).splitlines()
    out: list[str] = []
    for i, line in enumerate(lines):
        if not (line.startswith("### ") or re.match(r"^#+\s*(US-\d|使用者故事)", line)):
            continue
        if not STORY_HEADING.match(line):
            out.append(line.strip())
            continue
        following = next((l for l in lines[i + 1:] if l.strip()), "")
        if not SLUG_LINE.match(following):
            out.append(f"{line.strip()}（缺 `**slug**` 那一行）")
    return out


def stories_in_spec(text: str) -> dict[str, set[str]]:
    """spec.md 的 `## User Stories` 段：story-slug -> 它涵蓋的 FR 編號集合。

    併檔之前 slug 住在另一個檔的 `## Stories` 一節，story 與 FR 的對應是
    人手維護的清單。併檔之後那個對應是**結構性的**——FR 就掛在它的 story
    底下，所以走一遍同時拿到 slug 與 FR，不需要第二份清單。

    slug 從標題下一行的 `**slug**：`<slug>`` 取，它也是那則 story 的 `.feature` 檔名；
    標題本身寫壞或缺 slug 行，由 malformed_story_headings() 報。
    """
    section = re.search(
        r"^## User Stories\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return {}
    out: dict[str, set[str]] = {}
    current = None
    for line in section.group(1).splitlines():
        if line.startswith("### "):
            current = None          # 新的 story 標題：等它的 slug 行
            continue
        st = SLUG_LINE.match(line)
        if st:
            current = st.group(1)
            out.setdefault(current, set())
            continue
        if current and (fr := FR_LINE.match(line)):
            out[current].add(fr.group(1))
    return out


def orphan_frs(text: str) -> list[str]:
    """`## User Stories` 段裡不屬於任何一則 story 的 FR 編號。

    覆蓋比對是逐 story 走的：一則 story 認領哪些 FR，就決定它的 `.feature`
    該帶哪些 `@example-` tag。沒有 story 認領的 FR 因此不會被任何檔案要求
    覆蓋——它的 AC 一條都不必寫，而腳本照樣印出「全部通過」。

    最常見的來源是位置：FR 擺在第一個 story 標題之前，stories_in_spec()
    的 current 還是 None，於是它兩邊都在（frs_in_spec 看得到它）卻不屬於誰。
    那不是「錯的 FR」而是「沒有人認領的 FR」，只有用減法找得到——正向解析
    永遠看不見自己沒收進來的東西。

    另一個來源是 story 標題寫壞，那由 malformed_story_headings() 指名；
    這裡會跟著報一次，訊息指的是不同的東西：那邊說標題錯了，這邊說哪幾條
    FR 因此沒有人覆蓋。
    """
    owned = {fr for frs in stories_in_spec(text).values() for fr in frs}
    return sorted(set(frs_in_spec(text)) - owned, key=int)


def delta_marks(text: str) -> tuple[dict[str, str], list[str]]:
    """delta 的 `## User Stories` 段：{"FR-1": "修改", "AC-1.4": "新增"}，與沒有標記的編號。

    delta 只列有變的條目；沒標記的那一條分不出是新增還是改，下游也就不知道要加場景還是改場景。
    """
    section = re.search(
        r"^## User Stories\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    marks: dict[str, str] = {}
    unmarked: list[str] = []
    if not section:
        return marks, unmarked
    for line in section.group(1).splitlines():
        fr, ac = FR_LINE.match(line), AC_LINE.match(line)
        if not (fr or ac):
            continue
        key = f"FR-{fr.group(1)}" if fr else f"AC-{ac.group(1)}"
        m = MARK.search(line)
        if m:
            marks[key] = m.group(1)
        else:
            unmarked.append(key)
    return marks, unmarked


def delta_problems(base_frs: dict[str, set[str]], marks: dict[str, str]) -> list[str]:
    """變動標記跟現況對不上的地方：改或刪一條現況沒有的，或新增一條現況已經有的。"""
    base_acs = {ac for acs in base_frs.values() for ac in acs}
    out = []
    for key, kind in marks.items():
        num = key.split("-", 1)[1]
        exists = num in base_frs if key.startswith("FR-") else num in base_acs
        if kind == "新增" and exists:
            out.append(f"{key} 標了新增，但現況已經有它")
        elif kind != "新增" and not exists:
            out.append(f"{key} 標了{kind}，但現況沒有它")
    return out


def apply_delta(base_frs: dict[str, set[str]], base_stories: dict[str, set[str]],
                delta_frs: dict[str, set[str]], delta_stories: dict[str, set[str]],
                marks: dict[str, str]) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    """交付後的編號集合：現況 − 刪除 + 新增（修改的編號不變）。只動集合，不動文字。"""
    deleted_frs = {k[3:] for k, v in marks.items() if k.startswith("FR-") and v == "刪除"}
    frs = {fr: set(acs) for fr, acs in base_frs.items()}
    for fr, acs in delta_frs.items():
        target = frs.setdefault(fr, set())
        for ac in acs:
            if marks.get(f"AC-{ac}") == "刪除":
                target.discard(ac)
            else:
                target.add(ac)
    for fr in deleted_frs:
        frs.pop(fr, None)
    stories = {slug: set(f) for slug, f in base_stories.items()}
    for slug, f in delta_stories.items():
        stories.setdefault(slug, set()).update(f)
    for slug in stories:
        stories[slug] -= deleted_frs
    return frs, stories


TRACE = re.compile(r"←|\bQ-\d+")
OPEN_Q_ITEM = re.compile(r"^- Q-\d+[：:]")


def blocked_ids(text: str) -> dict[str, list[str]]:
    """還沒答的題擋住的編號：`- Q-<n>：` 底下 `**影響**` 那一行列出的 `AC-n.m`、`FR-n`。

    擋什麼的定義在 skills/spec/references/spec-format.md〈Q 擋什麼〉：一題只擋它列出的編號，
    沒列編號的題（優先級、範圍）什麼都不擋。回傳 編號 → 擋它的題號。
    """
    blocked: dict[str, list[str]] = {}
    current = None
    in_impact = False
    for line in text.splitlines():
        q = re.match(r"^- (Q-\d+)[：:]", line)
        if q:
            current, in_impact = q.group(1), False
            continue
        if current and not line.strip():
            continue  # 題目與子項之間的空行還在同一題裡
        if current and re.match(r"^\s+\S", line):
            if re.match(r"^\s+- ", line):
                in_impact = "**影響**" in line
            if in_impact:  # 子項本身，或它折到下一行的接續
                # 不用 \b：CJK 字元算 \w，「FR-2寫不出」的 2 後面沒有字界
                for ident in re.findall(r"(?<![\w.-])(AC-\d+\.\d+|FR-\d+)(?![\d.])", line):
                    if current not in blocked.setdefault(ident, []):
                        blocked[ident].append(current)
            continue
        current, in_impact = None, False
    return blocked


QUESTION_POINTER = re.compile(r"見\s*`?#{4}\s*Question`?")


def dangling_question_pointers(text: str) -> list[str]:
    """寫了「（見 #### Question）」、底下卻一題 `- Q-<n>` 都沒有的 story（回「使用者故事 <n>」）。

    interview-me 第二輪只讀 `- Q-<n>`；指向一題不存在的題，這個洞就沒有人會問。
    """
    dangling: list[str] = []
    story, points, has_q = None, False, False
    for line in text.splitlines() + ["## end"]:
        heading = re.match(r"^### (使用者故事 \d+)", line)
        if heading or line.startswith("## "):
            if story and points and not has_q:
                dangling.append(story)
            story, points, has_q = (heading.group(1) if heading else None), False, False
            continue
        if story:
            points = points or bool(QUESTION_POINTER.search(line))
            has_q = has_q or bool(OPEN_Q_ITEM.match(line))
    return dangling


def traces_in_spec(text: str) -> list[str]:
    """出現 `Q-<n>` 或 `←` 的行；還沒答的題那一項 `- Q-<n>：…`（story 的 `#### Question`
    或 `## Open Questions` 底下）除外，但項目底下的子項照樣查。

    2026-11-29 起 spec.md 不追溯：FR／AC 不標來源、不引題號。題號只當還沒答的題的標題，
    答掉就連同小節刪掉。2026-12-23 起沒有 `### 原文`，舊檔留著的那一節也不再跳過。
    """
    return [line.strip() for line in text.splitlines()
            if not OPEN_Q_ITEM.match(line) and TRACE.search(line)]


def step_templates(texts: list[str]) -> tuple[int, int, int]:
    """把引號內容、佔位符、數字正規化之後，數不重複的步驟樣板。

    正規化是重點：`「臥推」` 與 `「深蹲」` 是同一支 step definition 的兩次呼叫，
    不該算成兩個樣板。沒有正規化的話這個指標會永遠很難看，也就沒人會看。
    """
    seen: dict[str, int] = {}
    steps = 0
    for t in texts:
        for raw in re.findall(r"^\s*(?:Given|When|Then|And|But)\s+(.*)$", t, re.M):
            steps += 1
            n = re.sub(r"「[^」]*」", "「X」", raw.strip())
            n = re.sub(r'"[^"]*"', '"X"', n)
            # Outline 的 <佔位符> 在執行前就被代換成值，所以它和具體值版本
            # 由同一支 step definition 接住——正規化成同一個 token，否則
            # 每個 Outline 都會被算成多一個樣板，指標系統性高估。
            n = re.sub(r"<[^>]*>", "N", n)
            n = re.sub(r"\d+(\.\d+)?", "N", n).rstrip("：:")
            seen[n] = seen.get(n, 0) + 1
    return steps, len(seen), sum(1 for v in seen.values() if v == 1)


def outcome_coverage(text: str) -> list[tuple[str, int, int]]:
    """每條 Rule 走過幾個成功結果、幾個失敗結果。

    只數 `Then 操作成功` / `Then 操作失敗`——邊界是判斷題，機器數不出來，
    所以這裡不假裝數得出來，只把成功與失敗的分布攤開。
    """
    out = []
    for blk in re.split(r"^\s*Rule:", text, flags=re.M)[1:]:
        name = blk.split("\n", 1)[0].strip()
        ok = len(re.findall(r"^\s*Then 操作成功", blk, re.M))
        ng = len(re.findall(r"^\s*Then 操作失敗", blk, re.M))
        out.append((name, ok, ng))
    return out


def flat_layout_hint(specs: Path) -> str | None:
    """2026-11-15 以前的平鋪佈局（feature 直接放在 `specs/` 底下）的退件訊息；不是就回 None。

    新佈局的 feature 住 `specs/ongoing/`，做完搬到 `specs/sleeping/`。平鋪的目錄不擋下來
    就會被安靜地略過——腳本報「沒有任何 feature」，看起來像是還沒開始。
    """
    if (specs / "domain-model.md").exists():
        # 聚合的現況改住 docs/DOMAIN-MODEL.md，由 archive 在 feature 做完時增修
        return "specs/domain-model.md 是舊佈局：`git mv specs/domain-model.md docs/DOMAIN-MODEL.md`"
    for d in sorted(p for p in specs.iterdir() if p.is_dir() and p.name not in ("ongoing", "sleeping")):
        if any((d / f).exists() for f in ("discovery.md", "spec.md", "prd.md")):
            return (f"{d} 是舊佈局（feature 直接放在 specs/ 底下）："
                    f"`git mv specs/{d.name} specs/ongoing/{d.name}`")
    return None


def legacy_hint(specs_dir: Path) -> str | None:
    """舊佈局的退件訊息；沒有舊佈局回 None。

    兩種舊佈局都會被新邏輯讀錯而不報錯，所以要在讀之前擋下：10-02 的
    prd.md，與 11-18 以前把問答和原文放在旁邊 discovery.md 的兩檔佈局。
    2026-12-23 起 ai-bdd 不再讀問答，discovery.md 的出路是整理成同目錄的 intent.md。
    """
    for prd in sorted(specs_dir.glob("*/prd.md")):
        # 技術 spec.md 還在旁邊時要先讓位，否則第一個 mv 就撞檔。
        hint = ("先 `git mv spec.md design.md`，再 `git mv prd.md spec.md`"
                if (prd.parent / "spec.md").exists() else "`git mv prd.md spec.md`")
        return f"{prd.parent} 是舊版佈局（prd.md）：{hint}"
    for disc in sorted(specs_dir.glob("*/discovery.md")):
        return (f"{disc.parent} 是 11-18 以前的兩檔佈局：把 discovery.md 裡需求方確認過的意圖整理成同目錄的 "
                f"`intent.md`（Outcome／User／Why now／Success／Constraint／Out of scope），"
                f"`git rm discovery.md`，再跑 spec 從它重寫 `spec.md`")
    return None



def journey_covers(text: str) -> tuple[set[str], list[str]]:
    """驗收旅程裡所有 `@covers-` 的值，以及上方沒有任何 `@covers-` 的 Example 標題
    （上方緊貼 `# [need clarification]` 的除外：那條旅程還沒有 AC 可指）。

    值原樣收（`@covers-1`、`@covers-AC-1.1` 也收），交給呼叫端對 AC 清單比——
    形式錯的 tag 因此報成「不存在的 AC」，而不是安靜地不算。
    tag 只算緊貼在 Example 上方的那幾行；`Feature:`、`Rule:`、步驟都會清掉，
    所以掛在 `Feature:` 上的 tag 不會變成底下某條旅程的錨點。
    """
    covers: set[str] = set()
    bare: list[str] = []
    pending: list[str] = []
    unclear = False  # 緊貼上方有 `# [need clarification]`：還沒有 AC 可指，不必掛 @covers-
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("@"):
            found = re.findall(r"@covers-(\S+)", s)
            covers.update(found)
            pending.extend(found)
            continue
        if s.startswith("#"):
            unclear = unclear or "[need clarification]" in s
            continue
        if not s:
            unclear = False  # 要「緊貼」：隔一行空行就不算是這條旅程的標記
            continue
        ex = re.match(r"(?:Example|Scenario(?: Outline| Template)?):\s*(.*)", s)
        if ex and not pending and not unclear:
            bare.append(ex.group(1))
        pending = []
        unclear = False
    return covers, bare


def check(root: Path) -> int:
    specs_root = root / "specs"
    specs_dir = specs_root / "ongoing"
    feat_dir = find_features(root)
    if not specs_root.is_dir():
        print(f"找不到 {specs_root} —— 沒有 spec 的產物可以比對")
        return 1
    # 十四項裡有九項只讀 spec.md（第 6 項以後）。spec 交件到 formulation
    # 開跑之間還沒有任何 .feature，而那正是 spec.md 最需要被檢查的時刻——
    # 早退會讓那九項在整段空窗期一項都跑不到，壞掉的 spec.md 於是要等到
    # 下一個 skill 才被發現。所以缺 .feature 不再是「不能跑」，是「跑得到
    # 的先跑，跑不到的明講跳過」。
    spec_only = feat_dir is None

    hint = flat_layout_hint(specs_root) or (legacy_hint(specs_dir) if specs_dir.is_dir() else None)
    if hint:
        print(hint)
        return 1

    problems = 0
    if spec_only:
        print(f"specs: {specs_dir}    feature: 找不到任何 .feature\n"
              f"只跑 spec.md 自己的九項檢查；覆蓋比對、狀態 tag、方言陷阱、"
              f"缺口註解、樣板重用率五項需要 .feature，跳過。")
    else:
        print(f"specs: {specs_dir}    feature: {feat_dir}\n")

    specs = sorted(specs_dir.glob("*/spec.md"))
    if not specs:
        # 全部歸檔後 git 不留空的 ongoing/：那是做完了，不是還沒開始
        archived = [p for p in (specs_root / "sleeping").glob("*") if p.is_dir()]
        if archived:
            print(f"沒有進行中的 feature（specs/sleeping/ 有 {len(archived)} 個已歸檔）")
            return 0
        print(f"{specs_dir} 底下沒有 spec.md —— 先準備 intent.md（例如跑 interview-me 並存檔），再跑 spec（寫 spec.md）")
        return 1

    covered: set[str] = set()      # 有出現在某份 spec.md 裡的 story slug
    for spec_path in specs:
        stext = spec_path.read_text(encoding="utf-8")

        # 第 19 項：完整的規格不出現問答編號與來源標記。
        traces = traces_in_spec(stext)
        if traces:
            print(f"✗ {spec_path.parent.name} 的 spec.md 出現 `Q-<n>` 或 `←`——規格不追溯，"
                  f"不標來源、不引題號：")
            for line in traces:
                print(f"    {line}")
            problems += 1

        frs = frs_in_spec(stext)

        # 第 20 項：delta 只寫差異，覆蓋要拿交付後的集合比。現況讀不到就停在這一份——
        # 沒有基準，連「漏了」與「多了」都說不準。
        based = BASED_ON.search(stext)
        base = None
        if based:
            feature = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", spec_path.parent.name)
            base_path = root / "docs" / "specs" / feature / "spec.md"
            if not base_path.is_file():
                print(f"✗ {spec_path.parent.name} 的 spec.md 寫了 `**基於**`，但找不到現況 "
                      f"docs/specs/{feature}/spec.md")
                problems += 1
                continue
            btext = base_path.read_text(encoding="utf-8")
            vm = VERSION.search(btext)
            current = vm.group(1) if vm else "1"
            if current != based.group(1):
                print(f"✗ {spec_path.parent.name} 基於 V{based.group(1)}，但現況已經是 V{current}"
                      f"——在新的現況上重跑 spec")
                problems += 1
            marks, unmarked = delta_marks(stext)
            if unmarked:
                print(f"✗ {spec_path.parent.name} 的 delta 這些條目沒有變動標記（新增／修改／刪除）："
                      f"{', '.join(unmarked)}")
                problems += 1
            mismatch = delta_problems(frs_in_spec(btext), marks)
            if mismatch:
                print(f"✗ {spec_path.parent.name} 的變動標記對不上現況：{'；'.join(mismatch)}")
                problems += 1
            base = (frs_in_spec(btext), stories_in_spec(btext), marks)

        # 要先於 barren 檢查：v2 形式的標題會讓那條 FR 連同它的例子一起
        # 從 frs 消失，barren 於是對著一份殘缺的 dict 發出誤導訊息。
        stale = v2_forms_in_spec(stext)
        if stale:
            print(f"✗ {spec_path.parent.name} 的 `## User Stories` 底下有 v2 形式的"
                  f"標題，v3 要用粗體項目：{', '.join(stale)}")
            problems += 1

        malformed = malformed_story_headings(stext)
        if malformed:
            print(f"✗ {spec_path.parent.name} 的 `## User Stories` 底下有不合規的 "
                  f"story 標題，形式要是 `### 使用者故事 <n> - <標題> (Priority: <Pn>)`，下一行 `**slug**：`<slug>``：{', '.join(malformed)}")
            problems += 1

        if not frs:
            # 兩種空法，下一步都是 spec：沒有 story 是它還沒從 intent.md 切出 story；
            # 有 story 但一條 FR 都沒有，是它寫到一半。
            if stories_in_spec(stext):
                print(f"✗ {spec_path.parent.name} 的 spec.md 有 story 但底下沒有任何 FR "
                      f"—— 規則還沒寫，先跑 spec")
            else:
                print(f"✗ {spec_path.parent.name} 的 spec.md 沒有 `## User Stories` "
                      f"一節、或該節底下沒有任何 story —— 先跑 spec")
            problems += 1
            continue

        # 完全沒有 AC 的 FR，formulation 無從寫出場景，只能發明——而發明的驗收條件
        # 正是這支腳本要抓的另一個方向。FR 編號是每個 feature 各自從 1 編起，
        # 「FR-3」在多 feature 的 repo 裡定位不到是哪一份，所以訊息要帶上是
        # 哪個 feature 目錄。
        delta_frs = frs
        if base:
            frs, merged_stories = apply_delta(base[0], base[1], frs, stories_in_spec(stext), base[2])
            barren = sorted(fr for fr, exs in frs.items()
                            if not exs and base[2].get(f"FR-{fr}") == "新增")
        else:
            barren = sorted(fr for fr, exs in frs.items() if not exs)
        # T4：只有結論、沒有例子的 FR 照寫，列一題要例子——那題的 **影響** 列了它，就是在等答案，不算漏寫
        waiting = blocked_ids(stext)
        for fr in [b for b in barren if f"FR-{b}" in waiting]:
            print(f"  {spec_path.parent.name} FR-{fr} 還沒有 AC，等 {'、'.join(waiting[f'FR-{fr}'])}")
        barren = [b for b in barren if f"FR-{b}" not in waiting]
        if barren:
            print(f"✗ {spec_path.parent.name} 這些 FR 沒有任何 AC，formulation 無從寫出場景："
                  f"{', '.join('FR-' + b for b in barren)}")
            problems += 1

        # AC 的 <n> 必須等於它「（驗 FR-n）」的那條 FR。標記讓這件事在寫的時候
        # 看得見，但打字錯不會被結構擋下來——`AC-9.1` 標成「（驗 FR-1）」
        # 會被記成 FR-1 的例子，然後在下面的覆蓋比對裡變成一則
        # 「@example-9.1 不見了」的訊息，指著 .feature 說它漏寫，而錯在 spec.md。
        loose = unanchored_acs(stext)
        if loose:
            print(f"✗ {spec_path.parent.name} 這些 AC 沒有「（驗 FR-n）」，看不出驗哪條規則："
                  f"{', '.join('AC-' + a for a in loose)}")
            problems += 1
        mismatched = sorted(
            (fr, ac) for fr, acs in delta_frs.items() for ac in acs
            if ac.split(".")[0] != fr)
        if mismatched:
            print(f"✗ {spec_path.parent.name} 這些 AC 的編號對不上它所屬的 FR："
                  f"{', '.join(f'AC-{ac} 標的是驗 FR-{fr}' for fr, ac in mismatched)}")
            problems += 1

        # 第 17 項：驗收旅程不執行，`@covers-` 是它跟 spec.md 唯一的錨點。
        acs = {ac for exs in frs.values() for ac in exs}
        for jpath in sorted((spec_path.parent / "acceptance").glob("*.feature")):
            jtext = jpath.read_text(encoding="utf-8")
            jcovers, jbare = journey_covers(jtext)
            # 一條旅程都沒認出來（中文關鍵字、空檔）時，下面兩項都無從失敗，要自己報出來。
            if not re.search(r"^\s*(?:Example|Scenario(?: Outline| Template)?):", jtext, re.M):
                print(f"✗ {spec_path.parent.name} 的 acceptance/{jpath.name} 找不到任何 "
                      f"`Example:`——關鍵字要用英文（Feature／Rule／Example）")
                problems += 1
                continue
            unknown = sorted(jcovers - acs)
            if unknown:
                print(f"✗ {spec_path.parent.name} 的 acceptance/{jpath.name} 引用了 spec.md "
                      f"沒有的 AC：{', '.join('@covers-' + u for u in unknown)}")
                problems += 1
            if jbare:
                print(f"✗ {spec_path.parent.name} 的 acceptance/{jpath.name} 這些旅程上方沒有 "
                      f"`@covers-`，無從稽核：{', '.join(jbare)}")
                problems += 1

        stories = merged_stories if base else stories_in_spec(stext)
        if not stories:
            print(f"✗ {spec_path.parent.name} 的 spec.md `## User Stories` 一節底下沒有任何 story "
                  f"—— spec 還沒寫 story")
            problems += 1
            continue

        # 這裡原本有一個「技術文件點名了業務文件裡沒有的 FR」的檢查。它比的是
        # **兩份文件互相點名**，併檔之後那個方向不存在了，所以刪掉它沒有損失
        # 保護。但「story 與 FR 的對應可能不一致」是另一回事，併檔並沒有消掉
        # 它：同一次遍歷讀到的兩份資料仍然各有各的錨點（`### US-` 與
        # `**FR-**`），FR 擺在第一個 story 標題之前就誰也不屬於。那個方向由
        # 下面這個檢查接手。
        # 第 21 項：指向 #### Question 的行，要真的有一題在那裡
        dangling = dangling_question_pointers(stext)
        if dangling:
            print(f"✗ {spec_path.parent.name} 這些 story 寫了「見 #### Question」，底下卻沒有任何 `- Q-<n>`："
                  f"{'、'.join(dangling)}——補上那一題，interview-me 第二輪才會問到")
            problems += 1

        unowned = orphan_frs(stext)
        if unowned:
            print(f"✗ {spec_path.parent.name} 這些 FR 不屬於任何一則 story，"
                  f"沒有 .feature 會被要求涵蓋它們的 AC："
                  f"{', '.join('FR-' + f for f in unowned)}")
            problems += 1

        # slug 記的是「spec.md 提到哪些 story」，跟 .feature 在不在無關，
        # 所以留在守衛外面——孤兒 .feature 那一段要用它。
        for slug in sorted(stories):
            covered.add(slug)

        # 逐 story 比，不可把所有 story 的例子聯集起來跟單一 .feature 比：
        # 一則 story 一個 .feature，聯集會讓 A 的例子出現在 B 檔裡也算通過。
        # 被題擋住的 AC（spec-format〈Q 擋什麼〉）：formulation 不寫成場景——沒寫算已交代，寫了反而是錯
        blocked_acs = {ac for fr, exs in frs.items() if f"FR-{fr}" in waiting for ac in exs}
        blocked_acs |= {i[3:] for i in waiting if i.startswith("AC-")}
        if not spec_only:
            for slug, fr_ids in sorted(stories.items()):
                expected = {ex for fr in fr_ids for ex in frs.get(fr, set())}
                fpath = feat_dir / f"{slug}.feature"
                # No file at all is "formulation has not run for this story" —
                # the same state spec-only mode treats as not-yet, not as
                # failure. The walking skeleton's version.feature makes the
                # directory exist long before any story has a file, so this
                # branch is what spec sees right after it finishes. A
                # file that exists but lacks examples is the real defect and
                # is reported below.
                if not fpath.exists():
                    print(f"— {slug:30} 還沒有 .feature（{len(expected)} 個例子待 formulation）")
                    continue
                ftext = fpath.read_text(encoding="utf-8")

                tags = set(re.findall(r"@example-(\d+\.\d+)", ftext))
                key = lambda s: tuple(map(int, s.split(".")))
                missing = sorted(expected - tags, key=key)
                invented = sorted(tags - expected, key=key)

                states = [s for s in STATES if re.search(rf"^{s}\b", ftext, re.M)]
                zh_rule = re.findall(r"^\s*規則:", ftext, re.M)

                issues = []
                # 發明優先於漏做：憑空的驗收條件比缺一條更難發現，因為它看起來很完整。
                if invented:
                    issues.append(f"指向 spec.md 裡不存在的例子 {invented}")
                premature = sorted(tags & blocked_acs, key=key)
                if premature:
                    issues.append(f"這些例子還被題擋著，不該寫成場景 {premature}")
                if len(states) != 1:
                    issues.append(f"狀態 tag {states or '缺'} —— 每個檔恰好要一個")
                if zh_rule:
                    issues.append(f"用了中文「規則:」{len(zh_rule)} 處 —— 會被解析成散文，不會報錯")

                # 漏做不一定是錯：標「暫定」的例子本來就不該寫成場景。要求就地留註解交代。
                unexplained = [e for e in missing if e not in blocked_acs
                               and not re.search(rf"^\s*#.*Example {re.escape(e)}", ftext, re.M)]
                if unexplained:
                    issues.append(f"漏了 {unexplained} 且檔案裡沒有註解說明")

                # 一條規則只走過一種結果不是錯，但要看得見——多數時候它代表沒問過
                # 「這條規則被違反時會怎樣」。邊界機器判不了，所以只報成功／失敗。
                lop = [n for n, ok, ng in outcome_coverage(ftext) if bool(ok) != bool(ng)]

                explained = sorted(set(missing) - set(unexplained) - blocked_acs, key=key)
                waiting_here = sorted(set(missing) & blocked_acs, key=key)
                status = "✗" if issues else "✓"
                print(f"{status} {slug:30} {len(expected & tags):>3}/{len(expected)} 例子 · {states[0] if len(states)==1 else '?':7}"
                      + (f" · 已交代不寫 {explained}" if explained else "")
                      + (f" · 等題回答 {waiting_here}" if waiting_here else "")
                      + (f" · 單一結果的規則 {len(lop)}" if lop else ""))
                for i in issues:
                    print(f"    ✗ {i}")
                    problems += 1

    if not spec_only:
        written = [p.read_text(encoding="utf-8") for p in feat_dir.glob("*.feature")
                   if p.stem in covered]
        if written:
            n_steps, n_tpl, n_once = step_templates(written)
            n_scen = sum(len(re.findall(r"^\s*(?:Scenario|Scenario Outline|Example):", t, re.M))
                         for t in written)
            print(f"\n步驟 {n_steps} 行 · 不重複樣板 {n_tpl} · 只出現一次 {n_once} · 場景 {n_scen}")
            # 只出現一次的樣板 ≈ 一支只會被呼叫一次的 step definition。
            # 沒有及格線（那會是編出來的），但接近場景數就代表文法沒套上。
            if n_once >= n_scen:
                print(f"  ⚠ 只出現一次的樣板({n_once}) 已達場景數({n_scen})——"
                      f"封閉文法可能沒真的套上，step definition 會比場景還多")

    if not spec_only:
        orphans = [p.name for p in feat_dir.glob("*.feature")
                   if p.stem not in covered]
        if orphans:
            print(f"\n沒有對應 story 的 .feature（不在本檢查範圍）：{orphans}")

    print(f"\n{'全部通過' if not problems else f'{problems} 個問題'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(check(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()))
