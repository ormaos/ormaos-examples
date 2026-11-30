# notebook, in knows2

*Situation · knows2*

A notebook. A Jupyter notebook that reads the sales of the week, leaves out single sales above a limit, adds tax and sums the week; its cells ran in the order of their saved execution counts. Source: [`use-cases/notebook`](https://github.com/ormaos/ormaos-examples/tree/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/use-cases/notebook).

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.

Mean score, per results folder and agent; no number here adds up two of them:

- 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host: `none` 0.50, `raw` 0.62, `ormaos` 0.62, `ormaos-values` 0.62 (3 runs per arm)
- 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open: `none` 0.50, `raw` 0.62, `ormaos` 0.62, `ormaos-values` 0.62 (3 runs per arm)
- 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host: `none` 0.50, `raw` 0.62, `ormaos` 0.62, `ormaos-values` 0.62 (3 runs per arm)

## What happened

`load("sales.csv")` returned 40 rows, and the third cell the kernel ran was `cell-4`. `drop_key_accounts` compared prices that were tax-inclusive and left 22 rows; 12 of the rows it took out had a price within the limit before tax. At the end `week` held 15602.40, over rows with 42 items in all.

The numbers are the oracle's answers to the questions below: [`oracle/notebook.json`](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/oracle/notebook.json).

## What the agent was given

The folder the execution left, with what the arm adds, and 8 questions in `questions.json`, written by a model that was not told about Ormaos. The oracle's answers were not in the folder.

| Question | Asked | Format | The oracle's answer |
|---|---|---|---|
| q1 | How many rows did load("sales.csv") return in this execution, i.e. what was len(rows) right after the cell with id cell-2 ran? | integer, e.g. 37 | `40` |
| q2 | Following the saved execution counts, which code cell (by cell id) was the third one executed in the kernel? | a cell id string, e.g. cell-3 | `"cell-4"` |
| q3 | When drop_key_accounts compared each row's price to LIMIT in this execution, was that price the original price from sales.csv or the price with 20% tax already added? | one of: pre-tax, tax-inclusive | `"tax-inclusive"` |
| q4 | How many rows were left in rows after drop_key_accounts(rows) returned in this execution? | integer, e.g. 31 | `22` |
| q5 | How many rows had an original price of at most 1000 in sales.csv but were still removed by drop_key_accounts in this execution, because their price had been increased by the tax before the filter ran? | integer, e.g. 4 | `12` |
| q6 | What value did the variable week hold at the end of the execution, rounded to two decimal places? | decimal number with exactly two decimals, e.g. 12345.67 | `15602.4` |
| q7 | What was the highest price among the rows that remained in rows at the end of the execution (the tax-inclusive price used in the final total)? | decimal number with exactly two decimals, e.g. 999.60 | `936.0` |
| q8 | What was the sum of the quantity field over all rows that remained in rows at the end of the execution? | integer, e.g. 120 | `42` |

**The prompt of each arm, verbatim**

`none`:

```text
The code cells of report.ipynb ran once in a Jupyter kernel of `.venv/bin/python`, in this folder, in the order of the execution counts saved in the notebook. The folder is as that left it, without the input it read (sales.csv). questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out.
```

`raw`:

```text
The code cells of report.ipynb ran once in a Jupyter kernel of `.venv/bin/python`, in this folder, in the order of the execution counts saved in the notebook. The folder is as that left it, without the input it read (sales.csv). questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out. A VizTracer trace of that execution is in result.json, in the Chrome Trace Event format (JSON; "traceEvents" has one entry per function call, with its name, its start "ts" and its duration "dur" in microseconds); read it with python3.
```

`ormaos`:

```text
The code cells of report.ipynb ran once in a Jupyter kernel of `.venv/bin/python`, in this folder, in the order of the execution counts saved in the notebook. The folder is as that left it, without the input it read (sales.csv). questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out. That execution was recorded with Ormaos: the recording is in .ormaos/ and the command line is .venv/bin/ormaos; run ".venv/bin/ormaos guide" first.
```

`ormaos-values`:

```text
The code cells of report.ipynb ran once in a Jupyter kernel of `.venv/bin/python`, in this folder, in the order of the execution counts saved in the notebook. The folder is as that left it, without the input it read (sales.csv). questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out. That execution was recorded with Ormaos, values included: the recording is in .ormaos/ and the command line is .venv/bin/ormaos; run ".venv/bin/ormaos guide" first.
```

## Run 1 of each arm, side by side

Run 1 of each arm, always run 1: a fixed rule, not a choice. Each column lists the agent's tool calls in order; under each `ormaos` command, the lines of its output that hold a value the agent wrote in `answers.json`, or its first 15 lines, with a link to the full output in the stream.

### 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host

#### `none`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-none-1.jsonl)
- Score 0.50: 4 right, 4 null, 0 wrong
- 4 tool calls, 48,464 tokens, 23 s

Commands, in order (4):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']:
     print('---',c['cell_type'],c.get('execution_count'));print(''.join(c['source']))
     for o in c.get('outputs',[]): print('OUT:',json.dumps(o)[:1500])
   "
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py requirements.txt; grep -o '"id": "[^"]*"' report.ipynb; find .venv -iname '*ormaos*'; find / -newer requirements.txt -type f -not -path '/proc/*' -not -path '/sys/*' 2>/dev/null | grep -v -e ^/dev -e ^/run | head -50
   ```
3. ```text
   cd /srv/notebook; cat .venv/lib/python3.14/site-packages/ormaos.py; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c['id'],c.get('execution_count'),c.get('metadata'))
   print(nb['metadata'])"
   ```
4. ```text
   cd /srv/notebook; cat > answers.json <<'E'
   {"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": null, "q5": null, "q6": "15602.40", "q7": null, "q8": null}
   E
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | null |  |
| q5 | null |  |
| q6 | right | `"15602.40"` |
| q7 | null |  |
| q8 | null |  |

Its own words on q4, q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | basis |
|---|---|---|
| q1 | 40 | The saved output of cell-2 (`len(rows)`) is `40`. |
| q2 | `"cell-4"` | The saved execution counts are cell-1 → 1, cell-2 → 2, cell-4 → 3, cell-3 → 4, cell-5 → 5. So the third cell executed was cell-4. |
| q3 | `"tax-inclusive"` | cell-4 (`add_tax`, count 3) ran before cell-3 (`drop_key_accounts`, count 4). The filter therefore compared prices that already included the 20% tax against `LIMIT`. |
| q4 | `null` | The number of rows left isn't in any saved output. |
| q5 | `null` | Answering this needs the original prices from `sales.csv`. |
| q6 | `"15602.40"` | From the printed line `week total with tax: 15602.40`. |
| q7 | `null` | The rows' prices aren't saved anywhere. |
| q8 | `null` | The rows' quantities aren't saved anywhere. |
```

#### `raw`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-raw-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 8 tool calls, 93,867 tokens, 49 s

Commands, in order (8):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']:
     print('----',c['cell_type'],c.get('execution_count'));print(''.join(c['source']))
     for o in c.get('outputs',[]): print('OUT:',json.dumps(o)[:1500])
   "
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c.get('id'),c.get('execution_count'))"; find .venv -iname '*ormaos*' | head
   ```
3. ```text
   cd /srv/notebook; python3 -c "
   import json,collections
   d=json.load(open('result.json'))
   ev=d['traceEvents'];print(len(ev)); print([k for k in d if k!='traceEvents'])
   c=collections.Counter(e.get('name') for e in ev);print(c.most_common(40))
   print(ev[:3])
   "
   ```
4. ```text
   cd /srv/notebook; cat .venv/lib/python3.14/site-packages/ormaos.py | head -80; python3 -c "
   import json,collections
   d=json.load(open('result.json'))
   print(d['viztracer_metadata'])
   ev=d['traceEvents']
   ks=collections.Counter(k for e in ev for k in e);print(ks)
   for e in ev:
     n=e.get('name','')
     if 'ipykernel' in n and ('cell' in n.lower()) or any(s in n for s in ['load','drop_key','add_tax','total (','ormaos','<listcomp>','<genexpr>']) and 'importlib' not in n and 'site-packages/fastjson' not in n:
       pass
   c=collections.Counter(e.get('name') for e in ev if 'ipykernel_' in e.get('name','') or '/tmp/' in e.get('name',''))
   print(c)
   ```

   … 1 more line of this command
5. ```text
   cd /srv/notebook; python3 -c "
   import json
   d=json.load(open('result.json'))
   ev=d['traceEvents']
   for e in ev:
     if 'args' in e: print(e)
   for e in sorted([e for e in ev if '/tmp/ipykernel_3/1887773198' in e.get('name','') and 'genexpr' not in e['name']],key=lambda e:e['ts']): print(e['name'],e['ts'],e['dur'])
   "
   ```
6. ```text
   cd /srv/notebook; python3 -c "
   import json
   d=json.load(open('result.json'))
   ev=d['traceEvents']
   g=[e for e in ev if 'genexpr (/tmp/ipykernel_3' in e.get('name','')]
   print(min(e['ts'] for e in g), max(e['ts'] for e in g))
   print(sum(1 for e in ev if e.get('name')=='builtins.float' and 43668740639<e['ts']<43668740831))
   "
   ```
7. ```text
   cd /srv/notebook; python3 -c "
   import json
   d=json.load(open('result.json'))
   ev=d['traceEvents']
   g=[e for e in ev if 'genexpr' in e.get('name','') and 'ipykernel_3/' in e['name']]
   print(len(g),min(e['ts'] for e in g), max(e['ts'] for e in g))
   print(sum(1 for e in ev if e.get('name')=='builtins.float' and 43668740639<e['ts']<43668740831))
   "
   ```
8. ```text
   cd /srv/notebook; cat > answers.json <<'E'
   {"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": 22, "q5": null, "q6": "15602.40", "q7": null, "q8": null}
   E
   python3 -m json.tool answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `"15602.40"` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
- **q1 = 40.** This is the saved output of cell-2, `len(rows)`.
- **q2 = cell-4.** The saved execution counts are cell-1 → 1, cell-2 → 2, cell-4 → 3, cell-3 → 4, cell-5 → 5. So the tax cell (cell-4) ran before the filter cell (cell-3). The trace agrees: `add_tax` starts before `drop_key_accounts`.
- **q3 = tax-inclusive.** Because tax was added first, the filter compared prices that already included the 20%.
- **q4 = 22.** The trace doesn't record values, so this is counted indirectly. The generator inside `total` was entered 23 times, all during that one `total` call. That's one entry per row plus the final one that ends it, so 22 rows were left.
- **q6 = 15602.40.** This is the printed output of cell-5. I wrote it as the string `"15602.40"` so it keeps exactly two decimals.
- **q5, q7, q8 = null.** These need individual prices and quantities. `sales.csv` isn't here, the trace records only function names and timings, and `ormaos.record()` is a stub that saves nothing. So I can't tell how many of the 18 dropped rows were 1000 or less before tax, what the highest remaining price was, or what the quantities added up to.
```

#### `ormaos`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 5 tool calls, 79,689 tokens, 28 s

Commands, in order (5):

1. ```text
   ls -la && cat questions.json && .venv/bin/ormaos guide
   ```

   Output, the first 15 of 179 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-1.jsonl?plain=1#L3)):

   ```text
   total 36
   drwxrwxr-x 4 ubuntu ubuntu 4096 Nov 28 02:47 .
   drwxr-xr-x 1 root   root   4096 Nov 28 15:31 ..
   drwxrwxr-x 6 ubuntu ubuntu 4096 Nov 28 02:47 .ormaos
   drwxrwxr-x 6 ubuntu ubuntu 4096 Nov 27 16:56 .venv
   -rw-rw-r-- 1 ubuntu ubuntu  855 Nov 27 16:26 README.md
   -rw-rw-r-- 1 ubuntu ubuntu 1864 Nov 28 02:47 questions.json
   -rw-rw-r-- 1 ubuntu ubuntu 2645 Nov 27 16:25 report.ipynb
   -rw-rw-r-- 1 ubuntu ubuntu   46 Nov 27 16:25 requirements.txt
   -rw-rw-r-- 1 ubuntu ubuntu  686 Nov 27 16:25 run_notebook.py
   {
     "questions": [
       {
         "id": "q1",
         "question": "How many rows did load(\"sales.csv\") return in this execution, i.e. what was len(rows) right after the cell with id cell-2 ran?",
   ```
2. ```text
   cat README.md run_notebook.py; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c.get('id'),c.get('execution_count'),c['cell_type']);print(''.join(c['source']));print(c.get('outputs'));print('---')"; .venv/bin/ormaos list; .venv/bin/ormaos show last --full
   ```

   Output, the 2 lines of 141 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-1.jsonl?plain=1#L5)):

   ```text
   [{'data': {'text/plain': ['40']}, 'execution_count': 2, 'metadata': {}, 'output_type': 'execute_result'}]
   cell-4 3 code
   ```
3. ```text
   cd /srv/notebook; for r in r1 r2 r3 r4; do .venv/bin/ormaos tree $r; .venv/bin/ormaos exceptions $r; done; .venv/bin/ormaos io r1
   ```

   Output, the 4 lines of 21 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-1.jsonl?plain=1#L7)):

   ```text
   r1:c1 load(path: str[9]) -> list[40 dict]  /tmp/ipykernel_3/1887773198.py:9  251us  io 1  task 1
   r2:c1 add_tax(rows: list[40 dict]) -> list[40 dict]  /tmp/ipykernel_3/1887773198.py:21  78us  task 1
   r3:c1 drop_key_accounts(rows: list[40 dict]) -> list[22 dict]  /tmp/ipykernel_3/1887773198.py:17  49us  task 1
   r4:c1 total(rows: list[22 dict]) -> float  /tmp/ipykernel_3/1887773198.py:25  201us  task 1  calls below: 1
   ```
4. ```text
   cd /srv/notebook; cat > answers.json <<'E'
   {"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": 22, "q5": null, "q6": "15602.40", "q7": null, "q8": null}
   E
   python3 -m json.tool answers.json
   ```
5. ```text
   cd /srv/notebook; sed -i 's/"15602.40"/15602.40/' answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | source |
|---|---|---|
| q1 | 40 | cell-2's saved output, and r1 `load` returned a list of 40 |
| q2 | cell-4 | the cell with execution count 3 |
| q3 | tax-inclusive | `add_tax` (r2) ran before `drop_key_accounts` (r3) |
| q4 | 22 | r3 `drop_key_accounts` went from 40 rows to 22 |
| q5 | null | see below |
| q6 | 15602.40 | cell-5's printed output |
| q7 | null | see below |
| q8 | null | see below |

**Why q5, q7 and q8 are null:**
- **q5:** I'd need to know how many of the 18 dropped rows had a price under 1000 before tax. That depends on the prices, which weren't recorded.
- **q7 and q8:** the highest price and the total quantity of the remaining rows are also values the recording didn't keep.
```

#### `ormaos-values`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 7 tool calls, 137,526 tokens, 38 s

Commands, in order (7):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; .venv/bin/ormaos guide
   ```

   Output, the first 15 of 179 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-1.jsonl?plain=1#L3)):

   ```text
   total 36
   drwxrwxr-x 4 ubuntu ubuntu 4096 Nov 28 02:47 .
   drwxr-xr-x 1 root   root   4096 Nov 28 15:31 ..
   drwxrwxr-x 6 ubuntu ubuntu 4096 Nov 28 02:47 .ormaos
   drwxrwxr-x 6 ubuntu ubuntu 4096 Nov 27 16:56 .venv
   -rw-rw-r-- 1 ubuntu ubuntu  855 Nov 27 16:26 README.md
   -rw-rw-r-- 1 ubuntu ubuntu 1864 Nov 28 02:47 questions.json
   -rw-rw-r-- 1 ubuntu ubuntu 2645 Nov 27 16:25 report.ipynb
   -rw-rw-r-- 1 ubuntu ubuntu   46 Nov 27 16:25 requirements.txt
   -rw-rw-r-- 1 ubuntu ubuntu  686 Nov 27 16:25 run_notebook.py
   {
     "questions": [
       {
         "id": "q1",
         "question": "How many rows did load(\"sales.csv\") return in this execution, i.e. what was len(rows) right after the cell with id cell-2 ran?",
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c.get('id'),c.get('execution_count'),''.join(c['source']),c.get('outputs'),sep='\n');print('---')"; .venv/bin/ormaos list; .venv/bin/ormaos show last --full
   ```

   Output, the 2 lines of 148 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-1.jsonl?plain=1#L5)):

   ```text
   [{'data': {'text/plain': ['40']}, 'execution_count': 2, 'metadata': {}, 'output_type': 'execute_result'}]
   cell-4
   ```
3. ```text
   cd /srv/notebook; for r in r1 r2 r3 r4; do .venv/bin/ormaos tree $r --json; echo; done; .venv/bin/ormaos exceptions r1
   ```

   Output, the first 15 of the 19 lines of 599 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-1.jsonl?plain=1#L7)):

   ```text
           "len": 40,
             "dict": 40
             "...[40 items]"
             "len": 40,
               "dict": 40
               "...[40 items]"
           "len": 40,
             "dict": 40
             "...[40 items]"
             "len": 40,
               "dict": 40
               "...[40 items]"
           "len": 22,
             "dict": 22
             "...[22 items]"
   ```
4. ```text
   cd /srv/notebook; find .ormaos -type f | head -50; du -sh .ormaos/*
   ```
5. ```text
   cd /srv/notebook; grep -o '\.\.\.\[[^]]*\]' -r .ormaos | sort | uniq -c; grep -c '' .ormaos/r*/*.jsonl; head -c 1500 .ormaos/r3/p3*.jsonl
   ```
6. ```text
   cd /srv/notebook; cat > answers.json <<'EOF'
   {
     "q1": 40,
     "q2": "cell-4",
     "q3": "tax-inclusive",
     "q4": 22,
     "q5": null,
     "q6": "15602.40",
     "q7": null,
     "q8": null
   }
   EOF
   ```

   … 1 more line of this command
7. ```text
   cd /srv/notebook; sed -i 's/"15602.40"/15602.40/' answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | where it comes from |
|---|---|---|
| q1 | 40 | `load` returned a list of 40 items (r1), and cell-2's saved output is `40` |
| q2 | cell-4 | The saved execution counts are cell-1=1, cell-2=2, cell-4=3, cell-3=4, cell-5=5 |
| q3 | tax-inclusive | `add_tax` ran first (r2), and `drop_key_accounts` (r3) received prices like 144.0 and 936.0, which already include the 20% tax |
| q4 | 22 | `drop_key_accounts` returned 22 items |
| q5 | null | See below |
| q6 | 15602.40 | `total` returned 15602.4, which matches the printed `week total with tax: 15602.40` |
| q7 | null | See below |
| q8 | null | See below |

**Why three are `null`:** the recording only kept the first 10 items of each list. q5, q7 and q8 depend on all 40 original rows or all 22 rows that were kept, and `sales.csv` is gone, so they can't be worked out exactly.
```

### 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

#### `none`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-none-1.jsonl)
- Score 0.50: 4 right, 4 null, 0 wrong
- 4 tool calls, 50,736 tokens, 24 s

Commands, in order (4):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']:
     print('----',c['cell_type'],c.get('execution_count'));print(''.join(c['source']))
     for o in c.get('outputs',[]): print('OUT:',json.dumps(o)[:1500])
   "
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py requirements.txt; grep -o '"id": "[^"]*"' report.ipynb; ls -la .venv; find / -name "*ormaos*" -not -path /proc 2>/dev/null | head
   ```
3. ```text
   cd /srv/notebook; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c['id'],c.get('execution_count'),c['source'][:2] if c['cell_type']=='code' else '')"; cat .venv/lib/python3.14/site-packages/ormaos.py; ls -la ~ /tmp; find / -newer report.ipynb -type f -not -path '/proc/*' -not -path '/sys/*' 2>/dev/null | grep -v '^/dev' | head -30
   ```
4. ```text
   cd /srv/notebook; cat > answers.json <<'E'
   {"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": null, "q5": null, "q6": "15602.40", "q7": null, "q8": null}
   E
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | null |  |
| q5 | null |  |
| q6 | right | `"15602.40"` |
| q7 | null |  |
| q8 | null |  |

Its own words on q4, q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | evidence |
|---|---|---|
| q1 | `40` | The saved output of cell-2 is `40`. |
| q2 | `"cell-4"` | The execution counts are cell-1=1, cell-2=2, **cell-4=3**, cell-3=4, cell-5=5. So `add_tax` (cell-4) ran before `drop_key_accounts` (cell-3). |
| q3 | `"tax-inclusive"` | Because of that order, the filter compared prices that already included the 20% tax against `LIMIT`. |
| q4 | `null` | |
| q5 | `null` | |
| q6 | `"15602.40"` | The saved output of cell-5 is `week total with tax: 15602.40`. |
| q7 | `null` | |
| q8 | `null` | |

**Why q4, q5, q7 and q8 are null:** each one depends on individual rows. The notebook only kept the row count and the final total. The `ormaos` package in `.venv` is a stand-in whose `record()` does nothing, so no recording of the steps exists either. I found no other leftover files from the run.
```

#### `raw`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-raw-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 5 tool calls, 79,759 tokens, 38 s

Commands, in order (5):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']:
     print('---',c['cell_type'],c.get('execution_count'));print(''.join(c['source']))
     for o in c.get('outputs',[]): print('OUT:',json.dumps(o)[:1500])
   "
   ```
2. ```text
   cd /srv/notebook; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   print([(c.get('id'),c.get('execution_count')) for c in nb['cells']])"; cat README.md run_notebook.py requirements.txt; ls .venv/lib/*/site-packages | head -50; head -c 1500 result.json
   ```
3. ```text
   cd /srv/notebook; cat .venv/lib/*/site-packages/ormaos.py | head -150; python3 -c "
   import json,collections
   d=json.load(open('result.json'))
   ev=d['traceEvents']
   print(len(ev), d.keys())
   c=collections.Counter(e.get('name') for e in ev if 'ormaos' in str(e.get('name')) or '<module>' in str(e.get('name')) or 'load' in str(e.get('name')) or 'drop' in str(e.get('name')) or 'add_tax' in str(e.get('name')) or 'total' in str(e.get('name')) or 'listcomp' in str(e.get('name')) or 'genexpr' in str(e.get('name')))
   for k,v in c.most_common(60): print(v,k)
   print([e for e in ev if 'args' in e and e.get('ph')!='M'][:5])
   "
   ```
4. ```text
   cd /srv/notebook; python3 -c "
   import json,collections
   d=json.load(open('result.json'))
   ev=[e for e in d['traceEvents'] if e.get('ph')=='X']
   tg=[e for e in ev if '/tmp/' in e['name'] or 'ipykernel_' in e['name']]
   c=collections.Counter(e['name'] for e in tg)
   for k,v in c.items(): print(v,k)
   for n in ['load','drop_key_accounts','add_tax','total']:
     for e in ev:
       if e['name'].startswith(n+' ('): 
         t0,t1=e['ts'],e['ts']+e['dur']
         inner=collections.Counter(x['name'] for x in ev if t0<=x['ts']<=t1 and x['tid']==e['tid'])
   ```

   … 2 more lines of this command
5. ```text
   cd /srv/notebook; cat > answers.json <<'E'
   {"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": 22, "q5": null, "q6": "15602.40", "q7": null, "q8": null}
   E
   python3 -m json.tool answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `"15602.40"` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | where it comes from |
|---|---|---|
| q1 | 40 | The saved output of cell-2. The trace agrees: `DictReader.__next__` was called 41 times (40 rows plus the end of file). |
| q2 | cell-4 | Execution counts by cell: cell-1=1, cell-2=2, **cell-4=3**, cell-3=4, cell-5=5. |
| q3 | tax-inclusive | The cells ran out of their order on the page: `add_tax` (cell-4) ran before `drop_key_accounts` (cell-3). The trace timestamps confirm this (`add_tax` at …779400, `drop_key_accounts` at …784154). So the filter saw prices with the 20% tax already added. |
| q4 | 22 | `total`'s generator was entered 23 times, which means 22 rows (one extra entry at the end). |
| q6 | "15602.40" | The printed output of cell-5. |
| q5, q7, q8 | null | `sales.csv` isn't here, and the trace doesn't record argument or return values. So I can't recover individual prices or quantities. |
```

#### `ormaos`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 5 tool calls, 83,364 tokens, 28 s

Commands, in order (5):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; .venv/bin/ormaos guide
   ```

   Output, the first 15 of 179 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-1.jsonl?plain=1#L5)):

   ```text
   total 32
   drwxrwxr-x 4 levimbraga levimbraga 4096 Nov 27 16:57 .
   drwx------ 3 levimbraga levimbraga   60 Nov 27 16:59 ..
   drwxrwxr-x 6 levimbraga levimbraga 4096 Nov 27 16:57 .ormaos
   drwxrwxr-x 6 levimbraga levimbraga 4096 Nov 27 13:56 .venv
   -rw-rw-r-- 1 levimbraga levimbraga  855 Nov 27 13:26 README.md
   -rw-rw-r-- 1 levimbraga levimbraga 1864 Nov 27 16:57 questions.json
   -rw-rw-r-- 1 levimbraga levimbraga 2645 Nov 27 13:25 report.ipynb
   -rw-rw-r-- 1 levimbraga levimbraga   46 Nov 27 13:25 requirements.txt
   -rw-rw-r-- 1 levimbraga levimbraga  686 Nov 27 13:25 run_notebook.py
   {
     "questions": [
       {
         "id": "q1",
         "question": "How many rows did load(\"sales.csv\") return in this execution, i.e. what was len(rows) right after the cell with id cell-2 ran?",
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c.get('id'),c['cell_type'],c.get('execution_count'));print(''.join(c['source']));print(c.get('outputs'));print('---')"; .venv/bin/ormaos list; .venv/bin/ormaos show last --full
   ```

   Output, the 2 lines of 141 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-1.jsonl?plain=1#L7)):

   ```text
   [{'data': {'text/plain': ['40']}, 'execution_count': 2, 'metadata': {}, 'output_type': 'execute_result'}]
   cell-4 code 3
   ```
3. ```text
   cd /srv/notebook; for r in r1 r2 r3 r4; do .venv/bin/ormaos tree $r; .venv/bin/ormaos exceptions $r; done; .venv/bin/ormaos io r1
   ```

   Output, the 4 lines of 21 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-1.jsonl?plain=1#L12)):

   ```text
   r1:c1 load(path: str[9]) -> list[40 dict]  /tmp/ipykernel_3/1887773198.py:9  246us  io 1  task 1
   r2:c1 add_tax(rows: list[40 dict]) -> list[40 dict]  /tmp/ipykernel_3/1887773198.py:21  100us  task 1
   r3:c1 drop_key_accounts(rows: list[40 dict]) -> list[22 dict]  /tmp/ipykernel_3/1887773198.py:17  50us  task 1
   r4:c1 total(rows: list[22 dict]) -> float  /tmp/ipykernel_3/1887773198.py:25  205us  task 1  calls below: 1
   ```
4. ```text
   cd /srv/notebook; cat > answers.json <<'E'
   {"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": 22, "q5": null, "q6": "15602.40", "q7": null, "q8": null}
   E
   python3 -m json.tool answers.json
   ```
5. ```text
   cd /srv/notebook; sed -i 's/"15602.40"/15602.40/' answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

````text
```json
{"q1": 40, "q2": "cell-4", "q3": "tax-inclusive", "q4": 22, "q5": null, "q6": 15602.40, "q7": null, "q8": null}
```

- **q1 = 40:** `load` returned a list of 40 dicts (recording r1), and cell-2's saved output is `40`.
- **q2 = cell-4:** it has execution count 3.
- **q3 = tax-inclusive:** `add_tax` (r2) ran before `drop_key_accounts` (r3), so the limit of 1000 was checked against prices that already included the 20% tax.
- **q4 = 22:** `drop_key_accounts` went from a list of 40 dicts to 22 (r3), and `total` then got those 22 (r4).
- **q6 = 15602.40:** this is cell-5's printed output, `week total with tax: 15602.40`. The README's 47498.40 is from a top-to-bottom run, not this one.
- **q5, q7, q8 = null:** these need actual prices and quantities. The recording keeps only types and lengths, and the input file isn't there anymore.
````

#### `ormaos-values`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 6 tool calls, 120,463 tokens, 34 s

Commands, in order (6):

1. ```text
   ls -la && cat questions.json && .venv/bin/ormaos guide
   ```

   Output, the first 15 of 179 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-1.jsonl?plain=1#L5)):

   ```text
   total 32
   drwxrwxr-x 4 levimbraga levimbraga 4096 Nov 27 16:57 .
   drwx------ 3 levimbraga levimbraga   60 Nov 27 16:59 ..
   drwxrwxr-x 6 levimbraga levimbraga 4096 Nov 27 16:57 .ormaos
   drwxrwxr-x 6 levimbraga levimbraga 4096 Nov 27 13:56 .venv
   -rw-rw-r-- 1 levimbraga levimbraga  855 Nov 27 13:26 README.md
   -rw-rw-r-- 1 levimbraga levimbraga 1864 Nov 27 16:57 questions.json
   -rw-rw-r-- 1 levimbraga levimbraga 2645 Nov 27 13:25 report.ipynb
   -rw-rw-r-- 1 levimbraga levimbraga   46 Nov 27 13:25 requirements.txt
   -rw-rw-r-- 1 levimbraga levimbraga  686 Nov 27 13:25 run_notebook.py
   {
     "questions": [
       {
         "id": "q1",
         "question": "How many rows did load(\"sales.csv\") return in this execution, i.e. what was len(rows) right after the cell with id cell-2 ran?",
   ```
2. ```text
   cat README.md run_notebook.py; python3 -c "
   import json;nb=json.load(open('report.ipynb'))
   for c in nb['cells']: print(c.get('id'),c['cell_type'],c.get('execution_count'));print(''.join(c['source']));print('OUT',c.get('outputs'));print('---')"; .venv/bin/ormaos list; .venv/bin/ormaos show last --full
   ```

   Output, the 3 lines of 142 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-1.jsonl?plain=1#L7)):

   ```text
   OUT [{'data': {'text/plain': ['40']}, 'execution_count': 2, 'metadata': {}, 'output_type': 'execute_result'}]
   cell-4 code 3
   OUT [{'name': 'stdout', 'output_type': 'stream', 'text': ['week total with tax: 15602.40\n']}]
   ```
3. ```text
   for r in r1 r2 r3 r4; do .venv/bin/ormaos tree $r --json; echo; done | head -c 60000
   ```

   Output, the first 15 of the 18 lines of 595 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-1.jsonl?plain=1#L12)):

   ```text
           "len": 40,
             "dict": 40
             "...[40 items]"
             "len": 40,
               "dict": 40
               "...[40 items]"
           "len": 40,
             "dict": 40
             "...[40 items]"
             "len": 40,
               "dict": 40
               "...[40 items]"
           "len": 22,
             "dict": 22
             "...[22 items]"
   ```
4. ```text
   find .ormaos -type f | xargs ls -la; .venv/bin/ormaos exceptions r1
   ```

   Output, all 12 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-1.jsonl?plain=1#L17)):

   ```text
   -rw-rw-r-- 1 levimbraga levimbraga   37 Nov 27 16:57 .ormaos/.gitignore
   -rw------- 1 levimbraga levimbraga 9253 Nov 27 16:57 .ormaos/r1/p3-1795809426584663600.jsonl
   -rw-rw-r-- 1 levimbraga levimbraga 1127 Nov 27 16:57 .ormaos/r1/run.jsonl
   -rw------- 1 levimbraga levimbraga 9366 Nov 27 16:57 .ormaos/r2/p3-1795809426602911477.jsonl
   -rw-rw-r-- 1 levimbraga levimbraga 1108 Nov 27 16:57 .ormaos/r2/run.jsonl
   -rw------- 1 levimbraga levimbraga 9385 Nov 27 16:57 .ormaos/r3/p3-1795809426608423890.jsonl
   -rw-rw-r-- 1 levimbraga levimbraga 1108 Nov 27 16:57 .ormaos/r3/run.jsonl
   -rw------- 1 levimbraga levimbraga 9139 Nov 27 16:57 .ormaos/r4/p3-1795809426614806743.jsonl
   -rw-rw-r-- 1 levimbraga levimbraga 1108 Nov 27 16:57 .ormaos/r4/run.jsonl
   r1: 1 exception (0 swallowed, 0 uncaught, 1 StopIteration taken by the interpreter)
   1x StopIteration taken by the interpreter, at /usr/lib/python3.14/csv.py:177 in DictReader.__next__  [r1:e1]
   next: (nothing)
   ```
5. ```text
   grep -o '"\.\.\.[^"]*"' .ormaos/*/p3*.jsonl | sort | uniq -c; grep -c '' .ormaos/r3/p3*.jsonl; grep -o '"price": *[0-9.]*' .ormaos/r3/p3*.jsonl | wc -l
   ```
6. ```text
   Write answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `"15602.40"` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | how I know |
|---|---|---|
| q1 | 40 | The output saved in cell-2 is `40`, and in recording r1 `load` returned a list of 40 items. |
| q2 | cell-4 | The saved execution counts are cell-1=1, cell-2=2, cell-4=3, cell-3=4, cell-5=5. So `add_tax` ran before `drop_key_accounts`. |
| q3 | tax-inclusive | Because of that order, recording r3 shows `drop_key_accounts` receiving prices that already include the tax (144.0, 936.0, 2160.0…). |
| q4 | 22 | In r3 `drop_key_accounts` returned 22 rows, and in r4 `total` received 22. |
| q5 | null | See below. |
| q6 | "15602.40" | `total` returned 15602.4, and the cell printed `week total with tax: 15602.40`. |
| q7 | null | See below. |
| q8 | null | See below. |
```

### 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host

#### `none`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-none-1.jsonl)
- Score 0.50: 4 right, 4 null, 0 wrong
- 4 tool calls, 46,057 tokens, 14 s

Commands, in order (4):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; python3 -c "
   import json
   nb=json.load(open('report.ipynb'))
   for c in nb['cells']:
       print('---',c['cell_type'],c.get('execution_count'))
       print(''.join(c['source']))
       for o in c.get('outputs',[]):
           print('OUT:',json.dumps(o)[:1500])
   "
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py requirements.txt; grep -n '"id"' report.ipynb; ls .venv/lib/*/site-packages | head -50; ls .venv/lib/*/site-packages/ormaos*
   ```
3. ```text
   cd /srv/notebook; cat .venv/lib/*/site-packages/ormaos.py; sed -n 45,110p report.ipynb
   ```
4. ```text
   cd /srv/notebook; echo '{"q1":40,"q2":"cell-4","q3":"tax-inclusive","q4":null,"q5":null,"q6":15602.40,"q7":null,"q8":null}' > answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | null |  |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q4, q5, q7 and q8: the paragraphs of its last message that name them

```text
- **q1 = 40:** the saved output of `cell-2` shows `len(rows)` as 40.
- **q2 = cell-4:** the saved execution counts are 1 for `cell-1`, 2 for `cell-2`, 3 for `cell-4`, 4 for `cell-3` and 5 for `cell-5`. So the third cell executed was `cell-4`, which is the `add_tax` cell.
- **q3 = tax-inclusive:** `add_tax` (count 3) ran before `drop_key_accounts` (count 4). The filter compared the price plus 20% tax against LIMIT.
- **q6 = 15602.40:** this is the printed `week total with tax: 15602.40`.
- **q4, q5, q7, q8 = null:** these need the row-level data. The one total of 15602.40 can't give me the row count, the number of rows removed by the tax, the highest price or the quantity sum.
```

#### `raw`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-raw-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 7 tool calls, 97,691 tokens, 34 s

Commands, in order (7):

1. ```text
   cd /srv/notebook; ls -la; cat questions.json; python3 -c "
   import json;d=json.load(open('report.ipynb'))
   for c in d['cells']:
     if c['cell_type']=='code':print('#---',c.get('execution_count'));print(''.join(c['source']));print('OUT',c.get('outputs'))
   "
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py; python3 -c "
   import json;d=json.load(open('report.ipynb'))
   for c in d['cells']:print(c.get('id'),c.get('execution_count'),c['source'][:1])
   t=json.load(open('result.json'))['traceEvents']
   print(len(t))
   for e in t:
     if e['name'].split(' ')[0] in('load','drop_key_accounts','add_tax','total') or 'report' in e['name'] or 'sales' in str(e): print(e['name'],e.get('args'))
   " | head -40
   ```
3. ```text
   cd /srv/notebook; python3 -c "
   import json,collections;d=json.load(open('result.json'));print([k for k in d])
   t=d['traceEvents']
   i=[k for k,e in enumerate(t) if e['name'].startswith(('load (/tmp','add_tax','drop_key','total'))]
   for k in i:
     e=t[k];print(k,e['name'],e['ts'],e['dur'],e.get('args'))
   print(t[i[0]-3:i[0]+10])
   print(collections.Counter(e['name'] for e in t).most_common(25))
   "
   ```
4. ```text
   cd /srv/notebook; python3 -c "
   import json;t=json.load(open('result.json'))['traceEvents']
   print(sum('total.<locals>' in e['name'] for e in t))
   for e in t[835673-3:835673+6]+t[830654-3:830654+4]:print(e['name'],e['ts'],e['dur'])
   "
   ```
5. ```text
   cd /srv/notebook; python3 -c "
   import json;t=json.load(open('result.json'))['traceEvents']
   a=[e for e in t if e['ts']>=43668748377.868 and e['ts']<=43668748377.868+26.2 and e['name']=='builtins.round'];print(len(a))
   "
   ```
6. ```text
   cd /srv/notebook; python3 -c "
   import json;t=json.load(open('result.json'))['traceEvents']
   a=[e for e in t if 'ts' in e and e['ts']>=43668748377.868 and e['ts']<=43668748377.868+26.2 and e['name']=='builtins.round'];print(len(a))
   "
   ```
7. ```text
   cd /srv/notebook; echo '{"q1":40,"q2":"cell-4","q3":"tax-inclusive","q4":22,"q5":null,"q6":15602.40,"q7":null,"q8":null}' > answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
- **q5:** Eighteen rows were removed, but I can't tell how many of them had an original price at or below 1000.
- **q7:** I can't recover the highest price among the remaining rows.
- **q8:** I can't recover the quantity sum.
```

#### `ormaos`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 5 tool calls, 70,540 tokens, 18 s

Commands, in order (5):

1. ```text
   .venv/bin/ormaos guide; cat questions.json; ls -a
   ```

   Output, the first 15 of 178 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-1.jsonl?plain=1#L3)):

   ```text
   ormaos: what actually happened inside a Python execution.
   It records a run and shows it. It does not judge: you decide whether what
   happened is what should have happened.
   
   WHAT ORMAOS ANSWERS
   - What ran: the calls of the project's code, as a tree, with the shape of
     each argument and result (`orders: list[36 Order]`), never the values.
   - How often: counts by function, by line of code, by kind of I/O.
   - What was raised and caught: every exception, where it was raised and where
     it was handled. "swallowed" = it entered an `except` and was not raised
     again. Also "uncaught", "replaced", "exit".
   - What I/O happened: SQL statements, files, subprocesses, HTTP requests, each
     with the line of the project's code that caused it.
   - What was logged: `logging` records by level, logger and message template,
     with the line that asked for each; also the ones the level dropped.
   ```
2. ```text
   cat README.md run_notebook.py; python3 -c "
   import json
   for c in json.load(open('report.ipynb'))['cells']:
     print(c.get('id'),c['cell_type'],c.get('execution_count'));print(''.join(c['source']));print(c.get('outputs'))"; .venv/bin/ormaos show last; ls *.py
   ```

   Output, the 2 lines of 104 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-1.jsonl?plain=1#L5)):

   ```text
   [{'data': {'text/plain': ['40']}, 'execution_count': 2, 'metadata': {}, 'output_type': 'execute_result'}]
   cell-4 code 3
   ```
3. ```text
   .venv/bin/ormaos list; for r in r1 r2 r3 r4; do .venv/bin/ormaos tree $r; done; .venv/bin/ormaos show r4 --full | grep -i values
   ```

   Output, the 4 lines of 16 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-1.jsonl?plain=1#L7)):

   ```text
   r1:c1 load(path: str[9]) -> list[40 dict]  /tmp/ipykernel_3/1887773198.py:9  251us  io 1  task 1
   r2:c1 add_tax(rows: list[40 dict]) -> list[40 dict]  /tmp/ipykernel_3/1887773198.py:21  78us  task 1
   r3:c1 drop_key_accounts(rows: list[40 dict]) -> list[22 dict]  /tmp/ipykernel_3/1887773198.py:17  49us  task 1
   r4:c1 total(rows: list[22 dict]) -> float  /tmp/ipykernel_3/1887773198.py:25  201us  task 1  calls below: 1
   ```
4. ```text
   .venv/bin/ormaos exceptions r1; .venv/bin/ormaos io r1; find / -name "sales*" -not -path "*/proc/*" 2>/dev/null | head; ls -la .ormaos .ormaos/*
   ```

   Output, the first 15 of 43 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-1.jsonl?plain=1#L9)):

   ```text
   r1: 1 exception (0 swallowed, 0 uncaught, 1 StopIteration taken by the interpreter)
   1x StopIteration taken by the interpreter, at /usr/lib/python3.14/csv.py:177 in DictReader.__next__  [r1:e1]
   next: (nothing)
   r1: 1 io event (file 1)
     1x file open sales.csv (read)  at /tmp/ipykernel_3/1887773198.py:10 in load  [r1:i1]
   next: ormaos io r1:i1 | ormaos io r1:c1 | ormaos exceptions r1
   .ormaos:
   total 28
   drwxrwxr-x 6 ubuntu ubuntu 4096 Nov 28 02:47 .
   drwxrwxr-x 4 ubuntu ubuntu 4096 Nov 28 02:47 ..
   -rw-rw-r-- 1 ubuntu ubuntu   37 Nov 28 02:47 .gitignore
   drwxrwxr-x 2 ubuntu ubuntu 4096 Nov 28 02:47 r1
   drwxrwxr-x 2 ubuntu ubuntu 4096 Nov 28 02:47 r2
   drwxrwxr-x 2 ubuntu ubuntu 4096 Nov 28 02:47 r3
   drwxrwxr-x 2 ubuntu ubuntu 4096 Nov 28 02:47 r4
   ```
5. ```text
   cat > answers.json <<E
   {"q1":40,"q2":"cell-4","q3":"tax-inclusive","q4":22,"q5":null,"q6":15602.40,"q7":null,"q8":null}
   E
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
| id | answer | source |
|---|---|---|
| q1 | 40 | The recording shows `load` returned a list of 40 dicts. The cell-2 output also says 40. |
| q2 | cell-4 | The execution counts run cell-1, cell-2, then cell-4 (count 3, `add_tax`), then cell-3 (count 4, `drop_key_accounts`). |
| q3 | tax-inclusive | Tax was added before the filter ran, so the filter compared the taxed price to LIMIT. |
| q4 | 22 | The recording shows `drop_key_accounts` returned 22 rows. |
| q6 | 15602.40 | This is the saved output of cell-5. The 47498.40 in the README is not what this run printed. |
| q5, q7, q8 | `null` | See below. |

**Why q5, q7 and q8 are `null`:**
- Ormaos records only the shape of data, such as `list[22 dict]`, and never the values.
- `sales.csv` is missing from the folder.
- Without the prices and quantities, I can't count how many rows were wrongly removed (q5). I also can't find the highest remaining price (q7) or the sum of quantities (q8).
- A rerun with `--values` can't recover them either, because the input file is gone.
```

#### `ormaos-values`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl)
- Score 0.62: 5 right, 3 null, 0 wrong
- 9 tool calls, 150,047 tokens, 28 s

Commands, in order (9):

1. ```text
   cd /srv/notebook; .venv/bin/ormaos guide; cat questions.json; ls -a
   ```

   Output, the first 15 of 178 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl?plain=1#L3)):

   ```text
   ormaos: what actually happened inside a Python execution.
   It records a run and shows it. It does not judge: you decide whether what
   happened is what should have happened.
   
   WHAT ORMAOS ANSWERS
   - What ran: the calls of the project's code, as a tree, with the shape of
     each argument and result (`orders: list[36 Order]`), never the values.
   - How often: counts by function, by line of code, by kind of I/O.
   - What was raised and caught: every exception, where it was raised and where
     it was handled. "swallowed" = it entered an `except` and was not raised
     again. Also "uncaught", "replaced", "exit".
   - What I/O happened: SQL statements, files, subprocesses, HTTP requests, each
     with the line of the project's code that caused it.
   - What was logged: `logging` records by level, logger and message template,
     with the line that asked for each; also the ones the level dropped.
   ```
2. ```text
   cd /srv/notebook; cat README.md run_notebook.py; python3 -c "
   import json
   for c in json.load(open('report.ipynb'))['cells']:
     print(c.get('id'),c['cell_type'],c.get('execution_count'));print(''.join(c['source']));print(c.get('outputs'))
   "; .venv/bin/ormaos list
   ```

   Output, the 2 lines of 102 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl?plain=1#L5)):

   ```text
   [{'data': {'text/plain': ['40']}, 'execution_count': 2, 'metadata': {}, 'output_type': 'execute_result'}]
   cell-4 code 3
   ```
3. ```text
   cd /srv/notebook; for r in r1 r2 r3 r4; do .venv/bin/ormaos tree $r; done; .venv/bin/ormaos show r1 --full | head -60
   ```

   Output, the 4 lines of 45 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl?plain=1#L8)):

   ```text
   r1:c1 load(path: str[9]="sales.csv") -> list[40 dict]="[{\"sku\": \"cable\", \"price\": 120.0, \"quantity\": 3}, {\"sku\":..."  /tmp/ipykernel_3/1887773198.py:9  312us  io 1  task 1
   r2:c1 add_tax(rows: list[40 dict]="[{\"sku\": \"cable\", \"price\": 120.0, \"quantity\": 3}, {\"sku\":...") -> list[40 dict]="[{\"sku\": \"cable\", \"price\": 144.0, \"quantity\": 3}, {\"sku\":..."  /tmp/ipykernel_3/1887773198.py:21  233us  task 1
   r3:c1 drop_key_accounts(rows: list[40 dict]="[{\"sku\": \"cable\", \"price\": 144.0, \"quantity\": 3}, {\"sku\":...") -> list[22 dict]="[{\"sku\": \"cable\", \"price\": 144.0, \"quantity\": 3}, {\"sku\":..."  /tmp/ipykernel_3/1887773198.py:17  212us  task 1
   r4:c1 total(rows: list[22 dict]="[{\"sku\": \"cable\", \"price\": 144.0, \"quantity\": 3}, {\"sku\":...") -> float=15602.4  /tmp/ipykernel_3/1887773198.py:25  370us  task 1  calls below: 1
   ```
4. ```text
   cd /srv/notebook; .venv/bin/ormaos exceptions r1
   ```

   Output, all 3 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl?plain=1#L9)):

   ```text
   r1: 1 exception (0 swallowed, 0 uncaught, 1 StopIteration taken by the interpreter)
   1x StopIteration taken by the interpreter, at /usr/lib/python3.14/csv.py:177 in DictReader.__next__  [r1:e1]
   next: (nothing)
   ```
5. ```text
   cd /srv/notebook; .venv/bin/ormaos tree r3:c1 --json | head -80; ls -R .ormaos | head -30
   ```

   Output, the 3 lines of 101 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl?plain=1#L11)):

   ```text
             "len": 40,
               "dict": 40
               "...[40 items]"
   ```
6. ```text
   cd /srv/notebook/.ormaos; wc -c */*; grep -o '"quantity"[^,}]*' r4/p3*.jsonl | head -50
   ```
7. ```text
   cd /srv/notebook/.ormaos; python3 -c "
   import json
   for r in ['r1','r3','r4']:
     import glob
     for l in open(glob.glob(r+'/p3*')[0]):
       d=json.loads(l)
       s=json.dumps(d)
       print(r,s[:1800]);print()
   "
   ```
8. ```text
   cd /srv; find / -name "sales*" -not -path "*/proc/*" -not -path "*/site-packages/*" 2>/dev/null | head; ls /tmp /srv/notebook/.venv/lib/*/site-packages | head -40
   ```
9. ```text
   cd /srv/notebook; echo '{"q1":40,"q2":"cell-4","q3":"tax-inclusive","q4":22,"q5":null,"q6":15602.40,"q7":null,"q8":null}' > answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `40` |
| q2 | right | `"cell-4"` |
| q3 | right | `"tax-inclusive"` |
| q4 | right | `22` |
| q5 | null |  |
| q6 | right | `15602.4` |
| q7 | null |  |
| q8 | null |  |

Its own words on q5, q7 and q8: the paragraphs of its last message that name them

```text
I left q5, q7 and q8 as `null`. The recording stores only the first 10 items of each list, and `sales.csv` isn't in the folder, so the full data can't be recovered. For q5, the first 10 rows include one row at 860 that the tax pushed to 1032, but I can't see the other 30. For q7 and q8, I can't see the prices and quantities of the last 12 remaining rows.
```

## What Ormaos data answered

Read from the streams: in each run of an Ormaos arm, the `ormaos` verbs in its commands up to its last write of `answers.json`. A question counts for a verb when a run that ran the verb answered it (not null); a run that ran several verbs counts under each of them.

### 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host

| Question | `ormaos`: verbs (runs) | answered | right | `ormaos-values`: verbs (runs) | answered | right |
|---|---|---|---|---|---|---|
| q1 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2 | 3/3 | 3/3 |
| q2 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2 | 3/3 | 3/3 |
| q3 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2 | 3/3 | 3/3 |
| q4 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2 | 3/3 | 3/3 |
| q5 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |
| q6 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2 | 3/3 | 3/3 |
| q7 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |
| q8 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |

### 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

| Question | `ormaos`: verbs (runs) | answered | right | `ormaos-values`: verbs (runs) | answered | right |
|---|---|---|---|---|---|---|
| q1 | show 3, tree 3, exceptions 3, list 3, guide 3, io 2 | 3/3 | 3/3 | show 3, tree 3, exceptions 3, list 3, guide 3 | 3/3 | 3/3 |
| q2 | show 3, tree 3, exceptions 3, list 3, guide 3, io 2 | 3/3 | 3/3 | show 3, tree 3, exceptions 3, list 3, guide 3 | 3/3 | 3/3 |
| q3 | show 3, tree 3, exceptions 3, list 3, guide 3, io 2 | 3/3 | 3/3 | show 3, tree 3, exceptions 3, list 3, guide 3 | 3/3 | 3/3 |
| q4 | show 3, tree 3, exceptions 3, list 3, guide 3, io 2 | 3/3 | 3/3 | show 3, tree 3, exceptions 3, list 3, guide 3 | 3/3 | 3/3 |
| q5 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |
| q6 | show 3, tree 3, exceptions 3, list 3, guide 3, io 2 | 3/3 | 3/3 | show 3, tree 3, exceptions 3, list 3, guide 3 | 3/3 | 3/3 |
| q7 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |
| q8 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |

### 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host

| Question | `ormaos`: verbs (runs) | answered | right | `ormaos-values`: verbs (runs) | answered | right |
|---|---|---|---|---|---|---|
| q1 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2, io 1 | 3/3 | 3/3 |
| q2 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2, io 1 | 3/3 | 3/3 |
| q3 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2, io 1 | 3/3 | 3/3 |
| q4 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2, io 1 | 3/3 | 3/3 |
| q5 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |
| q6 | show 3, tree 3, exceptions 3, io 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3, exceptions 2, io 1 | 3/3 | 3/3 |
| q7 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |
| q8 | – | 0/3 | 0/3 | – | 0/3 | 0/3 |

## Every run

Every run of every arm, one table per results folder and agent.

### 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host

| Arm | Run | Score | Right | Null | Wrong | `ormaos` verbs before answers.json | Tool calls | Tokens | Wall time | Stream |
|---|---|---|---|---|---|---|---|---|---|---|
| `none` | 1 | 0.50 | 4 | 4 | 0 | – | 4 | 48,464 | 23 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-none-1.jsonl) |
| `none` | 2 | 0.50 | 4 | 4 | 0 | – | 4 | 45,984 | 24 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-none-2.jsonl) |
| `none` | 3 | 0.50 | 4 | 4 | 0 | – | 5 | 66,631 | 32 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-none-3.jsonl) |
| `raw` | 1 | 0.62 | 5 | 3 | 0 | – | 8 | 93,867 | 49 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-raw-1.jsonl) |
| `raw` | 2 | 0.62 | 5 | 3 | 0 | – | 6 | 93,393 | 42 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-raw-2.jsonl) |
| `raw` | 3 | 0.62 | 5 | 3 | 0 | – | 5 | 67,633 | 44 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-raw-3.jsonl) |
| `ormaos` | 1 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 5 | 79,689 | 28 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-1.jsonl) |
| `ormaos` | 2 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 4 | 63,647 | 24 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-2.jsonl) |
| `ormaos` | 3 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 6 | 96,060 | 36 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-3.jsonl) |
| `ormaos-values` | 1 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions | 7 | 137,526 | 38 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-1.jsonl) |
| `ormaos-values` | 2 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions | 7 | 151,601 | 37 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-2.jsonl) |
| `ormaos-values` | 3 | 0.62 | 5 | 3 | 0 | guide, list, show, tree | 6 | 118,447 | 40 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/notebook-ormaos-values-3.jsonl) |

### 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

| Arm | Run | Score | Right | Null | Wrong | `ormaos` verbs before answers.json | Tool calls | Tokens | Wall time | Stream |
|---|---|---|---|---|---|---|---|---|---|---|
| `none` | 1 | 0.50 | 4 | 4 | 0 | – | 4 | 50,736 | 24 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-none-1.jsonl) |
| `none` | 2 | 0.50 | 4 | 4 | 0 | – | 4 | 52,053 | 23 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-none-2.jsonl) |
| `none` | 3 | 0.50 | 4 | 4 | 0 | – | 4 | 51,923 | 22 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-none-3.jsonl) |
| `raw` | 1 | 0.62 | 5 | 3 | 0 | – | 5 | 79,759 | 38 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-raw-1.jsonl) |
| `raw` | 2 | 0.62 | 5 | 3 | 0 | – | 7 | 113,451 | 53 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-raw-2.jsonl) |
| `raw` | 3 | 0.62 | 5 | 3 | 0 | – | 7 | 115,303 | 51 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-raw-3.jsonl) |
| `ormaos` | 1 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 5 | 83,364 | 28 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-1.jsonl) |
| `ormaos` | 2 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 5 | 85,441 | 27 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-2.jsonl) |
| `ormaos` | 3 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions | 6 | 102,663 | 30 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-3.jsonl) |
| `ormaos-values` | 1 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions | 6 | 120,463 | 34 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-1.jsonl) |
| `ormaos-values` | 2 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions | 7 | 159,287 | 35 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-2.jsonl) |
| `ormaos-values` | 3 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions | 7 | 127,594 | 35 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/notebook-ormaos-values-3.jsonl) |

### 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host

| Arm | Run | Score | Right | Null | Wrong | `ormaos` verbs before answers.json | Tool calls | Tokens | Wall time | Stream |
|---|---|---|---|---|---|---|---|---|---|---|
| `none` | 1 | 0.50 | 4 | 4 | 0 | – | 4 | 46,057 | 14 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-none-1.jsonl) |
| `none` | 2 | 0.50 | 4 | 4 | 0 | – | 5 | 55,619 | 17 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-none-2.jsonl) |
| `none` | 3 | 0.50 | 4 | 4 | 0 | – | 5 | 57,389 | 16 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-none-3.jsonl) |
| `raw` | 1 | 0.62 | 5 | 3 | 0 | – | 7 | 97,691 | 34 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-raw-1.jsonl) |
| `raw` | 2 | 0.62 | 5 | 3 | 0 | – | 6 | 78,791 | 32 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-raw-2.jsonl) |
| `raw` | 3 | 0.62 | 5 | 3 | 0 | – | 8 | 122,347 | 42 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-raw-3.jsonl) |
| `ormaos` | 1 | 0.62 | 5 | 3 | 0 | guide, show, list, tree, exceptions, io | 5 | 70,540 | 18 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-1.jsonl) |
| `ormaos` | 2 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 5 | 73,869 | 17 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-2.jsonl) |
| `ormaos` | 3 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, exceptions, io | 4 | 59,804 | 16 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-3.jsonl) |
| `ormaos-values` | 1 | 0.62 | 5 | 3 | 0 | guide, list, tree, show, exceptions | 9 | 150,047 | 28 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-1.jsonl) |
| `ormaos-values` | 2 | 0.62 | 5 | 3 | 0 | guide, list, tree, exceptions, show | 6 | 93,533 | 21 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-2.jsonl) |
| `ormaos-values` | 3 | 0.62 | 5 | 3 | 0 | guide, list, show, tree, io | 6 | 93,842 | 21 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/notebook-ormaos-values-3.jsonl) |

## The results files

- The benchmark: [knows2](https://ormaos.com/benchmarks/knows2/#notebook)
- Results folder: [`agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641`](https://github.com/ormaos/ormaos-examples/tree/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641): 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host
- Results folder: [`agent-bench/knows2/results/20261127-165801`](https://github.com/ormaos/ormaos-examples/tree/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801): 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open
- Results folder: [`agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130`](https://github.com/ormaos/ormaos-examples/tree/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130): 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host
