# Changelog

## 0.7.3 (2026-12-28)

Built on datumesh-local 0.7.3 (http 0.7.2, store 0.8.3, engine 0.8.3). A home needs nothing but the new version. Its CHANGELOG has the full list.

- **Fixed: `publish --to-folder` could leave an old total in a folder** (0.7.0 to 0.7.2): when a list with exactly one row got another, and when a
  row below a total over totals changed. A folder that is wrong comes right at its next publish.
- **Fixed: `export` left out rows published without a `tx`**, in every release until 0.7.2, without a word. **If you moved or copied a home by
  `export` and `import`, export it again** and import that where the first one went.
- **Fixed: `import` refused withdrawals**, so a value that had been withdrawn stayed in the other home.
- **Fixed: `import-file` refused every new function** (`binding start ... is earlier than the mesh clock`).
- **Fixed: a `serve` or `mcp` that goes on running could keep a figure by an earlier definition**, when a formula was defined anew at least twice
  while it ran and the first change left the figure equal.
- **Not in this release:** `export` does not carry classes. In the home that imports, a method of a class answers `E_NAME_UNBOUND`.

## 0.7.2 (2026-12-26)

Built on datumesh-local 0.7.2 (http 0.7.2, store 0.8.3, engine 0.8.2). **Back up the home (your `--home`, or the data directory) before the first use:** 0.7.1 and earlier
cannot open it afterwards (`the database has migration 19, which this version does not know`). Stop a running `serve` or `mcp` before.

- **Fixed: an old figure could be given as today's**, in every release from 0.6.0 to 0.7.1. Two ways into it:
  - A formula that chooses (`if a then b else c`) went over to its other input while both were equal, someone asked, and that input
    changed later. The figure, and every figure above it, stayed at the old value.
  - A formula fell back (`otherwise(x, y)`) because `x` could not be worked out yet. Once it could, the figures two or more steps
    above (in 0.6.0 to 0.7.0: one or more) stayed at the fallback.
- **What a home already holds is proved once more**, each figure the first time it is asked for. The first question over a large home takes
  longer, once. Recorded cells and receipts are not changed.

## 0.7.1 (2026-12-23)

Built on datumesh-local 0.7.1 with its `python` feature on. Its CHANGELOG has the full list. For the command:
- **The stale read.** A long-lived `serve` or `mcp` now sees what another process published since it last read: each
  request first checks the store's order number and forgets its in-memory answers when another process wrote. A home
  where 0.7.0 stored a result over a replaced input is mended on read.
- **Text tables.** `import-table --value status:string` works (0.7.0 failed with `E_CANON_UNIT`); a column that is not
  numbers and has no type or unit is taken as text, and said so. The help shows `--licence`, `--summary` and
  `--own | --relayed-from` as required.
- **`calc --asof` over a formula that reads a formula** works (0.7.0: "the input receipt ... is not held").
- **A Python function runs once for a table:** one evaluation answers every row, and memory no longer grows a row.
- **A Python function's cell is readable by a build without the `python` feature** (the 0.7.0 known limit).
- **Documentation:** the formula limits, the sandbox and an offline home, a script's interface, and more (local's CHANGELOG).

## 0.7.0 (2026-12-19)

Built on datumesh-local 0.7.0 with its `python` feature on. Its CHANGELOG has the full list. For the command:
- **Python functions.** `define <name> --python <file.py> --signature <json> --input <name>...` stores a function whose
  body is Python; `get` evaluates it in a sandbox (WebAssembly, fixed clocks and randomness, no files, a memory limit
  and fuel), one evaluation computing the whole table. `run <name>` runs a function's job now. The sandbox (80 MB) is
  downloaded once from its GitHub release and checked against its sha256; `--offline` downloads nothing.
- `import-file <path> --function <name> ...` stores a file's bytes by hash with one signed cell pointing at them.
- **Folders:** `publish --to-folder` publishes `formula` lines (0.6.2 refused them) and computes their outputs under the
  folder host's key; a folder's function can be bound again (rebind); a cold read of a folder keeps its pages and
  discovery documents, so a second read fetches less.
- **Binary size:** the `python` feature (wasmtime and the component model) makes the binary larger. Measured on x86_64 Linux (glibc), same release profile: 36,410,872 bytes against 0.6.2's 20,716,648 (+15.7 MB, +75.8%); gzipped, 14.4 MB against 9.0 MB. The release's own musl archives give the shipped sizes.
- **Known limit:** a datumesh-local built without its `python` feature cannot read a published Python function's cell.
  This command has the feature, so it is not affected.

## 0.6.2 (2026-12-14)

Built on datumesh-local 0.6.2. Its CHANGELOG has the full list. For the command:
- `import-table --allow-chunks` (with `--publish` or `--to-folder`) publishes a table 1,000 rows at a time, so a
  table too big for memory can be loaded. If the load fails part way, the rows already published stay; run the same
  command again to finish. The memory refusal now ends: `split the table, or load it in chunks with --allow-chunks`.
- `publish --to-folder` refuses a computed function (a `formula` line, or a function line carrying `formula`) instead
  of leaving it out without a word. Nothing is written.
- `prefetch` of a slice from a peer that serves a folder works (it failed with `E_MESH_DOC`).
- A cold `get` over two different slices of one peer table, through two local functions, works (it gave
  `E_EVAL_UNAVAILABLE` until a callee had been read once).

## 0.6.1 (2026-12-13)

Built on datumesh-local 0.6.1 and datumesh-store 0.8.1. Its CHANGELOG has the full list. For the command:
- `import-table --publish` is faster. Measured: about 375 cells a second on a two-key table (100,000 rows; 165 on
  0.6.0, so 2.3 times), and about 270 on a table with four integer keys (244,000 rows). Each key column costs load time.
- `import-table --out` accepts `local/` names, and its file can be published later with `datumesh publish`: with no
  `--asof` and no `--bound`, the publish gives the times.
- A table is held in memory while it is published, about 8 KB a row (about 2.3 GB at 300,000 rows). A table that will
  not fit is refused, not killed: `import-table: 450000 rows need about 3.7 GB of memory, 2.4 GB is free; split the table`.
- The README's examples read production with names it has (the "test mesh" section was stale since 0.6.0).

## 0.6.0 (2026-12-12)

Built on datumesh-local 0.6.0 (spec-0.7.3: units, integer, year and month). Its CHANGELOG has the full list, including every
difference from the trial binary 0.6.0-trial.4. For the command:
- values can carry a unit (`--unit`, `datumesh units`, `datumesh units --exact`), and integer, year and month arguments;
- `datumesh help formula` prints the formula reference page; `--help` and `help <cmd>` work on every command;
- one rule for names: `local/f`, `@local/f` and `local.invalid/f` reach one function; the tool prints `local.invalid/f`.
  **Changed:** calc's JSON member `name` is now `local.invalid/calc_<h>` (was `local/calc_<h>`); calcs memoised by 0.5.x
  are still found;
- a formula with no inputs is defined and answered; an alias that resolves to nothing is `E_FORMULA_ALIAS`;
- `calc` names the address it read, like `get`;
- on Windows, `import-table --password-file` does not check the file's mode (Unix modes only).

## 0.5.9 (2026-12-05)

Built on datumesh-local 0.5.8 (spec-0.7.1, listed names):
- `find` marks a result a mesh lists for another mesh `listed from <mesh>` (the result's `listed` member, and the MCP line);
- `get`, `describe`, `explain`, `prefetch` and a calc of a listed name whose host is not allowed answer `E_LISTED_ELSEWHERE` with the listing mesh and the name, and say how to allow the host (`datumesh allow add <host>`); `get`, `describe` and `explain` exit 3;
- unknown members of a describe answer are ignored (datumesh-core 0.3.15).

## 0.5.8 (2026-12-02)

Built on datumesh-local 0.5.7:
- a read the mesh refused for rate limiting is no longer shown as an absent cell: the command waits out the 429 for up to 60 s, then fails with `E_RATE_LIMITED` naming the host, so an answer that was refused is never taken for a missing value;
- `licence accept` says when the licence register could not be read.

## 0.5.7 (2026-12-02)

Built on datumesh-local 0.5.6:
- `datumesh --version` and the MCP server's serverInfo now report the command's own version (datumesh 0.5.7); they used to report datumesh-local's;
- server.json lists the small profile as the default: `datumesh mcp --profile small` (four tools with short answers); omit the flag for every tool.

## 0.5.6 (2026-11-30)

Package page only; the binary is the same as 0.5.5's (datumesh-local 0.5.5):
- the description, keywords and categories say what the command is for (financial data, MCP, provenance, calculation), and the documentation link goes to datumesh.com/docs;
- the README opens with what Datumesh is, shows `datumesh mcp` as an MCP server, and carries the line `mcp-name: com.datumesh/datumesh`, by which the official MCP Registry verifies the package.

## 0.5.5 (2026-11-28)

The `datumesh` binary of datumesh-local 0.5.5, the agent tools:
- `get`'s description points to `interval` and to a calc over a slice for many dates;
- interval and slice answers are compact rows of call, value and receipt hash;
- `get` accepts a quoted canonical date and `date(y, m, d)`;
- an unlicensed answer also says that with `remote` the calculation runs on the mesh;
- failed reads say why: the nearest dates, the values a key takes, near names, and find for a name the mesh does not hold;
- a label is not read as a call (`E_LABEL`, with the top matches);
- a refused long interval says the most it takes and how to page;
- the small profile is held to about 4 KiB an answer (pages of 15, 10 find results), and its `calc` declares `remote` and its `interval` `keys`.

## 0.5.4 (2026-11-28)

The `datumesh` binary of datumesh-local 0.5.4: when a mesh answers a read `pending` (202), the client follows the job's `poll` link, waiting the answer's estimate (1 to 10 s), until it is done or the client's timeout; it does not send the read again while the job is known, and sends it once more if the mesh has forgotten the job (`E_JOB_UNKNOWN`). A read as of a past time now finishes.

## 0.5.3 (2026-11-27)

The `datumesh` binary of datumesh-local 0.5.3 (with datumesh-store 0.6.5, datumesh-engine 0.6.2 and datumesh-http 0.5.5): a calc's lineage gives a slice read one entry (entry, slice, members, members hash); the MCP text part is a short answer and the structured part the envelope; tool answers are budgeted (lineage cut to 20 with an `explain` pointer, `explain` paged, a slice `get` 100 members at a time); `notifications/tools/list_changed` after a catalogue retry succeeds; `datumesh --help` lists every command; a failed `get`, `explain` or `describe` is an error with its code; a slice `get` is bound by `slice_fetch_max`, and a foreign slice's `next` page is read. On the guard releases: each version carries its recorded time and a backdated version of a cell is refused (`E_BACKDATED`); a read that names an asof stores nothing and is signed each time; a bundle carries every slice manifest its receipts read, rebuilt when none is stored.

## 0.5.2 (2026-11-25)

The `datumesh` binary of datumesh-local 0.5.2 (with datumesh-engine 0.6.1): a local evaluation fetches the slice members it reads on demand, verified, up to `slice_fetch_max` (default 50,000; past it `E_SLICE_FETCH_LIMIT`); `datumesh whatif <request> --set '<cell>=<value>'`, and `POST /whatif` on `datumesh serve`; `define --tests` takes slice inputs; `datumesh mcp --profile small` (find, get, calc and interval, about 380 tokens on the approximation); `datumesh allow add|list|remove <domain>`; a `peers` origin must be `http://` or `https://`; a local `calc` answers text, date, instant and boolean results with their type; the held sentence is carried once, in the instructions; when the catalogue summary cannot be fetched the instructions say so and it is tried again at most once a minute; `find` with no match says "nothing on this mesh matches; look elsewhere" and marks each unavailable place `retry`; an older home's missing short names (`boe/`) come from the defaults.

## 0.5.1 (2026-11-24)

The `datumesh` binary of datumesh-local 0.5.1 (with datumesh-engine 0.6.1): production defaults for a new home (`forward_mesh` datumesh.com; the short names `ecb/`, `treasury/`, `boe/`, `scripture/` and `earth/` are production's; an existing home is not rewritten and gets a one-line notice); `datumesh licence accept|list|revoke`, so a calculation or your own function over relayed data whose licence you have accepted is computed on this machine (several restricted licences give `LicenseRef-datumesh-local-derivation`) and is never published or exported; positional calls in formulas use the callee's declared order; the MCP tool `interval`, every member's receipt verified; `describe` asks a function's page by its full name; `verify` says `signed` unless it recomputed.

## 0.5.0 (2026-11-23)

The `datumesh` binary of datumesh-local 0.5.0 (with datumesh-http 0.5.0, spec-0.7.0): the MCP instructions use the mesh's `held` sentence verbatim; `get` of a withdrawn cell, or through a withdrawn label, says it is not covered and gives the reason (exit 3, the reason on stderr); `describe` of a closed name says it is unbound.

## 0.4.3 (2026-11-21)

The `datumesh` binary of datumesh-local 0.4.3: `describe` of a function lists its tests: for a
function on a public mesh, the count, the last run's time and result and the first 100 cases
(call, expectation, result) with the total, read from the mesh's function page; for a local
formula, its own tests; otherwise "no tests".

## 0.4.2 (2026-11-20)

The `datumesh` binary of datumesh-local 0.4.2: `datumesh calc <formula>` (and the MCP tool `calc`)
evaluates a formula over cells in one call and answers its value with its lineage; here it is kept
as the memoised local cell `local/calc_<hash>()`, found later with `find`; `--remote` asks the
forward mesh's `x_calc` and keeps nothing. A slice `get` of more than 100 members answers a summary,
the first 100 and the exact `calc` call that aggregates it.

## 0.4.1 (2026-11-20)

The `datumesh` binary of datumesh-local 0.4.1 (with datumesh-http 0.4.2, spec-0.6.1): names with a
DNS name as a namespace segment after the host (`datumesh.com/relay/ecb.europa.eu/fx_reference`)
are read, defined against and verified; `find` and `describe` show the publisher (always the host)
and a relayed function's source as separate fields; a name that spec-0.6.1 refuses is
`E_CANON_NAME`.

## 0.4.0 (2026-11-19)

The `datumesh` binary of datumesh-local 0.4.0 (with datumesh-http 0.4.1, spec-0.6.0): `find`
fills a plain reference in one step and shows each match's canonical call and label; over MCP,
the `whatif` tool evaluates a scenario (value and slice overrides, `solve`) locally or at the
cell's mesh, never stored; `define --tests` takes tests with a formula; `publish --to <mesh>`
roots names and posts the bundle to a public mesh, which needs tests for a calculated function
(the refusal lists what is missing).

## 0.3.3 (2026-11-18)

The `datumesh` binary of datumesh-local 0.3.3 (with datumesh-http 0.3.2): over MCP, `get` returns
a text blob's content (up to 64 KiB) first, checked against its SHA-256 (`blob_checked`), or
otherwise its `blob://` address and size; a mismatch is `E_BLOB_MISMATCH`, never a partial
answer. The `blob://<sha256>` resource reads a held blob, checked.

## 0.3.2 (2026-11-18)

The `datumesh` binary of datumesh-local 0.3.2: `find` falls through to the configured meshes
(`find_meshes`, default `datumesh.com`) when the local names give nothing, one request per mesh,
the answer kept 24 hours, and says where it looked (`searched`); classes and methods are found
with plain descriptions. The Linux binaries are static (musl).

## 0.3.1 (2026-11-16)

The `datumesh` binary of datumesh-local 0.3.1 (0.3.0 of the library was tagged, not published; 0.3.1 also fixes `publish` across file systems): `datumesh mcp` (MCP over stdio, revision
2026-07-28 with the legacy `initialize` for 2025-11-25 and 2025-06-18; `--http [--port N]`,
Streamable HTTP on 127.0.0.1 and [::1] only, define and publish behind a bearer token kept in a
0600 file), `key rotate`, `trust add|revoke|list`, `root --namespace --key [--export]`, and
`publish` printing each cell's call form and URI. Rule A: no binding starts before now.

## 0.2.2 (2026-11-14)

The `datumesh` binary of datumesh-local 0.2.2 (spec-0.5.0; 0.2.1 was tagged, not published): `describe <id>` (a class name, a key
encoding, an object id, a short id or a cell id; exit 0 for an answer, 3 for any other),
`define <name> --class <file>` (a class under `local/`), and `get` of a method call
(`N(keys).m(args)`, `N[label]`), whose envelope carries `resolved` and whose stderr line names the
canonical call. A class is fetched from its forward mesh once and then answered offline.

## 0.2.0 (2026-11-13)

The `datumesh` binary of datumesh-local 0.2.0: the licence gate is the engine's licence
inheritance (spec-0.4.3 8.5) with the publisher's declarations; a declared restricted input
is forwarded, an undeclared one answered `unlicensed` here, open and local inputs computed
here with the inherited licence.

## 0.1.1 (2026-11-05)

The `datumesh` binary of datumesh-local 0.1.1: on Windows, a host name that does not resolve
answers `E_FOREIGN_UNAVAILABLE` with `detail` `dns`, not `network`
([datumesh-local#1](https://github.com/datumesh-com/datumesh-local/issues/1)).

## 0.1.0 (2026-11-04)

The first release: the `datumesh` binary of datumesh-local 0.1.0's CLI.
