from tea import wire


class DescribeSame:
    def it_holds_false_unlike_0_and_a_tuple_like_a_list(self):
        assert not wire.same(False, 0)
        assert wire.same((1, "a"), [1, "a"])
