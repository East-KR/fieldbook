// Verdict fields and goal guides (wiki/_schema.md "판정 칸"): build an index from a fixture wiki with
// python3 and check that recommend/list/show use them. The real wiki has few of these values yet.
import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { Fieldbook, handleMessage } from "../core.js";
import { loadFieldbook, call, MCP_DIR, REPO } from "./helpers.js";

const py = spawnSync("python3", ["--version"]);

test("index from a fixture wiki with goals, Verdict and a guide", { skip: py.status !== 0 && "python3 not found" }, async () => {
  const dir = mkdtempSync(join(tmpdir(), "fieldbook-mcp-"));
  try {
    const out = join(dir, "index.json");
    const r = spawnSync("python3", ["-I", REPO + "tools/build_mcp_index.py", "--wiki", MCP_DIR + "test/fixtures/wiki", "--out", out], { encoding: "utf8" });
    assert.equal(r.status, 0, r.stderr);
    const fb = loadFieldbook(out);
    const node = fb.nodes.get("screen-checker");
    assert.deepEqual(node.goals, ["fe-qa"]);
    assert.equal(node.install_risk, "low");
    assert.match(node.avoid_when, /회사 PC/);
    assert.match(node.verdict[0], /^- \(판정\)/);
    assert.deepEqual(fb.ix.goals.map((g) => g.slug), ["fe-qa", "context-cost"]);
    assert.equal(fb.ix.cautions[0].sev, "high");
    const guide = fb.ix.guides[0];
    assert.deepEqual(guide.picks, ["screen-checker", "doc-only"], "picks come from Pick by situation only");
    assert.deepEqual(guide.avoid, ["risky-tool"]);

    for (const goal of ["fe-qa", "화면 검증", "FE 화면 검증"]) {
      const rec = await fb.recommend({ goal });
      assert.match(rec, /목표: fe-qa \(FE 화면 검증/, goal);
      assert.match(rec, /근거: 가이드 fe-qa/, goal);
      assert.doesNotMatch(rec, /risky-tool\*\*/, "avoid-listed tools are not shown as picks");
      assert.match(rec, /1\. \*\*screen-checker\*\* \(tool\) — 직접 써 봄 · 주의점 high 1·medium 0·low 0 · 실측 비용 화면 하나에 4\.2초, 1,200토큰 · 설치 위험 low/);
      assert.match(rec, /2\. \*\*doc-only\*\* \(tool\) — 문서 정리\(실행 안 함\) · 주의점 목록에 없음/);
      assert.match(rec, /쓸 때: 배포 전/);
      assert.match(rec, /판정 근거 1줄: show\("screen-checker", "Verdict"\)/);
    }
    const avoid = await fb.recommend({ goal: "fe-qa", constraints: "회사 PC" });
    assert.match(avoid, /1\. \*\*doc-only\*\*/, "avoid_when matching the constraint moves a candidate down");

    // no guide yet: nodes whose metadata goals list the slug
    const noGuide = new Fieldbook({ ...JSON.parse(readFileSync(out, "utf8")), guides: [] });
    assert.match(await noGuide.recommend({ goal: "화면 검증" }), /근거: 판정 칸 goals=fe-qa[\s\S]*1\. \*\*screen-checker\*\*/);
    assert.match(await noGuide.show({ slug: "fe-qa" }), /가이드: 아직 없음[\s\S]*screen-checker/);

    assert.match(await fb.list({ goal: "fe-qa" }), /목표 fe-qa, 가이드 fe-qa[\s\S]*screen-checker/);
    assert.match(await fb.list({ type: "goal" }), /- fe-qa \| FE 화면 검증·QA·E2E·접근성 감사 \| https:\/\/.*guides\/fe-qa\.md \| 1/);
    const show = await fb.show({ slug: "screen-checker" });
    assert.match(show, /설치 위험 low · 실측 비용/);
    assert.match(show, /## Verdict\n- \(판정\)/);
    assert.match(await fb.show({ slug: "fe-qa" }), /# 가이드 fe-qa[\s\S]*추천 순서\(Pick by situation\): screen-checker, doc-only/);
    assert.match(await fb.search({ query: "화면 검증" }), /### 목표 가이드/);
    const list = await handleMessage(fb, call("tools/list"));
    const goalDesc = list.result.tools.find((t) => t.name === "recommend").inputSchema.properties.goal.description;
    assert.match(goalDesc, /목표 slug: fe-qa, context-cost/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("real wiki: goal words map to the schema's goal slugs", async () => {
  const fb = loadFieldbook();
  if (!fb.ix.goals?.length) return;
  const map = { "FE 화면 검증": "fe-qa", "화면 검증": "fe-qa", "토큰 비용 줄이기": "context-cost", "코드 리뷰": "code-review", "에이전트 보안": "agent-safety", "레거시 현대화": "legacy-modernization" };
  for (const [words, slug] of Object.entries(map)) assert.equal(fb.resolveGoal(words)?.slug, slug, words);
  assert.equal(fb.resolveGoal("Kubernetes 오퍼레이터"), null);
  for (const g of fb.ix.goals) {
    const t = await fb.recommend({ goal: g.slug });
    assert.match(t, new RegExp(`목표: ${g.slug} `));
    assert.match(t, /### 2순위: Fieldbook에서 써 본 후보|Fieldbook에 없음/, g.slug);
  }
});
