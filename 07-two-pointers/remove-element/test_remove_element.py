"""Tests for every Remove Element solution and revisit. Run: pytest 07-two-pointers/remove-element -v

YOU write this file. Start simple (plain test_ functions with assert), then
move to pytest.raises and @pytest.mark.parametrize when you're ready.
two-sum/test_two_sum.py shows the full layout.

The tests have to look at the list AFTER the call, not just at the return
value: call the solution on a list, then check k and nums[:k].

Test plan (what to cover; you choose the exact lists):
  Normal cases
    1. The LeetCode examples: [3, 2, 2, 3] with val 3 -> k = 2, and
       [0, 1, 2, 2, 3, 0, 4, 2] with val 2 -> k = 5.
    2. val that is not in the list -> k = len(nums), nothing removed.
    3. Every element equals val -> k = 0.
    4. val at the start, at the end, and several in a row.
    5. val = 0, and negative numbers.
  Edge cases
    6. An empty list -> 0; a single element that equals val; one that doesn't.
  What counts as correct
    7. Only the FIRST k elements matter. Compare sorted(nums[:k]) with the
       expected values, because the swap_with_last approach changes the
       order. For the order-keeping approaches (brute_force_remove,
       two_pointers, slice_assignment) also check the exact order.
    8. In place: after the call the SAME list object holds the answer
       (a solution that only returns a new list must fail your test).
  Bad inputs
    9. A string, tuple or None instead of a list; a float element; val as a
       string or None -> TypeError.
  Size and random
   10. 100,000 elements (brute_force_remove is too slow: leave it out, like
       SLOW = {"brute_force"} in two-sum/test_two_sum.py).
   11. 1,000 random lists compared with
       [x for x in original if x != val].

When you're done, Claude runs your tests against deliberately buggy versions
of removeElement to see which bugs they catch.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "removeElement")

# TODO: your tests here
