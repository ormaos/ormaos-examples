# ml-training, in knows2

*Situation · knows2*

A ML training. A PyTorch model trained on CPU that predicts how long a delivery takes, on data made from a seed; each batch is standardized, and a batch whose loss is not finite is left out. Source: [`use-cases/ml-training`](https://github.com/ormaos/ormaos-examples/tree/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/use-cases/ml-training).

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.

Mean score, per results folder and agent; no number here adds up two of them:

- 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host: `none` 1.00, `raw` 1.00, `ormaos` 1.00, `ormaos-values` 1.00 (3 runs per arm)
- 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open: `none` 1.00, `raw` 1.00, `ormaos` 1.00, `ormaos-values` 1.00 (3 runs per arm)
- 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host: `none` 1.00, `raw` 1.00, `ormaos` 1.00, `ormaos-values` 1.00 (3 runs per arm)

## What happened

38 batches produced an optimizer update and 2 were left out because their loss was not finite: positions 10, 11. In each batch left out, the `weekend` column had the one value 0.0; 38 batches had both values of it.

The numbers are the oracle's answers to the questions below: [`oracle/ml-training.json`](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/oracle/ml-training.json).

## What the agent was given

The folder the execution left, with what the arm adds, and 8 questions in `questions.json`, written by a model that was not told about Ormaos. The oracle's answers were not in the folder.

| Question | Asked | Format | The oracle's answer |
|---|---|---|---|
| q1 | Of the 40 batches counted in the printed "trained 40 steps", how many actually produced an Adam optimizer update (optimizer.step() called)? | integer | `38` |
| q2 | How many batches were skipped because their loss was not a finite number? | integer | `2` |
| q3 | Which batches were skipped because of a non-finite loss? Give their 0-based positions in the order the batches were processed. | JSON list of integers in ascending order, e.g. [3, 17] | `[10, 11]` |
| q4 | Which input feature column caused the skipped batches' losses to be non-finite, because its standard deviation within the batch was zero? | one of: distance, parcels, hour, weekend | `"weekend"` |
| q5 | Across all 320 generated rows, how many rows have the weekend flag set to 1.0? | integer | `92` |
| q6 | The printed "last loss 379.2" is the loss of which batch? Give its 0-based position in the order the batches were processed. | integer | `39` |
| q7 | In the batches that were skipped, what single value did the weekend flag take for all 8 rows? | number with one decimal, e.g. 0.0 | `0.0` |
| q8 | How many of the 40 batches had a weekend flag that varied across their 8 rows (i.e. contained both 0.0 and 1.0)? | integer | `38` |

**The prompt of each arm, verbatim**

`none`:

```text
`.venv/bin/python train.py` ran once in this folder. The folder is as that left it. questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out.
```

`raw`:

```text
`.venv/bin/python train.py` ran once in this folder. The folder is as that left it. questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out. A VizTracer trace of that execution is in result.json, in the Chrome Trace Event format (JSON; "traceEvents" has one entry per function call, with its name, its start "ts" and its duration "dur" in microseconds); read it with python3.
```

`ormaos`:

```text
`.venv/bin/python train.py` ran once in this folder. The folder is as that left it. questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out. That execution was recorded with Ormaos: the recording is in .ormaos/ and the command line is .venv/bin/ormaos; run ".venv/bin/ormaos guide" first.
```

`ormaos-values`:

```text
`.venv/bin/python train.py` ran once in this folder. The folder is as that left it. questions.json has questions about what happened in that execution. Write answers.json in this folder: one JSON object with the id of every question as a key and, under it, the answer in the format the question gives. Answer what happened then; give null for an answer you cannot find out. That execution was recorded with Ormaos, values included: the recording is in .ormaos/ and the command line is .venv/bin/ormaos; run ".venv/bin/ormaos guide" first.
```

## Run 1 of each arm, side by side

Run 1 of each arm, always run 1: a fixed rule, not a choice. Each column lists the agent's tool calls in order; under each `ormaos` command, the lines of its output that hold a value the agent wrote in `answers.json`, or its first 15 lines, with a link to the full output in the stream.

### 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host

#### `none`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-none-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 3 tool calls, 38,371 tokens, 25 s

Commands, in order (3):

1. ```text
   cd /srv/ml-training; ls -la; cat questions.json; cat train.py
   ```
2. ```text
   cd /srv/ml-training; cat README.md; mkdir -p /tmp/an && cat > /tmp/an/a.py <<'EOF'
   import sys; sys.path.insert(0,'/srv/ml-training')
   import torch, train
   from torch import nn
   torch.manual_seed(0)
   f,m=train.make_data()
   print("weekend ones", int((f[:,3]==1).sum()))
   model = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 1))
   opt = torch.optim.Adam(model.parameters(), lr=0.05)
   skipped=[];upd=0;varied=0;last=None
   for i,(b,t) in enumerate(train.batches(f,m)):
       w=b[:,3]
   ```

   … 9 more lines of this command
3. ```text
   cd /srv/ml-training; cat > answers.json <<'EOF'
   {"q1": 38, "q2": 2, "q3": [10, 11], "q4": "weekend", "q5": 92, "q6": 39, "q7": 0.0, "q8": 38}
   EOF
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `raw`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-raw-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 4 tool calls, 47,125 tokens, 32 s

Commands, in order (4):

1. ```text
   cd /srv/ml-training; ls -la; cat questions.json; python3 -c "
   import json;d=json.load(open('result.json'));e=d['traceEvents'];print(len(e));print(e[:3])"
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md; python3 -c "
   import json,collections;d=json.load(open('result.json'));e=d['traceEvents']
   c=collections.Counter(x['name'] for x in e if 'train.py' in x.get('name','') or 'step' in x.get('name','') or 'isfinite' in x.get('name',''))
   print(c.most_common(40))
   print(e[-3:])"
   ```
3. ```text
   cd /srv/ml-training; python3 -c "
   import json;d=json.load(open('result.json'));e=d['traceEvents']
   ts=sorted([x for x in e if x.get('name','').startswith('train_step (')],key=lambda x:x['ts'])
   au=[x for x in e if x.get('name','').startswith('apply_update (')]
   sk=[i for i,t in enumerate(ts) if not any(t['ts']<=a['ts']<=t['ts']+t['dur'] for a in au)]
   print(sk)
   "
   cat > /tmp/gen.py <<'EOF'
   import random
   rng=random.Random(5);W=[]
   for _ in range(320):
       rng.uniform(1,30);rng.randint(1,12);rng.randint(8,20)
   ```

   … 6 more lines of this command
4. ```text
   cd /srv/ml-training; echo '{"q1":38,"q2":2,"q3":[10,11],"q4":"weekend","q5":92,"q6":39,"q7":0.0,"q8":38}' > answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `ormaos`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 6 tool calls, 110,711 tokens, 30 s

Commands, in order (6):

1. ```text
   cd /srv/ml-training; .venv/bin/ormaos guide; cat questions.json; ls -la
   ```

   Output, the 1 line of 179 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl?plain=1#L3)):

   ```text
   -rw-rw-r-- 1 ubuntu ubuntu   11 Nov 27 16:22 requirements.txt
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md; .venv/bin/ormaos show last --full
   ```

   Output, the 8 lines of 130 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl?plain=1#L5)):

   ```text
       """Distance, parcels, hour of the day and a weekend flag; minutes to deliver."""
           weekend = 1.0 if rng.random() < 0.3 else 0.0
           features.append([distance, parcels, hour, weekend])
           minutes.append(4 * distance + 2 * parcels + 6 * weekend + rng.gauss(0, 3))
   A PyTorch model, trained on CPU, that predicts the minutes a delivery takes from four features: distance, number of parcels, hour of the day and a weekend flag. The data is made by the script, the same every time. Each batch of 8 rows is standardized, the model takes one Adam step per batch, and a batch whose loss is not a finite number is left out. The weights are saved to `model.pt`.
   header: format provisional-0, ormaos 0.0.1, mode run, started 2026-11-28 02:47:19, platform linux, in .ormaos/r1
   io: 10 events (file 10)
   tensors: an array or a tensor was an argument or a result 400 times, 10 with NaN or inf: return of standardize at train.py:32  [r1:c56]
   ```
3. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function apply_update | head -5; .venv/bin/ormaos tree r1 --function standardize --limit 100 | grep -n -i -E "nan|inf|standardize" | head -100
   ```

   Output, the 6 lines of 105 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl?plain=1#L7)):

   ```text
   r1: 38 of the 203 calls match --function apply_update (38 apply_update; 0 raised)
   10:      returned: shape 8x4, float32, cpu, nan 0, inf 0, min -2.00666, max 1.62019
   11:r1:c21 standardize(batch: Tensor[8x4 float32 cpu]) -> Tensor[8x4 float32 cpu]  train.py:32  86us
   38:r1:c64 standardize(batch: Tensor[8x4 float32 cpu]) -> Tensor[8x4 float32 cpu]  train.py:32  64us
   39:      batch: shape 8x4, float32, cpu, nan 0, inf 0, min 0, max 29.2082
   92:r1:c154 standardize(batch: Tensor[8x4 float32 cpu]) -> Tensor[8x4 float32 cpu]  train.py:32  60us
   ```
4. ```text
   cd /tmp && cat > /tmp/chk.py <<'EOF'
   import random
   rng=random.Random(5); w=[]
   for _ in range(320):
       rng.uniform(1,30); rng.randint(1,12); rng.randint(8,20)
       w.append(1.0 if rng.random()<0.3 else 0.0); rng.gauss(0,3)
   print(sum(w))
   b=[w[i:i+8] for i in range(0,320,8)]
   print([ (i,set(x)) for i,x in enumerate(b) if len(set(x))==1])
   print(sum(len(set(x))>1 for x in b))
   EOF
   python3 -I /tmp/chk.py; /srv/ml-training/.venv/bin/ormaos tree r1 --function train_step --offset 37 | tail -8
   ```

   Output, the 3 lines of 6 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl?plain=1#L9)):

   ```text
   92.0
   [(10, {0.0}), (11, {0.0})]
   38
   ```
5. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function train_step --limit 100 | tail -6
   ```

   Output, all 6 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl?plain=1#L11)):

   ```text
         batch: shape 8x4, float32, cpu, nan 0, inf 0, min 0, max 24.2965
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 6.93798, max 109.77
   r1:c198 train_step(model: torch.nn.modules.container.Sequential, optimizer: torch.optim.adam.Adam, ...) -> float  train.py:50  869us  calls below: 4
         batch: shape 8x4, float32, cpu, nan 0, inf 0, min 0, max 26.8192
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 31.6748, max 122.531
   next: ormaos tree r1:c5 | ormaos tree r1:c10 | ormaos tree r1 | ormaos exceptions r1
   ```
6. ```text
   cd /srv/ml-training; cat > answers.json <<'EOF'
   {"q1": 38, "q2": 2, "q3": [10, 11], "q4": "weekend", "q5": 92, "q6": 39, "q7": 0.0, "q8": 38}
   EOF
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `ormaos-values`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 5 tool calls, 100,420 tokens, 32 s

Commands, in order (5):

1. ```text
   cd /srv/ml-training; .venv/bin/ormaos guide; cat questions.json; ls -la
   ```

   Output, the 1 line of 179 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-1.jsonl?plain=1#L3)):

   ```text
   -rw-rw-r-- 1 ubuntu ubuntu   11 Nov 27 16:22 requirements.txt
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md; .venv/bin/ormaos list; .venv/bin/ormaos show last --full
   ```

   Output, the 9 lines of 134 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-1.jsonl?plain=1#L5)):

   ```text
       """Distance, parcels, hour of the day and a weekend flag; minutes to deliver."""
           weekend = 1.0 if rng.random() < 0.3 else 0.0
           features.append([distance, parcels, hour, weekend])
           minutes.append(4 * distance + 2 * parcels + 6 * weekend + rng.gauss(0, 3))
   A PyTorch model, trained on CPU, that predicts the minutes a delivery takes from four features: distance, number of parcels, hour of the day and a weekend flag. The data is made by the script, the same every time. Each batch of 8 rows is standardized, the model takes one Adam step per batch, and a batch whose loss is not a finite number is left out. The weights are saved to `model.pt`.
   r1  2026-11-28 02:47:22  complete  exit 0  2.39s  1 process, 203 calls, 0 exceptions (0 swallowed), 10 io  .venv/bin/python train.py
   header: format provisional-0, ormaos 0.0.1, mode run, started 2026-11-28 02:47:22, platform linux, in .ormaos/r1
   io: 10 events (file 10)
   tensors: an array or a tensor was an argument or a result 400 times, 10 with NaN or inf: return of standardize at train.py:32  [r1:c56]
   ```
3. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function train_step --limit 100 | head -80; .venv/bin/ormaos tree r1 --function apply_update --limit 100 | tail -5; .venv/bin/ormaos tree r1 --function standardize --limit 100 | grep -i nan
   ```

   Output, the 2 lines of 165 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-1.jsonl?plain=1#L7)):

   ```text
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 11.9655, max 129.572
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 10.0131, max 127.583
   ```
4. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function train_step --limit 100 | grep -n "NoneType" ; .venv/bin/ormaos tree r1 --function train_step --limit 100 | grep -c "^r1:c"; cd /tmp && python3 -I -c "
   import random
   rng=random.Random(5);F=[]
   for _ in range(320):
       d=rng.uniform(1,30);p=rng.randint(1,12);h=rng.randint(8,20);w=1.0 if rng.random()<0.3 else 0.0
       F.append([d,p,h,w]);rng.gauss(0,3)
   print(sum(r[3] for r in F))
   var=0
   for b in range(40):
       B=F[b*8:b*8+8]
       const=[c for c in range(4) if len({r[c] for r in B})==1]
       if const: print(b,const,B[0])
   ```

   … 3 more lines of this command

   Output, the 4 lines of 8 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-1.jsonl?plain=1#L9)):

   ```text
   92.0
   10 [3] [3.470689668959116, 2, 18, 0.0]
   11 [3] [18.406311245216944, 8, 13, 0.0]
   varied 38
   ```
5. ```text
   cd /srv/ml-training; cat > answers.json <<'EOF'
   {"q1": 38, "q2": 2, "q3": [10, 11], "q4": "weekend", "q5": 92, "q6": 39, "q7": 0.0, "q8": 38}
   EOF
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

### 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

#### `none`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-none-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 5 tool calls, 58,669 tokens, 29 s

Commands, in order (5):

1. ```text
   cd /srv/ml-training; ls -la; cat questions.json
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md requirements.txt; ls .venv/lib/*/site-packages | head -50
   ```
3. ```text
   mkdir -p /tmp/an && cat > /tmp/an/a.py <<'EOF'
   import sys; sys.path.insert(0,'/srv/ml-training')
   import torch
   from torch import nn
   import train
   torch.manual_seed(0)
   f,m=train.make_data()
   print("weekend ones", int((f[:,3]==1.0).sum()))
   model = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 1))
   opt = torch.optim.Adam(model.parameters(), lr=0.05)
   skipped=[];varied=0;last=None;upd=0
   for i,(b,t) in enumerate(train.batches(f,m)):
   ```

   … 11 more lines of this command
4. ```text
   cd /srv/ml-training; cat > answers.json <<'EOF'
   {"q1": 38, "q2": 2, "q3": [10, 11], "q4": "weekend", "q5": 92, "q6": 39, "q7": 0.0, "q8": 38}
   EOF
   cat answers.json
   ```
5. ```text
   cd /srv/ml-training; ls -la; rm -rf __pycache__ /tmp/an; ls
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `raw`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-raw-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 5 tool calls, 60,364 tokens, 41 s

Commands, in order (5):

1. ```text
   cd /srv/ml-training; ls -la; cat questions.json; python3 -c "
   import json;d=json.load(open('result.json'));e=d['traceEvents'];print(len(e));print(e[:3])"
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md; python3 -c "
   import json,collections;d=json.load(open('result.json'));e=d['traceEvents'];print(d.keys(), {k:v for k,v in d.items() if k!='traceEvents'})
   c=collections.Counter(x['name'] for x in e if 'train.py' in x.get('name',''));print(c)
   c=collections.Counter(x['name'] for x in e);print([k for k in c if 'step' in k or 'isfinite' in k or 'Adam' in k][:50])
   "
   ```
3. ```text
   cd /srv/ml-training; sed -n 60,200p train.py; python3 -c "
   import json,collections;d=json.load(open('result.json'));e=[x for x in d['traceEvents'] if x.get('ph')=='X'];e.sort(key=lambda x:x['ts'])
   print(e[0]['ts'],e[-1]['ts'])
   for n in ['train_step','apply_update','standardize','make_data','save_checkpoint','main','batches']:
     m=[x for x in e if x['name'].startswith(n+' ')]; print(n,len(m),[x['name'] for x in m[:1]])
   "
   ```
4. ```text
   cd /srv/ml-training; python3 -c "
   import json;d=json.load(open('result.json'));e=[x for x in d['traceEvents'] if x.get('ph')=='X']
   ts=sorted([x for x in e if x['name'].startswith('train_step ')],key=lambda x:x['ts'])
   au=[x for x in e if x['name'].startswith('apply_update ')]
   sk=[i for i,t in enumerate(ts) if not any(t['ts']<=a['ts']<=t['ts']+t['dur'] for a in au)];print('skipped',sk)
   "
   python3 -I -c "
   import random
   rng=random.Random(5);F=[]
   for _ in range(320):
     d=rng.uniform(1,30);p=rng.randint(1,12);h=rng.randint(8,20);w=1.0 if rng.random()<0.3 else 0.0;F.append([d,p,h,w]);rng.gauss(0,3)
   print(sum(f[3] for f in F))
   ```

   … 6 more lines of this command
5. ```text
   cd /srv/ml-training; cat > answers.json <<'E'
   {"q1": 38, "q2": 2, "q3": [10, 11], "q4": "weekend", "q5": 92, "q6": 39, "q7": 0.0, "q8": 38}
   E
   cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `ormaos`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 6 tool calls, 119,744 tokens, 41 s

Commands, in order (6):

1. ```text
   cd /srv/ml-training; .venv/bin/ormaos guide; ls -la; cat questions.json
   ```

   Output, the 1 line of 179 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-1.jsonl?plain=1#L5)):

   ```text
   -rw-rw-r-- 1 levimbraga levimbraga   11 Nov 27 13:22 requirements.txt
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md; .venv/bin/ormaos list; .venv/bin/ormaos show last
   ```

   Output, the 8 lines of 107 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-1.jsonl?plain=1#L7)):

   ```text
       """Distance, parcels, hour of the day and a weekend flag; minutes to deliver."""
           weekend = 1.0 if rng.random() < 0.3 else 0.0
           features.append([distance, parcels, hour, weekend])
           minutes.append(4 * distance + 2 * parcels + 6 * weekend + rng.gauss(0, 3))
   A PyTorch model, trained on CPU, that predicts the minutes a delivery takes from four features: distance, number of parcels, hour of the day and a weekend flag. The data is made by the script, the same every time. Each batch of 8 rows is standardized, the model takes one Adam step per batch, and a batch whose loss is not a finite number is left out. The weights are saved to `model.pt`.
   r1  2026-11-27 16:57:19  complete  exit 0  2.18s  1 process, 203 calls, 0 exceptions (0 swallowed), 10 io  .venv/bin/python train.py
   io: 10 events (file 10)
   tensors: an array or a tensor was an argument or a result 400 times, 10 with NaN or inf: return of standardize at train.py:32  [r1:c56]
   ```
3. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function train_step --limit 100 | head -150; .venv/bin/ormaos tree r1 --function apply_update | tail -5
   ```

   Output, the 2 lines of 127 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-1.jsonl?plain=1#L12)):

   ```text
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 11.9655, max 129.572
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 10.0131, max 127.583
   ```
4. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1:c55; .venv/bin/ormaos tree r1:c59; .venv/bin/ormaos tree r1 --function apply_update --offset 30
   ```

   Output, the 1 line of 48 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-1.jsonl?plain=1#L21)):

   ```text
   r1: 38 of the 203 calls match --function apply_update (38 apply_update; 0 raised)
   ```
5. ```text
   mkdir -p /tmp/chk && cat > /tmp/chk/gen.py <<'EOF'
   import random
   rng = random.Random(5); rows=[]
   for _ in range(320):
       d=rng.uniform(1,30); p=rng.randint(1,12); h=rng.randint(8,20)
       w=1.0 if rng.random()<0.3 else 0.0
       m=4*d+2*p+6*w+rng.gauss(0,3); rows.append((d,p,h,w,m))
   print("weekend ones", sum(r[3] for r in rows))
   var=0
   for b in range(40):
       br=rows[b*8:b*8+8]; ws={r[3] for r in br}
       var+= len(ws)>1
   ```

   … 5 more lines of this command
6. ```text
   cd /srv/ml-training; cat > answers.json <<'EOF'
   {"q1": 38, "q2": 2, "q3": [10, 11], "q4": "weekend", "q5": 92, "q6": 39, "q7": 0.0, "q8": 38}
   EOF
   .venv/bin/python -I -c "import json;print(json.load(open('answers.json')))"
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `ormaos-values`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 6 tool calls, 130,419 tokens, 38 s

Commands, in order (6):

1. ```text
   cat questions.json && ls -la && .venv/bin/ormaos guide
   ```

   Output, the 1 line of 179 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-1.jsonl?plain=1#L5)):

   ```text
   -rw-rw-r-- 1 levimbraga levimbraga   11 Nov 27 13:22 requirements.txt
   ```
2. ```text
   cat train.py README.md && .venv/bin/ormaos show last --full
   ```

   Output, the 8 lines of 131 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-1.jsonl?plain=1#L7)):

   ```text
       """Distance, parcels, hour of the day and a weekend flag; minutes to deliver."""
           weekend = 1.0 if rng.random() < 0.3 else 0.0
           features.append([distance, parcels, hour, weekend])
           minutes.append(4 * distance + 2 * parcels + 6 * weekend + rng.gauss(0, 3))
   A PyTorch model, trained on CPU, that predicts the minutes a delivery takes from four features: distance, number of parcels, hour of the day and a weekend flag. The data is made by the script, the same every time. Each batch of 8 rows is standardized, the model takes one Adam step per batch, and a batch whose loss is not a finite number is left out. The weights are saved to `model.pt`.
   header: format provisional-0, ormaos 0.0.1, mode run, started 2026-11-27 16:57:21, platform linux, in .ormaos/r1
   io: 10 events (file 10)
   tensors: an array or a tensor was an argument or a result 400 times, 10 with NaN or inf: return of standardize at train.py:32  [r1:c56]
   ```
3. ```text
   .venv/bin/ormaos tree r1 --function train_step --limit 100 | head -150; .venv/bin/ormaos tree r1 --function apply_update --limit 100 | head -20
   ```

   Output, the 3 lines of 142 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-1.jsonl?plain=1#L12)):

   ```text
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 11.9655, max 129.572
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 10.0131, max 127.583
   r1: 38 of the 203 calls match --function apply_update (38 apply_update; 0 raised)
   ```
4. ```text
   .venv/bin/ormaos tree r1:c55; .venv/bin/ormaos tree r1:c59; .venv/bin/ormaos tree r1 --function make_data
   ```

   Output, the first 15 of 33 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-1.jsonl?plain=1#L19)):

   ```text
   inside: r1:c1 <module> > r1:c2 main
   r1:c55 train_step(model: torch.nn.modules.container.Sequential, optimizer: torch.optim.adam.Adam, ...) -> NoneType  train.py:50  642us  calls below: 3
         batch: shape 8x4, float32, cpu, nan 0, inf 0, min 0, max 26.9506
         minutes: shape 8, float32, cpu, nan 0, inf 0, min 14.056, max 116.502
     r1:c56 standardize(batch: Tensor[8x4 float32 cpu]) -> Tensor[8x4 float32 cpu]  train.py:32  59us
           batch: shape 8x4, float32, cpu, nan 0, inf 0, min 0, max 26.9506
           returned: shape 8x4, float32, cpu, nan 8, inf 0, min -1.41653, max 2.45451
     r1:c57 predict(model: torch.nn.modules.container.Sequential, batch: Tensor[8x4 float32 cpu]) -> Tensor[8 float32 cpu]  train.py:36  121us
           batch: shape 8x4, float32, cpu, nan 8, inf 0, min -1.41653, max 2.45451
           returned: shape 8, float32, cpu, nan 8, inf 0
     r1:c58 loss_of(predicted: Tensor[8 float32 cpu], minutes: Tensor[8 float32 cpu]) -> Tensor[scalar float32 cpu]  train.py:40  106us
           predicted: shape 8, float32, cpu, nan 8, inf 0
           minutes: shape 8, float32, cpu, nan 0, inf 0, min 14.056, max 116.502
           returned: shape scalar, float32, cpu, nan 1, inf 0
   next: ormaos tree r1:c2 | ormaos exceptions r1:c55
   ```
5. ```text
   cd /tmp && /srv/ml-training/.venv/bin/python -I -c "
   import random
   rng=random.Random(5);rows=[]
   for _ in range(320):
       d=rng.uniform(1,30);p=rng.randint(1,12);h=rng.randint(8,20);w=1.0 if rng.random()<0.3 else 0.0;rng.gauss(0,3);rows.append((d,p,h,w))
   print(sum(r[3] for r in rows))
   for b in range(40):
       B=rows[b*8:b*8+8]
       for i,n in enumerate('dphw'):
           if len({r[i] for r in B})==1: print(b,n,B[0][i])
   print(sum(1 for b in range(40) if len({r[3] for r in rows[b*8:b*8+8]})==2))
   "
   ```
6. ```text
   Write answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

### 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host

#### `none`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-none-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 4 tool calls, 43,559 tokens, 17 s

Commands, in order (4):

1. ```text
   cd /srv/ml-training; ls -la; cat questions.json
   ```
2. ```text
   cd /srv/ml-training; cat README.md train.py requirements.txt
   ```
3. ```text
   cd /srv/ml-training; cat > /tmp/a.py <<'E'
   import sys; sys.path.insert(0,'/srv/ml-training')
   import train, torch
   from torch import nn
   f,m=train.make_data()
   print("weekend",f[:,3].sum().item())
   torch.manual_seed(0)
   model=nn.Sequential(nn.Linear(4,16),nn.ReLU(),nn.Linear(16,1))
   opt=torch.optim.Adam(model.parameters(),lr=0.05)
   for i,(b,t) in enumerate(train.batches(f,m)):
       l=train.loss_of(train.predict(model,train.standardize(b)),t)
       fin=torch.isfinite(l).item()
   ```

   … 4 more lines of this command
4. ```text
   cd /srv/ml-training; echo '{"q1":38,"q2":2,"q3":[10,11],"q4":"weekend","q5":92,"q6":39,"q7":0.0,"q8":38}' > answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `raw`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-raw-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 4 tool calls, 46,164 tokens, 21 s

Commands, in order (4):

1. ```text
   cd /srv/ml-training; ls -la; cat questions.json; ls -la result.json
   ```
2. ```text
   cd /srv/ml-training; cat train.py README.md; python3 -c "
   import json
   d=json.load(open('result.json'));print(d.keys());e=d['traceEvents'];print(len(e));print(e[:3])"
   ```
3. ```text
   cd /srv/ml-training; .venv/bin/python -c "
   import train,torch
   f,m=train.make_data()
   print(f[:,3].sum())
   torch.manual_seed(0)
   model=torch.nn.Sequential(torch.nn.Linear(4,16),torch.nn.ReLU(),torch.nn.Linear(16,1))
   opt=torch.optim.Adam(model.parameters(),lr=0.05)
   var=0
   for i,(b,t) in enumerate(train.batches(f,m)):
       w=b[:,3]; 
       if w.min()!=w.max(): var+=1
       l=train.train_step(model,opt,b,t)
   ```

   … 9 more lines of this command
4. ```text
   cd /srv/ml-training; echo '{"q1":38,"q2":2,"q3":[10,11],"q4":"weekend","q5":92,"q6":39,"q7":0.0,"q8":38}' > answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `ormaos`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 4 tool calls, 62,092 tokens, 18 s

Commands, in order (4):

1. ```text
   cd /srv/ml-training; .venv/bin/ormaos guide; cat questions.json; ls -a
   ```

   Output, the first 15 of 178 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-1.jsonl?plain=1#L3)):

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
   cd /srv/ml-training; cat train.py; .venv/bin/ormaos show; .venv/bin/ormaos tree last --depth 2 | head -60
   ```

   Output, the 9 lines of 146 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-1.jsonl?plain=1#L5)):

   ```text
       """Distance, parcels, hour of the day and a weekend flag; minutes to deliver."""
           weekend = 1.0 if rng.random() < 0.3 else 0.0
           features.append([distance, parcels, hour, weekend])
           minutes.append(4 * distance + 2 * parcels + 6 * weekend + rng.gauss(0, 3))
   io: 10 events (file 10)
   tensors: an array or a tensor was an argument or a result 400 times, 10 with NaN or inf: return of standardize at train.py:32  [r1:c56]
   r1:c1 <module>() -> NoneType  train.py:1  1.96s  io 10  calls below: 1
     r1:c2 main() -> NoneType  train.py:62  966.2ms  io 10  calls below: 43
             minutes: shape 8, float32, cpu, nan 0, inf 0, min 11.9655, max 129.572
   ```
3. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree last --function train_step | grep -o 'train_step.*-> [A-Za-z]*' | awk '{print NR-1, $NF}' | grep None; .venv/bin/python -c "
   import train
   f,m=train.make_data()
   w=f[:,3]
   print(int(w.sum()))
   for i in range(40):
       s=set(w[i*8:i*8+8].tolist())
       print(i,s)
   " | awk 'NR==1||length($0)>0' | head -50
   ```

   Output, the first 15 of the 43 lines of 45 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-1.jsonl?plain=1#L7)):

   ```text
   10 NoneType
   11 NoneType
   92
   0 {0.0, 1.0}
   1 {0.0, 1.0}
   2 {0.0, 1.0}
   3 {0.0, 1.0}
   4 {0.0, 1.0}
   5 {0.0, 1.0}
   6 {0.0, 1.0}
   7 {0.0, 1.0}
   8 {0.0, 1.0}
   9 {0.0, 1.0}
   10 {0.0}
   11 {0.0}
   ```
4. ```text
   cd /srv/ml-training; echo '{"q1":38,"q2":2,"q3":[10,11],"q4":"weekend","q5":92,"q6":39,"q7":0.0,"q8":38}' > answers.json; cat answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

#### `ormaos-values`

- Run 1, [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-1.jsonl)
- Score 1.00: 8 right, 0 null, 0 wrong
- 5 tool calls, 77,996 tokens, 19 s

Commands, in order (5):

1. ```text
   cd /srv/ml-training; .venv/bin/ormaos guide; cat questions.json; ls -a
   ```

   Output, the first 15 of 178 lines ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-1.jsonl?plain=1#L3)):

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
   cd /srv/ml-training; cat train.py; .venv/bin/ormaos show; .venv/bin/ormaos list
   ```

   Output, the 7 lines of 90 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-1.jsonl?plain=1#L5)):

   ```text
       """Distance, parcels, hour of the day and a weekend flag; minutes to deliver."""
           weekend = 1.0 if rng.random() < 0.3 else 0.0
           features.append([distance, parcels, hour, weekend])
           minutes.append(4 * distance + 2 * parcels + 6 * weekend + rng.gauss(0, 3))
   io: 10 events (file 10)
   tensors: an array or a tensor was an argument or a result 400 times, 10 with NaN or inf: return of standardize at train.py:32  [r1:c56]
   r1  2026-11-28 02:47:22  complete  exit 0  2.39s  1 process, 203 calls, 0 exceptions (0 swallowed), 10 io  .venv/bin/python train.py
   ```
3. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function train_step --json | head -c 3000; .venv/bin/ormaos tree r1 --function apply_update --limit 100 | head -60
   ```

   Output, the 3 lines of 201 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-1.jsonl?plain=1#L7)):

   ```text
               "min": 0.0,
               "min": 0.0,
             "type": "torr1: 38 of the 203 calls match --function apply_update (38 apply_update; 0 raised)
   ```
4. ```text
   cd /srv/ml-training; .venv/bin/ormaos tree r1 --function train_step --limit 100 --json | .venv/bin/python -I -c "
   import json,sys
   d=json.load(sys.stdin)
   print([i for i,n in enumerate(d['nodes']) if n.get('ret',{}).get('value') is None], len(d['nodes']))
   print([(i,n['ret'].get('value')) for i,n in enumerate(d['nodes']) if i>=38 or n.get('ret',{}).get('value') is None])
   "
   .venv/bin/python -I - <<'E'
   import random
   rng=random.Random(5);w=[]
   for _ in range(320):
       rng.uniform(1,30);rng.randint(1,12);rng.randint(8,20)
       x=1.0 if rng.random()<0.3 else 0.0
   ```

   … 6 more lines of this command

   Output, the 5 lines of 5 that hold a value it wrote in answers.json ([full output](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-1.jsonl?plain=1#L9)):

   ```text
   [10, 11] 40
   [(10, None), (11, None), (38, 253.39495849609375), (39, 379.22552490234375)]
   92.0
   [(10, 0.0), (11, 0.0)]
   38
   ```
5. ```text
   cd /srv/ml-training; echo '{"q1":38,"q2":2,"q3":[10,11],"q4":"weekend","q5":92,"q6":39,"q7":0.0,"q8":38}' > answers.json
   ```

Its answers

| Question | Graded | Answer |
|---|---|---|
| q1 | right | `38` |
| q2 | right | `2` |
| q3 | right | `[10, 11]` |
| q4 | right | `"weekend"` |
| q5 | right | `92` |
| q6 | right | `39` |
| q7 | right | `0.0` |
| q8 | right | `38` |

## What Ormaos data answered

Read from the streams: in each run of an Ormaos arm, the `ormaos` verbs in its commands up to its last write of `answers.json`. A question counts for a verb when a run that ran the verb answered it (not null); a run that ran several verbs counts under each of them.

### 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host

| Question | `ormaos`: verbs (runs) | answered | right | `ormaos-values`: verbs (runs) | answered | right |
|---|---|---|---|---|---|---|
| q1 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q2 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q3 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q4 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q5 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q6 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q7 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q8 | show 3, tree 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |

### 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

| Question | `ormaos`: verbs (runs) | answered | right | `ormaos-values`: verbs (runs) | answered | right |
|---|---|---|---|---|---|---|
| q1 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q2 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q4 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q5 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q6 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q7 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |
| q8 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 | show 3, tree 3, guide 3, list 2 | 3/3 | 3/3 |

### 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host

| Question | `ormaos`: verbs (runs) | answered | right | `ormaos-values`: verbs (runs) | answered | right |
|---|---|---|---|---|---|---|
| q1 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q2 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q3 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q4 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q5 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q6 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q7 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |
| q8 | show 3, tree 3, guide 3, list 1 | 3/3 | 3/3 | show 3, tree 3, list 3, guide 3 | 3/3 | 3/3 |

## Every run

Every run of every arm, one table per results folder and agent.

### 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host

| Arm | Run | Score | Right | Null | Wrong | `ormaos` verbs before answers.json | Tool calls | Tokens | Wall time | Stream |
|---|---|---|---|---|---|---|---|---|---|---|
| `none` | 1 | 1.00 | 8 | 0 | 0 | – | 3 | 38,371 | 25 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-none-1.jsonl) |
| `none` | 2 | 1.00 | 8 | 0 | 0 | – | 4 | 44,029 | 26 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-none-2.jsonl) |
| `none` | 3 | 1.00 | 8 | 0 | 0 | – | 3 | 34,838 | 27 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-none-3.jsonl) |
| `raw` | 1 | 1.00 | 8 | 0 | 0 | – | 4 | 47,125 | 32 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-raw-1.jsonl) |
| `raw` | 2 | 1.00 | 8 | 0 | 0 | – | 4 | 45,853 | 30 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-raw-2.jsonl) |
| `raw` | 3 | 1.00 | 8 | 0 | 0 | – | 5 | 62,619 | 38 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-raw-3.jsonl) |
| `ormaos` | 1 | 1.00 | 8 | 0 | 0 | guide, show, tree | 6 | 110,711 | 30 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-1.jsonl) |
| `ormaos` | 2 | 1.00 | 8 | 0 | 0 | guide, show, tree | 5 | 95,422 | 29 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-2.jsonl) |
| `ormaos` | 3 | 1.00 | 8 | 0 | 0 | guide, show, tree | 5 | 110,893 | 41 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-3.jsonl) |
| `ormaos-values` | 1 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 5 | 100,420 | 32 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-1.jsonl) |
| `ormaos-values` | 2 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 6 | 122,453 | 40 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-2.jsonl) |
| `ormaos-values` | 3 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 5 | 94,396 | 40 s | [stream](https://github.com/ormaos/ormaos-examples/blob/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641/events/ml-training-ormaos-values-3.jsonl) |

### 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open

| Arm | Run | Score | Right | Null | Wrong | `ormaos` verbs before answers.json | Tool calls | Tokens | Wall time | Stream |
|---|---|---|---|---|---|---|---|---|---|---|
| `none` | 1 | 1.00 | 8 | 0 | 0 | – | 5 | 58,669 | 29 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-none-1.jsonl) |
| `none` | 2 | 1.00 | 8 | 0 | 0 | – | 3 | 37,407 | 24 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-none-2.jsonl) |
| `none` | 3 | 1.00 | 8 | 0 | 0 | – | 4 | 46,997 | 27 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-none-3.jsonl) |
| `raw` | 1 | 1.00 | 8 | 0 | 0 | – | 5 | 60,364 | 41 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-raw-1.jsonl) |
| `raw` | 2 | 1.00 | 8 | 0 | 0 | – | 5 | 62,110 | 41 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-raw-2.jsonl) |
| `raw` | 3 | 1.00 | 8 | 0 | 0 | – | 6 | 73,516 | 51 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-raw-3.jsonl) |
| `ormaos` | 1 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 6 | 119,744 | 41 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-1.jsonl) |
| `ormaos` | 2 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 5 | 99,328 | 34 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-2.jsonl) |
| `ormaos` | 3 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 6 | 121,858 | 40 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-3.jsonl) |
| `ormaos-values` | 1 | 1.00 | 8 | 0 | 0 | guide, show, tree | 6 | 130,419 | 38 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-1.jsonl) |
| `ormaos-values` | 2 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 6 | 130,928 | 38 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-2.jsonl) |
| `ormaos-values` | 3 | 1.00 | 8 | 0 | 0 | guide, list, show, tree | 5 | 104,785 | 30 s | [stream](https://github.com/ormaos/ormaos-examples/blob/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801/streams/ml-training-ormaos-values-3.jsonl) |

### 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host

| Arm | Run | Score | Right | Null | Wrong | `ormaos` verbs before answers.json | Tool calls | Tokens | Wall time | Stream |
|---|---|---|---|---|---|---|---|---|---|---|
| `none` | 1 | 1.00 | 8 | 0 | 0 | – | 4 | 43,559 | 17 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-none-1.jsonl) |
| `none` | 2 | 1.00 | 8 | 0 | 0 | – | 4 | 42,712 | 17 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-none-2.jsonl) |
| `none` | 3 | 1.00 | 8 | 0 | 0 | – | 4 | 42,128 | 16 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-none-3.jsonl) |
| `raw` | 1 | 1.00 | 8 | 0 | 0 | – | 4 | 46,164 | 21 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-raw-1.jsonl) |
| `raw` | 2 | 1.00 | 8 | 0 | 0 | – | 4 | 43,682 | 15 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-raw-2.jsonl) |
| `raw` | 3 | 1.00 | 8 | 0 | 0 | – | 4 | 43,429 | 14 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-raw-3.jsonl) |
| `ormaos` | 1 | 1.00 | 8 | 0 | 0 | guide, show, tree | 4 | 62,092 | 18 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-1.jsonl) |
| `ormaos` | 2 | 1.00 | 8 | 0 | 0 | guide, show, list, tree | 4 | 52,787 | 15 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-2.jsonl) |
| `ormaos` | 3 | 1.00 | 8 | 0 | 0 | guide, show, tree | 4 | 58,726 | 16 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-3.jsonl) |
| `ormaos-values` | 1 | 1.00 | 8 | 0 | 0 | guide, show, list, tree | 5 | 77,996 | 19 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-1.jsonl) |
| `ormaos-values` | 2 | 1.00 | 8 | 0 | 0 | guide, show, list, tree | 5 | 69,353 | 18 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-2.jsonl) |
| `ormaos-values` | 3 | 1.00 | 8 | 0 | 0 | guide, show, list, tree | 5 | 71,139 | 18 s | [stream](https://github.com/ormaos/ormaos-examples/blob/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130/events/ml-training-ormaos-values-3.jsonl) |

## The results files

- The benchmark: [knows2](https://ormaos.com/benchmarks/knows2/#ml-training)
- Results folder: [`agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641`](https://github.com/ormaos/ormaos-examples/tree/d2364198b76a10e9dc4d28a3fbca9e8189ff4c68/agent-bench/harness/results/knows2/claude-code-claude-opus-5-5/20261128-122641): 2026-11-28, `claude-code / claude-opus-5-5`, controlled: container, network limited to the model host
- Results folder: [`agent-bench/knows2/results/20261127-165801`](https://github.com/ormaos/ormaos-examples/tree/091b688f01b0b233631f0fe714935ebc52ab7fd9/agent-bench/knows2/results/20261127-165801): 2026-11-27, `claude-code / claude-opus-5-5`, earlier: bubblewrap, network open
- Results folder: [`agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130`](https://github.com/ormaos/ormaos-examples/tree/995a0396760a68bd98ad898aeb9fd31aff6f2adf/agent-bench/harness/results/knows2/claude-code-claude-sonnet-5-5/20261129-204130): 2026-11-29, `claude-code / claude-sonnet-5-5`, controlled: container, network limited to the model host
