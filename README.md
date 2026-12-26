# Int and Float Practice Projects

Three small Python programs I wrote while learning variables, numbers, and the difference between `int` and `float`.

| Project | File | Level | What it practices |
|---|---|---|---|
| 🐷 Piggy Bank | [piggyBank.py](piggyBank.py) | Very easy | Variables, `int` arithmetic |
| 📝 Report Card Grade | [reportCardGrade.py](reportCardGrade.py) | Easy | `/`, `int()`, `round()` |
| 🥚 Egg Farm | [eggFarm.py](eggFarm.py) | Medium | `//`, `%`, mixing `int` and `float` |

## How to Run

You only need Python 3. There is nothing else to install. Open a terminal in this folder and run any of the files:

```
python piggyBank.py
python reportCardGrade.py
python eggFarm.py
```

The programs do not ask for any input. To try other numbers, change the values at the top of the file and run it again.

## Projects

### 🐷 Piggy Bank

Calculates how much money is in a piggy bank that holds 14 banknotes of 5 TL and 9 banknotes of 10 TL.

```
Total of the fives: 70 TL
Total of the tens: 90 TL
Total money in the piggy bank: 160 TL
```

**What I learned:** Adding and multiplying `int` values gives an `int`, so the result is `160` and not `160.0`.

### 📝 Report Card Grade

Finds the total and the average of three exam grades (70, 85, and 90), then shows the average in three different ways.

```
245
Exam Grade Average (Unrounded): 81.67
Exam Grade Average: 81
Exam Grade Average (Rounded): 82
```

**What I learned:** The full average is `81.666...`, and each function treats it differently:

| Code | Result | What it does |
|---|---|---|
| `round(examGradeAverage, 2)` | `81.67` | Rounds to 2 decimal places |
| `int(examGradeAverage)` | `81` | Cuts off the decimal part |
| `round(examGradeAverage)` | `82` | Rounds to the nearest whole number |

### 🥚 Egg Farm

Packs eggs into cartons of 30 and calculates the income. A full carton sells for 142.5 TL, and each leftover egg sells for 5.25 TL.

| | 1000 eggs | 500 eggs |
|---|---|---|
| Full cartons | 33 | 16 |
| Leftover eggs | 10 | 20 |
| Eggs missing to fill one more carton | 20 | 10 |
| Total income | 4755.0 TL | 2385.0 TL |

The program also tries 900 eggs, which fill exactly 30 cartons with no eggs left over.

**What I learned:** `//` tells me how many full cartons there are, and `%` tells me how many eggs are left. The income is a `float` because the prices are `float` values.

## Quick Reference

| Operation | Example | Result |
|---|---|---|
| Division, always gives a `float` | `8 / 4` | `2.0` |
| Floor division | `17 // 5` | `3` |
| Remainder | `17 % 5` | `2` |
| Convert to `int` | `int(81.67)` | `81` |
| Round | `round(81.67)` | `82` |
