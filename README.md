# The Eighty-Five Clue Theorem for the XOR Sudoku Grid

How many entries must you reveal so that a stranger can reconstruct one particular 16 by 16 Sudoku? A specific puzzle with **85** clues already has a Lean-verified unique solution. Two exhaustive computations found that every selection of 84 clues admits another completion. Full formal verification of this second assertion is open. [Goal and explicit puzzle](https://prove2.me/theorems/72bac48d-18f9-5b17-af0e-d6e03ffbb24e) · [85-clue proof](https://prove2.me/theorems/3aa4181c-fec5-55c0-83e6-ff4c88e1a7dd)

On 2 December 2026 the 71 geometric cases had 71 checked propositional certificates, three complete local Lean family proofs (weights 36, 49 and 63) and one complete family proof accepted on Prove2Me (weight 63). Each public branch page shows its current status and contributor. [All 71 work units](cases.csv) · [Public proof frontier](https://prove2.me/theorems/1b5065bf-5477-56cf-927f-dc3c0ae54126) · [Accepted case](https://prove2.me/theorems/5cc5a66b-a992-592f-991c-fae343bd57f8)

## Reproduce a case

Download and extract `xor-sudoku-71-audit.zip`. Its SHA-256 is `9198037530f6243236d3f684efe2b6e89d551026b2994fb3067c5cf84533ef34`. The archive contains the per-case formula and proof digests, checking and generation code, finite Sudoku data, the first independent enumeration and the pinned Lean reduction. [Download the audit](https://github.com/gperdigao/xor-sudoku-85/releases/download/audit-v1/xor-sudoku-71-audit.zip)

Use Python 3.11 or later and run these commands from the extracted directory. The first command regenerates and matches the 71 input formulas. The second runs a supported CaDiCaL build and independently checks an entire proof. The solver bundled with Lean 4.33.1 on Windows was used in the original run.

```sh
python scripts/xor_replay_71.py
python scripts/xor_replay_71.py --case whole-49 --solver /path/to/cadical
```

Replace `whole-49` with the work unit from the index. The geometry is fixed by the public case definition. The 71 original runs contain 95,388,817 independently checked deductions. Their initial formulas and deduction streams have separate SHA-256 digests. A different solver build can produce an equally valid proof with a different digest. [Public case predicate](https://prove2.me/definitions/7009e37d-b6f5-5ef0-a800-566c73a26b4b)

## Verify a stored proof without running the solver

The release includes original compressed formula/proof pairs where the streams were retained. For weight 49, download `whole-49.cnf.gz` and `whole-49.lrat.gz` and put them beside the extracted audit directory. Compile the self-contained streaming checker from the audit. On Linux or macOS run the following in a fresh directory, adjusting the path to the source if needed. The checker prints `VERIFIED` followed by the counts. SHA-256 values in `cases.csv` refer to the uncompressed bytes.

```sh
cc -O3 -std=c11 xor-sudoku-71-audit/scripts/xor_rup_stream.c -o xor-rup-check
gzip -dc whole-49.cnf.gz > whole-49.cnf
gzip -dc whole-49.lrat.gz | ./xor-rup-check whole-49.cnf
```

[Original input](https://github.com/gperdigao/xor-sudoku-85/releases/download/audit-v1/whole-49.cnf.gz) · [Original proof](https://github.com/gperdigao/xor-sudoku-85/releases/download/audit-v1/whole-49.lrat.gz) · [Release files](https://github.com/gperdigao/xor-sudoku-85/releases/tag/audit-v1)

## Contribute a Lean proof

Choose one open row in `cases.csv` and open its Prove2Me theorem. Verify the exact geometric branch in Lean 4.33.1 with Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. This includes the passage from a Sudoku clue set to the propositional constraints, or a direct proof of the same geometric conclusion. Submit the proof to the existing branch under your own account. The case split already connects those records to the exact-minimum theorem.

The computation and mission were organized by Gonçalo Perdigão with AI assistance. Eppstein and Zhang's work supplies the packed Latin-square construction and its lower bound of 80. The exact question here concerns the displayed grid. [Gonçalo Perdigão](https://prove2.me/users/goncalo-perdigao-8492337a-0156-4738-afbd-f2541e317cbe) · [Eppstein and Zhang, 2026](https://arxiv.org/abs/2607.05728)

## Existing proofs and local Lean sources

The [project register](https://github.com/gperdigao/xor-sudoku-85/blob/main/PROOFS.md) links every fixed-grid theorem and definition listed under this project on the captain’s profile, including accepted supporting results. The two complete local Lean source trees for weights 36 and 49 contain 674 modules. Each root was checked against its exact public case statement. [Lean source download](https://github.com/gperdigao/xor-sudoku-85/releases/download/audit-v1/lean-families-36-and-49.zip) · [Example of a proof checked directly from the public download](https://github.com/gperdigao/xor-sudoku-85/blob/main/examples/whole-49-replay.json)

To replay a stored original certificate directly from GitHub with the compiled independent C checker, run `python verify_stored.py --case whole-49 --checker ./xor-rup-check`.

The [SHA256SUMS](SHA256SUMS) file covers the compressed downloads. The digests in [cases.csv](cases.csv) identify each uncompressed formula and original proof stream.
