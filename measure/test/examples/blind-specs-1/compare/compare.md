# Decisions each spec yields under decision.rule.md

Matching of variants (excluded from decisions anyway, as "where the sides
differ"): pair-01 spec-2 a = y, b = x; pair-02 and pair-03 spec-1 b = x;
pair-04 spec-1 a = x, b = y.

## pair-01

spec-1:
1. input `axles`: int
2. input `hour`: int
3. output of `toll`: int
4. axles case 1, condition: axles > 4
5. axles case 1, outcome: 12
6. axles case 2, condition: axles > 2 (3 or 4)
7. axles case 2, outcome: 8
8. axles otherwise, outcome: 4
9. axles: add a case
10. hour case 1, condition: hour < 6
11. hour case 1, outcome: halve with floor division
12. hour case 2, condition: hour >= 17
13. hour case 2, outcome: double
14. hour otherwise, outcome: unchanged
15. hour: add a case

("not range-checked", "no errors": absence of further cases, covered by 9 and 15; the helpers `base`/`adjusted` are a side difference, excluded.)

spec-2: the same 15 (R1 gives 4-9, R2 gives 10-15, the signature 1-3; examples add none; helpers excluded).

same

## pair-02

spec-1:
1. input `Order.quantity`: int
2. input `Order.distance`: int
3. input `delivery(order)`: an `Order`
4. output of `delivery`: int, packing + carriage
5. packing condition: quantity > 3
6. packing outcome: 5
7. packing otherwise, outcome: 2
8. packing: add a case
9. carriage condition: distance > 100
10. carriage outcome: 12
11. carriage otherwise, outcome: 4
12. carriage: add a case

(the table adds none; `packing`/`carriage` helpers excluded.)

spec-2: the same 12 ("no validation or errors" adds none; the result list and examples add none; helpers excluded).

same

## pair-03

spec-1:
1. input `visits`: int
2. input `months`: int
3. output of `dues`: int, tier + joining
4. tier condition: visits > 12
5. tier outcome: 30
6. tier otherwise, outcome: 18
7. tier: add a case
8. joining condition: months <= 1
9. joining outcome: 15
10. joining otherwise, outcome: 0
11. joining: add a case

(R3's examples add none; `tier`/`joining` helpers excluded.)

spec-2: the same 11 ("no validation or errors" and the examples add none; helpers excluded).

same

## pair-04

spec-1:
1-6. inputs: `millilitres` int and `name` str, for each of `card`, `shelf`, `menu`
7-9. outputs: str, for each of `card`, `shelf`, `menu`
10. value: 250 ml per cup (shared by all three)
11. value: round up (shared)
12. value: name in title case (shared)
13. value: caption suffix `:` (shared)
14. value: `card` format `"<caption> <cups> cups"`
15. value: `shelf` format `"<cups>c | <caption>"`
16. value: `menu` format `"<caption> (<cups> cups)"`

(R4's examples add none; `cups`/`heading` vs `portion` excluded. A finer reading splitting each format into its literals splits both specs alike.)

spec-2: the same 16. Its `(ml + 249) // 250` equals rounding up for every integer, negatives included, so it is decision 11, not a further value; "cups is not made singular for 1" and "no errors" state the absence of a case where no case analysis exists, so add none.

same

all same
