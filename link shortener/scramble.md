In this file I wanted to explore how I decide when to expand the size of the dictionary/change the length of the shortened code.

Each time scramble picks a code, it’s an independent draw. If a fraction f of all codes are taken, a draw is a hit (free code) with probability 1 - f. Call that p.

You’re repeating a coin flip until it lands the way you want, and the average number of flips is 1/p. Intuition: if 1 in 10 draws is free, you expect about 10 draws per success. That’s all 1 / (1 - f) says.

The formula gives an average, though, and averages hide the tail. The probability that your first n draws all collide is f^n, since each draw independently collides with probability f. So at 80% full:

1 try fails: 0.8
10 tries all fail: 0.8^10 ≈ 11%
20 tries all fail: 0.8^20 ≈ 1%

An average of 5 tries sounds fine, but one in nine requests would still need more than 10. That tail is why the cap needs thinking about separately from the average.

What’s a good number of attempts?

There’s no universal number. It follows from two choices you make:

Your growth threshold (say you grow the length at f).
How rare a cap failure should be (say you tolerate a chance q of hitting the cap).

Solve f^n ≤ q for n. For example, growing at 50% full with a cap of 10 gives 0.5^10 ≈ 0.1%. Growing at 90% with the same cap gives 0.9^10 ≈ 35%, which is terrible. So the threshold and the cap aren’t independent: a late threshold forces a big cap, and an early threshold lets the cap stay small.

Also, they do different jobs:

The threshold is your capacity strategy (grow before it’s too crowded).
The cap is a safety net that turns a possible infinite loop into a bounded one. In normal operation it should almost never fire. If it does, something’s wrong or you got very unlucky, and that’s why the failure should be loud.