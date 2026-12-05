import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import {
  defineCatalog,
  createSpecStreamCompiler,
  createStateStore,
} from "@json-render/core";
import { schema } from "@json-render/react/schema";
import {
  defineRegistry,
  Renderer,
  JSONUIProvider,
  useBoundProp,
} from "@json-render/react";
import { z } from "@fieldbook/zod4";
import { MessageProcessor } from "@a2ui/web_core";
import { basicCatalog } from "@a2ui/web_core/catalogs/basic/v1";
import { A2uiSurface } from "@a2ui/react";
const title = "json-render로 답변을 그리면?";
const initial =
  "공개 글을 설명하는 고정 답변이에요. 카탈로그에 등록한 카드와 본문만 그려요.";
const final =
  "공개 글에 관한 고정 답변이 도착했어요. 모델 호출 없이 두 렌더러의 상태를 바꿨어요.";
const SID = "fieldbook-answer",
  CID = "https://a2ui.org/specification/v1_0/catalogs/basic/catalog.json";
const catalog = defineCatalog(schema, {
  components: {
    Card: { props: z.object({ title: z.string() }), slots: ["default"] },
    Text: { props: z.object({ text: z.string() }) },
    Input: { props: z.object({ label: z.string(), value: z.string() }) },
  },
  actions: {},
});
const { registry } = defineRegistry(catalog, {
  components: {
    Card: ({ props, children }) => (
      <section className="card">
        <h2>{props.title}</h2>
        {children}
      </section>
    ),
    Text: ({ props }) => <p>{props.text}</p>,
    Input: ({ props, bindings }) => {
      const [value, setValue] = useBoundProp(props.value, bindings?.value);
      return (
        <label>
          {props.label}
          <input
            aria-label={props.label}
            value={value ?? ""}
            onChange={(e) => setValue(e.target.value)}
          />
        </label>
      );
    },
  },
});
let compiler,
  store,
  processor,
  notify = () => {},
  stage = 0,
  buffer = "",
  records = [],
  errors = [];
const J = (op, path, value) => ({ op, path, value });
const A = (op, payload) => ({
  version: "1.0",
  [op]: { surfaceId: SID, ...payload },
});
const jrBatches = [
  [J("add", "/root", "answer")],
  [
    J("add", "/elements/answer", {
      type: "Card",
      props: { title },
      children: [],
    }),
  ],
  [
    J("add", "/elements/body", {
      type: "Text",
      props: { text: { $state: "/body" } },
      children: [],
    }),
    J("replace", "/elements/answer/children", ["body"]),
  ],
  [],
  [
    J("add", "/elements/input", {
      type: "Input",
      props: { label: "메모", value: { $bindState: "/note" } },
      children: [],
    }),
    J("add", "/elements/echo", {
      type: "Text",
      props: { text: { $state: "/note" } },
      children: [],
    }),
    J("replace", "/elements/answer/children", ["body", "input", "echo"]),
  ],
];
const aBatches = [
  [A("createSurface", { catalogId: CID })],
  [
    A("updateComponents", {
      components: [
        { id: "root", component: "Card", child: "layout" },
        { id: "layout", component: "Column", children: ["title"] },
        { id: "title", component: "Text", text: title },
      ],
    }),
  ],
  [
    A("updateComponents", {
      components: [
        { id: "layout", component: "Column", children: ["title", "body"] },
        { id: "body", component: "Text", text: { "@path": "/body" } },
      ],
    }),
    A("updateDataModel", { value: { body: initial, note: "초기 메모" } }),
  ],
  [A("updateDataModel", { path: "/body", value: final })],
  [
    A("updateComponents", {
      components: [
        {
          id: "layout",
          component: "Column",
          children: ["title", "body", "input", "echo"],
        },
        {
          id: "input",
          component: "TextField",
          label: "메모",
          value: { "@path": "/note" },
        },
        { id: "echo", component: "Text", text: { "@path": "/note" } },
      ],
    }),
  ],
];
function reset() {
  compiler = createSpecStreamCompiler({ elements: {} });
  store = createStateStore({ body: "", note: "초기 메모" });
  processor = new MessageProcessor([basicCatalog], () => {}, {
    version: "1.0",
    errorHandler: (e) =>
      errors.push({
        channel: "a2ui",
        message: String(e?.error?.message ?? JSON.stringify(e)),
      }),
  });
  stage = 0;
  records = [];
  errors = [];
  buffer = "";
  notify();
}
function processA(messages) {
  processor.processMessages(messages);
}
function next() {
  if (stage >= 5) return;
  const n = stage;
  for (const patch of jrBatches[n]) compiler.push(JSON.stringify(patch) + "\n");
  if (n === 2) store.set("/body", initial);
  if (n === 3) store.set("/body", final);
  processA(aBatches[n]);
  stage++;
  records.push({
    stage,
    json: structuredClone(compiler.getResult()),
    a2ui: aBatches[n],
  });
  notify();
}
function setBody(value) {
  store.set("/body", value);
  processA([A("updateDataModel", { path: "/body", value })]);
  notify();
}
function unknown() {
  reset();
  compiler.push(JSON.stringify(J("add", "/root", "unknown")) + "\n");
  compiler.push(
    JSON.stringify(
      J("add", "/elements/unknown", {
        type: "Script",
        props: { text: "unexpected" },
        children: [],
      }),
    ) + "\n",
  );
  processA([
    A("createSurface", { catalogId: CID }),
    A("updateComponents", {
      components: [{ id: "root", component: "Script", text: "unexpected" }],
    }),
  ]);
  stage = 5;
  notify();
}
function validation() {
  const good = {
    root: "card",
    elements: {
      card: {
        type: "Card",
        props: { title: "schema probe" },
        children: ["text"],
      },
      text: { type: "Text", props: { text: "valid" }, children: [] },
    },
  };
  const jr = [];
  for (const [name, value] of [
    ["valid", "valid"],
    ["number", 42],
    ["unknown", "Script"],
  ]) {
    const s = structuredClone(good);
    if (name === "unknown") s.elements.text.type = value;
    else s.elements.text.props.text = value;
    jr.push({
      name,
      catalog: catalog.validate(s).success,
      props:
        name === "unknown"
          ? null
          : catalog.data.components.Text.props.safeParse(s.elements.text.props)
              .success,
    });
  }
  const aa = [];
  for (const [name, component] of [
    ["valid", { component: "Text", text: "valid" }],
    ["number", { component: "Text", text: 42 }],
    ["unknown", { component: "Script", text: "unexpected" }],
  ]) {
    const p = new MessageProcessor([basicCatalog], () => {}, {
      version: "1.0",
    });
    p.processMessages([A("createSurface", { catalogId: CID })]);
    try {
      p.processMessages([
        A("updateComponents", { components: [{ id: "root", ...component }] }),
      ]);
      aa.push({ name, accepted: true });
    } catch (e) {
      aa.push({
        name,
        accepted: false,
        error: String(e.message).slice(0, 300),
      });
    }
  }
  const p = new MessageProcessor([basicCatalog], () => {}, { version: "1.0" });
  let missing;
  try {
    p.processMessages([
      A("updateComponents", {
        components: [{ id: "root", component: "Text", text: "before create" }],
      }),
    ]);
    missing = { accepted: true };
  } catch (e) {
    missing = { accepted: false, error: String(e.message) };
  }
  const c = createSpecStreamCompiler({ elements: {} });
  const wire = JSON.stringify(J("add", "/root", "answer")) + "\n";
  const split = c.push(wire.slice(0, 17));
  const complete = c.push(wire.slice(17));
  let malformed;
  try {
    const m = c.push("{invalid json}\n");
    malformed = { threw: false, patches: m.newPatches.length };
  } catch (e) {
    malformed = { threw: true, error: String(e.message) };
  }
  const strict = new MessageProcessor([basicCatalog], () => {}, {
    version: "1.0",
    validationConfig: { allowUnknownElements: false },
  });
  let strictUnknown;
  try {
    strict.processMessages([
      A("createSurface", { catalogId: CID }),
      A("updateComponents", {
        components: [{ id: "root", component: "Script", text: "unexpected" }],
      }),
    ]);
    strictUnknown = { accepted: true };
  } catch (e) {
    strictUnknown = { accepted: false, error: String(e.message) };
  }
  return {
    json_render: jr,
    a2ui: aa,
    a2ui_strict_unknown: strictUnknown,
    a2ui_before_create: missing,
    framing: {
      first17: split.newPatches.length,
      remainder: complete.newPatches.length,
      malformed,
    },
    modelCalls: 0,
  };
}
window.Lab = {
  reset,
  next,
  setBody,
  unknown,
  validation,
  inputs: { title, initial, final, json: jrBatches, a2ui: aBatches },
  get stage() {
    return stage;
  },
  get records() {
    return records;
  },
  get errors() {
    return errors;
  },
  states: () => ({
    json: store.getSnapshot(),
    a2ui: processor.model.surfacesMap.get(SID)?.dataModel.get("/"),
  }),
};
function App() {
  const [revision, setRevision] = useState(0);
  notify = () => setRevision((x) => x + 1);
  return (
    <main>
      <small>FIELDBOOK · FIXED INPUT / MODEL CALLS 0</small>
      <h1>같은 답변, 두 렌더러</h1>
      <p>json-render 0.23.2 · A2UI React/web_core 0.16.1 · protocol 1.0</p>
      <div className="toolbar">
        <button onClick={next}>다음 단계</button>
        <button onClick={reset}>처음부터</button>
        <span id="stage">단계 {stage}/5</span>
      </div>
      <div className="pair">
        <section id="json">
          <h2 className="label">json-render</h2>
          <div className="viewport">
            <JSONUIProvider key={store} registry={registry} store={store}>
              <Renderer spec={compiler.getResult()} registry={registry} />
            </JSONUIProvider>
            {stage < 2 && <p className="placeholder">카드를 기다리는 중…</p>}
          </div>
        </section>
        <section id="a2ui">
          <h2 className="label">A2UI</h2>
          <div className="viewport">
            {[...processor.model.surfacesMap.values()].map((s) => (
              <A2uiSurface key={s.id} surface={s} />
            ))}
            {stage < 2 && <p className="placeholder">카드를 기다리는 중…</p>}
          </div>
        </section>
      </div>
      <p className="scope">
        로컬 고정 메시지 재생이에요. 서버 응답 시간이나 모델 생성 속도의 비교가
        아니에요.
      </p>
      <details>
        <summary>지금 적용한 메시지와 state</summary>
        <pre>
          {JSON.stringify(
            { last: records.at(-1), states: window.Lab.states() },
            null,
            2,
          )}
        </pre>
      </details>
    </main>
  );
}
reset();
createRoot(document.getElementById("app")).render(<App />);
