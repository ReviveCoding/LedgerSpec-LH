# Reconciling ambiguous ledger entries without posting

Technical report · LedgerSpec-LH

LedgerSpec-LH proposes one-to-one links between bank rows and ledger entries. Its main failure case is a plausible match that consumes a row needed by a different entry. The engine keeps conflicting relationships available for review and records the completed request in a local SQLite journal. It makes no accounting postings.

## Matching and validation

The matcher extracts references from normalized text, checks party evidence and tracks duplicate bank fingerprints. Duplicate, late and amount-mismatch relationships can require review. A final uniqueness check compares the number of matches with the number of distinct identifiers on each side. A balanced journal is a separate invariant. Equal debit and credit totals do not identify the correct bank row.

## Offline regression

| Input | R3 correct links | R5 correct links | Pair F1, R3 to R5 |
| --- | ---: | ---: | ---: |
| Bank Feed and Ledger practice data | 177/198 | 177/198 | 94.40% to 94.40% |
| RecBench USD payouts | 334/447 | 415/447 | 85.53% to 96.29% |

R5 recovered 81 links and left 32 conflicts unresolved on the USD subset. With no observed false automatic matches, pair F1 simplifies to twice the number recovered divided by the sum of recovered and labeled links. For R5 this gives $830/862=96.29$ percent. The gain is 10.76 percentage points on data used to investigate earlier errors.

The synthetic 1,000-row workflow median fell from 14.559 to 1.029 seconds across five fresh processes per version on one Windows workstation. Both versions reproduced all 240 journal cent discrepancies.

## Portable checks

Run the reconciliation and journal examples with separate request IDs. Verify that B2 remains open with a 200-cent difference and that J1 balances at 10,000 cents per side. These examples test the portable CLI. Reproducing the timing and link study requires the original batch wrapper and evaluation inputs.

## Source record

- [Project documentation at 1370981c0](https://github.com/ReviveCoding/LedgerSpec-LH/blob/1370981c0dc4631c1076dfbb81c34cf80344c07b/README.md)
- [docs/evaluation.md](https://github.com/ReviveCoding/LedgerSpec-LH/blob/1370981c0dc4631c1076dfbb81c34cf80344c07b/docs/evaluation.md)
- [docs/usage.md](https://github.com/ReviveCoding/LedgerSpec-LH/blob/1370981c0dc4631c1076dfbb81c34cf80344c07b/docs/usage.md)
- [src/ledgerspec_lh/reconciliation.py](https://github.com/ReviveCoding/LedgerSpec-LH/blob/1370981c0dc4631c1076dfbb81c34cf80344c07b/src/ledgerspec_lh/reconciliation.py)
